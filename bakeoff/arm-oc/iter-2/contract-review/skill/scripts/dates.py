#!/usr/bin/env python3
"""Date arithmetic for contract deadlines, so cancel-by dates are computed, not guessed.

Usage:
  python3 dates.py term START MONTHS [--notice-days N] [--renewal-months M] [--renewals K]
      Prints the term end date, each renewal end, and the last day to give notice
      "at least N days before the end of the term" for each.
  python3 dates.py add DATE [+/-]N(days|months|years)
  python3 dates.py between DATE1 DATE2

Conventions (state them in the report): a term that starts on START and runs MONTHS months
ends the day before the same calendar day MONTHS later (Mar 1 2027 + 12 months -> ends Feb 29/28 2028).
"At least N days before the end" is read as: notice must arrive on or before END minus N days.
If the contract counts differently (business days, receipt vs sending, "prior to the anniversary"),
recompute with its rule and state the resulting date flatly. Give two dates only when the text
genuinely supports two readings, and then say which words create the doubt.
"""
import sys
from datetime import date, timedelta
import calendar

def parse(s):
    y, m, d = (int(x) for x in s.split("-"))
    return date(y, m, d)

def add_months(d, n):
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))

def term_end(start, months):
    nxt = add_months(start, months)
    if nxt.day < start.day:
        return nxt
    return nxt - timedelta(days=1)

def term(start, months, notice=None, renewal=None, renewals=2):
    end = term_end(start, months)
    rows = [("initial term", start, end)]
    s = end + timedelta(days=1)
    for k in range(renewals if renewal else 0):
        e = term_end(s, renewal)
        rows.append((f"renewal {k+1}", s, e))
        s = e + timedelta(days=1)
    for name, a, b in rows:
        line = f"{name}: {a.isoformat()} ({a:%a}) to {b.isoformat()} ({b:%a})"
        if notice is not None:
            nb = b - timedelta(days=notice)
            line += f"; notice due on or before {nb.isoformat()} ({nb:%a}) [{notice} days before {b.isoformat()}]"
            if nb.weekday() >= 5:
                line += " - falls on a weekend: send it by the Friday before"
        print(line)

def main(a):
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if a[0] == "term":
        start, months = parse(a[1]), int(a[2])
        opts = dict(zip(a[3::2], a[4::2]))
        term(start, months,
             int(opts["--notice-days"]) if "--notice-days" in opts else None,
             int(opts["--renewal-months"]) if "--renewal-months" in opts else None,
             int(opts.get("--renewals", 2)))
    elif a[0] == "add":
        d, spec = parse(a[1]), a[2]
        sign = -1 if spec.startswith("-") else 1
        spec = spec.lstrip("+-")
        num = int("".join(c for c in spec if c.isdigit()))
        unit = "".join(c for c in spec if c.isalpha())
        if unit.startswith("day"):
            r = d + timedelta(days=sign * num)
        elif unit.startswith("month"):
            r = add_months(d, sign * num)
        elif unit.startswith("year"):
            r = add_months(d, sign * 12 * num)
        else:
            sys.exit("unit must be days, months or years")
        print(f"{r.isoformat()} ({r:%a})")
    elif a[0] == "between":
        d1, d2 = parse(a[1]), parse(a[2])
        print(f"{(d2 - d1).days} days")
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main(sys.argv[1:])
