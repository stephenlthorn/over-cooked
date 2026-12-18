#!/usr/bin/env python3
"""Mechanical checks on a finished review before it is delivered.

Usage: python3 check_review.py CONTRACT.txt REVIEW.md

Reports (exit 1 if any FAIL):
  FAIL  a quoted passage (5+ words, outside '>' replacement-language lines) that is not in the contract verbatim
  FAIL  a section the review cites that the contract does not contain
  FAIL  a required part of the report missing
  WARN  bracketed placeholders the owner would have to fill
  INFO  dollar figures that are not in the contract (computed: the arithmetic must be shown next to them)
"""
import re
import sys
from pathlib import Path

REQUIRED = {
    "bottom line": r"^#+\s*.*bottom line",
    "key dates": r"^#+\s*.*key dates",
    "must-fix": r"must[- ]fix",
    "fine to accept": r"^#+\s*.*fine to accept",
    "not reviewed": r"^#+\s*.*(not reviewed|could not check|not checked)",
    "coverage map": r"^#+\s*.*coverage",
}
TOPICS = {
    "auto-renewal": r"renew",
    "liability": r"liabilit",
    "data": r"\bdata\b",
    "price increases": r"price|increase|uplift",
    "termination": r"terminat",
}

def norm(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("‘", "'").replace("’", "'")
    s = s.replace("–", "-").replace("\u2014", "-")
    s = re.sub(r"[*_`]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    contract = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
    review = Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace")
    c = norm(contract)
    fails, warns, infos = [], [], []

    for ln, line in enumerate(review.splitlines(), 1):
        if line.lstrip().startswith(">"):
            continue
        for m in re.finditer(r"[\"\u201c]([^\"\u201c\u201d]*)[\"\u201d]", line):
            q = m.group(1)
            if len(q.split()) < 5:
                continue
            parts = [p for p in re.split(r"\.\.\.|…|\[\.\.\.\]", q) if len(p.split()) >= 3]
            missing = [p for p in parts if norm(p).strip(" .,;:") not in c]
            if missing:
                fails.append(f"L{ln} quote not found verbatim in the contract: \"{q[:120]}\" (if this is your proposed wording, put it on a '>' line; if it claims to quote the contract, copy it exactly)")

    cited = set(re.findall(r"(?:§|Sections?\s+|Sec\.\s+)([0-9]{1,2}(?:\.[0-9]{1,2}){0,3}(?:\([a-z0-9]+\))?)", review))
    for sid in sorted(cited):
        base = re.sub(r"\(.*", "", sid)
        pat = r"(^|\n)\s*(?:section\s+|article\s+)?" + re.escape(base) + r"\.?\s"
        if not re.search(pat, contract, re.I) and not re.search(r"section\s+" + re.escape(base) + r"\b", contract, re.I):
            fails.append(f"cited section {sid} not found as a numbered section in the contract")

    low = review.lower()
    for name, pat in REQUIRED.items():
        if not re.search(pat, low, re.M):
            fails.append(f"missing required part: {name}")
    for name, pat in TOPICS.items():
        if not re.search(pat, low):
            fails.append(f"order topic never addressed: {name}")

    for ln, line in enumerate(review.splitlines(), 1):
        for m in re.finditer(r"\[([^\]]{1,40})\](?!\()", line):
            inner = m.group(1)
            if inner.strip() in ("x", " ", "X") or re.fullmatch(r"[0-9.]+", inner):
                continue
            if re.search(r"insert|tbd|xx|name|date|amount|number|address|\$|_{2,}|customer|vendor|company|state|percent|%", inner, re.I):
                warns.append(f"L{ln} placeholder [{inner}] - fill it from the contract if the contract has the answer")
        if re.search(r"\bTBD\b|_{3,}", line):
            warns.append(f"L{ln} blank or TBD left for the owner")

    def money(d):
        return round(float(d.replace("$", "").replace(" ", "").replace(",", "").rstrip(".") or 0), 2)
    cnorm = {money(d) for d in re.findall(r"\$\s?[0-9][0-9,]*(?:\.[0-9]{2})?", contract)}
    for d in sorted(set(re.findall(r"\$\s?[0-9][0-9,]*(?:\.[0-9]{2})?", review))):
        if money(d) not in cnorm:
            infos.append(f"computed figure {d}: show the arithmetic beside it")

    for tag, items in (("FAIL", fails), ("WARN", warns), ("INFO", infos)):
        for i in items:
            print(f"{tag}  {i}")
    print(f"\ncheck_review: {len(fails)} FAIL, {len(warns)} WARN, {len(infos)} INFO; review {len(review.split())} words")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
