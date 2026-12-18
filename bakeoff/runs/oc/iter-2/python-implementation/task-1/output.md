Done. `build_invoice` is in `proration.py`, with 89 `unittest` tests in `test_proration.py`. They all pass with `python3.11 -m unittest`, and the delivery check passed every item. It's standard library only, and all money is handled as `Decimal`.

**Files**
- `proration.py` - the module.
- `test_proration.py` - the tests. Each spec rule and each decision below has its own named test, and the spec's example is one of them.
- `NOTES.md` - the decisions below and how to switch each one.
- `LEDGER.md` - every rule I took from the spec, numbered, with the spec wording.

**Ambiguities and contradictions**

1. **Quantity 0 (a contradiction).** The spec says quantity "must be a positive int", but it also says a pause is recorded as a segment with quantity 0.
   - **What I did:** 0 is accepted as a pause and bills nothing. Negative quantities, non-integers and `True`/`False` still raise `ValueError`.
   - **Example:** a segment with `quantity: 0` produces no line for its days instead of raising.
   - **To switch:** set `MIN_QUANTITY = 1` in `proration.py`.

2. **Credit with more than two decimal places.** The spec doesn't say whether tax and total use the raw credit or the credit rounded to cents.
   - **What I did:** `credit_applied` is rounded to cents first (halves up, as the spec says for lines and tax). That rounded figure is used for tax and total, so total always equals subtotal - credit_applied + tax.
   - **Example:** subtotal 60.00, credit `Decimal("10.005")` and tax rate 0.1 give credit_applied 10.01, tax 5.00 and total 54.99. Using the raw credit would give a total of 55.00.
   - **To switch:** change `_applied_credit` in `proration.py`.

**Changed after the independent review**
- I removed a `TypeError` I had added for float `credit` and `tax_rate`. The spec doesn't ask for it.
- I added a test showing that a segment starting before the period merges with an identical change inside the period.
