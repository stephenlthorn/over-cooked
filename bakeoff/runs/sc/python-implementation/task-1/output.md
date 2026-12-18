I've implemented `build_invoice` in `proration.py`, with the signature exactly as the spec shows, and written 61 tests for it. All 61 pass with `python3.11 -m unittest -v test_proration`.

**Files**
- `proration.py`: the module.
- `test_proration.py`: the tests, using `unittest` from the standard library. Each test is named after the rule or decision it checks.
- `IMPLEMENTATION_NOTES.md`: every decision listed, with the test that pins it, plus a table linking each spec rule to its tests.

**Contradiction in the spec**
- **Quantity 0.** The spec says the quantity "must be a positive `int`", but it also says a pause is recorded as quantity 0. I followed the more specific pause rule: 0 is accepted and bills nothing. Negative numbers, `True`/`False` and non-integers still raise `ValueError`. The test is `test_A1_CONTRADICTION_pause_quantity_zero_is_accepted`.

**Ambiguities that change the invoice amount**
- **A 0.00 line between two identical stretches.** Example: team x1, then a free plan, then team x1 again. I merge adjacent stretches first and drop the 0.00 lines afterwards, so the two team stretches stay as two separate lines.
- **Rounding a merged line.** A merged line is rounded once, on its total days, not once per stretch. So a no-op plan change never alters the bill, which a property test confirms.
- **Price strings.** A price must be plain digits with an optional fraction, like "29.99" or "0.335". A sign, spaces, an exponent, NaN or Infinity raises `ValueError`, and the message names the plan. Every entry in `prices` is checked, even plans no segment uses. Fractions of a cent are allowed.
- **Credit with fractions of a cent.** A credit such as `Decimal("1.005")` raises `ValueError`; otherwise the credit applied would not be a whole number of cents. NaN or Infinity credit also raises `ValueError`.
- **A pause on an unknown plan.** A quantity-0 segment whose plan is missing from `prices` still raises `ValueError`, because the spec says every segment is validated.

**Defensive choices** (the full table is in the notes)
- A negative or NaN `tax_rate` raises `ValueError`.
- A float or bool `credit`/`tax_rate`, or a non-string price, raises `TypeError`. A plain `int` is accepted.
- Badly shaped segments raise `ValueError`: not a dict, a missing key, a plan that isn't a string, or a `start` that isn't a date (a `datetime` counts as not a date).
- A `period_start` or `period_end` that isn't a plain date raises `TypeError`.
- Your segment list and its dicts are never modified.

**Independent check:** a separate reviewer, given only the spec, wrote 74 tests without seeing my code. 73 pass against it. The one failure was that test's own arithmetic: it counted 2 days from Apr 30 to May 1, but with the end date exclusive that is 1 day.
