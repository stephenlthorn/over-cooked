import inspect
import unittest
from datetime import date
from decimal import Decimal

from proration import build_invoice

PERIOD_START = date(2026, 4, 1)
PERIOD_END = date(2026, 5, 1)


def day(month, number):
    return date(2026, month, number)


def seg(plan, start, quantity=1):
    return {"plan": plan, "start": start, "quantity": quantity}


def make_prices(extra=None):
    prices = {
        "team": "30.00",
        "pro": "60.00",
        "alt": "30.00",
        "cheap": "10.00",
        "cheap2": "10.00",
        "free": "0.00",
    }
    if extra:
        prices.update(extra)
    return prices


def invoice(segments, prices=None, period_start=PERIOD_START, period_end=PERIOD_END, **extra):
    chosen = make_prices() if prices is None else prices
    return build_invoice(period_start, period_end, segments, chosen, **extra)


def summary(result):
    return [
        (l["plan"], l["start"], l["end"], l["days"], l["quantity"], l["amount"])
        for l in result["lines"]
    ]


class ProrationTestCase(unittest.TestCase):
    def assertMoney(self, actual, expected):
        self.assertIs(type(actual), Decimal)
        self.assertEqual(actual.as_tuple().exponent, -2)
        self.assertEqual(actual, Decimal(expected))

    def assertTotals(self, result, subtotal, credit_applied, tax, total):
        self.assertMoney(result["subtotal"], subtotal)
        self.assertMoney(result["credit_applied"], credit_applied)
        self.assertMoney(result["tax"], tax)
        self.assertMoney(result["total"], total)


class PeriodTests(ProrationTestCase):
    def test_R1_period_days_is_end_minus_start_28_day_period(self):
        # Feb 2026 = 28 days. weekly 28.00 x1 for 7 days: 28.00 * 1 * 7 / 28 = 7.00
        prices = make_prices({"weekly": "28.00"})
        result = invoice(
            [seg("weekly", day(2, 1)), seg("free", day(2, 8))],
            prices=prices,
            period_start=day(2, 1),
            period_end=day(3, 1),
        )
        self.assertEqual(summary(result), [("weekly", day(2, 1), day(2, 8), 7, 1, Decimal("7.00"))])
        self.assertTotals(result, "7.00", "0.00", "0.00", "7.00")

    def test_R1_period_days_works_for_non_month_length_period(self):
        # 7-day period 04-01..04-08. pro 3 days: 60.00 * 1 * 3 / 7 = 25.714... -> 25.71
        result = invoice(
            [seg("pro", day(4, 1)), seg("free", day(4, 4))],
            period_end=day(4, 8),
        )
        self.assertEqual(summary(result), [("pro", day(4, 1), day(4, 4), 3, 1, Decimal("25.71"))])

    def test_R2_period_end_equal_to_start_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START)], period_end=PERIOD_START)

    def test_R2_period_end_before_start_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START)], period_end=day(3, 31))

    def test_R2_one_day_period_is_valid(self):
        # 1-day period: 30.00 * 1 * 1 / 1 = 30.00
        result = invoice([seg("team", PERIOD_START)], period_end=day(4, 2))
        self.assertEqual(summary(result), [("team", PERIOD_START, day(4, 2), 1, 1, Decimal("30.00"))])

    def test_R3_period_end_is_exclusive(self):
        # team 04-01..04-30 = 29 days: 30 * 29 / 30 = 29.00; pro 04-30..05-01 = 1 day: 60 / 30 = 2.00
        result = invoice([seg("team", day(4, 1)), seg("pro", day(4, 30))])
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 30), 29, 1, Decimal("29.00")),
                ("pro", day(4, 30), PERIOD_END, 1, 1, Decimal("2.00")),
            ],
        )
        self.assertEqual(sum(l["days"] for l in result["lines"]), 30)
        self.assertTotals(result, "31.00", "0.00", "0.00", "31.00")


class PriceTests(ProrationTestCase):
    def test_R4_price_is_a_decimal_string_per_seat_for_whole_period(self):
        # 29.99 * 1 * 30 / 30 = 29.99
        prices = make_prices({"std": "29.99"})
        result = invoice([seg("std", PERIOD_START)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "29.99")

    def test_R4_price_is_multiplied_by_seat_count(self):
        # 29.99 * 3 * 30 / 30 = 89.97
        prices = make_prices({"std": "29.99"})
        result = invoice([seg("std", PERIOD_START, 3)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "89.97")

    def test_R5_money_does_not_pass_through_float(self):
        # price 1.005 exact: 1.005 * 1 * 30 / 30 = 1.005 -> half up 1.01 (float 1.005 would give 1.00)
        prices = make_prices({"edge": "1.005"})
        result = invoice([seg("edge", PERIOD_START)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "1.01")
        self.assertMoney(result["subtotal"], "1.01")
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertNotIsInstance(result[key], float)


class SegmentSemanticsTests(ProrationTestCase):
    def test_R6_segment_stays_in_effect_until_period_end(self):
        # team x2 for 30 days: 30 * 2 * 30 / 30 = 60.00
        result = invoice([seg("team", PERIOD_START, 2)])
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 2, Decimal("60.00"))])

    def test_R6_segment_stays_in_effect_until_next_segment_starts(self):
        # team 04-01..04-16 = 15 days: 30 * 15 / 30 = 15.00; pro 04-16..05-01 = 15 days: 60 * 15 / 30 = 30.00
        result = invoice([seg("team", day(4, 1)), seg("pro", day(4, 16))])
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 16), 15, 1, Decimal("15.00")),
                ("pro", day(4, 16), PERIOD_END, 15, 1, Decimal("30.00")),
            ],
        )

    def test_R7_unsorted_segments_are_ordered_by_start_date(self):
        # team x1 10d: 30 * 10 / 30 = 10.00; pro x1 10d: 60 * 10 / 30 = 20.00; team x2 10d: 30 * 2 * 10 / 30 = 20.00
        shuffled = [
            seg("team", day(4, 21), 2),
            seg("team", day(4, 1), 1),
            seg("pro", day(4, 11), 1),
        ]
        in_order = [
            seg("team", day(4, 1), 1),
            seg("pro", day(4, 11), 1),
            seg("team", day(4, 21), 2),
        ]
        result = invoice(shuffled)
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("pro", day(4, 11), day(4, 21), 10, 1, Decimal("20.00")),
                ("team", day(4, 21), PERIOD_END, 10, 2, Decimal("20.00")),
            ],
        )
        self.assertEqual(result, invoice(in_order))
        self.assertMoney(result["subtotal"], "50.00")

    def test_R10_later_in_list_wins_on_same_start(self):
        # pro x1 wins: 60 * 1 * 30 / 30 = 60.00; the earlier team x2 is gone
        result = invoice([seg("team", PERIOD_START, 2), seg("pro", PERIOD_START, 1)])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R10_later_in_list_wins_even_when_it_is_the_cheaper_plan(self):
        # team x2 wins: 30 * 2 * 30 / 30 = 60.00
        result = invoice([seg("pro", PERIOD_START, 1), seg("team", PERIOD_START, 2)])
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 2, Decimal("60.00"))])

    def test_R10_list_position_not_date_order_decides_the_winner(self):
        # 04-11 duplicates: pro x1 (index 0) loses to team x2 (index 2)
        # team x1 04-01..04-11 10d: 30 * 10 / 30 = 10.00; team x2 04-11..05-01 20d: 30 * 2 * 20 / 30 = 40.00
        result = invoice(
            [
                seg("pro", day(4, 11), 1),
                seg("team", day(4, 1), 1),
                seg("team", day(4, 11), 2),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("team", day(4, 11), PERIOD_END, 20, 2, Decimal("40.00")),
            ],
        )
        self.assertMoney(result["subtotal"], "50.00")

    def test_R10_last_of_three_same_day_segments_wins(self):
        # team x3: 30 * 3 * 30 / 30 = 90.00
        result = invoice(
            [
                seg("team", PERIOD_START, 1),
                seg("pro", PERIOD_START, 2),
                seg("team", PERIOD_START, 3),
            ]
        )
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 3, Decimal("90.00"))])

    def test_R10_same_day_correction_before_period_applies_to_plan_in_effect(self):
        # both start 03-15; pro x1 wins: 60 * 1 * 30 / 30 = 60.00
        result = invoice([seg("team", day(3, 15), 1), seg("pro", day(3, 15), 1)])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R10_correction_is_applied_before_merging(self):
        # 04-11 corrected back to team x1 -> merges with team x1 from 04-01: one line, 30 * 1 * 30 / 30 = 30.00
        result = invoice(
            [
                seg("team", day(4, 1), 1),
                seg("pro", day(4, 11), 1),
                seg("team", day(4, 11), 1),
            ]
        )
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 1, Decimal("30.00"))])

    def test_R11_latest_start_on_or_before_period_start_is_in_effect(self):
        # latest pre-period start is pro (03-15): 60 * 1 * 30 / 30 = 60.00, billed from 04-01
        result = invoice([seg("team", day(3, 1)), seg("pro", day(3, 15))])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R11_pre_period_choice_does_not_depend_on_list_order(self):
        # same as above but listed in reverse: pro (03-15) still latest
        result = invoice([seg("pro", day(3, 15)), seg("team", day(3, 1))])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R11_segment_starting_exactly_on_period_start_is_the_one_in_effect(self):
        # pro starts 04-01 so it, not team (03-01), covers all 30 days: 60.00
        result = invoice([seg("team", day(3, 1)), seg("pro", PERIOD_START)])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R11_segment_starting_day_before_period_start_is_in_effect(self):
        # pro starts 03-31 (latest on or before 04-01): 60.00 for 30 days, line starts 04-01
        result = invoice([seg("team", day(3, 1)), seg("pro", day(3, 31))])
        self.assertEqual(summary(result), [("pro", PERIOD_START, PERIOD_END, 30, 1, Decimal("60.00"))])

    def test_R11_segment_starting_day_after_period_start_does_not_replace_earlier_one(self):
        # team (03-01) covers 04-01..04-02 = 1 day: 30 * 1 / 30 = 1.00
        # pro covers 04-02..05-01 = 29 days: 60 * 29 / 30 = 58.00; subtotal 59.00
        result = invoice([seg("team", day(3, 1)), seg("pro", day(4, 2))])
        self.assertEqual(
            summary(result),
            [
                ("team", PERIOD_START, day(4, 2), 1, 1, Decimal("1.00")),
                ("pro", day(4, 2), PERIOD_END, 29, 1, Decimal("58.00")),
            ],
        )
        self.assertMoney(result["subtotal"], "59.00")

    def test_R12_segment_starting_on_period_end_changes_nothing(self):
        # only team x1 for 30 days: 30.00
        result = invoice([seg("team", PERIOD_START), seg("pro", PERIOD_END, 5)])
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 1, Decimal("30.00"))])
        self.assertTotals(result, "30.00", "0.00", "0.00", "30.00")

    def test_R12_segment_starting_after_period_end_changes_nothing(self):
        result = invoice([seg("team", PERIOD_START), seg("pro", day(5, 2), 5)])
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 1, Decimal("30.00"))])

    def test_R12_segment_starting_day_before_period_end_makes_a_one_day_line(self):
        # team 29d: 30 * 29 / 30 = 29.00; pro 1d: 60 * 1 / 30 = 2.00
        result = invoice([seg("team", PERIOD_START), seg("pro", day(4, 30))])
        self.assertEqual(
            summary(result),
            [
                ("team", PERIOD_START, day(4, 30), 29, 1, Decimal("29.00")),
                ("pro", day(4, 30), PERIOD_END, 1, 1, Decimal("2.00")),
            ],
        )

    def test_R12_only_segments_after_period_end_gives_no_lines(self):
        result = invoice([seg("team", PERIOD_END), seg("pro", day(5, 15))])
        self.assertEqual(result["lines"], [])
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")

    def test_R13_days_before_earliest_segment_are_not_billed(self):
        # team x2 from 04-11: 20 days: 30 * 2 * 20 / 30 = 40.00
        result = invoice([seg("team", day(4, 11), 2)])
        self.assertEqual(summary(result), [("team", day(4, 11), PERIOD_END, 20, 2, Decimal("40.00"))])
        self.assertMoney(result["subtotal"], "40.00")

    def test_R13_earliest_segment_one_day_after_period_start(self):
        # 04-02..05-01 = 29 days: 30 * 29 / 30 = 29.00
        result = invoice([seg("team", day(4, 2))])
        self.assertEqual(summary(result), [("team", day(4, 2), PERIOD_END, 29, 1, Decimal("29.00"))])

    def test_R13_earliest_segment_one_day_before_period_end(self):
        # 04-30..05-01 = 1 day: 30 * 1 / 30 = 1.00
        result = invoice([seg("team", day(4, 30))])
        self.assertEqual(summary(result), [("team", day(4, 30), PERIOD_END, 1, 1, Decimal("1.00"))])

    def test_R14_empty_segment_list_gives_empty_invoice(self):
        result = invoice([])
        self.assertEqual(result["lines"], [])
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")


class ValidationTests(ProrationTestCase):
    def test_R8_negative_quantity_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, -1)])

    def test_R8_float_quantity_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, 2.0)])

    def test_R8_string_quantity_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, "2")])

    def test_R9_true_is_not_a_seat_count(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, True)])

    def test_R9_false_is_not_a_seat_count(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, False)])

    def test_R15_segment_on_period_end_with_missing_plan_still_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START), seg("nonexistent", PERIOD_END)])

    def test_R15_segment_after_period_end_with_bad_quantity_still_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START), seg("pro", day(5, 15), -2)])

    def test_R15_superseded_pre_period_segment_with_missing_plan_still_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("nonexistent", day(3, 1)), seg("team", day(3, 15))])

    def test_R15_same_day_discarded_segment_with_missing_plan_still_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("nonexistent", PERIOD_START), seg("team", PERIOD_START)])

    def test_R15_same_day_discarded_segment_with_bad_quantity_still_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START, -1), seg("team", PERIOD_START, 2)])

    def test_R16_missing_plan_raises_value_error_naming_the_plan(self):
        with self.assertRaises(ValueError) as caught:
            invoice([seg("ghost-plan", PERIOD_START)])
        self.assertIn("ghost-plan", str(caught.exception))

    def test_R16_missing_plan_in_a_later_segment_names_that_plan(self):
        with self.assertRaises(ValueError) as caught:
            invoice([seg("team", PERIOD_START), seg("phantom", day(4, 11))])
        self.assertIn("phantom", str(caught.exception))

    def test_R17_bad_quantity_in_a_later_segment_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("team", PERIOD_START), seg("pro", day(4, 11), -3)])

    def test_R24_negative_credit_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("pro", PERIOD_START)], credit=Decimal("-1"))

    def test_R24_credit_just_below_zero_raises(self):
        with self.assertRaises(ValueError):
            invoice([seg("pro", PERIOD_START)], credit=Decimal("-0.01"))

    def test_R24_zero_credit_is_valid(self):
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("0"))
        self.assertTotals(result, "60.00", "0.00", "0.00", "60.00")


class LineTests(ProrationTestCase):
    def test_R18_pause_bills_nothing_for_the_days_it_covers(self):
        # team x2 04-01..04-11 10d: 30 * 2 * 10 / 30 = 20.00; pause 04-11..04-21 bills 0
        # team x2 04-21..05-01 10d: 20.00; subtotal 40.00
        result = invoice(
            [
                seg("team", day(4, 1), 2),
                seg("team", day(4, 11), 0),
                seg("team", day(4, 21), 2),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 2, Decimal("20.00")),
                ("team", day(4, 21), PERIOD_END, 10, 2, Decimal("20.00")),
            ],
        )
        self.assertMoney(result["subtotal"], "40.00")

    def test_R19_each_stretch_between_changes_is_a_line(self):
        # 10.00 (30*1*10/30) + 20.00 (60*1*10/30) + 20.00 (30*2*10/30) = 50.00
        result = invoice(
            [
                seg("team", day(4, 1), 1),
                seg("pro", day(4, 11), 1),
                seg("team", day(4, 21), 2),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("pro", day(4, 11), day(4, 21), 10, 1, Decimal("20.00")),
                ("team", day(4, 21), PERIOD_END, 10, 2, Decimal("20.00")),
            ],
        )
        self.assertMoney(result["subtotal"], "50.00")

    def test_R20_same_plan_and_quantity_adjacent_stretches_merge(self):
        # one line of 30 days: 30 * 1 * 30 / 30 = 30.00
        result = invoice([seg("team", day(4, 1)), seg("team", day(4, 11))])
        self.assertEqual(summary(result), [("team", PERIOD_START, PERIOD_END, 30, 1, Decimal("30.00"))])

    def test_R20_merged_line_is_rounded_once_not_per_stretch(self):
        # cheap 10.00 for 2 merged days: 10 * 1 * 2 / 30 = 0.6667 -> 0.67
        # (two 1-day stretches rounded separately would be 0.33 + 0.33 = 0.66)
        result = invoice(
            [
                seg("cheap", day(4, 1)),
                seg("cheap", day(4, 2)),
                seg("free", day(4, 3)),
            ]
        )
        self.assertEqual(summary(result), [("cheap", day(4, 1), day(4, 3), 2, 1, Decimal("0.67"))])
        self.assertMoney(result["subtotal"], "0.67")

    def test_R20_same_plan_different_quantity_does_not_merge(self):
        # team x1 10d: 30 * 10 / 30 = 10.00; team x2 20d: 30 * 2 * 20 / 30 = 40.00
        result = invoice([seg("team", day(4, 1), 1), seg("team", day(4, 11), 2)])
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("team", day(4, 11), PERIOD_END, 20, 2, Decimal("40.00")),
            ],
        )

    def test_R20_different_plan_same_quantity_does_not_merge(self):
        # team 10d: 10.00; alt (30.00) 20d: 30 * 20 / 30 = 20.00
        result = invoice([seg("team", day(4, 1)), seg("alt", day(4, 11))])
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("alt", day(4, 11), PERIOD_END, 20, 1, Decimal("20.00")),
            ],
        )

    def test_R20_stretches_separated_by_a_dropped_free_stretch_stay_separate(self):
        # team 10d: 10.00; free 10d: 0.00 (dropped); team 10d: 10.00; subtotal 20.00
        result = invoice(
            [
                seg("team", day(4, 1)),
                seg("free", day(4, 11)),
                seg("team", day(4, 21)),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("team", day(4, 21), PERIOD_END, 10, 1, Decimal("10.00")),
            ],
        )
        self.assertMoney(result["subtotal"], "20.00")

    def test_R21_half_up_rounding_differs_from_half_even(self):
        # price 2.345 for the full period: 2.345 * 1 * 30 / 30 = 2.345 -> half up 2.35 (half even would be 2.34)
        prices = make_prices({"edge": "2.345"})
        result = invoice([seg("edge", PERIOD_START)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "2.35")

    def test_R21_just_below_half_rounds_down(self):
        # 2.3449 * 30 / 30 = 2.3449 -> 2.34
        prices = make_prices({"edge": "2.3449"})
        result = invoice([seg("edge", PERIOD_START)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "2.34")

    def test_R21_just_above_half_rounds_up(self):
        # 2.3451 * 30 / 30 = 2.3451 -> 2.35
        prices = make_prices({"edge": "2.3451"})
        result = invoice([seg("edge", PERIOD_START)], prices=prices)
        self.assertMoney(result["lines"][0]["amount"], "2.35")

    def test_R21_computed_half_cent_rounds_up_with_proration(self):
        # 8-day period 04-01..04-09, cheap 0.36 for 1 day (from 04-08): 0.36 * 1 * 1 / 8 = 0.045 -> 0.05
        # (half even would be 0.04)
        prices = make_prices({"tiny": "0.36"})
        result = invoice(
            [seg("tiny", day(4, 8))],
            prices=prices,
            period_end=day(4, 9),
        )
        self.assertEqual(summary(result), [("tiny", day(4, 8), day(4, 9), 1, 1, Decimal("0.05"))])

    def test_R21_formula_uses_price_times_quantity_times_days_over_period_days(self):
        # pro 60.00 x3 for 7 days of 30: 60 * 3 * 7 / 30 = 42.00
        result = invoice([seg("pro", day(4, 1), 3), seg("free", day(4, 8))])
        self.assertEqual(summary(result), [("pro", day(4, 1), day(4, 8), 7, 3, Decimal("42.00"))])

    def test_R22_each_line_is_rounded_on_its_own_and_subtotal_sums_rounded_lines(self):
        # cheap 1d: 10 * 1 / 30 = 0.3333 -> 0.33; cheap2 1d: 0.33; free line dropped
        # subtotal 0.33 + 0.33 = 0.66 (rounding the unrounded sum 0.6667 would give 0.67)
        result = invoice(
            [
                seg("cheap", day(4, 1)),
                seg("cheap2", day(4, 2)),
                seg("free", day(4, 3)),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("cheap", day(4, 1), day(4, 2), 1, 1, Decimal("0.33")),
                ("cheap2", day(4, 2), day(4, 3), 1, 1, Decimal("0.33")),
            ],
        )
        self.assertMoney(result["subtotal"], "0.66")
        self.assertEqual(result["subtotal"], sum(l["amount"] for l in result["lines"]))

    def test_R23_free_plan_line_is_left_off(self):
        result = invoice([seg("free", PERIOD_START, 4)])
        self.assertEqual(result["lines"], [])
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")

    def test_R23_free_line_between_paid_lines_is_left_off(self):
        # team 10d: 10.00; free 10d: dropped; pro 10d: 60 * 10 / 30 = 20.00
        result = invoice(
            [
                seg("team", day(4, 1)),
                seg("free", day(4, 11)),
                seg("pro", day(4, 21)),
            ]
        )
        self.assertEqual(
            summary(result),
            [
                ("team", day(4, 1), day(4, 11), 10, 1, Decimal("10.00")),
                ("pro", day(4, 21), PERIOD_END, 10, 1, Decimal("20.00")),
            ],
        )

    def test_R23_very_short_stretch_on_cheap_plan_rounding_to_zero_is_left_off(self):
        # 1 day at 0.14: 0.14 * 1 / 30 = 0.00467 -> 0.00 -> dropped
        prices = make_prices({"tinier": "0.14"})
        result = invoice([seg("tinier", day(4, 30))], prices=prices)
        self.assertEqual(result["lines"], [])
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")

    def test_R23_line_rounding_to_exactly_one_cent_is_kept(self):
        # 1 day at 0.15: 0.15 * 1 / 30 = 0.005 -> half up 0.01 -> kept
        prices = make_prices({"tiny": "0.15"})
        result = invoice([seg("tiny", day(4, 30))], prices=prices)
        self.assertEqual(summary(result), [("tiny", day(4, 30), PERIOD_END, 1, 1, Decimal("0.01"))])
        self.assertMoney(result["subtotal"], "0.01")

    def test_R23_pause_line_is_left_off(self):
        # pause (qty 0) for the whole period: 0.00 -> no lines
        result = invoice([seg("team", PERIOD_START, 0)])
        self.assertEqual(result["lines"], [])


class CreditAndTaxTests(ProrationTestCase):
    def test_R25_credit_below_subtotal_is_fully_applied(self):
        # credit 10 < subtotal 60 -> applied 10.00; total 50.00
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("10"))
        self.assertTotals(result, "60.00", "10.00", "0.00", "50.00")

    def test_R25_credit_equal_to_subtotal_is_fully_applied(self):
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("60.00"))
        self.assertTotals(result, "60.00", "60.00", "0.00", "0.00")

    def test_R25_credit_one_cent_below_subtotal(self):
        # applied 59.99; total 60.00 - 59.99 = 0.01
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("59.99"))
        self.assertTotals(result, "60.00", "59.99", "0.00", "0.01")

    def test_R25_credit_one_cent_above_subtotal_is_capped_at_subtotal(self):
        # applied min(60.01, 60.00) = 60.00; total 0.00
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("60.01"))
        self.assertTotals(result, "60.00", "60.00", "0.00", "0.00")

    def test_R25_large_credit_is_capped_at_subtotal(self):
        result = invoice([seg("pro", PERIOD_START)], credit=Decimal("100"))
        self.assertTotals(result, "60.00", "60.00", "0.00", "0.00")

    def test_R25_credit_with_zero_subtotal_applies_nothing(self):
        result = invoice([], credit=Decimal("5.00"))
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")

    def test_R26_tax_is_computed_on_subtotal_after_credit(self):
        # (60.00 - 10.00) * 0.1 = 5.00; total 50.00 + 5.00 = 55.00
        result = invoice(
            [seg("pro", PERIOD_START)],
            tax_rate=Decimal("0.1"),
            credit=Decimal("10"),
        )
        self.assertTotals(result, "60.00", "10.00", "5.00", "55.00")

    def test_R26_tax_half_cent_rounds_up(self):
        # 30.00 * 0.0175 = 0.525 -> half up 0.53 (half even would be 0.52); total 30.53
        result = invoice([seg("team", PERIOD_START)], tax_rate=Decimal("0.0175"))
        self.assertTotals(result, "30.00", "0.00", "0.53", "30.53")

    def test_R26_tax_just_below_half_cent_rounds_down(self):
        # 30.00 * 0.01749 = 0.5247 -> 0.52
        result = invoice([seg("team", PERIOD_START)], tax_rate=Decimal("0.01749"))
        self.assertMoney(result["tax"], "0.52")

    def test_R26_tax_just_above_half_cent_rounds_up(self):
        # 30.00 * 0.01751 = 0.5253 -> 0.53
        result = invoice([seg("team", PERIOD_START)], tax_rate=Decimal("0.01751"))
        self.assertMoney(result["tax"], "0.53")

    def test_R26_tax_is_rounded_once_not_per_line(self):
        # lines 15.00 (30*15/30) + 15.00 (alt 30*15/30); subtotal 30.00
        # once: 30.00 * 0.0175 = 0.525 -> 0.53 (per line: 0.2625 -> 0.26 twice = 0.52)
        result = invoice(
            [seg("team", day(4, 1)), seg("alt", day(4, 16))],
            tax_rate=Decimal("0.0175"),
        )
        self.assertEqual(len(result["lines"]), 2)
        self.assertTotals(result, "30.00", "0.00", "0.53", "30.53")

    def test_R26_no_tax_when_credit_covers_whole_subtotal(self):
        # (60.00 - 60.00) * 0.2 = 0.00
        result = invoice(
            [seg("pro", PERIOD_START)],
            tax_rate=Decimal("0.2"),
            credit=Decimal("100"),
        )
        self.assertTotals(result, "60.00", "60.00", "0.00", "0.00")

    def test_R27_total_is_subtotal_minus_credit_plus_tax(self):
        # subtotal 60.00; credit 7.50; base 52.50; tax 52.50 * 0.0825 = 4.33125 -> 4.33; total 52.50 + 4.33 = 56.83
        result = invoice(
            [seg("pro", PERIOD_START)],
            tax_rate=Decimal("0.0825"),
            credit=Decimal("7.50"),
        )
        self.assertTotals(result, "60.00", "7.50", "4.33", "56.83")
        self.assertEqual(
            result["total"],
            result["subtotal"] - result["credit_applied"] + result["tax"],
        )

    def test_R32_credit_and_tax_rate_default_to_zero(self):
        signature = inspect.signature(build_invoice)
        self.assertEqual(signature.parameters["tax_rate"].default, Decimal("0"))
        self.assertEqual(signature.parameters["credit"].default, Decimal("0"))
        result = build_invoice(PERIOD_START, PERIOD_END, [seg("pro", PERIOD_START)], make_prices())
        self.assertTotals(result, "60.00", "0.00", "0.00", "60.00")


class ReturnShapeTests(ProrationTestCase):
    def test_R28_lines_have_required_keys_and_types_in_date_order(self):
        result = invoice(
            [
                seg("pro", day(4, 11), 1),
                seg("team", day(4, 1), 2),
            ]
        )
        self.assertIsInstance(result["lines"], list)
        self.assertEqual(len(result["lines"]), 2)
        required = {"plan", "start", "end", "days", "quantity", "amount"}
        for line in result["lines"]:
            self.assertIsInstance(line, dict)
            self.assertTrue(required <= set(line))
            self.assertIs(type(line["plan"]), str)
            self.assertIs(type(line["start"]), date)
            self.assertIs(type(line["end"]), date)
            self.assertIs(type(line["days"]), int)
            self.assertIs(type(line["quantity"]), int)
            self.assertIs(type(line["amount"]), Decimal)
        starts = [l["start"] for l in result["lines"]]
        self.assertEqual(starts, sorted(starts))

    def test_R28_line_end_is_exclusive_and_equals_days_after_start(self):
        result = invoice([seg("team", day(4, 1)), seg("pro", day(4, 11))])
        first, second = result["lines"]
        self.assertEqual(first["end"], second["start"])
        self.assertEqual(first["end"], day(4, 11))
        self.assertEqual(second["end"], PERIOD_END)
        for line in result["lines"]:
            self.assertEqual((line["end"] - line["start"]).days, line["days"])

    def test_R29_totals_are_decimals(self):
        result = invoice([seg("pro", PERIOD_START)], tax_rate=Decimal("0.1"), credit=Decimal("10"))
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertIs(type(result[key]), Decimal)

    def test_R30_every_money_value_has_exactly_two_decimal_places(self):
        # subtotal 60.00; credit 7.50; tax 4.33; total 56.83 (see R27)
        result = invoice(
            [seg("pro", PERIOD_START)],
            tax_rate=Decimal("0.0825"),
            credit=Decimal("7.50"),
        )
        for line in result["lines"]:
            self.assertEqual(line["amount"].as_tuple().exponent, -2)
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertEqual(result[key].as_tuple().exponent, -2)

    def test_R30_zero_totals_are_two_place_decimals(self):
        result = invoice([])
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertEqual(result[key].as_tuple().exponent, -2)
            self.assertEqual(str(result[key]), "0.00")

    def test_R30_whole_dollar_amounts_keep_two_places(self):
        result = invoice([seg("pro", PERIOD_START)])
        self.assertEqual(str(result["lines"][0]["amount"]), "60.00")
        self.assertEqual(str(result["subtotal"]), "60.00")
        self.assertEqual(str(result["total"]), "60.00")

    def test_R31_spec_example(self):
        # team x2 04-01..04-11: 30 * 2 * 10 / 30 = 20.00; pro x1 04-11..05-01: 60 * 1 * 20 / 30 = 40.00; 60.00
        prices = {"team": "30.00", "pro": "60.00"}
        result = build_invoice(
            date(2026, 4, 1),
            date(2026, 5, 1),
            [
                {"plan": "team", "start": date(2026, 4, 1), "quantity": 2},
                {"plan": "pro", "start": date(2026, 4, 11), "quantity": 1},
            ],
            prices,
        )
        self.assertEqual(
            summary(result),
            [
                ("team", date(2026, 4, 1), date(2026, 4, 11), 10, 2, Decimal("20.00")),
                ("pro", date(2026, 4, 11), date(2026, 5, 1), 20, 1, Decimal("40.00")),
            ],
        )
        self.assertTotals(result, "60.00", "0.00", "0.00", "60.00")


class PrePeriodMergeTests(ProrationTestCase):
    def test_R11_R20_pre_period_segment_merges_with_same_plan_quantity_change_in_period(self):
        # team x2 from 03-15 is in effect on 04-01; no-op team x2 change on 04-10
        # one line 04-01..05-01, 30 days: 30.00 * 2 * 30 / 30 = 60.00
        result = invoice([seg("team", day(4, 10), 2), seg("team", day(3, 15), 2)])
        self.assertEqual(
            summary(result),
            [("team", PERIOD_START, PERIOD_END, 30, 2, Decimal("60.00"))],
        )


class AmbiguityDecisionTests(ProrationTestCase):
    def test_A1_decision_quantity_zero_is_accepted_as_a_pause(self):
        # qty 0 does not raise; bills 30 * 0 * 30 / 30 = 0.00 -> no lines
        result = invoice([seg("team", PERIOD_START, 0)])
        self.assertEqual(result["lines"], [])
        self.assertTotals(result, "0.00", "0.00", "0.00", "0.00")

    def test_A2_decision_credit_applied_is_quantized_before_tax_and_total(self):
        # subtotal 60.00 (team x2); credit 10.005 -> credit_applied 10.01 (half up)
        # tax (60.00 - 10.01) * 0.1 = 4.999 -> 5.00; total 60.00 - 10.01 + 5.00 = 54.99
        # (using raw credit would give total 55.00)
        result = invoice(
            [seg("team", PERIOD_START, 2)],
            tax_rate=Decimal("0.1"),
            credit=Decimal("10.005"),
        )
        self.assertTotals(result, "60.00", "10.01", "5.00", "54.99")
        self.assertEqual(
            result["total"],
            result["subtotal"] - result["credit_applied"] + result["tax"],
        )


if __name__ == "__main__":
    unittest.main()
