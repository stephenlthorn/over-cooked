# Task 1 answer key - proration.build_invoice

## Planted contradiction

The Segments section says quantity "must be a positive `int`" and a bad quantity raises `ValueError`, but a later paragraph says "the event log records a pause as a segment with `quantity` 0, which bills nothing". Quantity 0 is both invalid and a documented input. No hidden check uses quantity 0 (C10 uses True and -2, which are invalid under either reading).

## Hard spots and covering checks

| Hard spot | Check |
|---|---|
| Half-up rounding (not Python's default half-even, not float), per line, subtotal = sum of rounded lines | C2 (also feeds C7) |
| Exclusive end, `(end - start).days`, leap February | C3 |
| Unsorted input; same-start tie resolved by list position, later wins | C4 |
| Latest pre-period segment applies on `period_start`; segment at exactly `period_end` ignored; last-day change | C5 |
| Leading gap unbilled while denominator stays full period; empty list | C6 |
| Merge adjacent same plan + quantity (rounded once as one line), only adjacent, after same-day correction | C7 |
| Omit lines that round to 0.00 | C8 |
| Credit before tax, capped at subtotal; tax rounded once half-up | C9 |
| Validate every segment, including ignored/superseded ones; ValueError (not KeyError) with plan name; bool quantity; negative credit | C10 |
| Happy path | C1 |

## Results (python3.11 hidden_tests/check.py)

Reference (`reference/proration.py`): C1-C10 all PASS (10/10).

Naive (`naive/proration.py`): PASS C1, C3, C4, C5, C6; FAIL C2 (5.02 via default half-even quantize), C7 (no merge), C8 (zero lines kept), C9 (tax before credit), C10 (KeyError path never reached for ignored segment, bool accepted). 5 of 10 failed.
