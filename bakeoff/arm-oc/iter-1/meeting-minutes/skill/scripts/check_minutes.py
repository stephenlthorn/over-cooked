#!/usr/bin/env python3
"""Mechanical check of a minutes file written from assets/minutes-template.md.

Usage: python3 check_minutes.py minutes.md transcript.txt

Checks: required sections; every decision/action/deferred/open-question row cites a timestamp; every
cited timestamp exists in the transcript; every action has an Owner and a Due cell; weekday names match
their dates; no due date before the meeting date; no em dashes. Exit 0 = clean, 1 = problems listed.
It cannot judge content. Passing it is necessary, not sufficient.
"""
import re
import sys
from datetime import date

sys.path.insert(0, __import__("os").path.dirname(__file__))
from calendar_anchor import parse_date  # noqa: E402

REQUIRED = ["Decisions", "Changed during the meeting", "Action items", "Deferred", "Open questions", "Needs confirmation"]
TS_RE = re.compile(r"\b(\d{1,2}:\d{2}(?::\d{2})?)\b")
WEEKDAYS = {"mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6}
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], start=1)}
DATE_WITH_DAY = re.compile(
    r"\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s+(?:(\d{1,2})\s+([a-z]{3})[a-z]*\.?|([a-z]{3})[a-z]*\.?\s+(\d{1,2}))(?:,?\s+(20\d\d))?", re.I)
ISO_WITH_DAY = re.compile(r"\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s+(20\d\d)-(\d{2})-(\d{2})", re.I)


def norm_ts(t):
    parts = [int(p) for p in t.split(":")]
    if len(parts) == 2:
        parts = [0] + parts
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        h = re.match(r"^#{2,3}\s+(.*)$", line)
        if h:
            cur = h.group(1).strip()
            out[cur] = []
            continue
        if cur:
            out[cur].append(line)
    return out


def table_rows(lines):
    rows = [l for l in lines if l.strip().startswith("|")]
    if len(rows) < 2:
        return [], []
    header = [c.strip().lower() for c in rows[0].strip().strip("|").split("|")]
    body = []
    for r in rows[1:]:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in cells):
            continue
        body.append(cells)
    return header, body


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    minutes = open(argv[1], encoding="utf-8").read()
    transcript = open(argv[2], encoding="utf-8", errors="replace").read()
    problems = []

    meeting_day = parse_date("\n".join(transcript.splitlines()[:8]))
    transcript_ts = sorted({norm_ts(t) for t in TS_RE.findall(transcript)})

    if "\u2014" in minutes:
        problems.append("Em dash found. Use a plain hyphen.")

    secs = sections(minutes)
    for name in REQUIRED:
        if not any(k.lower().startswith(name.lower()) for k in secs):
            problems.append(f"Missing section: '## {name}' (write 'None.' under it if empty).")

    def sec(name):
        for k, v in secs.items():
            if k.lower().startswith(name.lower()):
                return v
        return []

    for name in ["Decisions", "Changed during the meeting", "Action items", "Deferred", "Open questions"]:
        header, body = table_rows(sec(name))
        for cells in body:
            row = " | ".join(cells)
            if not TS_RE.search(row):
                problems.append(f"[{name}] row cites no timestamp: {row[:110]}")
            if name == "Action items" and header:
                for col in ("owner", "due"):
                    idx = next((i for i, h in enumerate(header) if h.startswith(col)), None)
                    if idx is None:
                        problems.append(f"[Action items] table has no '{col}' column.")
                    elif idx >= len(cells) or not cells[idx].strip():
                        problems.append(f"[Action items] empty {col} (write UNASSIGNED / none stated): {row[:110]}")

    if transcript_ts:
        for t in sorted(set(TS_RE.findall(minutes)), key=norm_ts):
            s = norm_ts(t)
            if s > transcript_ts[-1] + 60:
                problems.append(f"Cited timestamp {t} is after the end of the transcript.")
            elif not any(abs(s - x) <= 2 for x in transcript_ts) and not any(abs(s - x) <= 59 for x in transcript_ts):
                problems.append(f"Cited timestamp {t} not found in transcript (nearest line is more than a minute away).")

    for m in DATE_WITH_DAY.finditer(minutes):
        wd = WEEKDAYS[m.group(1).lower()[:3]]
        day = m.group(2) or m.group(5)
        mon = (m.group(3) or m.group(4) or "").lower()[:3]
        if mon not in MONTHS:
            continue
        year = int(m.group(6)) if m.group(6) else (meeting_day.year if meeting_day else None)
        if year is None:
            continue
        try:
            d = date(year, MONTHS[mon], int(day))
        except ValueError:
            problems.append(f"Impossible date: '{m.group(0)}'")
            continue
        if d.weekday() != wd:
            problems.append(f"Weekday mismatch: '{m.group(0)}' is actually a {d.strftime('%A')}.")
    for m in ISO_WITH_DAY.finditer(minutes):
        d = date(int(m.group(2)), int(m.group(3)), int(m.group(4)))
        if d.weekday() != WEEKDAYS[m.group(1).lower()[:3]]:
            problems.append(f"Weekday mismatch: '{m.group(0)}' is actually a {d.strftime('%A')}.")

    if meeting_day:
        header, body = table_rows(sec("Action items"))
        idx = next((i for i, h in enumerate(header) if h.startswith("due")), None)
        if idx is not None:
            for cells in body:
                if idx < len(cells):
                    d = parse_date(cells[idx])
                    if d and d < meeting_day:
                        problems.append(f"Due date before the meeting date: {cells[idx]}")

    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  - " + p)
        return 1
    print("check_minutes: clean (structure, evidence timestamps, dates). Content still needs the verification pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
