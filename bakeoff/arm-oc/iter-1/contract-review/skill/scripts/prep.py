#!/usr/bin/env python3
"""Pre-read a SaaS contract package so nothing gets skipped.

Usage: python3 prep.py OUTDIR FILE [FILE ...]

Writes to OUTDIR:
  sections.json        every numbered section found, per document
  coverage-map.md      a skeleton table with one row per section, to fill in
  numbers.md           every money amount, percentage, day/month/year count and date, with its section
  hunt-hits.md         per hunt category: which sections mention it, and categories with NO hits
Prints a short summary. Standard library only.
"""
import json
import os
import re
import sys

NUMERIC_HEADING = re.compile(
    r"^\s{0,6}(?:#+\s*)?(?:\*\*)?(?:(?:section|sec\.|clause|article)\s+)?"
    r"(\d{1,2}(?:\.\d{1,2}){0,3}[A-Za-z]?)[.):]?(?:\*\*)?\s+(?=[A-Za-z(\"*])(.{0,90})",
    re.IGNORECASE,
)
KEYWORD_HEADING = re.compile(
    r"^\s{0,6}(?:#+\s*)?(?:\*\*)?((?:article|schedule|exhibit|appendix|part|annex|attachment)\s+[A-Z0-9IVXL]{1,6})[.):\-]?(?:\*\*)?\s*(.{0,90})",
    re.IGNORECASE,
)
FALSE_HEADING = re.compile(r"^\s*\d+[.)]?\s+(?:days?|months?|years?|hours?|business|calendar|percent|users?|seats?)\b", re.I)

CATEGORIES = {
    "renewal": r"renew|evergreen|successive|non-renewal|nonrenewal|automatically extend",
    "notice-window": r"days? (?:prior|before|in advance)|prior written notice|notice of (?:non-renewal|termination|cancellation)",
    "price-change": r"increase|uplift|escalat|cpi|consumer price|then[- ]current|list price|adjust (?:the )?(?:fees|pricing|prices)|price change|pricing change",
    "usage-overage": r"overage|excess|true[- ]up|minimum|commit|tier|additional (?:users|seats|units)|usage (?:fee|charge)|back[- ]bill",
    "payment": r"invoice|due (?:upon|on|within)|net \d+|late|interest|past due|auto(?:matic)?(?:ally)? charg|credit card|non-?refundable|non-?cancel",
    "liability-cap": r"liabilit|aggregate|in no event|shall not exceed|will not exceed|cap\b|consequential|indirect|lost profits",
    "indemnity": r"indemnif|hold harmless|defend",
    "warranty-disclaimer": r"warrant|as is|as available|merchantab|fitness for",
    "sla": r"uptime|availability|service level|sla\b|service credit|downtime|scheduled maintenance",
    "data-rights": r"customer data|your data|content|license to use|improve|aggregat|anonymi|de-?identif|machine learning|artificial intelligence|\bai\b|train|model|derived|usage data|statistical",
    "data-security-breach": r"security|breach|incident|unauthori[sz]ed access|soc ?2|iso ?27001|encrypt",
    "data-exit": r"export|return|delet|retention|retain|destroy|after termination|post-termination|transition",
    "subprocessors-location": r"sub-?processor|third[- ]party (?:service|provider|processor)|data (?:location|residency|center)|transfer",
    "termination": r"terminat|cancel|convenience|for cause|cure|wind[- ]down",
    "acceleration-fees": r"accelerat|remaining (?:fees|term)|early termination|termination fee|all fees (?:for|through)|balance of the (?:term|subscription)",
    "suspension": r"suspend|suspension|disable|restrict access",
    "unilateral-change": r"modify|amend|update|change these|from time to time|posted|https?://|www\.|as amended|continued use",
    "precedence": r"preceden|prevail|conflict|inconsisten|supersede|control(?:s)? over|notwithstanding",
    "assignment": r"assign|change of control|merger|successor",
    "law-venue-disputes": r"governing law|governed by|venue|jurisdiction|arbitrat|jury|class action|attorneys?'? fees|limitation period|brought within",
    "restrictive-covenants": r"solicit|hire|disparag|exclusiv|non-?compete",
    "publicity": r"logo|publicity|marketing|press release|customer list|trademark",
    "audit": r"audit|inspect|verify (?:your|customer)|records",
    "ip-ownership": r"intellectual property|ownership|owns|feedback|assign(?:s|ment)? (?:to|all)|work product|configuration|template|workflow",
    "insurance": r"insurance|insured",
    "beta-ai-features": r"beta|preview|early access|generative|third[- ]party (?:ai|model|llm)|opt[- ]?out|opt[- ]?in|enabled by default",
}

NUMBER_PATTERNS = [
    ("money", r"(?:US)?\$\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:k|K|million|M))?"),
    ("percent", r"\d+(?:\.\d+)?\s?(?:%|percent)"),
    ("duration", r"\b(?:\d+|one|two|three|four|five|six|seven|ten|twelve|fifteen|thirty|sixty|ninety)\s*(?:\(\d+\)\s*)?(?:business\s+|calendar\s+)?(?:day|week|month|year|hour)s?\b"),
    ("date", r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4}\b|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b"),
    ("multiple", r"\b(?:\d+(?:\.\d+)?|one|two|three)\s?(?:x|times)\b"),
]


PART_TITLE = re.compile(
    r"^\s*(?:#+\s*)?(?:\*\*)?([A-Z][A-Z0-9 &,.'\-]{3,80}(?:ORDER FORM|AGREEMENT|TERMS OF SERVICE|TERMS|QUOTE|QUOTATION|SCHEDULE|EXHIBIT|ADDENDUM|POLICY|STATEMENT OF WORK|PROPOSAL)[A-Z0-9 &,.'\-]{0,40}|ORDER FORM|QUOTE|SALES QUOTE)(?:\*\*)?\s*$"
)
FIELD = re.compile(r"^\s*[-*]?\s*(?:\*\*)?([A-Z][A-Za-z0-9 /&()'\-]{2,45})(?:\*\*)?:\s*(?:\*\*)?\s*\S")


def split_sections(text, doc):
    lines = text.splitlines()
    sections = []
    part = "(untitled)"
    current = {"doc": doc, "part": part, "id": "preamble", "heading": "(text before first numbered section)", "start": 1, "lines": []}
    fields = []
    for i, line in enumerate(lines, 1):
        pt = PART_TITLE.match(line)
        if pt:
            part = pt.group(1).strip()
        m = None if FALSE_HEADING.match(line) else (NUMERIC_HEADING.match(line) or KEYWORD_HEADING.match(line))
        if m:
            if current["lines"] or current["id"] != "preamble":
                sections.append(current)
            current = {"doc": doc, "part": part, "id": m.group(1), "heading": m.group(2).strip().strip("*").strip(), "start": i, "lines": [line]}
        else:
            if pt and current["lines"]:
                sections.append(current)
                current = {"doc": doc, "part": part, "id": "preamble", "heading": f"(start of {part})", "start": i, "lines": []}
            current["lines"].append(line)
            f = FIELD.match(line)
            if f and not m:
                fields.append({"doc": doc, "part": part, "line": i, "label": f.group(1).strip(), "text": line.strip()[:110]})
    split_sections.fields = fields
    sections.append(current)
    for s in sections:
        s["text"] = "\n".join(s.pop("lines"))
        s["words"] = len(s["text"].split())
    return [s for s in sections if s["words"] > 0]


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    outdir, files = sys.argv[1], sys.argv[2:]
    os.makedirs(outdir, exist_ok=True)
    all_sections, all_fields = [], []
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        all_sections.extend(split_sections(text, os.path.basename(f)))
        all_fields.extend(split_sections.fields)

    with open(os.path.join(outdir, "sections.json"), "w") as fh:
        json.dump([{k: s[k] for k in ("doc", "part", "id", "heading", "start", "words")} for s in all_sections], fh, indent=1)

    with open(os.path.join(outdir, "coverage-map.md"), "w") as fh:
        fh.write("| Part | Sec | Heading | Status (flag / accept / n.a.) | Note |\n|---|---|---|---|---|\n")
        for s in all_sections:
            fh.write(f"| {s['part'][:40]} | {s['id']} | {s['heading'][:60]} |  |  |\n")
        if all_fields:
            fh.write("\nLabelled fields (order forms and quotes put their most dangerous terms here; check each one against the agreement):\n\n")
            fh.write("| Part | Line | Field | Text | Changes the agreement? |\n|---|---|---|---|---|\n")
            for f in all_fields:
                fh.write(f"| {f['part'][:40]} | {f['line']} | {f['label']} | {f['text'].replace('|', '/')} |  |\n")

    with open(os.path.join(outdir, "numbers.md"), "w") as fh:
        fh.write("| Doc | Sec | Kind | Value | Context |\n|---|---|---|---|---|\n")
        for s in all_sections:
            flat = " ".join(s["text"].split())
            for kind, pat in NUMBER_PATTERNS:
                for m in re.finditer(pat, flat, re.I):
                    a, b = max(0, m.start() - 70), min(len(flat), m.end() + 70)
                    ctx = flat[a:b].replace("|", "/")
                    fh.write(f"| {s['doc']} | {s['id']} | {kind} | {m.group(0)} | ...{ctx}... |\n")

    empty = []
    with open(os.path.join(outdir, "hunt-hits.md"), "w") as fh:
        for cat, pat in CATEGORIES.items():
            hits = [f"{s['doc']}:{s['id']}" for s in all_sections if re.search(pat, s["text"], re.I)]
            if hits:
                fh.write(f"- **{cat}**: {', '.join(hits)}\n")
            else:
                empty.append(cat)
                fh.write(f"- **{cat}**: NO HITS. Likely absent: confirm by reading, then list under missing protections if it matters.\n")

    parts = []
    for s in all_sections:
        if (s["doc"], s["part"]) not in parts:
            parts.append((s["doc"], s["part"]))
    print(f"parts: {len(parts)} | sections: {len(all_sections)} | labelled fields: {len(all_fields)} | categories with no hits: {', '.join(empty) or 'none'}")
    for d, p in parts:
        ids = [s["id"] for s in all_sections if s["doc"] == d and s["part"] == p]
        print(f"  {d} / {p[:50]}: {len(ids)} sections: {' '.join(ids[:80])}{' ...' if len(ids) > 80 else ''}")
    print(f"wrote {outdir}/sections.json, coverage-map.md, numbers.md, hunt-hits.md")


if __name__ == "__main__":
    main()
