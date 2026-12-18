# proration: implementation notes

## How to run
python3.11 -m unittest -v test_proration      # 61 tests, all passing

## Contradictions in the spec
- **A1: seat quantity of 0.** "The quantity is a seat count and must be a positive `int`" conflicts with "the event log records a pause as a segment with `quantity` 0". I followed the more specific pause rule. Quantity 0 is accepted and bills nothing. Negative quantities, `True`/`False` and non-ints still raise `ValueError`. Pinned by `test_A1_CONTRADICTION_pause_quantity_zero_is_accepted`. To change it, edit the quantity guard in `_validate_segment()`.

## Decisions that change results
| ID | Spec says | Unclear | Input that exposes it | Chose | Pinned by test | To change |
|---|---|---|---|---|---|---|
| A2 | Adjacent identical stretches merge; 0.00 lines are dropped | Whether a dropped 0.00 line in between makes its neighbours adjacent | team x1, free x3, team x1 | Merge runs before the drop, so the result is 2 team lines | test_A2_dropped_zero_line_does_not_join_neighbours | ordering in `build_invoice()` / `_stretches()` |
| A3 | "billed as a single line" | Whether a merged line is rounded once or per stretch | 0.10 plan with no-op changes on days 11 and 21 | Rounded once on the merged days (0.10, not 0.09) | test_A3_merged_line_rounded_once, test_R15_noop_change_does_not_alter_bill_property | `_stretches()` |
| A4 | Prices are "a decimal string such as "29.99"" | Which strings are valid; whether unused price entries are checked | `{"x": "-1"}`, `"NaN"`, `" 1.00"`, `"1e2"` | Must match `[0-9]+(\.[0-9]+)?`, otherwise `ValueError` naming the plan. Every entry is checked, used or not. Sub-cent prices such as "0.335" are allowed | test_A4_* | `_parse_prices()` |
| A7 | Credit is a non-negative Decimal | Credit with sub-cent precision | `credit=Decimal("1.005")` | `ValueError`; non-finite credit also raises `ValueError` | test_A7_* | guard in `build_invoice()` |
| A10 | Every segment is validated | Whether a quantity-0 pause needs a priced plan | pause segment whose plan is not in `prices` | Raises `ValueError` like any other segment | test_A10_pause_with_unknown_plan_still_raises | `_validate_segment()` |

## Defensive choices (inputs the spec did not contemplate)
| ID | Case | Chose | Pinned by test |
|---|---|---|---|
| A5 | Negative or NaN `tax_rate` | `ValueError` | test_A5_* |
| A6 | `credit` / `tax_rate` given as float or bool | `TypeError`. A plain `int` is accepted | test_A6_* |
| A8 | Segment not a dict, a missing key, a non-str plan, or `start` not a `date` (a `datetime` counts as not a date) | `ValueError`, the same exception the spec uses for bad segments | test_A8_bad_segment_shape_rejected |
| A9 | `period_start` / `period_end` not a plain `date` | `TypeError` | test_A9_datetime_period_rejected |
| A11 | Segments given as any iterable; caller's data | Iterables are accepted, and neither the list nor the dicts are mutated | test_A11_inputs_not_mutated_and_iterables_accepted |
| A4 | Price value not a str (e.g. float) | `TypeError` | test_A4_float_price_rejected |

Validation order: period, prices, tax_rate, credit, then each segment.

## Independent check
A separate subagent saw only the spec and wrote 74 black-box tests. Run against this implementation, 73 passed and 1 failed. The failure was a misreading in that test: it expected 2 days from 2026-04-30 to 2026-05-01 (end exclusive), but the correct count is 1. That test was discarded. Its list of ambiguities matched mine (quantity 0 vs positive, merging across a dropped line, rounding a merged line once, validating discarded segments).

## Requirement traceability
| ID | Requirement | Test(s) |
|---|---|---|
| R1 | period_days; end <= start raises ValueError | test_R1_* |
| R2 | Decimal-only money | test_R2_R16_exact_decimal_property, test_A4_float_price_rejected, test_A6_* |
| R3 | segment lasts until next start / period end | test_R3_segment_runs_until_next_start |
| R4 | unsorted input | test_R4_unsorted_input_is_ordered_by_start |
| R5 | True/False quantity -> ValueError | test_R5_* |
| R6 | non-int / negative quantity -> ValueError | test_R6_* |
| R7 | same-day: later in list wins, earlier discarded | test_R7_* |
| R8 | pre-period: latest start on/before period_start | test_R8_* |
| R9 | start on/after period_end ignored | test_R9_* |
| R10 | days before first segment unbilled | test_R10_* |
| R11 | empty list -> no lines, zero totals | test_R11_* |
| R12 | irrelevant segments still validated | test_R12_irrelevant_segments_still_validated |
| R13 | unknown plan -> ValueError naming plan | test_R13_missing_plan_message_names_plan |
| R14 | pause bills nothing | test_R14_pause_bills_nothing |
| R15 | merge adjacent same plan+qty | test_R15_* |
| R16 | line formula, ROUND_HALF_UP to cents | test_R16_*, test_R2_R16_exact_decimal_property |
| R17 | subtotal = sum of rounded lines | test_R17_subtotal_is_sum_of_rounded_lines |
| R18 | 0.00 lines omitted | test_R18_* |
| R19 | negative credit -> ValueError | test_R19_negative_credit_rejected |
| R20 | credit_applied = min(credit, subtotal) | test_R20_* |
| R21 | tax on (subtotal - credit), rounded once half up | test_R21_* |
| R22 | total formula | test_R22_total_formula_property |
| R23 | line dict shape, date order | test_R23_* |
| R24/R25 | Decimal money, two places | test_R24_R25_money_types_and_two_places |
| EX1 | spec example | test_EX1_spec_example |

## Assumptions about the environment
Python 3.11.x (/opt/homebrew/bin/python3.11), standard library only. Arithmetic runs in a local Decimal context with 60 digits of precision, so non-terminating divisions round correctly before quantizing.
