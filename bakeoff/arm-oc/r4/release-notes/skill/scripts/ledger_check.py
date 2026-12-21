#!/usr/bin/env python3
"""Check the PR ledger against the input and the deliverable.

Usage: python3 ledger_check.py <input.md> <02-ledger.md> <deliverable.md> [--out 07-ledger-check.txt]

The ledger is a markdown table whose first nine columns are:
| PR | Title | Shipped | User-facing | Impact | Affects | Decision | Note or reason | Evidence |

FAIL when: the ledger has no rows; a PR id is not found verbatim in the input
(invented); Shipped/User-facing/Impact/Decision hold a value outside the allowed
set; Evidence is empty; a row with Shipped NO is INCLUDEd; the deliverable has no
"For the release manager" section; an UNSURE row's id is not mentioned in that
section; an INCLUDEd ACTION or HEADS-UP row has no "Action: ..." in its note.
WARN (no failure) when an id that heads a PR entry in the input is missing from
the ledger: check it is a PR of this release and add a row, or ignore it if it
is not (for example an id from the previous notes).

Writes a report ending in "LEDGER: PASS" or "LEDGER: FAIL"; exits 1 on FAIL.
"""
import argparse
import re
import sys
from pathlib import Path

ALLOWED = {
    "shipped": {"YES", "NO", "PARTIAL", "UNCLEAR"},
    "user_facing": {"YES", "NO", "UNCLEAR"},
    "impact": {"ACTION", "HEADS-UP", "NONE", "-"},
    "decision": {"INCLUDE", "EXCLUDE", "UNSURE"},
}
COLUMNS = ["pr", "title", "shipped", "user_facing", "impact", "affects", "decision", "note", "evidence"]
RM_HEADING = "for the release manager"
ID = r"(?:#\d{1,7}|[A-Z][A-Z0-9]{1,9}-\d{1,7})"
ENTRY_ID = re.compile(rf"^\s*(?:#{{1,6}}\s+|\|\s*|[-*]\s+|\d+\.\s+)?(?:\*\*)?(?:PR\s*)?({ID})\b", re.I | re.M)
MIN_EVIDENCE = 4


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_separator(parts):
    return all(re.fullmatch(r":?-{2,}:?", p) for p in parts if p)


def parse_ledger(text):
    lines = [line for line in text.splitlines() if line.strip().startswith("|")]
    rows = [cells(line) for line in lines]
    data = [r for r in rows if not is_separator(r) and r and r[0].lower() not in {"pr", "pr id", "id"}]
    return [dict(zip(COLUMNS, (r + [""] * len(COLUMNS))[: len(COLUMNS)])) for r in data]


def norm(value):
    return value.strip().strip("*`").upper()


def check_row(row, input_text):
    pr = row["pr"]
    invented = [] if pr and pr in input_text else [("FAIL", f"{pr or '(blank id)'} not found in the input: invented or mistyped id")]
    bad_values = [
        ("FAIL", f"{pr}: {field.replace('_', '-').capitalize()} is {row[field]!r}, expected one of {sorted(allowed)}")
        for field, allowed in ALLOWED.items()
        if norm(row[field]) not in allowed
    ]
    no_evidence = (
        [("FAIL", f"{pr}: no evidence quoted; every decision must point at the PR text that supports it")]
        if len(row["evidence"].strip()) < MIN_EVIDENCE
        else []
    )
    unshipped = (
        [("FAIL", f"{pr}: marked not shipped but INCLUDEd in the customer notes")]
        if norm(row["shipped"]) == "NO" and norm(row["decision"]) == "INCLUDE"
        else []
    )
    no_action = (
        [("FAIL", f"{pr}: {norm(row['impact'])} item has no 'Action: ...' in its note; state what the customer must do, or 'Action: none' with why")]
        if norm(row["impact"]) in {"ACTION", "HEADS-UP"}
        and norm(row["decision"]) == "INCLUDE"
        and not re.search(r"action:\s*\S+(\s+\S+)?", row["note"], re.I)
        else []
    )
    return invented + bad_values + no_evidence + unshipped + no_action


def rm_section(deliverable):
    index = deliverable.lower().find(RM_HEADING)
    return None if index < 0 else deliverable[index:]


def check_unsure(rows, deliverable):
    section = rm_section(deliverable)
    if section is None:
        return [("FAIL", "deliverable has no 'For the release manager' section after the customer notes")]
    return [
        ("FAIL", f"{r['pr']}: UNSURE in the ledger but not raised in the release manager section")
        for r in rows
        if norm(r["decision"]) == "UNSURE" and r["pr"] not in section
    ]


def check_coverage(rows, input_text):
    listed = {r["pr"] for r in rows}
    found = sorted(set(ENTRY_ID.findall(input_text)) - listed)
    return [("WARN", f"{pr} heads an entry in the input but has no ledger row") for pr in found]


def check(input_path, ledger_path, deliverable_path):
    input_text = Path(input_path).read_text(encoding="utf-8")
    rows = parse_ledger(Path(ledger_path).read_text(encoding="utf-8"))
    deliverable = Path(deliverable_path).read_text(encoding="utf-8")
    if not rows:
        return [("FAIL", "ledger has no rows: every PR needs one")]
    row_results = [result for row in rows for result in check_row(row, input_text)]
    return row_results + check_unsure(rows, deliverable) + check_coverage(rows, input_text)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input")
    parser.add_argument("ledger")
    parser.add_argument("deliverable")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    results = check(args.input, args.ledger, args.deliverable)
    failed = any(level == "FAIL" for level, _ in results)
    lines = [f"{level}: {message}" for level, message in results] + [f"LEDGER: {'FAIL' if failed else 'PASS'}"]
    report = "\n".join(lines) + "\n"
    print(report, end="")
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
