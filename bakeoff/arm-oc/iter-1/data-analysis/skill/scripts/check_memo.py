#!/usr/bin/env python3
"""Check a findings memo against the bar before sending it.

Usage:
    python3 check_memo.py memo.md facts.txt [more_output_files...]

facts.txt is the saved stdout of your analysis script(s). The check:
  1. body word count (everything above a line starting '## Method' or '## Appendix') <= 350
  2. required sections present, in order
  3. the bottom line comes first and contains a number
  4. every number in the body appears in the facts output (after rounding) -> lists untraced numbers
  5. no em dashes
  6. each 'can't tell' bullet says what would settle it
Exit code 0 = pass, 1 = fix something.
"""
import re
import sys

REQUIRED = ["bottom line", "what we found", "data issues", "can't tell"]
BUDGET = 350


def numbers(text):
    out = []
    for m in re.finditer(r"(?<![\w.])[-+]?\$?\d[\d,]*(\.\d+)?\s?(%|pp|x|k|K|M)?", text):
        raw = m.group(0).strip()
        val = raw.replace("$", "").replace(",", "").rstrip("%xkKMp ").strip()
        try:
            f = float(val)
        except ValueError:
            continue
        suffix = (m.group(2) or "")
        if suffix in ("k", "K"):
            f *= 1000
        elif suffix == "M":
            f *= 1e6
        out.append((raw, f))
    return out


def traced(f, pool):
    if 1900 <= f <= 2100 and float(f).is_integer():
        return True  # years
    if f in (0, 1, 2, 3, 4, 5, 7, 10, 12, 14, 24, 30, 31, 50, 60, 90, 95, 100):
        return True  # small counts, CI level, unit factors
    for p in pool:
        for cand in (p, p * 100, p / 100, p / 1000, p / 1e6):
            if cand == 0:
                continue
            if abs(abs(cand) - abs(f)) <= max(0.006 * abs(cand), 0.051 if abs(f) < 10 else 0.5):
                return True
    return False


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    memo = open(sys.argv[1], encoding="utf-8").read()
    facts = "\n".join(open(p, encoding="utf-8", errors="replace").read() for p in sys.argv[2:])
    body = re.split(r"(?im)^#+\s*(method|appendix)", memo)[0]
    problems = []

    words = len(re.findall(r"\S+", re.sub(r"[#*|`>-]+", " ", body)))
    if words > BUDGET:
        problems.append(f"Body is {words} words; budget {BUDGET}. Cut caveats that do not change the answer; move method detail under '## Method'.")
    low = body.lower()
    pos = []
    for sec in REQUIRED:
        i = low.find(sec)
        if i < 0:
            problems.append(f"Missing section: '{sec}'.")
        pos.append(i)
    found = [p for p in pos if p >= 0]
    if found != sorted(found):
        problems.append("Sections out of order: Bottom line, What we found, Data issues, What this can't tell us.")
    bl = re.search(r"(?is)bottom line\W*(.{0,400})", body)
    if bl and not re.search(r"\d", bl.group(1)[:300]):
        problems.append("Bottom line has no number. Give the headline figure (or say plainly that no defensible number exists, and why).")
    if "\u2014" in memo:
        problems.append("Em dash found; use a hyphen.")

    sect = re.search(r"(?is)can.t tell[^\n]*\n(.*?)(\n#|\Z)", body)
    if sect:
        bullets = [b for b in re.findall(r"(?m)^\s*[-*]\s+(.+)$", sect.group(1))]
        settle = re.compile(r"\b(pull|export|ask|test|holdout|randomi[sz]ed|confirm|request|need|would (settle|show|tell|establish|answer)|check with|re-?run|wait|track|measure|compare|get)\w*", re.I)
        weak = [b[:70] for b in bullets if not settle.search(b)]
        if not bullets:
            problems.append("'What this can't tell us' has no bullets.")
        for b in weak:
            problems.append(f"Can't-tell bullet does not say what would settle it (export to pull, test to run, person to ask): '{b}...'")
    pool = [f for _, f in numbers(facts)]
    untraced = sorted({raw for raw, f in numbers(body) if not traced(f, pool)})
    if untraced:
        problems.append("Numbers in the memo not found in the analysis output (compute them in the script and print them, or remove): " + ", ".join(untraced[:30]))

    print(f"words={words} budget={BUDGET}")
    if problems:
        print("FAIL")
        for p in problems:
            print("- " + p)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
