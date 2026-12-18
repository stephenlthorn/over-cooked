import copy
import unittest
from datetime import date, datetime
from decimal import Decimal

from proration import build_invoice

APR1 = date(2026, 4, 1)
MAY1 = date(2026, 5, 1)
PRICES = {"team": "30.00", "pro": "60.00", "free": "0.00", "cheap": "0.01"}


def seg(plan, start, quantity):
    return {"plan": plan, "start": start, "quantity": quantity}


def d(day, month=4):
    return date(2026, month, day)


def inv(segments, prices=PRICES, start=APR1, end=MAY1, **kw):
    return build_invoice(start, end, segments, prices, **kw)


def summary(result):
    return [(l["plan"], l["start"], l["end"], l["days"], l["quantity"], l["amount"]) for l in result["lines"]]


class SpecExample(unittest.TestCase):
    def test_EX1_spec_example(self):
        r = inv([seg("team", d(1), 2), seg("pro", d(11), 1)])
        self.assertEqual(summary(r), [
            ("team", d(1), d(11), 10, 2, Decimal("20.00")),
            ("pro", d(11), MAY1, 20, 1, Decimal("40.00")),
        ])
        self.assertEqual(r["subtotal"], Decimal("60.00"))
        self.assertEqual(r["total"], Decimal("60.00"))
        self.assertEqual(r["tax"], Decimal("0.00"))
        self.assertEqual(r["credit_applied"], Decimal("0.00"))


class Period(unittest.TestCase):
    def test_R1_equal_dates_raise(self):
        with self.assertRaises(ValueError):
            inv([], start=APR1, end=APR1)

    def test_R1_end_before_start_raises(self):
        with self.assertRaises(ValueError):
            inv([], start=MAY1, end=APR1)

    def test_R1_one_day_period(self):
        r = inv([seg("team", APR1, 1)], start=APR1, end=d(2))
        self.assertEqual(summary(r), [("team", APR1, d(2), 1, 1, Decimal("30.00"))])

    def test_R1_non_month_period_length(self):
        r = inv([seg("team", APR1, 1), seg("pro", d(8), 1)], start=APR1, end=d(15))
        self.assertEqual([l["amount"] for l in r["lines"]], [Decimal("15.00"), Decimal("30.00")])

    def test_A9_datetime_period_rejected(self):
        with self.assertRaises(TypeError):
            build_invoice(datetime(2026, 4, 1), MAY1, [], PRICES)


class Ordering(unittest.TestCase):
    def test_R4_unsorted_input_is_ordered_by_start(self):
        r = inv([seg("pro", d(11), 1), seg("team", d(1), 2)])
        self.assertEqual([l["plan"] for l in r["lines"]], ["team", "pro"])

    def test_R23_lines_in_date_order(self):
        r = inv([seg("pro", d(21), 1), seg("team", d(1), 1), seg("pro", d(11), 2)])
        starts = [l["start"] for l in r["lines"]]
        self.assertEqual(starts, sorted(starts))

    def test_R3_segment_runs_until_next_start(self):
        r = inv([seg("team", d(1), 1), seg("pro", d(16), 1)])
        self.assertEqual(r["lines"][0]["end"], d(16))
        self.assertEqual(r["lines"][1]["start"], d(16))
        self.assertEqual(r["lines"][1]["end"], MAY1)


class SameDay(unittest.TestCase):
    def test_R7_later_in_list_wins(self):
        r = inv([seg("team", d(1), 2), seg("pro", d(1), 1)])
        self.assertEqual(summary(r), [("pro", d(1), MAY1, 30, 1, Decimal("60.00"))])

    def test_R7_later_wins_even_if_input_unsorted(self):
        r = inv([seg("pro", d(1), 1), seg("team", d(11), 1), seg("team", d(1), 3)])
        self.assertEqual(r["lines"][0]["plan"], "team")
        self.assertEqual(r["lines"][0]["quantity"], 3)

    def test_R7_discarded_entirely_can_cause_merge(self):
        r = inv([seg("team", d(1), 1), seg("pro", d(11), 1), seg("team", d(11), 1)])
        self.assertEqual(summary(r), [("team", d(1), MAY1, 30, 1, Decimal("30.00"))])


class OutsidePeriod(unittest.TestCase):
    def test_R8_latest_segment_on_or_before_start_applies(self):
        r = inv([seg("pro", date(2026, 2, 1), 1), seg("team", date(2026, 3, 15), 2)])
        self.assertEqual(summary(r), [("team", APR1, MAY1, 30, 2, Decimal("60.00"))])

    def test_R8_segment_exactly_on_period_start_beats_earlier(self):
        r = inv([seg("pro", date(2026, 3, 1), 1), seg("team", APR1, 1)])
        self.assertEqual([l["plan"] for l in r["lines"]], ["team"])

    def test_R9_segment_on_period_end_changes_nothing(self):
        r = inv([seg("team", d(1), 1), seg("pro", MAY1, 5)])
        self.assertEqual(summary(r), [("team", d(1), MAY1, 30, 1, Decimal("30.00"))])

    def test_R9_segment_after_period_end_changes_nothing(self):
        r = inv([seg("pro", date(2026, 6, 1), 5)])
        self.assertEqual(r["lines"], [])
        self.assertEqual(r["total"], Decimal("0.00"))

    def test_R10_days_before_first_segment_not_billed(self):
        r = inv([seg("team", d(16), 1)])
        self.assertEqual(summary(r), [("team", d(16), MAY1, 15, 1, Decimal("15.00"))])

    def test_R11_empty_segments(self):
        r = inv([])
        self.assertEqual(r["lines"], [])
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertEqual(r[key], Decimal("0.00"))
            self.assertEqual(r[key].as_tuple().exponent, -2)

    def test_R11_empty_segments_with_credit_and_tax(self):
        r = inv([], credit=Decimal("10.00"), tax_rate=Decimal("0.2"))
        self.assertEqual(r["credit_applied"], Decimal("0.00"))
        self.assertEqual(r["total"], Decimal("0.00"))


class Validation(unittest.TestCase):
    def test_R5_true_quantity_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), True)])

    def test_R5_false_quantity_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), False)])

    def test_R6_non_int_quantities_rejected(self):
        for bad in (1.0, 2.5, "2", None, Decimal("2")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                inv([seg("team", d(1), bad)])

    def test_R6_negative_quantity_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), -1)])

    def test_R13_missing_plan_message_names_plan(self):
        with self.assertRaises(ValueError) as cm:
            inv([seg("enterprise-x", d(1), 1)])
        self.assertIn("enterprise-x", str(cm.exception))

    def test_R12_irrelevant_segments_still_validated(self):
        cases = [
            [seg("team", d(1), 1), seg("nope", date(2026, 7, 1), 1)],
            [seg("team", d(1), 1), seg("nope", date(2026, 1, 1), 1)],
            [seg("nope", d(1), 1), seg("team", d(1), 1)],
            [seg("team", d(1), 1), seg("team", date(2026, 9, 1), True)],
            [seg("team", date(2026, 1, 1), -3), seg("team", d(1), 1)],
        ]
        for segments in cases:
            with self.subTest(segments=segments), self.assertRaises(ValueError):
                inv(segments)

    def test_A8_bad_segment_shape_rejected(self):
        cases = [
            {"plan": "team", "start": d(1)},
            {"plan": "team", "quantity": 1},
            {"start": d(1), "quantity": 1},
            {"plan": "team", "start": "2026-04-01", "quantity": 1},
            {"plan": "team", "start": datetime(2026, 4, 1), "quantity": 1},
            {"plan": 7, "start": d(1), "quantity": 1},
            ("team", d(1), 1),
        ]
        for bad in cases:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                inv([bad])

    def test_A4_bad_price_strings_rejected(self):
        for bad in ("-1.00", "abc", "NaN", "Infinity", "1e2", " 1.00", "", "1_000"):
            with self.subTest(bad=bad), self.assertRaises(ValueError) as cm:
                inv([seg("team", d(1), 1)], prices={"team": "30.00", "weird": bad})
            self.assertIn("weird", str(cm.exception))

    def test_A4_float_price_rejected(self):
        with self.assertRaises(TypeError):
            inv([seg("team", d(1), 1)], prices={"team": 30.0})

    def test_A4_price_with_sub_cent_precision_accepted(self):
        r = inv([seg("team", d(1), 3)], prices={"team": "0.335"})
        self.assertEqual(r["subtotal"], Decimal("1.01"))

    def test_R19_negative_credit_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), 1)], credit=Decimal("-0.01"))

    def test_A5_negative_tax_rate_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), 1)], tax_rate=Decimal("-0.1"))

    def test_A5_non_finite_tax_rate_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), 1)], tax_rate=Decimal("NaN"))

    def test_A6_float_credit_and_tax_rejected(self):
        with self.assertRaises(TypeError):
            inv([seg("team", d(1), 1)], credit=1.5)
        with self.assertRaises(TypeError):
            inv([seg("team", d(1), 1)], tax_rate=0.2)
        with self.assertRaises(TypeError):
            inv([seg("team", d(1), 1)], credit=True)

    def test_A6_int_credit_and_tax_accepted(self):
        r = inv([seg("team", d(1), 1)], credit=10, tax_rate=0)
        self.assertEqual(r["total"], Decimal("20.00"))

    def test_A7_sub_cent_credit_rejected(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), 1)], credit=Decimal("1.005"))

    def test_A7_non_finite_credit_rejected(self):
        for bad in (Decimal("NaN"), Decimal("Infinity")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                inv([seg("team", d(1), 1)], credit=bad)

    def test_A10_pause_with_unknown_plan_still_raises(self):
        with self.assertRaises(ValueError):
            inv([seg("team", d(1), 1), seg("gone", d(11), 0)])


class Pause(unittest.TestCase):
    def test_A1_CONTRADICTION_pause_quantity_zero_is_accepted(self):
        r = inv([seg("team", d(1), 2), seg("team", d(11), 0), seg("team", d(21), 2)])
        self.assertEqual(summary(r), [
            ("team", d(1), d(11), 10, 2, Decimal("20.00")),
            ("team", d(21), MAY1, 10, 2, Decimal("20.00")),
        ])

    def test_R14_pause_bills_nothing(self):
        r = inv([seg("team", d(1), 0)])
        self.assertEqual(r["lines"], [])
        self.assertEqual(r["total"], Decimal("0.00"))

    def test_A2_dropped_zero_line_does_not_join_neighbours(self):
        r = inv([seg("team", d(1), 1), seg("free", d(11), 3), seg("team", d(21), 1)])
        self.assertEqual(len(r["lines"]), 2)


class MergingAndRounding(unittest.TestCase):
    def test_R15_noop_change_merged_into_one_line(self):
        r = inv([seg("team", d(1), 2), seg("team", d(11), 2)])
        self.assertEqual(summary(r), [("team", d(1), MAY1, 30, 2, Decimal("60.00"))])

    def test_R15_same_plan_different_quantity_not_merged(self):
        r = inv([seg("team", d(1), 2), seg("team", d(11), 3)])
        self.assertEqual(len(r["lines"]), 2)

    def test_R15_merge_with_pre_period_segment(self):
        r = inv([seg("team", date(2026, 3, 1), 1), seg("team", d(11), 1)])
        self.assertEqual(summary(r), [("team", APR1, MAY1, 30, 1, Decimal("30.00"))])

    def test_A3_merged_line_rounded_once(self):
        prices = {"p": "0.10"}
        merged = inv([seg("p", d(1), 1), seg("p", d(11), 1), seg("p", d(21), 1)], prices=prices)
        self.assertEqual(merged["subtotal"], Decimal("0.10"))
        self.assertEqual(len(merged["lines"]), 1)

    def test_R15_noop_change_does_not_alter_bill_property(self):
        prices = {"p": "17.37", "q": "3.33"}
        for split in range(2, 30):
            base = inv([seg("p", d(1), 3)], prices=prices)
            noop = inv([seg("p", d(1), 3), seg("p", d(split), 3)], prices=prices)
            with self.subTest(split=split):
                self.assertEqual(base, noop)

    def test_R16_half_cent_rounds_up(self):
        r = inv([seg("p", APR1, 1)], prices={"p": "2.345"}, start=APR1, end=d(2))
        self.assertEqual(r["lines"][0]["amount"], Decimal("2.35"))

    def test_R16_half_up_not_bankers(self):
        r = inv([seg("p", APR1, 1)], prices={"p": "0.025"}, start=APR1, end=d(2))
        self.assertEqual(r["lines"][0]["amount"], Decimal("0.03"))

    def test_R16_formula_with_fraction(self):
        r = inv([seg("team", d(1), 1), seg("pro", d(2), 1)], prices={"team": "10.00", "pro": "10.00"}, start=APR1, end=d(4))
        self.assertEqual([l["amount"] for l in r["lines"]], [Decimal("3.33"), Decimal("6.67")])

    def test_R17_subtotal_is_sum_of_rounded_lines(self):
        prices = {"a": "0.10", "b": "0.10", "c": "0.10"}
        r = inv([seg("a", d(1), 1), seg("b", d(11), 1), seg("c", d(21), 1)], prices=prices)
        self.assertEqual([l["amount"] for l in r["lines"]], [Decimal("0.03")] * 3)
        self.assertEqual(r["subtotal"], Decimal("0.09"))

    def test_R18_free_plan_line_omitted(self):
        r = inv([seg("free", d(1), 5), seg("team", d(11), 1)])
        self.assertEqual([l["plan"] for l in r["lines"]], ["team"])

    def test_R18_tiny_stretch_rounding_to_zero_omitted(self):
        r = inv([seg("cheap", d(1), 1), seg("team", d(2), 1)])
        self.assertEqual([l["plan"] for l in r["lines"]], ["team"])

    def test_R2_R16_exact_decimal_property(self):
        prices = {"p": "0.07"}
        for days in range(1, 31):
            r = inv([seg("p", d(1), 9), seg("pro", d(1 + days), 1)] if days < 30 else [seg("p", d(1), 9)], prices={**prices, "pro": "60.00"})
            line = r["lines"][0]
            expected = (Decimal("0.07") * 9 * days / 30).quantize(Decimal("0.01"), rounding="ROUND_HALF_UP")
            with self.subTest(days=days):
                if expected == 0:
                    self.assertNotEqual(line["plan"], "p")
                else:
                    self.assertEqual(line["amount"], expected)


class CreditAndTax(unittest.TestCase):
    def test_R20_credit_smaller_than_subtotal(self):
        r = inv([seg("team", d(1), 1)], credit=Decimal("10.00"))
        self.assertEqual(r["credit_applied"], Decimal("10.00"))
        self.assertEqual(r["total"], Decimal("20.00"))

    def test_R20_credit_capped_at_subtotal(self):
        r = inv([seg("team", d(1), 1)], credit=Decimal("100.00"))
        self.assertEqual(r["credit_applied"], Decimal("30.00"))
        self.assertEqual(r["total"], Decimal("0.00"))

    def test_R20_credit_equal_to_subtotal(self):
        r = inv([seg("team", d(1), 1)], credit=Decimal("30.00"), tax_rate=Decimal("0.1"))
        self.assertEqual(r["credit_applied"], Decimal("30.00"))
        self.assertEqual(r["tax"], Decimal("0.00"))

    def test_R21_tax_after_credit(self):
        r = inv([seg("team", d(1), 1)], credit=Decimal("10.00"), tax_rate=Decimal("0.2"))
        self.assertEqual(r["tax"], Decimal("4.00"))
        self.assertEqual(r["total"], Decimal("24.00"))

    def test_R21_tax_rounded_half_up(self):
        r = inv([seg("p", APR1, 1)], prices={"p": "0.50"}, start=APR1, end=d(2), tax_rate=Decimal("0.05"))
        self.assertEqual(r["tax"], Decimal("0.03"))
        self.assertEqual(r["total"], Decimal("0.53"))

    def test_R22_total_formula_property(self):
        for credit in ("0", "5.55", "29.99", "30.00", "45.00"):
            for rate in ("0", "0.0825", "0.2"):
                r = inv([seg("team", d(1), 1)], credit=Decimal(credit), tax_rate=Decimal(rate))
                with self.subTest(credit=credit, rate=rate):
                    self.assertEqual(r["total"], r["subtotal"] - r["credit_applied"] + r["tax"])
                    self.assertGreaterEqual(r["total"], 0)


class Shape(unittest.TestCase):
    def test_R23_line_keys_and_types(self):
        r = inv([seg("team", d(1), 2)])
        line = r["lines"][0]
        self.assertEqual(set(line), {"plan", "start", "end", "days", "quantity", "amount"})
        self.assertIs(type(line["start"]), date)
        self.assertIs(type(line["end"]), date)
        self.assertIs(type(line["days"]), int)
        self.assertIs(type(line["quantity"]), int)
        self.assertIsInstance(line["amount"], Decimal)
        self.assertIsInstance(r["lines"], list)

    def test_R24_R25_money_types_and_two_places(self):
        r = inv([seg("team", d(1), 1)], credit=Decimal("1"), tax_rate=Decimal("0.1"))
        for key in ("subtotal", "credit_applied", "tax", "total"):
            self.assertIsInstance(r[key], Decimal)
            self.assertEqual(r[key].as_tuple().exponent, -2, key)
        self.assertEqual(r["lines"][0]["amount"].as_tuple().exponent, -2)
        self.assertEqual(set(r), {"lines", "subtotal", "credit_applied", "tax", "total"})

    def test_A11_inputs_not_mutated_and_iterables_accepted(self):
        segments = [seg("pro", d(11), 1), seg("team", d(1), 2)]
        before = copy.deepcopy(segments)
        prices = dict(PRICES)
        inv(segments, prices=prices)
        self.assertEqual(segments, before)
        self.assertEqual(prices, PRICES)
        r = inv(iter(segments))
        self.assertEqual(r["subtotal"], Decimal("60.00"))


if __name__ == "__main__":
    unittest.main()
