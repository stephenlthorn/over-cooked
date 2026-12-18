# Invoicing a billing period with mid-period plan changes

Owner: Billing platform team. Status: ready to build.

Customers can change plan or seat count at any point during a billing period. At the end of the period we build one invoice that charges each stretch of days at the price that applied to it. This spec covers only that calculation. It lives in `proration.py`:

```python
from datetime import date
from decimal import Decimal

def build_invoice(
    period_start: date,
    period_end: date,
    segments: list[dict],
    prices: dict[str, str],
    tax_rate: Decimal = Decimal("0"),
    credit: Decimal = Decimal("0"),
) -> dict: ...
```

## The period and the price list

A billing period starts on `period_start` and runs up to, but not including, `period_end`. The period's length `period_days` is `(period_end - period_start).days`; periods are usually a calendar month but can be any length. A `period_end` that is not after `period_start` is a `ValueError`.

`prices` maps a plan name to that plan's price per seat for a whole period, written as a decimal string such as `"29.99"`. Some internal plans are free (`"0.00"`). All money arithmetic must be done with `Decimal`; money must never pass through `float`.

## Segments

Each segment is a dict `{"plan": str, "start": date, "quantity": int}` and means "from `start` onward the customer is on `plan` with `quantity` seats". A segment stays in effect until the next segment starts or the period ends, whichever comes first. The list comes from an event log and is not sorted.

The quantity is a seat count and must be a positive `int`. `True` and `False` are not seat counts.

When two segments share the same `start`, the one that appears later in the list wins and the earlier one is discarded entirely (the customer corrected a change on the same day).

Segments can start before the period. Billing then begins on `period_start` with the plan that was in effect on that day, which is the segment with the latest `start` on or before `period_start`. A segment that starts on or after `period_end` changes nothing on this invoice. If the earliest segment starts after `period_start`, the customer had no subscription for the days before it and those days are not billed. An empty segment list gives an invoice with no lines and all totals zero.

Every segment in the list is validated, even one that turns out not to affect this invoice. A plan that is missing from `prices` raises `ValueError`, and the message must include the plan name. A bad quantity also raises `ValueError`.

Customers who pause keep their subscription; the event log records a pause as a segment with `quantity` 0, which bills nothing for the days it covers.

## Lines and rounding

Once the segments are ordered and same-day corrections resolved, each stretch of days between consecutive changes becomes an invoice line. Adjacent stretches with the same plan and the same quantity are billed as a single line covering both stretches (a no-op change must not alter the bill).

A line's amount is `price * quantity * days / period_days`, rounded to whole cents with halves rounded up (2.345 becomes 2.35). Each line is rounded on its own, and the subtotal is the sum of the rounded line amounts. A line whose rounded amount is 0.00 is left off the invoice altogether; that covers free plans and very short stretches on cheap plans.

## Credit and tax

`credit` is the customer's credit balance, a non-negative `Decimal`; a negative credit is a `ValueError`. Credit is used before tax: `credit_applied` is the smaller of `credit` and the subtotal. Tax is `(subtotal - credit_applied) * tax_rate`, rounded once to whole cents with halves rounded up. The total is `subtotal - credit_applied + tax`.

## Return value

A dict with these keys:

- `"lines"`: a list of dicts in date order, each with `"plan"`, `"start"` (date), `"end"` (date, exclusive), `"days"` (int), `"quantity"` (int) and `"amount"` (Decimal).
- `"subtotal"`, `"credit_applied"`, `"tax"`, `"total"`: `Decimal`.

All money values are quantized to two decimal places.

## Example

Period 2026-04-01 to 2026-05-01 (30 days), prices `{"team": "30.00", "pro": "60.00"}`, segments team x2 from 2026-04-01 and pro x1 from 2026-04-11, no tax, no credit. Lines: team, 04-01 to 04-11, 10 days, 2 seats, 20.00; pro, 04-11 to 05-01, 20 days, 1 seat, 40.00. Subtotal and total 60.00.
