Done. `expand(rule, window_start, window_end)` is in `recurrence.py`, with 172 `unittest` tests in `test_recurrence.py`. They all pass with `python3.11 -m unittest`, and the delivery check passed every item. It uses only the standard library (`zoneinfo`, `datetime`), and results don't depend on the machine's time zone.

**Files**
- `recurrence.py` - the module.
- `test_recurrence.py` - the tests. Each spec rule and each decision below has its own named test, and the spec's example is one of them. They cover daylight-saving changes in New York, London and Lord Howe (which shifts by 30 minutes).
- `NOTES.md` - the decisions below and how to switch each one.
- `LEDGER.md` - every rule I took from the spec, numbered, with the spec wording.

**Ambiguities and contradictions**

1. **Weekly rule with no `byweekday` (a contradiction).** The weekly section says an omitted `byweekday` means "repeats on the weekday of start". The validation section says a "missing or empty byweekday on a weekly rule" is a `ValueError`.
   - **What I did:** a missing `byweekday` repeats on the start's weekday. An empty list `[]` still raises.
   - **Example:** `{"tz": "UTC", "start": "2026-01-07T10:00", "freq": "weekly", "count": 2}` returns Wednesday 7 and Wednesday 14 January instead of raising.
   - **To switch:** set `MISSING_BYWEEKDAY_DEFAULTS_TO_START = False`.

2. **Empty window vs. invalid input.** The spec says an empty window (end not after start) returns `[]`. It also lists `ValueError` cases, but doesn't say which check comes first.
   - **What I did:** the rule and both window datetimes are validated first.
   - **Example:** an unknown `freq` with `window_end == window_start` raises `ValueError` instead of returning `[]`.
   - **To switch:** move the empty-window `return []` to the top of `expand`.

**Changed after the independent review**
- **Repeated weekday codes:** I dropped this as an ambiguity. "An occurrence on each listed weekday" already settles it, so `["MO", "MO"]` gives one Monday occurrence. The behaviour is unchanged.
- **Year-9999 hang:** an unbounded monthly rule with a window in year 9999 used to loop forever. The series now stops at the last date Python can represent, and there's a test for it.
- **30-minute DST tests:** I added tests for the skipped and repeated hours in a zone that shifts by 30 minutes.
