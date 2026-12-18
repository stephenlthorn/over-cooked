"""Check that every ledger ID (R*, EX*, A*) is referenced by at least one test.

Usage: python3.11 trace_check.py LEDGER.md TEST_FILE [TEST_FILE ...]

A test 'references' an ID if the ID appears as a whole token anywhere in a
test file: in a test name (test_R7_...), a docstring, or a comment. IDs are
read from ledger lines that start with '- R<n>', '- EX<n>' or '- A<n>'
(clause lines C<n> from the draft are ignored). Exits 1 if anything is
untraced, so it can gate a run. Standard library only.
"""

import re
import sys
from pathlib import Path

LEDGER_ID = re.compile(r"^\s*[-*]\s*\**((?:R|EX|A)\d+)\b", re.MULTILINE)


def ledger_ids(text: str) -> list[str]:
    seen: list[str] = []
    for match in LEDGER_ID.finditer(text):
        if match.group(1) not in seen:
            seen.append(match.group(1))
    return seen


def referenced(test_text: str, ident: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9]){ident}(?![0-9])", test_text) is not None


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    ids = ledger_ids(Path(argv[1]).read_text(encoding="utf-8"))
    tests = "\n".join(Path(p).read_text(encoding="utf-8") for p in argv[2:])
    if not ids:
        print("No R/EX/A ids found in the ledger. Lines must look like '- R1 (C3): ...'.")
        return 1
    missing = [i for i in ids if not referenced(tests, i)]
    print(f"{len(ids) - len(missing)}/{len(ids)} ledger ids referenced by tests")
    for i in missing:
        print(f"  UNTRACED: {i}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
