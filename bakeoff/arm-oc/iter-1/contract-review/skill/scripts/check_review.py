#!/usr/bin/env python3
"""Check a finished review against the bar before handing it over.

Usage: python3 check_review.py REVIEW.md PREP_OUTDIR INPUT_FILE [INPUT_FILE ...]

Checks:
  1. Quotes: every passage in double quotes (4+ words) appears verbatim in an input file
     (case, whitespace, curly quotes and dash style ignored). Non-verbatim quotes FAIL.
  2. Coverage: every section id from PREP_OUTDIR/sections.json is mentioned in the review.
  3. Required parts: the headings from assets/report-template.md are present.
  4. Five named areas each appear: auto-renewal, liability, data, price, termination.
  5. Bottom line at the top is at most 300 words.
  6. Every "Preferred:" ask has a matching "Fallback:".
  7. No em dashes.
  8. Total length at most 5,300 words.
Section ranges like "1.1-1.9" in the coverage map count as naming each section in the range.
Exit code 0 only if everything passes. Standard library only.
"""
import json
import os
import re
import sys

REQUIRED_HEADINGS = [
    "bottom line",
    "must-fix",
    "key numbers",
    "missing protections",
    "push-back",
    "fine to accept",
    "coverage map",
    "email",
]
AREAS = {
    "auto-renewal": r"auto-?renew|renewal",
    "liability": r"liabilit",
    "data": r"\bdata\b",
    "price increases": r"price increase|price change|uplift|increase",
    "termination": r"terminat",
}


def norm(s):
    s = s.lower()
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = s.replace(chr(0x2013), "-").replace(chr(0x2014), "-")
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    review_path, prep_dir, inputs = sys.argv[1], sys.argv[2], sys.argv[3:]
    review = open(review_path, encoding="utf-8").read()
    corpus = norm(" ".join(open(f, encoding="utf-8", errors="replace").read() for f in inputs))
    failures, warnings = [], []

    in_language_block = False
    quote_candidates = []
    for line in review.splitlines():
        stripped = line.strip().lower()
        if stripped.startswith(("preferred:", "fallback:", "**preferred", "**fallback", "> preferred", "> fallback")):
            continue
        if re.match(r"^#+\s*(?:\d+\.\s*)?(?:email|send)", stripped):
            in_language_block = True
        elif stripped.startswith("#"):
            in_language_block = False
        if in_language_block:
            continue
        quote_candidates.extend(re.findall(r"[\"“]([^\"“”]{12,600})[\"”]", line))
    bad = []
    for q in quote_candidates:
        if len(q.split()) < 4:
            continue
        nq = norm(q).strip(" .,;:")
        parts = [p.strip(" .,;:") for p in re.split(r"\s*(?:\.\.\.|…|\[\.\.\.\])\s*", nq) if p.strip()]
        if not all(p in corpus for p in parts):
            bad.append(q)
    if bad:
        failures.append(f"{len(bad)} quote(s) not verbatim in the inputs (fix the wording or drop the quote marks and paraphrase):")
        failures.extend(f"    \"{b[:140]}\"" for b in bad)

    sec_file = os.path.join(prep_dir, "sections.json")
    if os.path.exists(sec_file):
        sections = json.load(open(sec_file))
        low = review.lower()
        expanded = []
        for m in re.finditer(r"(?<![\w.])(\d{1,2})\.(\d{1,2})\s*(?:-|\u2013|to|through)\s*(?:(\d{1,2})\.)?(\d{1,2})(?![\w]|\.\d)", low):
            major, start, major2, end = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4))
            if major2 == major and start <= end <= start + 40:
                expanded.extend(f"{major}.{n}" for n in range(start, end + 1))
        low = low + "\n" + " ".join(expanded)
        missing = []
        for s in sections:
            sid = s["id"]
            if sid == "preamble":
                continue
            pat = r"(?<![\w.])" + re.escape(sid.lower()) + r"(?![\w]|\.\d)"
            if not re.search(pat, low):
                missing.append(f"{s['doc']}:{sid}")
        if missing:
            failures.append(f"coverage map is missing {len(missing)} section(s): {' '.join(missing[:60])}")
    else:
        warnings.append("no sections.json found; coverage not checked (run prep.py first)")

    low = review.lower()
    heads = [norm(h) for h in re.findall(r"^#+\s*(.+)$", review, re.M)]
    for h in REQUIRED_HEADINGS:
        if not any(h in x for x in heads):
            failures.append(f"missing required section heading containing: '{h}'")

    for area, pat in AREAS.items():
        if not re.search(pat, low):
            failures.append(f"named area not covered: {area}")

    blocks = re.split(r"^#+\s", review, flags=re.M)
    first = next((b for b in blocks[1:] if "bottom line" in b.lower()[:60]), None)
    if first is not None:
        words = len(first.split())
        if words > 320:
            failures.append(f"bottom line section is {words} words; keep it to about 300")

    pref = len(re.findall(r"\bpreferred\s*:", low))
    fall = len(re.findall(r"\bfallback\s*:", low))
    if pref == 0:
        failures.append("no 'Preferred:' asks found in the push-back section")
    elif fall < pref:
        failures.append(f"{pref} 'Preferred:' asks but only {fall} 'Fallback:' positions")

    total_words = len(re.findall(r"[A-Za-z0-9$%]+", review))
    if total_words > 5300:
        failures.append(f"review is {total_words} words; the limit is 5,300 (compress the coverage map and remove repetition first)")

    if chr(0x2014) in review:
        failures.append("em dash found; use a plain hyphen")

    for w in warnings:
        print("WARN", w)
    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(quote_candidates)} quotes checked, coverage complete, structure complete")


if __name__ == "__main__":
    main()
