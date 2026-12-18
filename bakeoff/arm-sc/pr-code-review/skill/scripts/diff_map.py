#!/usr/bin/env python3
"""Map a unified diff for review: files, new-side line numbers, and risk hotspots.

Usage:
    python3 diff_map.py path/to/pr.diff            # summary + hotspots
    python3 diff_map.py path/to/pr.diff --numbered # also print every hunk with new-side line numbers
    cat pr.diff | python3 diff_map.py -

The hotspot list is a map of where to look, not a list of bugs. A flag means
"a human reviewer would slow down here"; most flags will turn out fine, and
many real bugs (logic, missing checks) trigger no flag at all.
"""

import re
import sys
from dataclasses import dataclass, field

HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$")

SURFACES = [
    ("migration", re.compile(r"(alembic|migrations?)/|versions/.*\.py$|\.sql$")),
    ("auth", re.compile(r"auth|security|permission|perm|acl|jwt|token|session|login|oauth|rbac|policy", re.I)),
    ("api", re.compile(r"routers?/|routes?/|endpoints?/|api/|views?/|main\.py$|app\.py$")),
    ("db", re.compile(r"models?/|models?\.py$|repositor|crud|dao|db/|database|queries|schema", re.I)),
    ("async-worker", re.compile(r"worker|tasks?/|jobs?/|consumer|queue|scheduler|celery|background", re.I)),
    ("config", re.compile(r"settings|config|\.env|docker|k8s|helm|\.ya?ml$|\.toml$|\.ini$", re.I)),
    ("tests", re.compile(r"(^|/)tests?/|test_.*\.py$|_test\.py$|conftest\.py$")),
]

HOTSPOTS = [
    # migrations (only applied to migration files; matched against the whole call, not one line)
    ("migration: NOT NULL column added (fails on existing rows, or rewrite/lock)", re.compile(r"add_column\(.*nullable\s*=\s*False|ADD COLUMN .*NOT NULL", re.I | re.S)),
    ("migration: index build without CONCURRENTLY (blocks writes for the whole build)", re.compile(r"^(?!.*postgresql_concurrently\s*=\s*True).*create_index\(|CREATE (UNIQUE )?INDEX (?!CONCURRENTLY)", re.I | re.S)),
    ("migration: column type change (table rewrite under ACCESS EXCLUSIVE?)", re.compile(r"alter_column\(.*type_\s*=|ALTER COLUMN .* TYPE", re.I | re.S)),
    ("migration: rename (old pods still use the old name during rollout)", re.compile(r"alter_column\(.*new_column_name|rename_table|RENAME (COLUMN|TO)", re.I | re.S)),
    ("migration: drop (irreversible; old pods may still read it)", re.compile(r"drop_column|drop_table|DROP (COLUMN|TABLE)", re.I)),
    ("migration: FK/unique/check constraint (full scan under lock unless NOT VALID / USING INDEX)", re.compile(r"create_foreign_key|create_unique_constraint|create_check_constraint|ADD CONSTRAINT", re.I)),
    ("migration: SET NOT NULL (full scan under ACCESS EXCLUSIVE; fails if any NULL remains)", re.compile(r"alter_column\((?!.*new_column_name).*nullable\s*=\s*False|SET NOT NULL", re.I | re.S)),
    ("migration: data change in migration (one huge transaction? batching? ORM import?)", re.compile(r"^\s*(UPDATE|DELETE\s+FROM|INSERT\s+INTO)\b|op\.execute\(.*(UPDATE|DELETE|INSERT)|bulk_insert|session\.query|from app\.|from src\.", re.I)),
    ("migration: enum change (ADD VALUE cannot run in a transaction on older PG; new value unusable until commit)", re.compile(r"ADD VALUE|sa\.Enum\(|postgresql\.ENUM", re.I)),
    ("migration: autocommit block (commits everything before it)", re.compile(r"autocommit_block\(")),
    # auth
    ("auth: new route (same auth dependency as its siblings? object-level check?)", re.compile(r"@(app|router|\w+_router)\.(get|post|put|patch|delete)\(")),
    ("auth: router wiring (router-level dependencies present like siblings?)", re.compile(r"include_router\(|APIRouter\(")),
    ("auth: token/crypto handling", re.compile(r"jwt\.(de|en)code|verify_signature|verify_exp|algorithms\s*=|hmac\.|compare_digest|hashlib\.|bcrypt|passlib|==\s*\w*(token|secret|signature)", re.I)),
    ("auth: role/permission logic", re.compile(r"is_admin|is_superuser|is_staff|\brole\b|\broles\b|scopes?\b.*in\b|permission|require_\w+", re.I)),
    ("authz: scoping filter changed (who can now see which rows?)", re.compile(r"\.(where|filter|filter_by)\(.*(tenant_id|org_id|owner_id|account_id|user_id)", re.I)),
    ("authz: optional scoping parameter (a caller that omits it silently gets every org's rows)", re.compile(r"(tenant_id|org_id|owner_id|account_id|workspace_id)\s*:\s*[^=,)]*None\s*=\s*None|if\s+(tenant_id|org_id|owner_id|account_id|workspace_id)\s+is\s+not\s+None", re.I)),
    ("auth: possible mass assignment", re.compile(r"\*\*\w+\.(dict|model_dump)\(|setattr\(\w+,\s*\w+,|\.update\(\*\*|extra\s*=\s*['\"]allow")),
    ("security: raw SQL built from strings", re.compile(r"text\(f['\"]|execute\(f['\"]|\.format\(.*(SELECT|INSERT|UPDATE|DELETE)|f['\"].*(SELECT|INSERT|UPDATE|DELETE) .*\{", re.I)),
    ("security: CORS/cookie config", re.compile(r"allow_origins|allow_credentials|samesite|httponly", re.I)),
    # concurrency / async
    ("async: blocking call (inside async def it stalls every request on this worker)", re.compile(r"\btime\.sleep\(|\brequests\.(get|post|put|patch|delete|request|Session)\b|\burllib\.request|\bsubprocess\.(run|call|check_output|Popen)\(|\bpsycopg2\b|\bboto3\b")),
    ("async: gather/create_task (shared session? task kept referenced? errors surfaced? bounded?)", re.compile(r"asyncio\.(gather|create_task|wait|TaskGroup)|ensure_future|add_task\(")),
    ("async: module-level mutable state (per-process, shared across concurrent tasks)", re.compile(r"^(_?[A-Za-z_][A-Za-z0-9_]*)\s*(:\s*[^=]+)?=\s*(\{\}|\[\]|dict\(\)|set\(\)|list\(\)|defaultdict|OrderedDict)|^\s*global\s+\w+")),
    ("async: startup hook / per-process background loop (runs once per worker process)", re.compile(r"on_event\(['\"]startup|lifespan|while True:")),
    ("concurrency: read-modify-write in Python (lost update?)", re.compile(r"(\w+(\.\w+)+)\s*=\s*\1\s*[+-]|\w+(\.\w+)+\s*[+-]=\s*")),
    ("concurrency: limit/quota check (enforced atomically?)", re.compile(r"if .*(>=|>|<=|<)\s*\w*\.?(max_\w+|limit\w*|quota\w*|capacity|balance|stock|remaining)", re.I)),
    ("concurrency: lookup-then-write (unique constraint or lock backing it?)", re.compile(r"scalar_one_or_none\(\)|\.first\(\)|if not \w+:|if (existing|already|found)\b")),
    ("concurrency: locking / isolation", re.compile(r"with_for_update|FOR UPDATE|SKIP LOCKED|isolation_level|advisory_lock|asyncio\.Lock|Semaphore", re.I)),
    ("db: transaction boundary", re.compile(r"\.commit\(|\.rollback\(|\.begin\(|begin_nested|expire_on_commit")),
    ("db: session created outside request DI (lifetime? shared across tasks?)", re.compile(r"async_session_factory\(|sessionmaker\(|SessionLocal\(|async_sessionmaker\(")),
    ("side effect: external call (inside a DB transaction? retried? idempotent?)", re.compile(r"httpx\.|aiohttp|send_email|\.publish\(|enqueue|\.delay\(|stripe\.|webhook", re.I)),
    ("errors: broad except / swallowed errors", re.compile(r"except\s*:|except Exception\s*(as \w+)?:\s*$|except Exception.*:\s*pass|suppress\(Exception|return_exceptions\s*=\s*True")),
    ("time: naive datetime (compared with timezone-aware columns?)", re.compile(r"datetime\.utcnow\(\)|datetime\.now\(\)")),
]

STATEMENT_START = re.compile(r"(add_column|create_index|alter_column|create_foreign_key|drop_index)\(")


@dataclass
class Hunk:
    old_start: int
    new_start: int
    header: str
    lines: list = field(default_factory=list)  # (kind, new_lineno or None, old_lineno or None, text)


@dataclass
class FileDiff:
    old_path: str = ""
    new_path: str = ""
    status: str = "modified"
    hunks: list = field(default_factory=list)

    @property
    def path(self):
        return self.new_path if self.new_path and self.new_path != "/dev/null" else self.old_path

    def counts(self):
        added = sum(1 for h in self.hunks for k, *_ in h.lines if k == "+")
        removed = sum(1 for h in self.hunks for k, *_ in h.lines if k == "-")
        return added, removed


def strip_prefix(p):
    p = p.strip().split("\t")[0]
    if p.startswith(("a/", "b/")):
        return p[2:]
    return p


LENIENT_FILES = set()


def parse(text):
    files = []
    cur = None
    hunk = None
    old_no = new_no = 0
    old_left = new_left = 0
    all_lines = text.splitlines()
    for i, raw in enumerate(all_lines):
        nxt = all_lines[i + 1] if i + 1 < len(all_lines) else ""
        in_hunk = hunk is not None and (old_left > 0 or new_left > 0)
        if not in_hunk and hunk is not None:
            # Lenient mode for hand-edited diffs whose @@ counts are off: keep treating
            # +/-/space lines as hunk content unless they look like a new file header.
            is_header = (raw.startswith("--- ") and nxt.startswith("+++ ")) or raw.startswith("+++ ")
            if not is_header and raw[:1] in ("+", "-", " ") and not raw.startswith("diff --git"):
                in_hunk = True
                LENIENT_FILES.add(cur.path if cur is not None else "?")
        if in_hunk:
            if raw.startswith("+"):
                hunk.lines.append(("+", new_no, None, raw[1:]))
                new_no += 1
                new_left -= 1
                continue
            if raw.startswith("-"):
                hunk.lines.append(("-", None, old_no, raw[1:]))
                old_no += 1
                old_left -= 1
                continue
            if raw.startswith("\\"):
                continue
            if raw.startswith(" ") or raw == "":
                hunk.lines.append((" ", new_no, old_no, raw[1:]))
                new_no += 1
                old_no += 1
                old_left -= 1
                new_left -= 1
                continue
            old_left = new_left = 0
        if raw.startswith("\\"):
            continue
        if raw.startswith("diff --git "):
            cur = FileDiff()
            files.append(cur)
            hunk = None
            parts = raw.split(" ")
            if len(parts) >= 4:
                cur.old_path, cur.new_path = strip_prefix(parts[2]), strip_prefix(parts[3])
            continue
        if raw.startswith("--- "):
            if cur is None or cur.hunks:
                cur = FileDiff()
                files.append(cur)
            hunk = None
            cur.old_path = strip_prefix(raw[4:])
            if cur.old_path == "/dev/null":
                cur.status = "added"
            continue
        if raw.startswith("+++ ") and cur is not None:
            cur.new_path = strip_prefix(raw[4:])
            if cur.new_path == "/dev/null":
                cur.status = "deleted"
            continue
        if cur is None:
            continue
        if raw.startswith("new file mode"):
            cur.status = "added"
            continue
        if raw.startswith("deleted file mode"):
            cur.status = "deleted"
            continue
        if raw.startswith("rename from "):
            cur.status = "renamed"
            cur.old_path = raw[len("rename from "):]
            continue
        if raw.startswith("rename to "):
            cur.new_path = raw[len("rename to "):]
            continue
        m = HUNK_RE.match(raw)
        if m:
            old_no, new_no = int(m.group(1)), int(m.group(3))
            old_left = int(m.group(2)) if m.group(2) is not None else 1
            new_left = int(m.group(4)) if m.group(4) is not None else 1
            hunk = Hunk(old_no, new_no, m.group(5).strip())
            cur.hunks.append(hunk)
            continue
    return [f for f in files if f.path and f.path != "/dev/null"]


def surfaces_for(path):
    return [name for name, rx in SURFACES if rx.search(path)] or ["other"]


def hotspots_for(fd):
    is_migration = "migration" in surfaces_for(fd.path)
    hits = []
    for h in fd.hunks:
        enclosing = ""
        lines = h.lines
        for idx, (kind, new_no, old_no, text) in enumerate(lines):
            m = re.match(r"\s*(async\s+)?def\s+(\w+)", text)
            if m:
                enclosing = m.group(2)
            if kind == " ":
                continue
            stripped = text.strip()
            if stripped.startswith(("import ", "from ")) and " import " in stripped + " ":
                if not (is_migration and re.match(r"from (app|src)\.", stripped)):
                    continue
            if stripped.startswith("#"):
                continue
            window = text
            if STATEMENT_START.search(text):
                depth = text.count("(") - text.count(")")
                j = idx + 1
                while depth > 0 and j < len(lines) and j < idx + 15:
                    window += " " + lines[j][3].strip()
                    depth += lines[j][3].count("(") - lines[j][3].count(")")
                    j += 1
            for label, rx in HOTSPOTS:
                if label.startswith("migration") and not is_migration:
                    continue
                if is_migration and enclosing == "downgrade" and label.startswith("migration"):
                    continue
                if rx.search(window):
                    where = f"L{new_no}" if kind == "+" else f"old L{old_no} (removed)"
                    hits.append((where, label, stripped[:110]))
    return hits


import ast
import builtins

BUILTIN_NAMES = set(dir(builtins))


def _visible_new_text(fd):
    return "\n".join(t for h in fd.hunks for k, n, o, t in h.lines if k != "-")


def _imported_and_defined(text):
    names = set()
    chunks = [m.group(1) for m in re.finditer(r"^\s*from\s+[\w.]+\s+import\s*\(([^)]*)\)", text, re.M)]
    chunks += [m.group(1) for m in re.finditer(r"^\s*from\s+[\w.]+\s+import\s+([^(\n]+)$", text, re.M)]
    for chunk in chunks:
        for part in re.split(r"[,\n]", chunk):
            part = part.split("#")[0].strip()
            if part:
                names.add(part.split(" as ")[-1].strip())
    for m in re.finditer(r"^\s*import\s+([\w., ]+)", text, re.M):
        for part in m.group(1).split(","):
            names.add(part.strip().split(" as ")[-1].split(".")[0].strip())
    for m in re.finditer(r"^\s*(?:async\s+)?(?:class|def)\s+(\w+)", text, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"^\s*([A-Za-z_]\w*)\s*(?::[^=\n]+)?=(?!=)", text, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"^\s*(?:[A-Za-z_]\w*\s*,\s*)*([A-Za-z_]\w*)\s*=", text, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"\b([A-Z]\w*)\s*=\s*TypeVar", text):
        names.add(m.group(1))
    return names


def undefined_names(fd):
    """Capitalized names used in added lines but never imported or defined in the visible text.

    Only runs when the import block is visible (new file, or a hunk starting at line 1),
    because otherwise the import may simply be outside the diff context.
    """
    if not fd.path.endswith(".py") or not fd.hunks:
        return []
    visible = _visible_new_text(fd)
    if fd.status == "added":
        try:
            tree = ast.parse(visible)
        except SyntaxError:
            tree = None
        if tree is not None:
            defined = set(BUILTIN_NAMES)
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    for a in node.names:
                        defined.add((a.asname or a.name).split(".")[0])
                elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    defined.add(node.name)
                    if not isinstance(node, ast.ClassDef):
                        for arg in node.args.args + node.args.kwonlyargs + node.args.posonlyargs:
                            defined.add(arg.arg)
                        if node.args.vararg:
                            defined.add(node.args.vararg.arg)
                        if node.args.kwarg:
                            defined.add(node.args.kwarg.arg)
                elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
                    defined.add(node.id)
                elif isinstance(node, ast.ExceptHandler) and node.name:
                    defined.add(node.name)
                elif isinstance(node, ast.alias):
                    pass
            for node in ast.walk(tree):
                if isinstance(node, (ast.comprehension,)):
                    for n in ast.walk(node.target):
                        if isinstance(n, ast.Name):
                            defined.add(n.id)
            used = {}
            for node in ast.walk(tree):
                if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and node.id not in defined:
                    used.setdefault(node.id, node.lineno)
            first_new = fd.hunks[0].new_start
            return sorted((first_new + ln - 1, name) for name, ln in used.items())
    if fd.hunks[0].new_start != 1:
        return []
    known = _imported_and_defined(visible + "\n" + "\n".join(h.header for h in fd.hunks)) | BUILTIN_NAMES
    hits = []
    in_doc = False
    for h in fd.hunks:
        for kind, new_no, old_no, text in h.lines:
            if kind == "-":
                continue
            quotes = text.count('"""') + text.count("'''")
            was_in_doc = in_doc
            if quotes % 2 == 1:
                in_doc = not in_doc
            if was_in_doc or quotes:
                continue
            if kind != "+":
                continue
            code = re.sub(r"(['\"]).*?\1", "", text.split("#")[0])
            for m in re.finditer(r"(?<![\w.])([A-Z][A-Za-z0-9_]*)\b", code):
                name = m.group(1)
                if name not in known and not re.match(r"^[A-Z0-9_]+$", name):
                    hits.append((new_no, name))
    seen, out = set(), []
    tag = "" if _import_block_complete(fd) else " [import block only partly visible]"
    for ln, name in hits:
        if name not in seen:
            seen.add(name)
            out.append((ln, name + tag))
    return out


def _import_block_complete(fd):
    """True if the first hunk shows the whole import block (a top-level statement follows it)."""
    in_paren = False
    in_doc = False
    for kind, new_no, old_no, text in fd.hunks[0].lines:
        if kind == "-":
            continue
        t = text.strip()
        q = t.count('"""') + t.count("'''")
        if in_doc or q:
            if q % 2 == 1:
                in_doc = not in_doc
            continue
        if in_paren:
            if ")" in t:
                in_paren = False
            continue
        if not t or t.startswith("#"):
            continue
        if t.startswith(("import ", "from ")):
            if t.endswith("("):
                in_paren = True
            continue
        return True
    return False


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    src = argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8", errors="replace").read()
    numbered = "--numbered" in argv
    files = parse(text)
    if not files:
        print("No files found. Is this a unified diff (lines starting with ---, +++, @@)?")
        return 1

    if LENIENT_FILES:
        print("WARNING: @@ line counts don't match the content in: " + ", ".join(sorted(LENIENT_FILES)))
        print("The diff was probably hand-edited or truncated. Line numbers past that point may be off;")
        print("check anything you'd report as missing or undefined against the raw diff.\n")
    total_add = sum(f.counts()[0] for f in files)
    total_rem = sum(f.counts()[1] for f in files)
    print(f"# Diff map: {len(files)} files, +{total_add} -{total_rem}\n")
    print("## Files (by surface)")
    for f in files:
        a, r = f.counts()
        print(f"- {f.path} [{f.status}] +{a} -{r}  surfaces: {', '.join(surfaces_for(f.path))}")

    tests_touched = any("tests" in surfaces_for(f.path) for f in files)
    migrations = [f.path for f in files if "migration" in surfaces_for(f.path)]
    print()
    print(f"Tests touched: {'yes' if tests_touched else 'NO'}")
    if migrations:
        print(f"Migrations: {', '.join(migrations)}  -> read references/migrations.md")
    print()

    print("## Hotspots (places to slow down; NOT findings)")
    any_hits = False
    for f in files:
        if "tests" in surfaces_for(f.path):
            continue
        hits = hotspots_for(f)
        if not hits:
            continue
        any_hits = True
        print(f"\n### {f.path}")
        seen = set()
        for where, label, snippet in hits:
            key = (where, label)
            if key in seen:
                continue
            seen.add(key)
            print(f"- {where}: {label}\n    `{snippet}`")
    if not any_hits:
        print("(none matched; that does not mean there is nothing to find)")

    print("\n## Possibly undefined names (will it run?)")
    print("Names used in added code but not imported/defined anywhere in the visible text.")
    print("Checked only where the import block is visible; confirm before reporting.")
    any_undef = False
    for f in files:
        if "tests" in surfaces_for(f.path):
            continue
        undef = undefined_names(f)
        if undef:
            any_undef = True
            print(f"- {f.path}: " + ", ".join(f"{n} (L{ln})" for ln, n in undef))
    if not any_undef:
        print("(none found)")

    if numbered:
        print("\n## Hunks with new-side line numbers")
        for f in files:
            print(f"\n### {f.path}")
            for h in f.hunks:
                print(f"@@ new L{h.new_start} @@ {h.header}")
                for kind, new_no, old_no, text in h.lines:
                    num = f"{new_no:>5}" if new_no is not None else "     "
                    print(f"{num} {kind} {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
