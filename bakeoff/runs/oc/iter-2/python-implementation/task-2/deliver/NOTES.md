# recurrence.py - notes

Run the tests from this folder: `python3.11 -m unittest`

## Ambiguities

- **A1 - Weekly rule without `byweekday` (a contradiction).** The weekly section says "If byweekday is omitted, a weekly rule repeats on the weekday of start", but the validation list says a "missing or empty byweekday on a weekly rule" is a `ValueError`. Chosen: a missing `byweekday` repeats on the start's weekday; an empty list `[]` still raises. Effect: `{"tz": "UTC", "start": "2026-01-07T10:00", "freq": "weekly", "count": 2}` returns Wed 7 and Wed 14 January instead of raising. To switch: set `MISSING_BYWEEKDAY_DEFAULTS_TO_START = False` in recurrence.py.
- **A2 - An empty window together with an invalid rule or a naive window.** The spec says an empty window returns `[]` and also lists `ValueError` cases, without saying which comes first. Chosen: the rule and both window datetimes are validated first, so an unknown `freq` with `window_end == window_start` raises `ValueError`. To switch: move the `if not window_end > window_start: return []` line to the top of `expand`.

## Changed after the independent audit

- Repeated weekday codes (e.g. `["MO", "MO"]`) are no longer listed as an ambiguity: "an occurrence on each listed weekday" already means one per weekday. Behaviour unchanged (one occurrence).
- An unbounded monthly rule with a window in year 9999 used to loop forever; the series now stops when dates run past `datetime.max` (test added).
- Added tests for a 30-minute DST zone (Australia/Lord_Howe) gap and fold.
