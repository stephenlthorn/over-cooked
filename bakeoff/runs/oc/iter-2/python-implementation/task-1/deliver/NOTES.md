# proration.py - notes

Run the tests from this folder: `python3.11 -m unittest`

## Ambiguities

- **A1 - Is quantity 0 allowed?** The spec says quantity "must be a positive int" but also that a pause is recorded "as a segment with quantity 0". Chosen: 0 is accepted as a pause and bills nothing; only negative (and non-int / bool) quantities raise `ValueError`. Effect: `{"plan": "team", "start": ..., "quantity": 0}` gives no line for its days instead of raising. To switch: set `MIN_QUANTITY = 1` in proration.py.
- **A2 - Credit with more than two decimals.** The spec does not say whether the raw or the cent-rounded credit is used in tax and total. Chosen: `credit_applied` is rounded to cents first (half up, the same mode the spec gives for lines and tax), then used for tax and total, so `total == subtotal - credit_applied + tax` always holds. Effect: subtotal 60.00, credit `Decimal("10.005")`, tax_rate 0.1 gives credit_applied 10.01, tax 5.00, total 54.99 (the raw-credit reading would give 55.00). To switch: in `_applied_credit`, return `min(credit, subtotal)` unrounded and quantize `credit_applied` only in the returned dict.

## Changed after the independent audit

- Removed an explicit `TypeError` for float `credit` / `tax_rate` and its ambiguity entry: the spec types these as `Decimal` and lists no such error, so it was unrequested behaviour.
- Added a test that a pre-period segment merges with a same-plan, same-quantity change inside the period.
