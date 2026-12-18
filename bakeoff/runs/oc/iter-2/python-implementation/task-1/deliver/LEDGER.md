# Rule ledger: proration.build_invoice

Source: input/spec.md. Quotes are the spec's words.

## Rules

- R1 "period_days is (period_end - period_start).days" (The period, para 1)
- R2 "A period_end that is not after period_start is a ValueError" - equal dates also raise (para 1)
- R3 "runs up to, but not including, period_end" - period_end is exclusive (para 1)
- R4 "prices maps a plan name to that plan's price per seat for a whole period, written as a decimal string" (para 2)
- R5 "All money arithmetic must be done with Decimal; money must never pass through float" (para 2)
- R6 "from start onward the customer is on plan with quantity seats" / "stays in effect until the next segment starts or the period ends, whichever comes first" (Segments para 1)
- R7 "The list comes from an event log and is not sorted" - input order does not decide date order (Segments para 1)
- R8 "quantity ... must be a positive int" - negative quantity and non-int quantity (e.g. 2.0, "2") raise ValueError (Segments para 2; see A1 for 0)
- R9 "True and False are not seat counts" - bool quantity raises ValueError (Segments para 2)
- R10 "When two segments share the same start, the one that appears later in the list wins and the earlier one is discarded entirely" (Segments para 3)
- R11 "Billing then begins on period_start with the plan that was in effect on that day, which is the segment with the latest start on or before period_start" (Segments para 4)
- R12 "A segment that starts on or after period_end changes nothing on this invoice" (Segments para 4)
- R13 "If the earliest segment starts after period_start ... those days are not billed" (Segments para 4)
- R14 "An empty segment list gives an invoice with no lines and all totals zero" (Segments para 4)
- R15 "Every segment in the list is validated, even one that turns out not to affect this invoice" - includes segments on/after period_end, superseded pre-period segments and same-day-discarded segments (Segments para 5)
- R16 "A plan that is missing from prices raises ValueError, and the message must include the plan name" (Segments para 5)
- R17 "A bad quantity also raises ValueError" (Segments para 5)
- R18 "a pause as a segment with quantity 0, which bills nothing for the days it covers" (Segments para 6)
- R19 "each stretch of days between consecutive changes becomes an invoice line" (Lines para 1)
- R20 "Adjacent stretches with the same plan and the same quantity are billed as a single line covering both stretches (a no-op change must not alter the bill)" - amount computed once on the combined days (Lines para 1)
- R21 "amount is price * quantity * days / period_days, rounded to whole cents with halves rounded up (2.345 becomes 2.35)" (Lines para 2)
- R22 "Each line is rounded on its own, and the subtotal is the sum of the rounded line amounts" (Lines para 2)
- R23 "A line whose rounded amount is 0.00 is left off the invoice altogether" - free plans, short cheap stretches, pauses (Lines para 2)
- R24 "credit ... a non-negative Decimal; a negative credit is a ValueError" (Credit para)
- R25 "credit_applied is the smaller of credit and the subtotal" (Credit para)
- R26 "Tax is (subtotal - credit_applied) * tax_rate, rounded once to whole cents with halves rounded up" (Credit para)
- R27 "The total is subtotal - credit_applied + tax" (Credit para)
- R28 "lines: a list of dicts in date order, each with plan, start (date), end (date, exclusive), days (int), quantity (int) and amount (Decimal)" (Return value)
- R29 "subtotal, credit_applied, tax, total: Decimal" (Return value)
- R30 "All money values are quantized to two decimal places" - e.g. Decimal("60.00"), zero totals are Decimal("0.00") (Return value)
- R31 Example: period 2026-04-01..2026-05-01, team x2 from 04-01, pro x1 from 04-11 -> lines team 10 days 20.00, pro 20 days 40.00; subtotal and total 60.00 (Example)
- R32 Defaults: tax_rate Decimal("0"), credit Decimal("0") (signature)

Precedence:
- Same-day correction (R10) is applied before choosing the plan in effect at period_start (R11) and before merging (R20).
- Validation (R15-R17) wins over "changes nothing" (R12) and "discarded entirely" (R10): the spec says "every segment in the list".
- Merging (R20) happens on stretches before rounding, so the merged line is rounded once.

## Ambiguities

- A1 Quantity 0. "must be a positive int" (Segments para 2) contradicts "a pause as a segment with quantity 0" (para 6). Separating input: segment qty 0. Reading (a) raise ValueError; reading (b) accept as a pause billing nothing. Chosen: (b), the pause paragraph is the specific rule and says the log records pauses that way; only negatives are rejected. Lives in `MIN_QUANTITY = 0` in proration.py.
- A2 Credit with more than two decimals. "credit_applied is the smaller of credit and the subtotal" and "All money values are quantized to two decimal places" do not say whether the quantized or raw credit feeds tax and total. Separating input: subtotal 60.00, credit Decimal("10.005"), tax_rate 0.1: (a) quantize credit_applied half-up to 10.01 first, tax = 49.99*0.1 = 4.999 -> 5.00, total 60.00 - 10.01 + 5.00 = 54.99; (b) use raw 10.005, tax = 49.995*0.1 = 4.9995 -> 5.00, total 60 - 10.005 + 5.00 = 54.995 -> 55.00 (half up). Chosen: (a), so the returned figures add up exactly (total == subtotal - credit_applied + tax). Lives in `_applied_credit`.

## Walk table

| Parameter / state | size 0/1/many | boundaries | bad data | type look-alikes | precision | ordering/ties | state after drop-out |
|---|---|---|---|---|---|---|---|
| period_start/period_end | - | R2, R3 | R2 | - | - | - | - |
| segments (list) | R14, R31 | R11, R12, R13 | R15 | - | - | R7, R10 | R10, R12, R15 |
| segment.plan | - | - | R16 | - | - | R20 | - |
| segment.quantity | A1 | A1, R8 | R8, R17 | R9 | R8 | - | R18 |
| segment.start | - | R11, R12, R13 | - | - | - | R7, R10 | R11 |
| prices | R23 | - | R16 | R4 | R21 | - | - |
| tax_rate | R32 | R26 | - | - | R26 | - | - |
| credit | R32 | R24, R25 | R24 | - | A2 | - | - |
| lines (output) | R14, R23 | R21 | - | R28 | R21, R22, R30 | R28 | R20, R23 |
| totals (output) | R14 | R25 | - | R29 | R26, R30 | - | R27 |
