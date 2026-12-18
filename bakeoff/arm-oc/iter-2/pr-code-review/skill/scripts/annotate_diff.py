#!/usr/bin/env python3
"""Annotate a unified diff for review.

Usage: python3 annotate_diff.py DIFF [DESCRIPTION] > annotated.md

Prints:
  1. A file table.
  2. Leads: routes and their dependencies, DB writes and locks, migration
     operations, async hazards, module-level mutable state, description claims.
     Leads are places to look, never findings.
  3. The diff with a citable location on every line: path:N where N is the
     new-file line for context and added lines, and path:-N (old-file line)
     for removed lines.
"""
import re
import sys
from dataclasses import dataclass, field

HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$")
ROUTE = re.compile(r"^\s*@(\w+)\.(get|post|put|patch|delete|api_route|websocket)\(\s*(['\"][^'\"]*['\"])?")
DEF = re.compile(r"^\s*(async\s+)?def\s+(\w+)\s*\(")
ROUTER_DECL = re.compile(r"^(\w+)\s*=\s*APIRouter\((.*)")
AUTHISH = re.compile(r"(Depends\(|Security\(|Scope|User|Auth|Admin|Principal|Member|Owner|current_|require_|api_key|ApiKey|token)", re.I)
WRITE = re.compile(r"(session\.(add|add_all|delete|merge|flush|commit|execute)|\.execute\(|\b(insert|update|delete)\(|text\(|on_conflict|with_for_update|FOR UPDATE|isolation_level|begin_nested|\.begin\(\))")
MIG_OP = re.compile(r"\bop\.(\w+)\(")
ASYNC_HAZARD = re.compile(r"(requests\.|time\.sleep|urllib\.request|smtplib|subprocess\.|open\(|\.read_bytes\(|\.read_text\(|\.write_bytes\(|\.write_text\(|create_task\(|ensure_future\(|asyncio\.gather|to_thread|run_in_executor|BackgroundTasks|add_task\(|wait_for\(|asyncio\.timeout|shield\(|Lock\(|Semaphore\()")
MUTABLE_TOP = re.compile(r"^[A-Za-z_][\w]*\s*(:\s*[^=]+)?=\s*(\{|\[|set\(|dict\(|list\(|defaultdict\(|OrderedDict\(|Counter\(|TTLCache\(|LRUCache\()")
CLAIM = re.compile(r"\b(safe|atomic|idempotent|race|concurren|lock|transaction|only|never|always|guarantee|cannot|can't|backward|compatible|zero.downtime|workers?|replicas?|pods?|rows|million|\d+M\b|v1|legacy|mobile|rollback|retry|retries|isolation|cache|tenant|admin|public)\b", re.I)


@dataclass
class FileDiff:
    old: str = ""
    new: str = ""
    status: str = "modified"
    added: int = 0
    removed: int = 0
    lines: list = field(default_factory=list)  # (loc, sign, text, enclosing_def)


def parse(diff_text):
    files = []
    cur = None
    old_n = new_n = 0
    enclosing = ""
    for raw in diff_text.splitlines():
        if raw.startswith("diff --git "):
            m = re.match(r"diff --git a/(\S+) b/(\S+)", raw)
            cur = FileDiff(old=m.group(1) if m else "", new=m.group(2) if m else "")
            files.append(cur)
            enclosing = ""
            continue
        if cur is None:
            continue
        if raw.startswith("new file mode"):
            cur.status = "added"
            continue
        if raw.startswith("deleted file mode"):
            cur.status = "deleted"
            continue
        if raw.startswith("rename from") or raw.startswith("rename to"):
            cur.status = "renamed"
            continue
        if raw.startswith("--- ") or raw.startswith("+++ ") or raw.startswith("index ") or raw.startswith("similarity"):
            continue
        m = HUNK.match(raw)
        if m:
            old_n, new_n = int(m.group(1)), int(m.group(3))
            ctx = m.group(5).strip()
            dm = DEF.match(ctx) if ctx else None
            enclosing = dm.group(2) if dm else enclosing
            cur.lines.append(("", "@", raw, enclosing))
            continue
        sign = raw[:1] if raw[:1] in "+- " else " "
        body = raw[1:] if raw[:1] in "+- " else raw
        path = cur.new if cur.status != "deleted" else cur.old
        if sign == "-":
            loc = f"{path}:-{old_n}"
            old_n += 1
            cur.removed += 1
        else:
            loc = f"{path}:{new_n}"
            new_n += 1
            if sign == " ":
                old_n += 1
            else:
                cur.added += 1
        dm = DEF.match(body)
        if dm:
            enclosing = dm.group(2)
        cur.lines.append((loc, sign, body, enclosing))
    return files


def is_migration(path):
    return "alembic" in path or "migrations" in path or "/versions/" in path


def leads(files):
    out = {"routes": [], "writes": [], "migrations": [], "async": [], "state": [], "routers": []}
    for f in files:
        rows = [r for r in f.lines if r[1] != "@"]
        for i, (loc, sign, body, encl) in enumerate(rows):
            mark = "" if sign == " " else f"({sign})"
            rm = ROUTER_DECL.match(body)
            if rm:
                out["routers"].append(f"{loc} {mark} {body.strip()[:160]}")
            r = ROUTE.match(body)
            if r:
                sig, j = [], i + 1
                while j < len(rows) and j < i + 15:
                    sig.append(rows[j][2].strip())
                    if rows[j][2].rstrip().endswith(":") and DEF.match(rows[j][2]) or (sig and sig[-1].endswith("):")) or ("->" in sig[-1] and sig[-1].endswith(":")):
                        break
                    j += 1
                joined = " ".join(sig)
                dm = DEF.search(joined)
                kind = "async def" if joined.startswith("async") else "def"
                name = dm.group(2) if dm else "?"
                deps = sorted(set(m.group(0) for m in AUTHISH.finditer(joined)))
                extra = re.search(r"dependencies\s*=\s*\[[^\]]*\]", body)
                out["routes"].append(
                    f"{loc} {mark} {r.group(2).upper()} {r.group(3) or ''} -> {kind} {name}; auth-like params: {', '.join(deps) or 'NONE SEEN'}"
                    + (f"; {extra.group(0)}" if extra else "")
                )
            if WRITE.search(body) and not body.strip().startswith(("#", "import", "from")):
                out["writes"].append(f"{loc} {mark} in {encl or '?'}: {body.strip()[:140]}")
            if is_migration(f.new) and MIG_OP.search(body):
                out["migrations"].append(f"{loc} {mark} in {encl or '?'}: {body.strip()[:160]}")
            if ASYNC_HAZARD.search(body) and not body.strip().startswith(("#", "import", "from")):
                out["async"].append(f"{loc} {mark} in {encl or '?'}: {body.strip()[:140]}")
            if sign != "-" and MUTABLE_TOP.match(body) and not is_migration(f.new) and "tests/" not in f.new:
                out["state"].append(f"{loc} {mark}: {body.strip()[:140]}")
    return out


def async_defs(files):
    names = set()
    for f in files:
        for _, sign, body, _ in f.lines:
            m = DEF.match(body)
            if m and m.group(1) and sign != "-":
                names.add(m.group(2))
    return names


def unawaited_calls(files, names):
    hits = []
    for f in files:
        for loc, sign, body, encl in f.lines:
            if sign != "+" or not names:
                continue
            s = body.strip()
            if s.startswith(("def ", "async def", "#")):
                continue
            for n in names:
                if re.search(rf"(?<![\w.]){n}\(|\.{n}\(", s) and not re.search(rf"await\s+[\w.]*{n}\(", s) and "create_task" not in s and "gather" not in s and f"={n}" not in s.replace(" ", ""):
                    hits.append(f"{loc} calls async `{n}` without await on this line: {s[:120]}")
    return hits


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    diff_text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    files = parse(diff_text)
    print("# Annotated diff\n")
    print("Locations: each diff block below is headed by its file path; the number before each line is N, giving the location `path:N` (new-file line, for context and added lines) or `path:-N` (old-file line, for removed lines). Cite locations as `path:N` in the review.\n")
    print("## Files\n")
    print("| File | Status | +/- |\n|---|---|---|")
    for f in files:
        print(f"| {f.new if f.status != 'deleted' else f.old} | {f.status} | +{f.added}/-{f.removed} |")
    L = leads(files)
    print("\n## Leads (places to look, not findings)\n")
    sections = [
        ("APIRouter declarations (router-level dependencies apply to every route)", L["routers"]),
        ("Routes and auth-like parameters", L["routes"]),
        ("DB writes, raw SQL, locks, transactions", L["writes"]),
        ("Migration operations", L["migrations"]),
        ("Async hazards and task/concurrency primitives", L["async"]),
        ("Module-level mutable state (shared across requests in one worker, NOT across workers)", L["state"]),
        ("Possible un-awaited calls to async functions defined in this diff", unawaited_calls(files, async_defs(files))),
    ]
    for title, items in sections:
        print(f"### {title}\n")
        print("\n".join(f"- {x}" for x in items) if items else "- none seen in the diff")
        print()
    if len(sys.argv) > 2:
        desc = open(sys.argv[2], encoding="utf-8", errors="replace").read()
        claims = [ln.strip() for ln in re.split(r"(?<=[.!?])\s+|\n", desc) if ln.strip() and CLAIM.search(ln)]
        print("### Description statements to verify against the code (claims are hypotheses; system facts like worker count or table size change what is a bug)\n")
        print("\n".join(f"- {c[:220]}" for c in claims) if claims else "- none")
        print()
    print("## Diff with locations\n")
    for f in files:
        print(f"### {f.new if f.status != 'deleted' else f.old} ({f.status})\n")
        print("```")
        for loc, sign, body, _ in f.lines:
            if sign == "@":
                print(body)
            else:
                print(f"{loc.rsplit(':', 1)[1]:>5} {sign}{body}")
        print("```\n")


if __name__ == "__main__":
    main()
