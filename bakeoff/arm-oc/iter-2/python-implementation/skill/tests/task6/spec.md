# Task 6: subscription billing helpers

Put everything in `billing.py` (Python 3.11, standard library only). There is no stub: define every type listed below yourself, inside `billing.py` (do not import them from anywhere else). Expose exactly these names.

```python
class BillingError(ValueError): ...
class PeriodError(BillingError): ...
class CreditError(BillingError): ...

@dataclass(frozen=True)
class Charge:   description: str; amount: Decimal
@dataclass(frozen=True)
class Credit:   id: str; amount: Decimal; expires: date | None
@dataclass(frozen=True)
class Settlement:
    charges_total: Decimal
    credits_used: tuple[tuple[str, Decimal], ...]
    amount_due: Decimal
    remaining: tuple[Credit, ...]

def prorate(amount: Decimal, period_start: date, period_end: date, use_from: date, use_to: date) -> Decimal: ...
def refund_unused(amount: Decimal, period_start: date, period_end: date, cancelled_on: date) -> Decimal: ...
def apply_credits(charges: list[Charge], credits: list[Credit], on: date) -> Settlement: ...
def split_evenly(total: Decimal, parts: int) -> tuple[Decimal, ...]: ...
def tax(charges: list[Charge], rate: Decimal, mode: str = "per_line") -> Decimal: ...
```

## Shared conventions

Every money value that these functions return is a `Decimal` with exactly two decimal places. Every exception raised by this module that is a `BillingError` (or a subclass) has a message that starts with `billing: ` (lower case, one space after the colon); what follows is free text. A billing period runs from `period_start` up to but not including `period_end`, so its length in days is `(period_end - period_start).days`. Unless a function says otherwise, rounding to cents is half-up: a tie moves away from zero, so 0.125 becomes 0.13 and -0.125 becomes -0.13. Nothing the caller passes in may be modified.

## prorate

`prorate` returns the part of `amount` that belongs to the days from `use_from` to `use_to`, which are both inclusive (a one-day usage has `use_from == use_to`). The usage range is clipped to the billing period first; days outside the period do not count. The result is `amount * used_days / period_days`, computed exactly and rounded once to cents. A usage range that does not overlap the period at all is not an error and gives `Decimal("0.00")`. `amount` may be negative or zero (a credit note is prorated like a charge). Errors: `amount` that is not a `Decimal` (an `int` included) raises `TypeError`, and this check happens before anything else. After that, `period_end <= period_start` raises `PeriodError`, and so does `use_to < use_from`.

## refund_unused

When a customer cancels, service lasts through the end of `cancelled_on` (that day itself counts as used). Every later day of the period is unused. `refund_unused` returns `amount * unused_days / period_days` rounded to cents toward zero (truncated), never up, so that the business never refunds more than the exact share. If `cancelled_on` is before the period starts, all days are unused; if it is on or after the last day of the period, no day is. Notes: a refund that comes out below 0.50 after truncation is returned as `0.00` instead, because small refunds are not paid out; a refund of exactly 0.50 is paid. Checks happen in this order: `TypeError` for a non-`Decimal` amount, then `PeriodError` for a bad period (same rule as `prorate`), then `BillingError` (the plain class) if `amount` is zero or negative.

## apply_credits

`apply_credits` settles `charges` against prepaid `credits` as of the date `on`. Each charge amount is first rounded to cents (half-up) and these rounded amounts are summed into `charges_total`; negative charges (adjustments) are allowed and reduce the total. Credits are not applied line by line but against the total. If the total is zero or negative, no credit is used and `amount_due` equals the total (it may be negative).

A credit is expired when `expires` is not `None` and is strictly before `on`; a credit that expires on `on` itself can still be used. Expired credits are ignored and are left out of `remaining`. Usable credits are consumed in order of expiry date, soonest first, credits with `expires=None` last; credits with the same expiry date are consumed in the order they appear in the input list. Each credit gives `min(its amount, still due)`. `credits_used` lists `(credit id, amount taken)` pairs in the order of consumption, and only credits that actually gave something appear in it. `remaining` is a tuple of `Credit` objects that still have a balance (with the reduced amount, same id and expiry), in their original input order, not consumption order; credits that were drained to zero are left out. `amount_due` is the total minus everything used and never goes below zero because of credits.

Validation covers every credit, expired ones included, and happens before any settling: a credit whose amount is zero or negative raises `CreditError`, and so does a repeated `id`; ids are compared exactly, so `"A"` and `"a"` are different ids. Empty `charges` give a total of 0.00 and an empty `credits_used`. Descriptions are never validated (an empty string is fine). All credit amounts in the lists passed to this function are meant to be whole cents.

## split_evenly

`split_evenly(total, parts)` divides an amount into `parts` shares that add up exactly to `total`. Work in whole cents: every share gets the same base number of cents, and the leftover cents go one each to the earliest shares, so 0.10 split three ways is `(0.04, 0.03, 0.03)`. For a negative total the same happens with the magnitudes, so -0.10 three ways is `(-0.04, -0.03, -0.03)`. The result is a tuple of `Decimal`s with two places. `parts` below 1 raises `BillingError`. A `total` that has more than two decimal places (for example `Decimal("1.005")`) raises `BillingError` rather than being rounded; `Decimal("1.50")` and `Decimal("1.5")` are both fine.

## tax

`tax(charges, rate, mode)` returns the tax on a list of charges. First each charge amount is rounded to cents half-up, in both modes. With `mode="per_line"` the tax of each charge (`rounded amount * rate`) is rounded half-up on its own and the rounded taxes are summed. With `mode="per_total"` the rounded amounts are summed first and the tax is `total * rate` rounded once. Any other `mode` (the comparison is case-sensitive, so `"Per_Line"` is wrong) raises `BillingError`. A negative `rate` raises `BillingError`; a rate of zero is fine and so is a rate above 1. `rate` that is not a `Decimal` raises `TypeError`. An empty list gives `0.00`.

## Examples

```python
D = Decimal
prorate(D("30.00"), date(2024, 2, 1), date(2024, 3, 1), date(2024, 2, 10), date(2024, 2, 19))   # 10 of 29 days -> Decimal("10.34")
refund_unused(D("29.00"), date(2024, 2, 1), date(2024, 3, 1), date(2024, 2, 10))              # 19 unused days -> Decimal("19.00")
refund_unused(D("0.40"), date(2024, 2, 1), date(2024, 3, 1), date(2024, 1, 15))               # Decimal("0.40") (nothing was used)
apply_credits([Charge("pro", D("10.00"))], [Credit("a", D("4.00"), None), Credit("b", D("3.00"), date(2024, 5, 1))], date(2024, 5, 1))
# credits_used == (("b", D("3.00")), ("a", D("4.00"))), amount_due == D("3.00"), remaining == ()
```
