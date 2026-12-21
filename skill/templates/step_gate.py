#!/usr/bin/env python3
"""End-of-run gate: every step that matters must have left its file, and the
countable parts of the order must hold.

Usage: python3 step_gate.py <run-dir> --spec gate.json

gate.json:
{
  "steps": [
    {"file": "02-hunt-pass-1.md", "min_chars": 40},
    {"file": "05-audit.md", "must_match": ["VERDICT:\\\\s*(SHIP|FIX)"]}
  ],
  "deliverable": {
    "file": "08-deliverable.md",
    "max_words": 450,
    "must_contain": ["Notes before you send"],
    "must_not_match": ["\\\\[(TODO|placeholder|name)\\\\]"]
  }
}

Prints PASS/FAIL lines and a SUMMARY line; exits 1 on any FAIL.
Copy it into the built skill's scripts/ folder, write its gate.json, and test
both against the skill's own worked example before shipping.
"""
import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_MIN_CHARS = 20


def word_count(text):
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", text))


def read(run_dir, name):
    path = Path(run_dir) / name
    return path.read_text(encoding="utf-8") if path.is_file() else None


def search(pattern, text):
    try:
        return re.search(pattern, text, re.M), None
    except re.error as err:
        return None, f"bad pattern {pattern!r} in the spec: {err}"


def check_patterns(name, text, entry):
    required = [
        ("FAIL", error) if error else ("FAIL", f"{name} lacks /{pattern}/: was the step done properly?")
        for pattern in entry.get("must_match", [])
        for match, error in [search(pattern, text)]
        if error or not match
    ]
    forbidden = [
        ("FAIL", error) if error else ("FAIL", f"{name} still contains a placeholder or banned text: {match.group(0)!r}")
        for pattern in entry.get("must_not_match", [])
        for match, error in [search(pattern, text)]
        if error or match
    ]
    return required + forbidden


def check_step(run_dir, entry):
    name = entry["file"]
    text = read(run_dir, name)
    min_chars = entry.get("min_chars", DEFAULT_MIN_CHARS)
    if text is None or len(text.strip()) < min_chars:
        return [("FAIL", f"{name} missing or under {min_chars} characters: the step that writes it was skipped")]
    return [("PASS", f"{name} present")] + check_patterns(name, text, entry)


def check_deliverable(run_dir, entry):
    present = check_step(run_dir, entry)
    text = read(run_dir, entry["file"])
    if text is None:
        return present
    words = word_count(text)
    budget = entry.get("max_words")
    over = (
        [("FAIL", f"{entry['file']} is {words} words, over the {budget}-word budget the order implies")]
        if budget is not None and words > budget
        else []
    )
    missing = [
        ("FAIL", f"{entry['file']} lacks the required part {phrase!r}")
        for phrase in entry.get("must_contain", [])
        if phrase.lower() not in text.lower()
    ]
    return present + over + missing


def check(run_dir, spec):
    steps = [result for entry in spec.get("steps", []) for result in check_step(run_dir, entry)]
    deliverable = spec.get("deliverable")
    return steps + (check_deliverable(run_dir, deliverable) if deliverable else [])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run_dir")
    parser.add_argument("--spec", required=True)
    args = parser.parse_args(argv)
    try:
        spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        print(
            f"SPEC ERROR: cannot read {args.spec}: {err}. In JSON every regex backslash "
            "is doubled: write \\\\s, not \\s.",
            file=sys.stderr,
        )
        return 2
    results = check(args.run_dir, spec)
    for level, message in results:
        print(f"{level}: {message}")
    failures = sum(1 for level, _ in results if level == "FAIL")
    print(f"SUMMARY: {failures} FAIL")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
