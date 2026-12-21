#!/usr/bin/env python3
"""Small date helper for support replies. Dates are YYYY-MM-DD.

  datecalc.py days 2026-11-30 2026-12-19        -> calendar days from first to second date
  datecalc.py add 2026-11-30 30                 -> date N calendar days later (N may be negative)
  datecalc.py add 2026-12-18 10 --business      -> date N business days later (Mon-Fri, no holidays)
  datecalc.py months 2026-12-19 2027-11-30      -> whole calendar months + leftover days between dates

Weekday names are printed so a date can be sanity-checked against the thread.
Public holidays are NOT skipped; say "business days" in the reply, not a promised calendar date,
when the policy counts business days and holidays may fall inside the window.
Money arithmetic is plain multiplication/division: do it with python3 -c and show the formula.
"""
import argparse
import calendar
import sys
from datetime import date, timedelta


def parse(value):
    try:
        return date.fromisoformat(value)
    except ValueError:
        sys.exit(f"error: '{value}' is not a valid date; use YYYY-MM-DD")


def label(d):
    return f"{d.isoformat()} {d.strftime('%a')}"


def add_months(d, n):
    month_index = d.month - 1 + n
    year, month = d.year + month_index // 12, month_index % 12 + 1
    return date(year, month, min(d.day, calendar.monthrange(year, month)[1]))


def add_business(d, n):
    step = 1 if n >= 0 else -1
    remaining = abs(n)
    while remaining:
        d += timedelta(days=step)
        if d.weekday() < 5:
            remaining -= 1
    return d


def full_months(start, end):
    months = 0
    while add_months(start, months + 1) <= end:
        months += 1
    return months, (end - add_months(start, months)).days


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_days = sub.add_parser("days")
    p_days.add_argument("start")
    p_days.add_argument("end")
    p_add = sub.add_parser("add")
    p_add.add_argument("start")
    p_add.add_argument("n", type=int)
    p_add.add_argument("--business", action="store_true")
    p_months = sub.add_parser("months")
    p_months.add_argument("start")
    p_months.add_argument("end")
    args = parser.parse_args()

    if args.cmd == "days":
        start, end = parse(args.start), parse(args.end)
        print(f"{(end - start).days} days ({label(start)} -> {label(end)})")
    elif args.cmd == "add":
        start = parse(args.start)
        result = add_business(start, args.n) if args.business else start + timedelta(days=args.n)
        print(label(result))
    else:
        start, end = parse(args.start), parse(args.end)
        if end < start:
            sys.exit("error: end date is before start date")
        months, days = full_months(start, end)
        print(f"{months} full months + {days} days")


if __name__ == "__main__":
    main()
