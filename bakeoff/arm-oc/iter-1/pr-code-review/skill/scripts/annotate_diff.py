#!/usr/bin/env python3
"""Annotate a unified diff with real file line numbers and list review leads.

Usage: python3 annotate_diff.py PATH_TO_DIFF [--leads-only]

Output part 1: every hunk line as `path:NEW_LINE | +/space | text` (removed
lines show `path:-OLD_LINE | - | text`). Cite these numbers in the review.
Output part 2: LEADS, grouped by hunt-list class. A lead is a line worth a
look, never a finding by itself. Many leads are fine code.
"""
import re
import sys
from collections import defaultdict

HUNK = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")

PATTERNS = {
    "R race / shared state": [
        (r"^[A-Za-z_][A-Za-z0-9_]*\s*(:\s*[^=]+)?=\s*(\{|\[|dict\(|set\(|defaultdict|OrderedDict|Counter)", "module-level mutable container: who writes it, and across an await?"),
        (r"^\s*global\s+\w+", "global write"),
        (r"\.\w+\s*[-+]=|=\s*\w+\.\w+\s*[-+]\s*", "read-modify-write in Python: is the read locked or the write atomic?"),
        (r"with_for_update|FOR UPDATE|SKIP LOCKED", "row lock present: check it covers the read that decides"),
        (r"if\s+.*\b(balance|count|quota|stock|limit|remaining|used|seats|credits)\b.*[<>]", "check-then-act candidate: is the value re-checked atomically at write time?"),
        (r"get_or_create|first\(\)\s*$|scalar_one_or_none", "lookup-then-insert candidate: unique constraint / ON CONFLICT?"),
    ],
    "A authn / authz": [
        (r"@(router|app)\.(get|post|put|patch|delete)\(", "endpoint: who may call it, and what objects can it reach?"),
        (r"session\.get\(|\.get\(\s*\w+,\s*\w*id", "fetch by client-supplied id: scoped to caller/tenant?"),
        (r"select\([^)]*\)(?!.*where)", "select without where on this line: check scoping"),
        (r"\b(role|is_admin|is_owner|permission|scopes?)\b\s*(==|!=|in|not in)|\.role\b", "privilege logic: checked on the actor, not the target?"),
        (r"class \w+(?<!Out)(?<!Response)(?<!Read)\(BaseModel\)", "request model: can the client set fields it must not (role, owner_id, tenant_id, is_admin)?"),
        (r"model_dump\(|\.dict\(\)|\*\*\w+\.(model_dump|dict)", "mass assignment candidate"),
    ],
    "M migration": [
        (r"op\.add_column", "add column: NOT NULL without server_default on a populated table? volatile default?"),
        (r"nullable\s*=\s*False", "NOT NULL: existing rows? lock while scanning?"),
        (r"op\.create_index|create_index\(", "index: CONCURRENTLY + outside the transaction (autocommit_block)?"),
        (r"postgresql_concurrently|CONCURRENTLY", "concurrent index: inside autocommit_block?"),
        (r"autocommit_block", "autocommit block: what runs inside it?"),
        (r"op\.alter_column|new_column_name|op\.rename_table|op\.drop_column|op\.drop_table", "rename/drop/type change: does running code (old pods) still work?"),
        (r"op\.execute|UPDATE\s+\w+|INSERT\s+INTO|DELETE\s+FROM", "data change in migration: batched, outside the DDL transaction?"),
        (r"create_foreign_key|create_check_constraint|create_unique_constraint|ForeignKey\(", "constraint: NOT VALID then VALIDATE? unique built concurrently?"),
        (r"SET NOT NULL", "SET NOT NULL: full scan under ACCESS EXCLUSIVE unless a validated CHECK exists"),
        (r"def downgrade", "downgrade: reversible? data loss?"),
    ],
    "Y async": [
        (r"\brequests\.|urllib\.request|time\.sleep\(|\bopen\(|subprocess\.|psycopg2|\.read_text\(|smtplib", "blocking call: inside async def? (fine in plain def: FastAPI threadpool)"),
        (r"create_task\(|ensure_future\(", "fire-and-forget task: reference kept? exceptions observed?"),
        (r"BackgroundTasks|add_task\(", "background task: runs after response; session still open?"),
        (r"asyncio\.gather\(", "gather: shared session across tasks? return_exceptions?"),
    ],
    "T transactions / integrity / idempotency": [
        (r"\.commit\(\)|\.begin\(\)|\.rollback\(\)|\.flush\(\)", "transaction boundary: side effects before/after commit?"),
        (r"webhook|event_id|idempot|retry|redeliver", "external delivery: duplicate-safe?"),
        (r"datetime\.(utcnow|now)\(\)(?!\s*\.astimezone)|\.replace\(tzinfo", "datetime: naive vs aware comparison?"),
        (r"except\s*(Exception)?\s*:", "broad except: swallows a failure that should abort?"),
    ],
    "I injection / input": [
        (r"text\(\s*f[\"']|execute\(\s*f[\"']|f[\"'].*\b(SELECT|INSERT|UPDATE|DELETE|WHERE|ORDER BY)\b", "SQL built with f-string: is every interpolated value allowlisted?"),
        (r"\.format\(.*\)|%\s*\(", "string formatting near SQL?"),
        (r"Query\(|Path\(", "query/path param: bounds (ge/le) and types?"),
    ],
}


def parse(diff_text):
    files, rows = [], []
    path, old_no, new_no = None, 0, 0
    for raw in diff_text.splitlines():
        if raw.startswith("diff --git"):
            path = None
            continue
        if raw.startswith("+++ "):
            target = raw[4:].strip()
            path = target[2:] if target.startswith("b/") else target
            files.append(path)
            continue
        if raw.startswith("--- "):
            continue
        m = HUNK.match(raw)
        if m:
            old_no, new_no = int(m.group(1)), int(m.group(2))
            rows.append((path, None, "@@", raw))
            continue
        if path is None or not raw:
            if path is not None and raw == "":
                rows.append((path, new_no, " ", ""))
                old_no += 1
                new_no += 1
            continue
        tag, text = raw[0], raw[1:]
        if tag == "+":
            rows.append((path, new_no, "+", text))
            new_no += 1
        elif tag == "-":
            rows.append((path, -old_no, "-", text))
            old_no += 1
        elif tag == " ":
            rows.append((path, new_no, " ", text))
            old_no += 1
            new_no += 1
    return files, rows


def async_names(rows):
    return {m.group(1) for _, _, _, t in rows for m in [re.search(r"async def (\w+)", t)] if m}


def leads(rows):
    found = defaultdict(list)
    coros = async_names(rows)
    in_async = {}
    for path, no, tag, text in rows:
        if tag == "@@" or tag == "-":
            continue
        d = re.match(r"(\s*)(async\s+)?def\s+\w+", text)
        if d:
            in_async[path] = bool(d.group(2))
        if tag != "+" or re.match(r"\s*(from|import)\s", text):
            continue
        for cls, pats in PATTERNS.items():
            for pat, why in pats:
                if re.search(pat, text, re.IGNORECASE if cls.startswith("M") else 0):
                    note = why
                    if cls.startswith("Y") and "blocking" in why:
                        note = ("INSIDE async def: " if in_async.get(path) else "in plain def (likely fine): ") + why
                    found[cls].append(f"{path}:{no}  {text.strip()[:110]}  <- {note}")
                    break
        for name in coros:
            if re.search(rf"(?<![\w.])(\w+\.)?{name}\(", text) and not re.search(rf"(await|create_task|gather|ensure_future|def)\s*\(?\s*[\w.]*{name}\(", text):
                found["Y async"].append(f"{path}:{no}  {text.strip()[:110]}  <- calls coroutine `{name}` without await?")
        if re.search(r"\.(record|send|publish|emit|log_event|notify|enqueue)\(", text) and "await" not in text:
            found["Y async"].append(f"{path}:{no}  {text.strip()[:110]}  <- if this callee is async, it is never awaited")
    return found


def endpoints(rows):
    out, cur = [], None
    for path, no, tag, text in rows:
        if tag in ("@@", "-"):
            continue
        m = re.search(r"@(router|app)\.(get|post|put|patch|delete)\(\s*[\"']([^\"']*)", text)
        if m:
            cur = {"loc": f"{path}:{no}", "verb": m.group(2).upper(), "route": m.group(3), "deps": [], "fn": "", "new": tag == "+"}
            out.append(cur)
            continue
        if cur is not None and not cur["fn"]:
            f = re.search(r"(async\s+)?def\s+(\w+)", text)
            if f:
                cur["fn"] = ("async " if f.group(1) else "") + f.group(2)
        if cur is not None:
            cur["deps"] += re.findall(r"Depends\((\w*)", text)
            if re.search(r"\)\s*(->.*)?:\s*$", text) and cur["fn"]:
                cur = None
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        files, rows = parse(fh.read())
    if "--leads-only" not in argv:
        print("=== ANNOTATED DIFF (cite these line numbers) ===")
        for path, no, tag, text in rows:
            if tag == "@@":
                print(f"\n## {path}  {text}")
            elif tag == "-":
                print(f"{path}:-{-no} | - | {text}")
            else:
                print(f"{path}:{no} | {tag} | {text}")
    print("\n=== FILES ===")
    for f in files:
        kind = "MIGRATION" if re.search(r"alembic|migrations?/|versions/", f) else ("TEST" if "test" in f else "")
        print(f"- {f} {kind}".rstrip())
    print("\n=== ENDPOINTS (auth dependencies seen in the signature) ===")
    for e in endpoints(rows):
        deps = ", ".join(d or "?" for d in e["deps"]) or "NONE"
        ids = re.findall(r"\{(\w+)\}", e["route"])
        print(f"- {e['verb']} {e['route']}  {e['fn']}  at {e['loc']}  deps=[{deps}]" + (f"  client ids={ids}: object-level check needed" if ids else "") + ("" if e["new"] else "  (existing, context only)"))
    print("\n=== LEADS (places to look; most are fine; not findings) ===")
    found = leads(rows)
    for cls in PATTERNS:
        items = found.get(cls, [])
        print(f"\n[{cls}] {len(items)}")
        for item in items:
            print(f"  {item}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
