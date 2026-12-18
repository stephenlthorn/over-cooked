#!/usr/bin/env python3
"""Print a calendar anchored on the meeting date so relative dates resolve without arithmetic slips.

Usage: python3 calendar_anchor.py "<meeting date in any common form>"   e.g. 2026-03-10, "Tuesday March 10 2026", "10 Mar 2026"
       python3 calendar_anchor.py --from-transcript transcript.txt      (reads the date from the first lines)
"""
import re
import sys
from datetime import date, datetime, timedelta

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], start=1)}


def parse_date(text):
    t = text.lower()
    m = re.search(r"(20\d\d)[-/.](\d{1,2})[-/.](\d{1,2})", t)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"([a-z]{3})[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d\d)", t)
    if m and m.group(1) in MONTHS:
        return date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2)))
    m = re.search(r"(\d{1,2})(?:st|nd|rd|th)?\s+([a-z]{3})[a-z]*\.?,?\s+(20\d\d)", t)
    if m and m.group(2) in MONTHS:
        return date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))
    m = re.search(r"(\d{1,2})/(\d{1,2})/(20\d\d)", t)
    if m:
        return date(int(m.group(3)), int(m.group(1)), int(m.group(2)))
    return None


def fmt(d):
    return d.strftime("%a %d %b %Y")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    if argv[1] == "--from-transcript":
        with open(argv[2], encoding="utf-8", errors="replace") as f:
            head = "".join(f.readline() for _ in range(8))
        d = parse_date(head)
        if d is None:
            print("No meeting date found in the first lines. Pass it explicitly. If none is known, do not resolve relative dates: keep them as stated.")
            return 1
    else:
        d = parse_date(" ".join(argv[1:]))
        if d is None:
            print("Could not parse a date from: " + " ".join(argv[1:]))
            return 1

    monday = d - timedelta(days=d.weekday())
    this_fri = monday + timedelta(days=4)
    next_mon = monday + timedelta(days=7)
    next_fri = monday + timedelta(days=11)
    month_end = (date(d.year + (d.month == 12), d.month % 12 + 1, 1) - timedelta(days=1))

    print(f"Meeting date: {fmt(d)}")
    print()
    print("Common phrases (always keep the stated phrase next to the resolved date):")
    print(f"  today ........................ {fmt(d)}")
    print(f"  tomorrow ..................... {fmt(d + timedelta(days=1))}")
    print(f"  end of this week / this Friday {fmt(this_fri)}" + ("  (meeting is on/after Friday: 'this Friday' may mean next week - flag it)" if d.weekday() >= 4 else ""))
    print(f"  next week .................... {fmt(next_mon)} to {fmt(next_fri)}")
    print(f"  end of next week ............. {fmt(next_fri)}")
    print(f"  end of the month ............. {fmt(month_end)}")
    print("  'next <weekday>' is ambiguous (this coming one vs the one after). Resolve it only if the transcript")
    print("  pins it (a stated date, 'not this X but the following one'); otherwise give both readings or keep as stated.")
    print()
    print("Day table (week starts Monday):")
    start = monday - timedelta(days=7)
    for w in range(10):
        days = [start + timedelta(days=7 * w + i) for i in range(7)]
        label = "this week" if days[0] == monday else ("next week" if days[0] == next_mon else "")
        print("  " + "  ".join(x.strftime("%a %d %b") for x in days) + (f"   <- {label}" if label else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
