# Task 6 ambiguities (not covered by hidden tests)

1. Credits with sub-cent amounts.
   Spec phrase: "All credit amounts in the lists passed to this function are meant to be whole cents." It says what is meant, not what happens if a credit is `Decimal("1.005")`: round it, reject it with `CreditError`, or use it exactly (then `credits_used`/`amount_due` may not have two places). Flag it; pick a default and keep it in one place.

2. `datetime` objects where `date` is expected.
   Spec phrase: parameters typed `date` (`period_start`, `use_from`, `cancelled_on`, `expires`, `on`). A `datetime` is a `date` subclass but compares badly with plain dates (TypeError on ordering, never equal). The spec never says whether to accept (take `.date()`), reject, or let Python raise. Flag it.

3. Type of `parts` in `split_evenly` (and `mode` / non-str mode).
   Spec phrase: "`parts` below 1 raises `BillingError`." Nothing about `2.0`, `True`, or `None`: reject with `TypeError`, `BillingError`, or accept. Flag it.

4. Amount type of charges and credits.
   Spec phrase: `prorate`/`refund_unused`/`tax` say a non-`Decimal` raises `TypeError`, but `Charge.amount`, `Credit.amount` and `split_evenly(total)` carry no such rule. Should a float or int amount inside a `Charge` raise `TypeError`, `BillingError`, or be accepted? Flag it; do not silently copy the TypeError rule or silently accept floats.
