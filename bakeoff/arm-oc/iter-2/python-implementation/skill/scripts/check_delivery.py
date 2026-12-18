"""Gate check for a spec-to-python delivery.

Usage: python3.11 check_delivery.py <delivery_dir> <module_name>

Checks, each printed as PASS/FAIL:
  1. LEDGER.md exists and every rule id (R1, R2, ...) and ambiguity id (A1, ...) in it
     is referenced by at least one test (in a test name, docstring or comment).
  2. The module imports only the standard library (or itself), never a *_stub module.
  3. The module parses and runs under the current interpreter (should be 3.11).
  4. The delivered unittest suite passes.
  5. NOTES.md exists and lists every ambiguity id from the ledger.
Exit code 0 only if every check passes.
"""
import ast
import os
import re
import subprocess
import sys

ID = re.compile(r"(?<![A-Za-z0-9])([RA]\d+)(?!\d)")


def ledger_ids(text):
    ids = []
    for line in text.splitlines():
        m = re.match(r"\s*(?:[-*|]|#+)?\s*\**\s*([RA]\d+)(?!\d)", line)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def test_text(d):
    chunks = []
    for root, _, files in os.walk(d):
        for f in files:
            if f.startswith("test") and f.endswith(".py"):
                with open(os.path.join(root, f), encoding="utf-8") as fh:
                    chunks.append(fh.read())
    return "\n".join(chunks)


def imports(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), path)
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names += [a.name.split(".")[0] for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.append(node.module.split(".")[0])
    return names


def main():
    d, mod = sys.argv[1], sys.argv[2]
    ok = True

    def report(passed, label, detail=""):
        nonlocal ok
        ok = ok and passed
        print(("PASS " if passed else "FAIL ") + label + (": " + detail if detail else ""))

    ledger_path = os.path.join(d, "LEDGER.md")
    ids = []
    if os.path.exists(ledger_path):
        with open(ledger_path, encoding="utf-8") as fh:
            ids = ledger_ids(fh.read())
        cited = set(ID.findall(test_text(d)))
        missing = [i for i in ids if i not in cited]
        report(bool(ids) and not missing, "every ledger id has a test",
               "no ids found" if not ids else ("untested: " + ", ".join(missing) if missing else f"{len(ids)} ids"))
    else:
        report(False, "LEDGER.md present")

    mod_path = os.path.join(d, mod + ".py")
    if not os.path.exists(mod_path):
        report(False, "module present", mod_path)
    else:
        try:
            names = imports(mod_path)
            bad = [n for n in names if n not in sys.stdlib_module_names and n != mod]
            stub = [n for n in names if n.endswith("_stub")]
            report(not bad and not stub, "stdlib-only imports, no stub import",
                   ", ".join(bad + stub) if bad or stub else "")
        except SyntaxError as e:
            report(False, "module parses", str(e))

    p = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", d, "-p", "test*.py"],
                       cwd=d, capture_output=True, text=True)
    last = (p.stderr.strip().splitlines() or ["no output"])[-1]
    ran = re.search(r"Ran (\d+) test", p.stderr)
    report(p.returncode == 0 and ran is not None and int(ran.group(1)) > 0,
           f"delivered tests pass on Python {sys.version_info.major}.{sys.version_info.minor}",
           (ran.group(0) if ran else "no tests ran") + " / " + last)

    notes_path = os.path.join(d, "NOTES.md")
    if os.path.exists(notes_path):
        with open(notes_path, encoding="utf-8") as fh:
            notes = fh.read()
        amb = [i for i in ids if i.startswith("A")]
        missing = [i for i in amb if not re.search(r"(?<![A-Za-z0-9])" + i + r"(?!\d)", notes)]
        report(not missing, "NOTES.md lists every ambiguity", ", ".join(missing))
    else:
        report(False, "NOTES.md present")

    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
