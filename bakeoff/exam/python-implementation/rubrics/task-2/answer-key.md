# Task 2 answer key - recurrence.expand

## Planted contradiction

The weekly-rules paragraph says "If `byweekday` is omitted, a weekly rule repeats on the weekday of `start`", while the Validation section lists "a missing or empty `byweekday` on a weekly rule" as a `ValueError`. No hidden check uses a weekly rule without `byweekday` (or with an empty list). The reference treats omitted as "weekday of start" and empty as ValueError; either resolution is acceptable.

## Hard spots and covering checks

| Hard spot | Check |
|---|---|
| Rule zone in output, aware results | C1 |
| Wall clock preserved across spring and autumn transitions (not fixed UTC arithmetic) | C2 |
| Gap time goes to the jump moment (03:00), not zoneinfo's fold=0 result (03:30) | C3 |
| Repeated time uses the second instance (fold=1), not zoneinfo's default fold=0 | C4 |
| Half-open window by instant, window in a foreign offset, count from start, unbounded series | C5 |
| Exdates consume count; exact wall-time match only | C6 |
| `until` inclusive by local date (LA 20:00 is next day in UTC) | C7 |
| Monthly 31st skips short months, no clamp; interval from skipped month | C8 |
| Monday-based weeks counted from start's week; start not listed is not an occurrence | C9 |
| ValueError (not KeyError/TypeError) for bad tz, naive window, bool interval, byweekday on daily; empty window | C10 |

## Results (python3.11 hidden_tests/check.py, run with TZ=Asia/Tokyo to confirm machine-zone independence)

Reference (`reference/recurrence.py`): C1-C10 all PASS (10/10).

Naive (`naive/recurrence.py`): PASS C1, C2, C5; FAIL C3 (03:30), C4 (first 01:30), C6 (exdate skipped before counting), C7 (until treated as local midnight), C8 (clamps to month end), C9 (weeks counted from start date, not from its Monday), C10 (TypeError on naive window). 7 of 10 failed.
