#!/usr/bin/env python3
"""Pre-read a contract text file so no clause is skipped.

Usage: python3 prep.py CONTRACT.txt OUTDIR

Writes to OUTDIR:
  sections.md   every numbered section / document heading with its line number
  numbers.md    every amount, percentage, duration and date, with its section
  hits.md       every sentence matching a risk pattern, grouped by pattern
  terms.md      every defined term, where it is defined, and the sections that use it
  urls.md       every URL or externally incorporated document (not provided = not reviewed)
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

HEADING = re.compile(
    r"^\s*(?:(?:ARTICLE|Article|SECTION|Section)\s+[0-9IVX]+|"
    r"(?:EXHIBIT|Exhibit|SCHEDULE|Schedule|ANNEX|Annex|APPENDIX|Appendix|ADDENDUM|Addendum|ATTACHMENT|Attachment)\b.*|"
    r"[0-9]{1,2}(?:\.[0-9]{1,2}){0,3}\.?\s+\S.*|"
    r"[A-Z][A-Z0-9 ,&/'\-()]{6,})\s*$"
)
SECTION_ID = re.compile(r"^\s*((?:[A-Z]\.)?[0-9]{1,2}(?:\.[0-9]{1,2}){0,3})\.?\s")

NUMBER = re.compile(
    r"(\$\s?[0-9][0-9,]*(?:\.[0-9]+)?(?:\s?(?:k|K|million|M))?"
    r"|[0-9]+(?:\.[0-9]+)?\s?%|[0-9]+(?:\.[0-9]+)?\s?percent"
    r"|\(?[0-9]{1,4}\)?\s*(?:calendar\s+|business\s+|consecutive\s+)?(?:days?|months?|years?|hours?|minutes?|weeks?)"
    r"|(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+[0-9]{1,2},\s+[0-9]{4}"
    r"|[0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}/[0-9]{1,2}/[0-9]{2,4})",
    re.I,
)

PATTERNS = {
    "renewal": r"renew|auto-?renew|evergreen|successive|non-?renewal|then-current term",
    "notice-window": r"(?:prior|advance) (?:written )?notice|days (?:prior|before|after)|no later than|at least [0-9a-z ()]+ days",
    "price-change": r"increase|adjust|list price|then-current (?:price|rate|fee)|CPI|uplift|discount|promotional|introductory|pricing",
    "usage-overage": r"overage|true-?up|in arrears|excess|minimum|commit|tier|peak|credits?\b|rollover|roll over|expire|allowance|consumption|billable",
    "payment": r"non-?refundable|non-?cancel|late|interest|invoice|auto-?charge|credit card|net [0-9]+|due (?:upon|on|within)|collection|dispute",
    "acceleration": r"accelerat|remaining (?:fees|term)|all (?:unpaid|remaining) fees|early termination|termination fee|liquidated|immediately due",
    "termination": r"terminat|cancel|expir|wind-?down|transition",
    "suspension": r"suspend|suspension|disable|restrict access",
    "liability-cap": r"aggregate liability|total liability|liability .{0,40}(?:exceed|limited)|paid (?:or payable )?(?:by customer )?(?:in|during)|preceding|cap\b|in no event",
    "liability-exclusion": r"consequential|indirect|lost profits|loss of data|special damages|punitive|exclusive remed|sole remed",
    "indemnity": r"indemnif|defend|hold harmless",
    "data-use": r"machine learning|train|artificial intelligence|\bAI\b|model|aggregate|anonymi|de-?identif|derived|usage data|improve|any purpose|commerciali",
    "security-breach": r"security|breach|incident|unauthori[sz]ed access|notif|SOC ?2|ISO ?27001|encrypt",
    "data-exit": r"export|return|delet|retain|retention|purge|destroy|backup",
    "subprocessor-location": r"subprocessor|sub-processor|third-party (?:hosting|provider)|transfer|locat|offshore|region",
    "unilateral-change": r"from time to time|at any time|in its (?:sole )?discretion|may (?:update|modify|change|amend)|posting|as updated|continued use",
    "precedence-override": r"notwithstanding|precedence|prevail|control(?:s)? over|supersede|in the event of (?:a |any )?conflict|except as (?:set out|otherwise|provided)|unless (?:the|an) order form",
    "sla-remedy": r"service level|uptime|availability|downtime|service credit|scheduled maintenance|emergency maintenance|response time",
    "warranty": r"warrant|as is|as available|disclaim",
    "assignment": r"assign|change of control|merger|successor",
    "law-disputes": r"governing law|venue|arbitrat|jury|class action|attorneys'? fees|prevailing party|limitation period|within one \(1\) year|courts? (?:of|in|located)",
    "covenants": r"non-?solicit|hire|disparag|exclusiv|publicity|logo|trademark|case stud|press release|reference customer",
    "audit-of-customer": r"audit|inspect|verify (?:customer|usage)|records",
    "ip-ownership": r"own(?:s|ership)?\b|intellectual property|feedback|work product|deliverable|configuration|template",
    "survival": r"surviv",
    "professional-services": r"professional services|implementation|onboarding|statement of work|SOW|change order|hourly|rate card|travel",
    "insurance": r"insurance|insured|coverage",
}

DOC = re.compile(r"\b(ORDER FORM|ORDER|EXHIBIT|SCHEDULE|ADDENDUM|ANNEX|APPENDIX|ATTACHMENT|AGREEMENT|POLICY|TERMS|STATEMENT OF WORK|SERVICE LEVEL)\b")

def sections(lines):
    out, cur, doc = [], "preamble", "DOC"
    owners = []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        m = SECTION_ID.match(s) if s else None
        if not m and s and len(s) < 120 and s.upper() == s and DOC.search(s):
            doc = " ".join(s.split()[:4])
        if m or (s and len(s) < 120 and HEADING.match(s)):
            cur = f"{doc} {m.group(1)}" if m else s[:60]
            out.append((i, cur, s[:110]))
        owners.append(cur)
    return out, owners

def sentences(line):
    return [p.strip() for p in re.split(r"(?<=[.;:])\s+(?=[A-Z(])", line) if p.strip()]

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    secs, owner = sections(lines)

    with open(outdir / "sections.md", "w") as f:
        f.write(f"# Sections ({len(secs)}) in {src.name}, {len(text.split())} words, {len(lines)} lines\n\n")
        f.write("Tick each one off in your notes as read. Document boundaries (ORDER FORM, EXHIBIT, SCHEDULE, ADDENDUM) are where overrides hide.\n\n")
        for ln, sid, head in secs:
            f.write(f"- L{ln} [{sid}] {head}\n")

    with open(outdir / "numbers.md", "w") as f:
        f.write("# Every number, by section. Compare rows that describe the same thing across documents.\n\n")
        for i, line in enumerate(lines):
            for m in NUMBER.finditer(line):
                a, b = max(0, m.start() - 70), min(len(line), m.end() + 70)
                f.write(f"- L{i+1} [{owner[i]}] **{m.group(0).strip()}** ... {line[a:b].strip()}\n")

    hits = defaultdict(list)
    for i, line in enumerate(lines):
        for sent in sentences(line):
            for name, pat in PATTERNS.items():
                if re.search(pat, sent, re.I):
                    hits[name].append((i + 1, owner[i], sent[:400]))
    with open(outdir / "hits.md", "w") as f:
        f.write("# Risk-pattern hits. Read every hit in the categories you are hunting; a zero count means search by hand before saying 'absent'.\n\n")
        for name in PATTERNS:
            f.write(f"## {name} ({len(hits[name])})\n\n")
            for ln, sid, sent in hits[name]:
                f.write(f"- L{ln} [{sid}] {sent}\n")
            f.write("\n")

    defs = {}
    for i, line in enumerate(lines):
        for m in re.finditer(r"[\"“]([A-Z][A-Za-z0-9 \-/]{1,40})[\"”]\s*(?:means|shall mean|has the meaning|have the meanings|refers to|includes)", line):
            defs.setdefault(m.group(1), (i + 1, owner[i], line.strip()[:300]))
        for m in re.finditer(r"\((?:the |each, a |each an |a |an )?[\"“]([A-Z][A-Za-z0-9 \-/]{1,40})[\"”]\)", line):
            defs.setdefault(m.group(1), (i + 1, owner[i], line.strip()[:300]))
    with open(outdir / "terms.md", "w") as f:
        f.write("# Defined terms. Read each definition against every section that uses it: does it widen what you pay or owe, or narrow what they promise?\n\n")
        for term, (ln, sid, line) in sorted(defs.items()):
            used = sorted({owner[i] for i, l in enumerate(lines) if re.search(r"\b" + re.escape(term) + r"\b", l)} - {sid})
            f.write(f"## {term}\n- defined L{ln} [{sid}]: {line}\n- used in: {', '.join(used) if used else '(nowhere else)'}\n\n")

    with open(outdir / "urls.md", "w") as f:
        f.write("# Documents incorporated by reference. Each one not in the input is NOT REVIEWED; say so in the report.\n\n")
        seen = set()
        for i, line in enumerate(lines):
            for m in re.finditer(r"https?://\S+|www\.\S+", line):
                u = m.group(0).rstrip(".,;)")
                f.write(f"- L{i+1} [{owner[i]}] {u}\n")
                seen.add(u)
        f.write("\n## Named documents mentioned (check whether each is in the input)\n\n")
        named = defaultdict(set)
        for i, line in enumerate(lines):
            for m in re.finditer(r"(?:Acceptable Use Policy|Data Processing (?:Addendum|Agreement)|Service Level (?:Agreement|Addendum|Policy)|Support Policy|Security (?:Policy|Overview|Exhibit|Addendum)|Privacy (?:Policy|Notice)|Rate (?:Card|Schedule)|Statement of Work|Price List|Additional Terms|Product Terms|Third[- ]Party Terms)", line):
                named[m.group(0)].add(owner[i])
        for k, v in sorted(named.items()):
            f.write(f"- {k}: mentioned in {', '.join(sorted(v))}\n")
    print(f"prep: {len(secs)} sections, {len(defs)} defined terms, {sum(len(v) for v in hits.values())} pattern hits -> {outdir}")

if __name__ == "__main__":
    main()
