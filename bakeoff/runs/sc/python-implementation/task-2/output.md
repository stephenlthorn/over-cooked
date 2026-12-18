I've implemented `expand(rule, window_start, window_end)` in `recurrence.py`, with the signature exactly as the spec shows, and written 59 tests for it. All 59 pass with `python3.11 -m unittest -v test_recurrence`.

**Files**
- `recurrence.py`: the module.
- `test_recurrence.py`: the tests, using `unittest` from the standard library. Each test is named after the rule or decision it checks.
- `IMPLEMENTATION_NOTES.md`: every decision listed, with the test that pins it, plus a table linking each spec rule to its tests.

**Contradiction in the spec**
- **Weekly rule with no `byweekday`.** The weekly section says an omitted `byweekday` repeats on `start`'s weekday, and the rule table doesn't list it as required. But the Validation section says "a missing or empty `byweekday` on a weekly rule" is a `ValueError`. I followed the weekly section: a missing `byweekday` uses `start`'s weekday, and an empty list raises `ValueError`. If you'd rather a missing one raise too, it's a one-line change in `_weekdays()`, and the test to flip is `test_R12_A1_CONTRADICTION_omitted_byweekday_uses_start_weekday`.

**Ambiguities that change results**
- **Unknown rule keys raise `ValueError`.** A typo like `"untill"` would otherwise quietly make the series unbounded.
- **Time zone names must match exactly.** Python on macOS accepts lowercase names like `"utc"` but Linux rejects them. I only accept exact IANA names, so a rule behaves the same on every machine.
- **`until` before `start`** gives an empty list, not an error.
- **Duplicate weekday codes** (`["MO", "MO"]`) are merged into one, so that day gets one occurrence and uses up one place in `count`.
- **A clock change that skips a whole day** (Samoa on 2011-12-30) moves the occurrence to the first time that exists after the gap (12-31 00:00). For `until`, it still counts as scheduled on its original date.
- **An invalid rule or naive window raises even when the window is empty.** Validation runs before the empty-window shortcut.
- **Readings I treated as settled by the spec:**
  - Skipped months don't use up `count`.
  - Window boundaries are compared as actual instants (UTC), so an occurrence in the repeated hour when clocks go back is placed correctly.
  - In the spring-forward gap, everything from 02:00 to 02:59 New York time becomes 03:00, and an exdate must name the originally scheduled time (02:30, not 03:00).

**Defensive choices** (the full table is in the notes)
- A missing `tz`, `start` or `freq` raises `ValueError`.
- A `None` value for an optional key raises `ValueError`.
- Date strings must be exactly `YYYY-MM-DDTHH:MM` or `YYYY-MM-DD` with ASCII digits.
- `freq` and weekday codes are case-sensitive.
- A window bound that isn't a `datetime`, or a rule that isn't a dict, raises `TypeError`.

Rules with no end skip straight to the window, so a window in the year 2400 returns instantly. A test also confirms that the results don't change with the machine's own time zone.

**Independent check:** a separate reviewer, given only the spec, wrote 93 tests without seeing my code. All 93 pass against it. It reached the same reading of the `byweekday` contradiction independently.
