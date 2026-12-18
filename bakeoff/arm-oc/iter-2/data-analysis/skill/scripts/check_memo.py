#!/usr/bin/env python3
"""Mechanical checks on a findings memo before the audit.

Usage: python3 check_memo.py memo.md facts.txt

Checks:
  1. Every number in the memo appears in facts.txt (the printed output of the
     analysis script), allowing for rounding to the memo's precision and for
     percent/fraction conversion. Untraced numbers are listed.
  2. The memo has the required sections: an answer first, "What I cleaned",
     "What I checked", and "What this can't tell us".
  3. Every bullet under "What this can't tell us" names what would settle it
     (contains "would settle", "to settle", "would tell us" or "would answer").
  4. No em dashes.
Exit code 0 when clean, 1 otherwise. Fix the memo, or print the missing
number from the analysis script, and run again.
"""
import re
import sys

NUM_RE = re.compile(r"(?<![\w.])[-+]?\$?\d[\d,]*(?:\.\d+)?%?")
DATE_RE = re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b")
SETTLE_RE = re.compile(r"would settle|to settle|would tell us|would answer|settled by|would resolve", re.I)


def nums_in(text):
    text = DATE_RE.sub(" ", text)
    out = []
    for m in NUM_RE.finditer(text):
        s = m.group(0)
        raw = s
        s = s.replace("$", "").replace(",", "").replace("+", "")
        pct = s.endswith("%")
        s = s.rstrip("%")
        try:
            v = float(s)
        except ValueError:
            continue
        dec = len(s.split(".")[1]) if "." in s else 0
        out.append((raw, v, dec, pct))
    return out


def traced(v, dec, pct, facts):
    tol = 0.5 * 10 ** (-dec) + 1e-9
    for f in facts:
        cands = [f, -f]
        if pct:
            cands += [f * 100, -f * 100]
        for c in cands:
            if abs(c - v) <= tol:
                return True
            if dec == 0 and abs(v) >= 1000 and abs(c - v) <= max(tol, abs(v) * 0.005):
                return True
    return False


def main():
    memo_p, facts_p = sys.argv[1], sys.argv[2]
    memo = open(memo_p, encoding="utf-8").read()
    facts_txt = open(facts_p, encoding="utf-8").read()
    facts = [v for _, v, _, _ in nums_in(facts_txt)]
    problems = []

    trivial = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 24, 30, 31, 60, 90, 95, 99, 100, 365}
    untr = []
    for raw, v, dec, pct in nums_in(memo):
        if (v in trivial and dec == 0 and not pct and "$" not in raw):
            continue
        if 1990 <= v <= 2100 and dec == 0 and not pct:
            continue
        if not traced(v, dec, pct, facts):
            untr.append(raw)
    if untr:
        problems.append(f"UNTRACED numbers (not printed by the analysis script): {sorted(set(untr))}. Print them from the script into facts.txt, or remove them.")

    heads = [h.strip().lower() for h in re.findall(r"^#+\s*(.+)$", memo, re.M)]
    need = {"cleaned": "a 'What I cleaned' section", "checked": "a 'What I checked' section", "can't tell": "a 'What this can't tell us' section"}
    for key, label in need.items():
        if not any(key in h or key.replace("'", "’") in h or (key == "can't tell" and "cannot tell" in h) for h in heads):
            problems.append(f"MISSING {label}")
    body = re.split(r"^#+\s*.+$", memo, flags=re.M)
    first = next((b.strip() for b in body if b.strip() and not b.strip().startswith(("To:", "From:", "Date:", "Re:", "Subject:"))), "")
    if not any(ch.isdigit() for ch in first[:600]):
        problems.append("ANSWER FIRST: the opening paragraph has no figure. Lead with the answer and its key number.")

    m = re.search(r"^#+\s*[^\n]*(can.t tell|cannot tell)[^\n]*\n(.*?)(?=^#+\s|\Z)", memo, re.M | re.S | re.I)
    if m:
        bullets = [b for b in re.findall(r"^\s*[-*]\s+(.+(?:\n(?!\s*[-*]\s).+)*)", m.group(2), re.M)]
        if not bullets:
            problems.append("CAN'T-TELL section has no bullets")
        for b in bullets:
            if not SETTLE_RE.search(b):
                problems.append(f"CAN'T-TELL bullet does not say what would settle it: {b[:90]!r}")

    if "\u2014" in memo:
        problems.append("EM DASH found; use a hyphen")

    if problems:
        print("check_memo: FAIL")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("check_memo: PASS (numbers traced, sections present, limits actionable)")


if __name__ == "__main__":
    main()
