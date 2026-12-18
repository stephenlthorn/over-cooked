#!/usr/bin/env python3
"""Safety-net scanner for SaaS vendor agreements.

This does NOT replace reading the contract. It finds every line that touches a
risk category so the reviewer can confirm each hit was considered, and it pulls
out the numbers (money, percentages, day counts, terms) and the outside
documents the contract pulls in by reference.

Usage:
  python3 scan_contract.py scan FILE [FILE ...]        # category hits + numbers + references
  python3 scan_contract.py deadline --start YYYY-MM-DD --term-months N --notice-days D
                                    [--renewal-months R] [--renewals K]
  python3 scan_contract.py dateadd YYYY-MM-DD [--days N] [--months M]   # any other date math (N/M may be negative)
  python3 scan_contract.py quotes REPORT.md SOURCE [SOURCE ...]         # verify quotes in the report are verbatim

Stdlib only. Works on .txt / .md. Convert PDFs or .docx to text first.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

CATEGORIES = {
    "renewal": [
        r"auto(matic(ally)?)?[- ]?renew", r"\brenew(al|s|ed)?\b", r"evergreen",
        r"successive", r"unless (either|a) party", r"non-?renew", r"then[- ]current term",
        r"extend(ed|s)? (for|by)",
    ],
    "notice_windows": [
        r"\b\d+\)?\s*\(?\w*\)?\s*days?['’]?\s*(prior|before|advance|written)?\s*(written\s*)?notice",
        r"prior written notice", r"notice of non-?renewal", r"written notice",
    ],
    "price_changes": [
        r"increase", r"uplift", r"escalat", r"\bCPI\b", r"consumer price", r"then[- ]current (list )?(price|rate|fee)",
        r"list price", r"pricing (may|is subject)", r"subject to change", r"adjust(ment)? (the )?(fees|prices|pricing)",
        r"discount", r"promotional", r"introductory", r"price (hold|lock|protection)",
    ],
    "fees_and_payment": [
        r"non-?cancel", r"non-?refund", r"overage", r"true[- ]?up", r"minimum (commit|purchase|fee|spend|quantity)",
        r"\bseats?\b", r"\busers?\b.*(fee|charge|bill)", r"late (fee|charge|payment)", r"interest", r"per month",
        r"collection", r"net \d+", r"invoice", r"\btaxes\b", r"in advance", r"prepa(y|id)", r"auto(matic(ally)?)? (charge|bill)",
        r"credit card", r"additional (fees|charges)", r"implementation fee", r"setup fee", r"usage[- ]based", r"\bcredits?\b",
    ],
    "termination": [
        r"terminat", r"cancel", r"for convenience", r"for cause", r"material breach", r"cure", r"insolven", r"bankrupt",
        r"effect of (termination|expiration)", r"surviv", r"early termination", r"wind[- ]down", r"transition",
    ],
    "suspension": [r"suspend", r"suspension", r"disable", r"restrict access", r"throttl"],
    "liability": [
        r"limitation of liability", r"liabilit", r"aggregate", r"in no event", r"consequential", r"indirect",
        r"lost profits", r"loss of (data|revenue|profits|business)", r"exclusive remedy", r"sole (and exclusive )?remedy",
        r"cap\b", r"exceed",
    ],
    "indemnity": [r"indemnif", r"hold harmless", r"defend", r"third[- ]party claim", r"infring"],
    "warranty": [r"warrant", r"as is", r"as available", r"disclaim", r"merchantab", r"fitness for a particular", r"conform"],
    "sla_support": [r"\bSLA\b", r"service level", r"uptime", r"availability", r"service credit", r"downtime", r"maintenance window", r"support", r"response time"],
    "data_rights": [
        r"customer data", r"your data", r"\bcontent\b", r"personal (data|information)", r"\blicen[cs]e\b.*\b(data|content)\b",
        r"aggregat", r"anonymi[sz]", r"de-?identif", r"usage data", r"telemetry", r"machine learning", r"artificial intelligence",
        r"\bAI\b", r"train(ing)?\b", r"model", r"improv(e|ing|ement) (the|our) (services|products)", r"feedback", r"derived",
    ],
    "data_exit": [r"export", r"return (of )?(all )?(customer )?data", r"delet", r"destroy", r"retriev", r"portab", r"format"],
    "security_privacy": [
        r"security", r"breach", r"incident", r"notif", r"encrypt", r"SOC ?2", r"ISO ?27001", r"penetration", r"subprocessor",
        r"sub-processor", r"data processing (agreement|addendum)", r"\bDPA\b", r"GDPR", r"CCPA", r"HIPAA", r"BAA", r"audit",
        r"insurance", r"data (location|residency)", r"offshore", r"transfer",
    ],
    "unilateral_changes": [
        r"from time to time", r"sole discretion", r"at any time", r"reserve(s)? the right", r"may (modify|amend|update|change)",
        r"continued use", r"posting", r"updated (terms|version)", r"without notice", r"discontinue", r"deprecat", r"end[- ]of[- ]life",
    ],
    "incorporated_docs": [
        r"incorporated (herein )?by reference", r"available at", r"located at", r"https?://", r"www\.", r"policy",
        r"acceptable use", r"\bAUP\b", r"terms of (service|use)", r"order of precedence", r"conflict", r"supersede", r"entire agreement",
        r"shrink-?wrap", r"click-?(through|wrap)", r"purchase order",
    ],
    "ip_and_restrictions": [
        r"intellectual property", r"ownership", r"\bown(s)?\b", r"restrict", r"shall not", r"reverse engineer", r"benchmark",
        r"competitor", r"publicity", r"\blogo\b", r"marketing", r"reference customer", r"non-?solicit", r"exclusiv",
    ],
    "disputes_and_law": [
        r"governing law", r"governed by", r"jurisdiction", r"venue", r"arbitrat", r"jury", r"class action", r"attorneys?['’]? fees",
        r"prevailing party", r"limitation(s)? period", r"within one \(1\) year", r"statute of limitations", r"injunct",
    ],
    "assignment_and_control": [r"assign", r"change of control", r"merger", r"acquisition", r"successor", r"subcontract"],
    "audit_and_compliance": [r"audit", r"verify (your|customer'?s?) (use|compliance)", r"inspect", r"export control", r"sanction", r"anti-?corruption"],
    "insurance": [r"insurance", r"cyber", r"errors and omissions", r"\bE&O\b"],
    "force_majeure": [r"force majeure", r"beyond (its|their) (reasonable )?control", r"act of god"],
    "confidentiality": [r"confidential", r"non-?disclosure", r"trade secret"],
}

MONEY = re.compile(r"(?:US)?\$\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:k|K|m|M|million|thousand))?|\b\d[\d,]*(?:\.\d+)?\s?(?:USD|dollars)\b")
PERCENT = re.compile(r"\b\d+(?:\.\d+)?\s?(?:%|percent\b)")
DAYS = re.compile(r"\(?\b(\d+)\)?\s*(?:\([a-z\- ]+\)\s*)?(business |calendar )?days?\b", re.I)
WORD_DAYS = re.compile(r"\b(thirty|sixty|ninety|fifteen|forty[- ]five|one hundred (?:and )?twenty|seven|ten|five)\s+(business |calendar )?days?\b", re.I)
TERMS = re.compile(r"\b(\d+|one|two|three|four|five|twelve|twenty[- ]four|thirty[- ]six)\s*(?:\(\d+\)\s*)?(months?|years?)\b", re.I)
URL = re.compile(r"(https?://[^\s)\]>\"']+|www\.[^\s)\]>\"']+)")
DEFINED = re.compile(r"[\"“]([A-Z][A-Za-z ]{1,40})[\"”]\s*(?:means|shall mean|has the meaning|refers to)")


def load_lines(paths):
    out = []
    for p in paths:
        text = Path(p).read_text(encoding="utf-8", errors="replace")
        for i, line in enumerate(text.splitlines(), 1):
            out.append((Path(p).name, i, line))
    return out


def clip(s, n=180):
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 3] + "..."


def scan(paths):
    lines = load_lines(paths)
    compiled = {k: [re.compile(p, re.I) for p in v] for k, v in CATEGORIES.items()}
    hits = {k: [] for k in CATEGORIES}
    for fname, ln, line in lines:
        if not line.strip():
            continue
        for cat, pats in compiled.items():
            if any(p.search(line) for p in pats):
                hits[cat].append((fname, ln, line))

    print("# Contract scan (safety net - read the whole contract too)\n")
    print(f"Files: {', '.join(Path(p).name for p in paths)} | non-empty lines: {sum(1 for _, _, l in lines if l.strip())}\n")

    print("## Category hit counts")
    for cat in CATEGORIES:
        flag = "  <-- ZERO HITS: confirm the contract is truly silent here" if not hits[cat] else ""
        print(f"- {cat}: {len(hits[cat])}{flag}")
    print()

    print("## Outside documents pulled in by reference (you must list each one in the report)")
    seen = set()
    for fname, ln, line in lines:
        for u in URL.findall(line):
            key = u.rstrip(".,;")
            if key not in seen:
                seen.add(key)
                print(f"- {fname}:{ln}  {key}   | {clip(line, 140)}")
    for fname, ln, line in lines:
        if re.search(r"incorporated (herein )?by reference|as (amended|updated|modified) from time to time|then[- ]current version", line, re.I):
            print(f"- {fname}:{ln}  [by-reference language] {clip(line, 160)}")
    if not seen:
        print("- (no URLs found)")
    print()

    print("## Defined terms (check how each one narrows or widens a clause)")
    for fname, ln, line in lines:
        for d in DEFINED.findall(line):
            print(f"- {fname}:{ln}  \"{d.strip()}\"")
    print()

    print("## Numbers that drive money and deadlines")
    for label, rx in (("money", MONEY), ("percent", PERCENT), ("days", DAYS), ("days(words)", WORD_DAYS), ("terms", TERMS)):
        found = []
        for fname, ln, line in lines:
            for m in rx.finditer(line):
                found.append(f"{fname}:{ln} [{m.group(0).strip()}] {clip(line, 120)}")
        print(f"### {label} ({len(found)})")
        for f in found:
            print(f"- {f}")
        print()

    print("## Hits by category (file:line)")
    for cat in CATEGORIES:
        print(f"### {cat} ({len(hits[cat])})")
        for fname, ln, line in hits[cat]:
            print(f"- {fname}:{ln}  {clip(line)}")
        print()


def add_months(d, months):
    y = d.year + (d.month - 1 + months) // 12
    m = (d.month - 1 + months) % 12 + 1
    import calendar
    day = min(d.day, calendar.monthrange(y, m)[1])
    return dt.date(y, m, day)


def deadline(args):
    start = dt.date.fromisoformat(args.start)
    renewal_months = args.renewal_months or args.term_months
    term_start = start
    months = args.term_months
    print("| Term | Starts | Ends (last day) | Last day to send non-renewal notice |")
    print("|---|---|---|---|")
    for i in range(args.renewals + 1):
        end = add_months(term_start, months) - dt.timedelta(days=1)
        notice = end - dt.timedelta(days=args.notice_days)
        label = "Initial" if i == 0 else f"Renewal {i}"
        print(f"| {label} | {term_start} | {end} | {notice} ({notice.strftime('%A')}) |")
        term_start = end + dt.timedelta(days=1)
        months = renewal_months
    print(
        "\nAssumes notice must be RECEIVED at least N days before the term's last day. "
        "If the contract counts from the renewal date (day after end) the deadline is one day later; "
        "if it requires business days, or notice by a specific method (certified mail, email to a named address), adjust and say so. "
        "Recommend calendaring a reminder 2-3 weeks before the deadline."
    )


def dateadd(args):
    d = dt.date.fromisoformat(args.date)
    if args.months:
        d = add_months(d, args.months)
    d = d + dt.timedelta(days=args.days)
    print(f"{d} ({d.strftime('%A')})")


def _norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace('"', "").replace("'", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def quotes(args):
    src = _norm(" ".join(Path(p).read_text(encoding="utf-8", errors="replace") for p in args.sources))
    skip_line = re.compile(r"^\s*>|replacement|replace (with|the)|\bask\b|fallback|insert|add:|new section|pushback email|dear ", re.I)
    qrx = re.compile(r'"([^"\n]*)"|\u201c([^\u201d\n]*)\u201d')
    in_email = False
    checked, unmatched = 0, []
    for ln, line in enumerate(Path(args.report).read_text(encoding="utf-8").splitlines(), 1):
        if re.match(r"^#+ .*(email|replacement)", line, re.I):
            in_email = True
        elif re.match(r"^#+ ", line):
            in_email = False
        if in_email or skip_line.search(line):
            continue
        for m in qrx.finditer(line):
            q = m.group(1) or m.group(2) or ""
            if len(q) < args.min:
                continue
            parts = [x.strip(" .,;:") for x in re.split(r"\.\.\.|\u2026|\[[^\]]*\]", q) if len(x.strip(" .,;:")) >= 6]
            if not parts:
                continue
            checked += 1
            if not all(_norm(x) in src for x in parts):
                unmatched.append((ln, q))
    print(f"Checked {checked} quoted passages (lines with replacement language, asks, blockquotes and the email skipped).")
    if not unmatched:
        print("All checked quotes appear verbatim in the sources.")
    for ln, q in unmatched:
        print(f"- report line {ln}: NOT FOUND VERBATIM: \"{clip(q, 200)}\"")
    if unmatched:
        print("\nFor each: if it is presented as the contract's words, fix it to the exact text or remove the quotation marks. "
              "If it is your own proposed wording or the user's words, it is fine; make sure it is clearly labeled as such.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("files", nargs="+")
    d = sub.add_parser("deadline")
    d.add_argument("--start", required=True)
    d.add_argument("--term-months", type=int, required=True)
    d.add_argument("--notice-days", type=int, required=True)
    d.add_argument("--renewal-months", type=int, default=0)
    d.add_argument("--renewals", type=int, default=2)
    da = sub.add_parser("dateadd")
    da.add_argument("date")
    da.add_argument("--days", type=int, default=0)
    da.add_argument("--months", type=int, default=0)
    qa = sub.add_parser("quotes")
    qa.add_argument("report")
    qa.add_argument("sources", nargs="+")
    qa.add_argument("--min", type=int, default=20)
    a = ap.parse_args()
    if a.cmd == "scan":
        scan(a.files)
    elif a.cmd == "quotes":
        quotes(a)
    elif a.cmd == "dateadd":
        dateadd(a)
    else:
        deadline(a)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
