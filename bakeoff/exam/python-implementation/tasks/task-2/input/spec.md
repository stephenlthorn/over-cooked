# Expanding recurring bookings into concrete times

Owner: Scheduling team. Status: ready to build.

Rooms and classes are booked with a recurrence rule. The calendar view asks "which occurrences fall inside this window?" and we need a single function that answers it. It goes in `recurrence.py`:

```python
from datetime import datetime

def expand(rule: dict, window_start: datetime, window_end: datetime) -> list[datetime]: ...
```

## The rule

A rule is a dict:

| key | required | meaning |
|---|---|---|
| `tz` | yes | IANA zone name, e.g. `"America/New_York"` |
| `start` | yes | first occurrence as local wall-clock time, `"YYYY-MM-DDTHH:MM"` |
| `freq` | yes | `"daily"`, `"weekly"` or `"monthly"` |
| `interval` | no, default 1 | repeat every `interval` days / weeks / months |
| `byweekday` | weekly only | list of `"MO" "TU" "WE" "TH" "FR" "SA" "SU"`, any order |
| `count` | no | total number of occurrences in the series |
| `until` | no | last local date of the series, `"YYYY-MM-DD"` |
| `exdates` | no | list of local wall-clock times `"YYYY-MM-DDTHH:MM"` to skip |

Bookings are about the local clock on the wall of the room: a 09:30 class is at 09:30 local time every time it happens, whatever the UTC offset is that day.

Daily rules repeat every `interval` days from `start`. Monthly rules repeat on the day-of-month of `start` every `interval` months; in a month that doesn't have that day (the 31st in April, the 30th in February) there is no occurrence that month, and the next one is still `interval` months on from the skipped month, not from the last real occurrence.

For weekly rules, weeks start on Monday. The week containing `start` is the first week of the series, and the series uses every `interval`-th week counted from that first week. In each such week there is an occurrence on each listed weekday at the start time of day. Days of the first week that fall before `start` are not occurrences, and `start` itself is an occurrence only if its weekday is listed. If `byweekday` is omitted, a weekly rule repeats on the weekday of `start`.

## Clock changes

Two wall-clock situations need a decision and the decision is product-approved:

- If the local time does not exist on a given day because the clocks jump forward, the occurrence happens at the moment of the jump, which is the first local time that does exist after the gap (03:00 in New York on the spring-forward day, for anything scheduled from 02:00 up to 02:59).
- If the local time happens twice because the clocks go back, the occurrence is the second of the two, after the clocks have gone back.

## Ending the series

`count` and `until` are mutually exclusive; a rule with both is a `ValueError`. Without either, the series is unbounded and you only generate what the window needs.

`count` is the number of occurrences in the whole series counted from `start`, not the number returned for the window. `until` is inclusive: every occurrence whose scheduled local date is on or before `until` is part of the series.

An exdate removes the occurrence scheduled for exactly that local wall-clock time (compare against the scheduled time, before any clock-change adjustment). Removed occurrences still use up their place in `count`: a 3-occurrence series with one exdate yields 2 times, not 3.

## The window

`window_start` and `window_end` must be timezone-aware datetimes (any zone); a naive datetime for either is a `ValueError`. An occurrence is returned when `window_start <= occurrence < window_end`, comparing actual instants. If `window_end` is not after `window_start`, return an empty list.

## Output

A list of timezone-aware datetimes in ascending order, in the rule's zone. Nothing is returned for occurrences outside the window or removed by exdates.

## Validation

Raise `ValueError` for: an unknown `tz` (including what `zoneinfo` itself would reject), an unknown `freq`, a malformed `start`, `until` or exdate string, an `interval` or `count` that is not a positive `int` (`bool` does not count as an int here), both `count` and `until`, a missing or empty `byweekday` on a weekly rule, an unknown weekday code, and `byweekday` on a non-weekly rule.

Use the standard library only (`zoneinfo`, `datetime`). Results must not depend on the machine's local time zone.

## Example

`{"tz": "America/New_York", "start": "2026-01-05T09:00", "freq": "daily", "count": 3}` with a window covering January 2026 gives 09:00 New York time on 5, 6 and 7 January (14:00 UTC each day).
