"""Number every clause of a spec so none is skipped when building the ledger.

Usage: python3.11 extract_clauses.py SPEC_FILE

Prints a markdown draft ledger to stdout. Each sentence or bullet becomes a
clause C1, C2, ... Code blocks are kept whole and labelled EX (examples).
Clauses containing edge-case trigger words are tagged so they get a closer
look; untagged clauses are printed too, marked 'plain'. Standard library only.
"""

import re
import sys
from pathlib import Path

TRIGGERS = {
    "empty/none": r"\bempty\b|\bnone\b|\bno\b|\bzero\b|\bblank\b|\bmissing\b|\bnull\b",
    "boundary": r"at most|at least|more than|less than|fewer than|greater|up to|inclusive|exclusive|between|maximum|minimum|\bmax\b|\bmin\b|limit|exceed|only|exactly",
    "rounding/precision": r"round|decimal|cent|precision|places|quantiz|truncat|floor|ceil",
    "ordering": r"sort|order|ascending|descending|first|last|earlier|later|before|after|tie|rank|stable",
    "duplicates": r"duplicate|more than once|unique|distinct|repeat|same",
    "time": r"time ?zone|\btz\b|utc|offset|dst|midnight|date|day|hour|iso|timestamp|naive|aware|local",
    "errors": r"raise|error|exception|invalid|reject|malformed|bad|must|must not|never",
    "case/whitespace": r"case|whitespace|strip|trim|upper|lower",
    "types": r"\bint\b|\bfloat\b|\bstr\b|\bbool\b|decimal|list|tuple|dict|iterable|generator|type",
}

def split_clauses(text: str) -> list[tuple[str, str]]:
    clauses: list[tuple[str, str]] = []
    in_code = False
    code: list[str] = []
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.strip().startswith("```"):
            if in_code:
                clauses.append(("EX", "\n".join(code).strip()))
                code = []
            in_code = not in_code
            continue
        if in_code:
            code.append(line)
            continue
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            clauses.append(("H", stripped.lstrip("#").strip()))
            continue
        stripped = re.sub(r"^([-*+]|\d+[.)])\s+", "", stripped)
        parts = re.split(r"(?<=[.;!?])\s+(?=[A-Z`\"(])", stripped)
        clauses.extend(("C", p.strip()) for p in parts if p.strip())
    if code:
        clauses.append(("EX", "\n".join(code).strip()))
    return clauses


def tags_for(text: str) -> list[str]:
    low = text.lower()
    return [name for name, pat in TRIGGERS.items() if re.search(pat, low)]


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    text = Path(argv[1]).read_text(encoding="utf-8")
    clauses = split_clauses(text)
    print(f"# Draft ledger for {argv[1]}\n")
    print("Turn each tagged clause into one or more atomic R lines; every EX block")
    print("becomes R lines verbatim. Anything undecided goes under Ambiguities.\n")
    print("## Clauses\n")
    c_n = 0
    ex_n = 0
    for kind, body in clauses:
        if kind == "H":
            print(f"\n### {body}\n")
        elif kind == "EX":
            ex_n += 1
            print(f"- EX{ex_n}:\n```\n{body}\n```")
        else:
            c_n += 1
            tags = tags_for(body)
            label = ", ".join(tags) if tags else "plain"
            print(f"- C{c_n} [{label}]: {body}")
    print("\n## Requirements\n\n- R1 (Cn): ...\n")
    print("## Ambiguities\n\n- A1 (Cn): ... Chose: ... Why: ... To change: ...")
    print(f"\n<!-- {c_n} clauses, {ex_n} example blocks -->")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
