#!/usr/bin/env python3
"""Domain checks for a support-reply run folder. Writes 07-checks.txt.

Usage: python3 check_reply.py <run-dir> --today YYYY-MM-DD

Checks:
1. Every `CALC:` line in 03-numbers.md is arithmetically right (to the
   precision written on the right-hand side). A numbers file with no CALC
   lines must say "NO CALCULATIONS NEEDED".
2. Every weekday written in 08-note.md and 09-reply.md sits next to a date and
   matches it. A bare weekday ("on Thursday") fails: write the date.
3. Every money amount and calendar date in 09-reply.md appears in the evidence
   files (01-facts.md, 03-numbers.md). Anything else was invented or mistyped.

Exit 0 and "CHECKS: PASS" when all hold; exit 1 and "CHECKS: FAIL" otherwise.
"""
import argparse
import datetime as dt
import re
import sys
from decimal import Decimal, InvalidOperation, DivisionByZero
from pathlib import Path

MONTH_NAMES = [
    ("january", "jan"), ("february", "feb"), ("march", "mar"), ("april", "apr"),
    ("may",), ("june", "jun"), ("july", "jul"), ("august", "aug"),
    ("september", "sept", "sep"), ("october", "oct"), ("november", "nov"), ("december", "dec"),
]
WEEKDAY_NAMES = [
    ("monday", "mon"), ("tuesday", "tues", "tue"), ("wednesday", "wed"), ("thursday", "thurs", "thu"),
    ("friday", "fri"), ("saturday", "sat"), ("sunday", "sun"),
]
MONTHS = {name: i for i, names in enumerate(MONTH_NAMES, start=1) for name in names}
WEEKDAYS = {name: i for i, names in enumerate(WEEKDAY_NAMES) for name in names}
MONTH_RE = r"(?:" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\b\.?"
WEEKDAY_RE = r"(?:" + "|".join(sorted(WEEKDAYS, key=len, reverse=True)) + r")\b\.?"
DATE_BODY = (
    rf"(?P<iso>\d{{4}}-\d{{2}}-\d{{2}})"
    rf"|(?P<md_month>{MONTH_RE})\s+(?P<md_day>\d{{1,2}})(?:st|nd|rd|th)?(?:,?\s+(?P<md_year>\d{{4}}))?(?![\d:])"
    rf"|(?<![\d$.,])(?P<dm_day>\d{{1,2}})(?:st|nd|rd|th)?\s+(?P<dm_month>{MONTH_RE})(?:,?\s+(?P<dm_year>\d{{4}}))?"
)
DATE_RE = re.compile(DATE_BODY, re.I)
CURRENCY = r"(?:USD|CAD|EUR|GBP|AUD|NZD)"
MONEY_RE = re.compile(
    rf"(?:[$€£]|\b{CURRENCY}\s?)\s?(?P<a>\d[\d,]*(?:\.\d{{1,2}})?)"
    rf"|(?P<b>\d[\d,]*(?:\.\d{{1,2}})?)\s?{CURRENCY}\b",
)
NUMBER_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")
CALC_RE = re.compile(r"^\s*CALC:\s*(?P<lhs>.+?)\s*=\s*(?P<rhs>[^=\n]+?)\s*$", re.M)


def to_decimal(text):
    try:
        return Decimal(text.replace(",", ""))
    except InvalidOperation:
        return None


def tokenize(expression):
    cleaned = re.sub(rf"[$€£]|\b{CURRENCY}\b", "", expression)
    cleaned = re.sub(r"(?<=\d),(?=\d{3})", "", cleaned)
    cleaned = re.sub(r"(?<=[\d\s)])[x×](?=[\s\d(])", "*", cleaned)
    cleaned = cleaned.replace("÷", "/").replace("−", "-")
    if not re.fullmatch(r"[\d\s.+\-*/()]+", cleaned):
        return None
    return re.findall(r"\d+(?:\.\d+)?|[+\-*/()]", cleaned)


def parse_expression(tokens, pos):
    value, pos = parse_term(tokens, pos)
    while pos < len(tokens) and tokens[pos] in "+-":
        op = tokens[pos]
        right, pos = parse_term(tokens, pos + 1)
        value = value + right if op == "+" else value - right
    return value, pos


def parse_term(tokens, pos):
    value, pos = parse_factor(tokens, pos)
    while pos < len(tokens) and tokens[pos] in "*/":
        op = tokens[pos]
        right, pos = parse_factor(tokens, pos + 1)
        value = value * right if op == "*" else value / right
    return value, pos


def parse_factor(tokens, pos):
    token = tokens[pos]
    if token == "-":
        value, pos = parse_factor(tokens, pos + 1)
        return -value, pos
    if token == "(":
        value, pos = parse_expression(tokens, pos + 1)
        if tokens[pos] != ")":
            raise SyntaxError("unclosed bracket")
        return value, pos + 1
    return Decimal(token), pos + 1


def evaluate(expression):
    tokens = tokenize(expression)
    if not tokens:
        return None
    try:
        value, pos = parse_expression(tokens, 0)
    except (IndexError, SyntaxError, InvalidOperation, DivisionByZero, ZeroDivisionError):
        return None
    return value if pos == len(tokens) else None


def check_calc_line(match):
    line = match.group(0).strip()
    value = evaluate(match.group("lhs"))
    rhs_number = re.search(r"-?\d[\d,]*(?:\.\d+)?", match.group("rhs"))
    stated = to_decimal(rhs_number.group(0)) if rhs_number else None
    if value is None or stated is None:
        return ("FAIL", f"cannot evaluate {line!r}: write CALC lines as plain arithmetic, e.g. CALC: 294.00 * 0.07 = 20.58")
    quantum = Decimal(1).scaleb(min(stated.as_tuple().exponent, 0))
    if value.quantize(quantum) == stated or abs(value - stated) <= quantum / 2:
        return ("PASS", line)
    return ("FAIL", f"wrong arithmetic {line!r}: it comes to {value.quantize(Decimal('0.01'))}")


def check_calcs(numbers_text):
    lines = list(CALC_RE.finditer(numbers_text))
    if lines:
        return [check_calc_line(m) for m in lines]
    if "NO CALCULATIONS NEEDED" in numbers_text:
        return [("PASS", "no calculations declared")]
    return [("FAIL", "03-numbers.md has no CALC: lines and does not say NO CALCULATIONS NEEDED")]


def date_parts(match):
    if match.group("iso"):
        return tuple(int(p) for p in match.group("iso").split("-"))
    prefix = "md" if match.group("md_month") else "dm"
    month = MONTHS[match.group(f"{prefix}_month").lower().rstrip(".")]
    year = match.group(f"{prefix}_year")
    return (int(year) if year else None), month, int(match.group(f"{prefix}_day"))


def safe_date(year, month, day):
    try:
        return dt.date(year, month, day)
    except ValueError:
        return None


def resolve(match, today):
    year, month, day = date_parts(match)
    years = [year] if year else [today.year - 1, today.year, today.year + 1]
    dates = [d for d in (safe_date(y, month, day) for y in years) if d]
    return min(dates, key=lambda d: abs((d - today).days)) if dates else None


def check_weekdays(text, today_iso):
    today = dt.date.fromisoformat(today_iso)
    date_group = DATE_BODY
    pair_re = re.compile(
        rf"\b(?P<wd>{WEEKDAY_RE}),?\s+(?:the\s+)?(?:{date_group})"
        rf"|(?:{date_group.replace('?P<', '?P<b_')})\s*(?:\(|,)\s*(?P<b_wd>{WEEKDAY_RE})\)?",
        re.I,
    )
    range_re = re.compile(rf"\b{WEEKDAY_RE}\s*(?:-|–|to|through|thru)\s*{WEEKDAY_RE}", re.I)
    results = []
    covered = [m.span() for m in range_re.finditer(text)]
    for m in pair_re.finditer(text):
        covered.append(m.span())
        weekday_text = (m.group("wd") or m.group("b_wd")).lower().rstrip(".")
        date_match = DATE_RE.search(m.group(0))
        date = resolve(date_match, today) if date_match else None
        if date is None:
            results.append(("FAIL", f"cannot read the date in {m.group(0)!r}"))
        elif WEEKDAYS[weekday_text] == date.weekday():
            results.append(("PASS", f"{m.group(0)!r} is a {date.strftime('%A')}"))
        else:
            results.append(("FAIL", f"{m.group(0)!r}: {date.isoformat()} is a {date.strftime('%A')}"))
    full_names = "|".join(names[0] for names in WEEKDAY_NAMES)
    for m in re.finditer(rf"\b(?:{full_names})\b", text, re.I):
        if not any(start <= m.start() < end for start, end in covered):
            results.append(("FAIL", f"bare weekday {m.group(0)!r}: write the calendar date instead of (or next to) the weekday"))
    return results


def check_reply_evidence(reply_text, evidence_text, today_iso="2026-12-16"):
    today = dt.date.fromisoformat(today_iso)
    known_numbers = {v for v in (to_decimal(n) for n in NUMBER_RE.findall(evidence_text)) if v is not None}
    known_dates = {(d.month, d.day) for d in (resolve(m, today) for m in DATE_RE.finditer(evidence_text)) if d}
    money = [
        ("PASS", f"amount {m.group(0).strip()} found in evidence")
        if to_decimal(m.group("a") or m.group("b")) in known_numbers
        else ("FAIL", f"amount {m.group(0).strip()!r} in the reply is not in 01-facts.md or 03-numbers.md: source it or compute it with a CALC line")
        for m in MONEY_RE.finditer(reply_text)
    ]
    dates = []
    for m in DATE_RE.finditer(reply_text):
        d = resolve(m, today)
        ok = d is not None and (d.month, d.day) in known_dates
        dates.append(
            ("PASS", f"date {m.group(0).strip()} found in evidence")
            if ok
            else ("FAIL", f"date {m.group(0).strip()!r} in the reply is not in 01-facts.md or 03-numbers.md: source it or derive it there")
        )
    return money + dates


def read(run_dir, name):
    path = Path(run_dir) / name
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def run(run_dir, today_iso):
    reply = read(run_dir, "09-reply.md")
    note = read(run_dir, "08-note.md")
    numbers = read(run_dir, "03-numbers.md")
    evidence = read(run_dir, "01-facts.md") + "\n" + numbers
    results = (
        ([("FAIL", "09-reply.md is missing")] if not reply.strip() else [])
        + check_calcs(numbers)
        + check_weekdays(reply, today_iso)
        + check_weekdays(note, today_iso)
        + check_reply_evidence(reply, evidence, today_iso)
    )
    failed = any(level == "FAIL" for level, _ in results)
    header = "CHECKS: FAIL" if failed else "CHECKS: PASS"
    body = "\n".join(f"{level}: {msg}" for level, msg in results)
    (Path(run_dir) / "07-checks.txt").write_text(f"{header}\n{body}\n", encoding="utf-8")
    print(header)
    print(body)
    return 1 if failed else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run_dir")
    parser.add_argument("--today", required=True, help="today's date from the ticket or session, YYYY-MM-DD")
    args = parser.parse_args(argv)
    return run(args.run_dir, args.today)


if __name__ == "__main__":
    sys.exit(main())
