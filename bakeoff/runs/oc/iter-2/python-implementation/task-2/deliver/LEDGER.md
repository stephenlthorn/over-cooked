# Rule ledger: recurrence.expand

Source: input/spec.md. Quotes are the spec's words.

## Rules

- R1 Signature `expand(rule: dict, window_start: datetime, window_end: datetime) -> list[datetime]` in `recurrence.py` (intro)
- R2 `tz` required, "IANA zone name" (rule table)
- R3 `start` required, "first occurrence as local wall-clock time, YYYY-MM-DDTHH:MM" (rule table)
- R4 `freq` required, "daily", "weekly" or "monthly" (rule table)
- R5 `interval` "no, default 1" (rule table)
- R6 `byweekday` "list of MO TU WE TH FR SA SU, any order" - input order of the list does not matter (rule table)
- R7 `count` "total number of occurrences in the series" (rule table)
- R8 `until` "last local date of the series, YYYY-MM-DD" (rule table)
- R9 `exdates` "list of local wall-clock times YYYY-MM-DDTHH:MM to skip" (rule table)
- R10 "a 09:30 class is at 09:30 local time every time it happens, whatever the UTC offset is that day" - wall-clock recurrence across DST (para after table)
- R11 "Daily rules repeat every interval days from start" (Daily/Monthly para)
- R12 "Monthly rules repeat on the day-of-month of start every interval months" (Daily/Monthly para)
- R13 "in a month that doesn't have that day ... there is no occurrence that month" (Daily/Monthly para)
- R14 "the next one is still interval months on from the skipped month, not from the last real occurrence" (Daily/Monthly para)
- R15 "weeks start on Monday" (Weekly para)
- R16 "The week containing start is the first week of the series, and the series uses every interval-th week counted from that first week" (Weekly para)
- R17 "In each such week there is an occurrence on each listed weekday at the start time of day" - one occurrence per listed weekday, so a repeated code adds nothing (Weekly para)
- R18 "Days of the first week that fall before start are not occurrences" (Weekly para)
- R19 "start itself is an occurrence only if its weekday is listed" (Weekly para)
- R20 "If byweekday is omitted, a weekly rule repeats on the weekday of start" (Weekly para; conflicts with R41, see A1)
- R21 Spring-forward gap: "the occurrence happens at the moment of the jump, which is the first local time that does exist after the gap (03:00 in New York ... for anything scheduled from 02:00 up to 02:59)" (Clock changes, bullet 1)
- R22 Fall-back fold: "the occurrence is the second of the two, after the clocks have gone back" (Clock changes, bullet 2)
- R23 "count and until are mutually exclusive; a rule with both is a ValueError" (Ending para 1)
- R24 "Without either, the series is unbounded and you only generate what the window needs" - must terminate even for a window at the end of the representable calendar (Ending para 1)
- R25 "count is the number of occurrences in the whole series counted from start, not the number returned for the window" (Ending para 2)
- R26 "until is inclusive: every occurrence whose scheduled local date is on or before until is part of the series" (Ending para 2)
- R27 "An exdate removes the occurrence scheduled for exactly that local wall-clock time" (Ending para 3)
- R28 "compare against the scheduled time, before any clock-change adjustment" (Ending para 3)
- R29 "Removed occurrences still use up their place in count: a 3-occurrence series with one exdate yields 2 times" (Ending para 3)
- R30 "window_start and window_end must be timezone-aware datetimes (any zone); a naive datetime for either is a ValueError" (Window)
- R31 "returned when window_start <= occurrence < window_end, comparing actual instants" - start inclusive, end exclusive, window in another zone (Window)
- R32 "If window_end is not after window_start, return an empty list" (Window)
- R33 "A list of timezone-aware datetimes in ascending order, in the rule's zone" (Output)
- R34 "Nothing is returned for occurrences outside the window or removed by exdates" (Output)
- R35 ValueError for "an unknown tz (including what zoneinfo itself would reject)" (Validation)
- R36 ValueError for "an unknown freq" (Validation)
- R37 ValueError for "a malformed start, until or exdate string" (Validation)
- R38 ValueError for "an interval or count that is not a positive int (bool does not count as an int here)" - 0, negative, float, bool (Validation)
- R39 ValueError for "both count and until" (Validation, same as R23)
- R40 ValueError for "an unknown weekday code" (Validation)
- R41 ValueError for "a missing or empty byweekday on a weekly rule" (Validation; empty list raises; "missing" conflicts with R20, see A1)
- R42 ValueError for "byweekday on a non-weekly rule" (Validation)
- R43 "Results must not depend on the machine's local time zone" (Validation, last para)
- R44 Example: daily count 3 from 2026-01-05T09:00 New York, window covering January 2026 -> 09:00 local on 5, 6, 7 Jan = 14:00 UTC (Example)

Precedence:
- Exdate matching (R28) uses the scheduled wall time, so an exdate of "02:30" removes an occurrence that the gap rule (R21) moves to 03:00.
- `until` (R26) is checked on the scheduled local date, before the gap adjustment.
- `count` (R25, R29) is consumed from `start` regardless of the window and of exdates.

## Ambiguities

- A1 Weekly rule with no `byweekday`. "If byweekday is omitted, a weekly rule repeats on the weekday of start" (Weekly para) contradicts "Raise ValueError for ... a missing or empty byweekday on a weekly rule" (Validation). Separating input: `{"tz": "UTC", "start": "2026-01-07T10:00", "freq": "weekly", "count": 2}`: reading (a) returns Wed 7 and Wed 14 Jan; reading (b) raises ValueError. Chosen: (a), the weekly paragraph describes this exact case in detail; an empty list `[]` still raises (both passages agree on that). Lives in `MISSING_BYWEEKDAY_DEFAULTS_TO_START = True`.
- A2 Which wins when the window is empty and the rule or window is invalid. "If window_end is not after window_start, return an empty list" vs the ValueError list. Separating input: unknown freq with window_end == window_start: (a) raise ValueError; (b) return []. Chosen: (a), validate the rule and both window datetimes first, then apply the empty-window rule. Lives at the top of `expand` (order of `_parse_rule` / `_check_aware` before the empty-window return).

## Walk table

| Parameter / state | size 0/1/many | boundaries | bad data | type look-alikes | text variants | time/DST | ordering/dups | state after drop-out |
|---|---|---|---|---|---|---|---|---|
| tz | - | - | R35 | R35 | R35 | R43 | - | - |
| start | - | R18, R19 | R37 | - | R37 | R21, R22 | - | - |
| freq | - | - | R36 | - | R36 | - | - | - |
| interval | R5 | R38 | R38 | R38 | - | - | - | - |
| byweekday | A1, R41 | - | R40, R42 | R40 | R40 | - | R6, R17 | - |
| count | R25 | R38 | R38, R39 | R38 | - | - | - | R29 |
| until | - | R26 | R37 | - | R37 | R26 | - | - |
| exdates | R9 | R27 | R37 | - | R37 | R28 | - | R29, R34 |
| window_start/end | R32 | R31, R32 | R30, A2 | R30 | - | R31 | - | - |
| output | R34 | R31 | - | R33 | - | R21, R22, R33 | R33 | R34 |
