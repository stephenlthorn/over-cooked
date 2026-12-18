import copy
import unittest
from datetime import date
from decimal import Decimal

import billing
from billing import (BillingError, Charge, Credit, CreditError, PeriodError, Settlement,
                     apply_credits, prorate, refund_unused, split_evenly, tax)

D = Decimal
FEB1, MAR1 = date(2024, 2, 1), date(2024, 3, 1)


def pr(amount="30.00", use_from=date(2024, 2, 10), use_to=date(2024, 2, 19)):
    return prorate(D(amount), FEB1, MAR1, use_from, use_to)


def rf(amount="29.00", cancelled=date(2024, 2, 10), start=FEB1, end=MAR1):
    return refund_unused(D(amount), start, end, cancelled)


def ch(*amounts):
    return [Charge(f"c{i}", D(a)) for i, a in enumerate(amounts)]


ON = date(2024, 5, 1)


class Prorate(unittest.TestCase):
    def test_spec_example_ten_of_twenty_nine_days(self):
        self.assertEqual(pr(), D("10.34"))

    def test_usage_range_is_end_inclusive_single_day(self):
        self.assertEqual(pr("29.00", date(2024, 2, 5), date(2024, 2, 5)), D("1.00"))

    def test_period_end_day_itself_is_not_part_of_period(self):
        self.assertEqual(pr("29.00", date(2024, 2, 1), MAR1), D("29.00"))
        self.assertEqual(pr("29.00", MAR1, MAR1), D("0.00"))

    def test_usage_outside_period_is_zero_not_error(self):
        self.assertEqual(pr("29.00", date(2023, 1, 1), date(2023, 1, 5)), D("0.00"))
        self.assertEqual(str(pr("29.00", date(2025, 1, 1), date(2025, 1, 5))), "0.00")

    def test_rounding_is_half_up_on_ties(self):
        self.assertEqual(prorate(D("0.05"), FEB1, date(2024, 2, 3), FEB1, FEB1), D("0.03"))

    def test_negative_amount_ties_round_away_from_zero(self):
        self.assertEqual(prorate(D("-0.05"), FEB1, date(2024, 2, 3), FEB1, FEB1), D("-0.03"))

    def test_rounded_once_at_the_end_not_per_day(self):
        self.assertEqual(prorate(D("1.00"), FEB1, date(2024, 2, 4), FEB1, date(2024, 2, 2)), D("0.67"))

    def test_int_amount_is_type_error(self):
        with self.assertRaises(TypeError):
            prorate(30, FEB1, MAR1, FEB1, FEB1)

    def test_type_error_wins_over_period_error(self):
        with self.assertRaises(TypeError):
            prorate(30, MAR1, FEB1, FEB1, FEB1)

    def test_period_end_not_after_start_is_period_error(self):
        for end in (FEB1, date(2024, 1, 1)):
            with self.assertRaises(PeriodError):
                prorate(D("1"), FEB1, end, FEB1, FEB1)

    def test_use_to_before_use_from_is_period_error(self):
        with self.assertRaises(PeriodError):
            pr("1.00", date(2024, 2, 5), date(2024, 2, 4))

class Refund(unittest.TestCase):
    def test_cancel_day_counts_as_used(self):
        self.assertEqual(rf(), D("19.00"))

    def test_cancel_on_last_day_refunds_nothing(self):
        self.assertEqual(rf(cancelled=date(2024, 2, 29)), D("0.00"))

    def test_cancel_before_period_is_full_refund(self):
        self.assertEqual(rf(cancelled=date(2024, 1, 1)), D("29.00"))

    def test_refund_truncated_not_half_up(self):
        self.assertEqual(refund_unused(D("10.00"), FEB1, date(2024, 2, 4), FEB1), D("6.66"))

    def test_refund_just_below_minimum_is_zero(self):
        self.assertEqual(refund_unused(D("0.99"), FEB1, date(2024, 2, 3), FEB1), D("0.00"))

    def test_refund_of_exactly_fifty_cents_is_paid(self):
        self.assertEqual(refund_unused(D("1.00"), FEB1, date(2024, 2, 3), FEB1), D("0.50"))

    def test_full_refund_is_exempt_from_minimum(self):
        self.assertEqual(rf("0.40", cancelled=date(2024, 1, 15)), D("0.40"))

    def test_small_partial_refund_is_zeroed_but_amount_itself_is_not_error(self):
        self.assertEqual(rf("0.40", cancelled=date(2024, 2, 10)), D("0.00"))

    def test_non_decimal_amount_is_type_error(self):
        with self.assertRaises(TypeError):
            refund_unused(29, FEB1, MAR1, FEB1)

    def test_zero_or_negative_amount_is_plain_billing_error(self):
        for a in ("0", "-5.00"):
            with self.assertRaises(BillingError) as cm:
                refund_unused(D(a), FEB1, MAR1, FEB1)
            self.assertIs(type(cm.exception), BillingError)
            self.assertTrue(str(cm.exception).startswith("billing: "))

    def test_type_error_is_checked_before_period(self):
        with self.assertRaises(TypeError):
            refund_unused(1, MAR1, FEB1, FEB1)


class ApplyCredits(unittest.TestCase):
    def test_spec_example(self):
        s = apply_credits(
            [Charge("pro", D("10.00"))],
            [Credit("a", D("4.00"), None), Credit("b", D("3.00"), date(2024, 5, 1))],
            ON,
        )
        self.assertEqual(s.credits_used, (("b", D("3.00")), ("a", D("4.00"))))
        self.assertEqual(s.amount_due, D("3.00"))
        self.assertEqual(s.remaining, ())
        self.assertEqual(s.charges_total, D("10.00"))

    def test_credit_expiring_on_the_day_is_usable(self):
        s = apply_credits(ch("5.00"), [Credit("a", D("5.00"), ON)], ON)
        self.assertEqual(s.amount_due, D("0.00"))

    def test_credit_expired_yesterday_is_ignored_and_dropped_from_remaining(self):
        s = apply_credits(ch("5.00"), [Credit("a", D("5.00"), date(2024, 4, 30))], ON)
        self.assertEqual(s.amount_due, D("5.00"))
        self.assertEqual(s.credits_used, ())
        self.assertEqual(s.remaining, ())

    def test_soonest_expiry_first_none_last(self):
        credits = [Credit("n", D("2.00"), None), Credit("late", D("2.00"), date(2024, 9, 1)),
                   Credit("soon", D("2.00"), date(2024, 6, 1))]
        s = apply_credits(ch("5.00"), credits, ON)
        self.assertEqual(s.credits_used, (("soon", D("2.00")), ("late", D("2.00")), ("n", D("1.00"))))

    def test_same_expiry_consumed_in_input_order(self):
        credits = [Credit("x", D("2.00"), date(2024, 6, 1)), Credit("y", D("2.00"), date(2024, 6, 1))]
        s = apply_credits(ch("3.00"), credits, ON)
        self.assertEqual(s.credits_used, (("x", D("2.00")), ("y", D("1.00"))))

    def test_remaining_is_in_input_order_not_consumption_order(self):
        credits = [Credit("a", D("10.00"), None), Credit("b", D("10.00"), date(2024, 6, 1))]
        s = apply_credits(ch("12.00"), credits, ON)
        self.assertEqual(s.credits_used, (("b", D("10.00")), ("a", D("2.00"))))
        self.assertEqual(s.remaining, (Credit("a", D("8.00"), None),))

    def test_partially_used_credit_keeps_id_and_expiry(self):
        s = apply_credits(ch("1.00"), [Credit("a", D("5.00"), date(2025, 1, 1))], ON)
        self.assertEqual(s.remaining, (Credit("a", D("4.00"), date(2025, 1, 1)),))

    def test_unused_credits_stay_in_remaining_and_not_in_used(self):
        credits = [Credit("a", D("5.00"), date(2024, 6, 1)), Credit("b", D("5.00"), None)]
        s = apply_credits(ch("2.00"), credits, ON)
        self.assertEqual(s.credits_used, (("a", D("2.00")),))
        self.assertEqual([c.id for c in s.remaining], ["a", "b"])

    def test_drained_credit_is_left_out_of_remaining(self):
        s = apply_credits(ch("5.00"), [Credit("a", D("5.00"), None), Credit("b", D("1.00"), None)], ON)
        self.assertEqual([c.id for c in s.remaining], ["b"])

    def test_credits_never_push_amount_due_below_zero(self):
        s = apply_credits(ch("1.00"), [Credit("a", D("100.00"), None)], ON)
        self.assertEqual(s.amount_due, D("0.00"))
        self.assertEqual(str(s.amount_due), "0.00")

    def test_charges_are_rounded_half_up_before_summing(self):
        s = apply_credits(ch("0.005", "0.005", "0.004"), [], ON)
        self.assertEqual(s.charges_total, D("0.02"))

    def test_negative_charge_reduces_total(self):
        s = apply_credits(ch("10.00", "-4.00"), [Credit("a", D("20.00"), None)], ON)
        self.assertEqual(s.charges_total, D("6.00"))
        self.assertEqual(s.credits_used, (("a", D("6.00")),))

    def test_negative_total_uses_no_credit_and_stays_negative(self):
        credits = [Credit("a", D("3.00"), None)]
        s = apply_credits(ch("2.00", "-7.00"), credits, ON)
        self.assertEqual(s.amount_due, D("-5.00"))
        self.assertEqual(s.credits_used, ())
        self.assertEqual(s.remaining, tuple(credits))

    def test_empty_charges(self):
        s = apply_credits([], [Credit("a", D("3.00"), None)], ON)
        self.assertEqual((s.charges_total, s.amount_due, s.credits_used), (D("0.00"), D("0.00"), ()))
        self.assertEqual(str(s.charges_total), "0.00")

    def test_non_positive_credit_is_credit_error(self):
        for a in ("0.00", "-1.00"):
            with self.assertRaises(CreditError) as cm:
                apply_credits(ch("1.00"), [Credit("a", D(a), None)], ON)
            self.assertTrue(str(cm.exception).startswith("billing: "))

    def test_duplicate_id_is_credit_error(self):
        with self.assertRaises(CreditError):
            apply_credits(ch("1.00"), [Credit("a", D("1.00"), None), Credit("a", D("2.00"), None)], ON)

    def test_ids_are_case_sensitive(self):
        s = apply_credits(ch("5.00"), [Credit("A", D("1.00"), None), Credit("a", D("1.00"), None)], ON)
        self.assertEqual(len(s.credits_used), 2)

    def test_expired_credits_are_validated_too(self):
        with self.assertRaises(CreditError):
            apply_credits(ch("1.00"), [Credit("a", D("0"), date(2020, 1, 1))], ON)
        with self.assertRaises(CreditError):
            apply_credits(ch("1.00"), [Credit("a", D("1"), date(2020, 1, 1)), Credit("a", D("1"), None)], ON)

    def test_inputs_are_not_mutated(self):
        charges = ch("5.00", "1.00")
        credits = [Credit("a", D("1.00"), None), Credit("b", D("9.00"), date(2024, 6, 1))]
        before = copy.deepcopy((charges, credits))
        apply_credits(charges, credits, ON)
        self.assertEqual((charges, credits), before)


class SplitEvenly(unittest.TestCase):
    def test_extra_cents_go_to_earliest_shares(self):
        self.assertEqual(split_evenly(D("0.10"), 3), (D("0.04"), D("0.03"), D("0.03")))

    def test_several_extra_cents(self):
        self.assertEqual(split_evenly(D("0.05"), 3), (D("0.02"), D("0.02"), D("0.01")))

    def test_negative_total_gives_extra_magnitude_to_earliest(self):
        self.assertEqual(split_evenly(D("-0.10"), 3), (D("-0.04"), D("-0.03"), D("-0.03")))

    def test_single_part_returns_total(self):
        r = split_evenly(D("1.5"), 1)
        self.assertEqual(r, (D("1.50"),))
        self.assertEqual(str(r[0]), "1.50")

    def test_more_parts_than_cents(self):
        self.assertEqual(split_evenly(D("0.02"), 4), (D("0.01"), D("0.01"), D("0.00"), D("0.00")))

    def test_parts_below_one_is_billing_error(self):
        for p in (0, -2):
            with self.assertRaises(BillingError) as cm:
                split_evenly(D("1.00"), p)
            self.assertTrue(str(cm.exception).startswith("billing: "))

    def test_sub_cent_total_is_rejected_not_rounded(self):
        with self.assertRaises(BillingError):
            split_evenly(D("1.005"), 2)

    def test_trailing_zero_sub_cent_digits_are_fine(self):
        self.assertEqual(split_evenly(D("1.500"), 2), (D("0.75"), D("0.75")))


class Tax(unittest.TestCase):
    def test_per_line_is_the_default_and_rounds_each_line(self):
        c = ch("0.10", "0.10", "0.10")
        self.assertEqual(tax(c, D("0.05")), D("0.03"))


    def test_modes_can_differ(self):
        c = ch("0.10", "0.10")
        self.assertEqual(tax(c, D("0.05"), "per_line"), D("0.02"))
        self.assertEqual(tax(c, D("0.05"), "per_total"), D("0.01"))

    def test_amounts_are_rounded_before_taxing_in_both_modes(self):
        c = ch("1.005")
        self.assertEqual(tax(c, D("0.50"), "per_line"), D("0.51"))
        self.assertEqual(tax(c, D("0.50"), "per_total"), D("0.51"))

    def test_negative_lines_use_half_up_away_from_zero(self):
        self.assertEqual(tax(ch("-0.10"), D("0.05")), D("-0.01"))

    def test_mode_is_case_sensitive(self):
        for m in ("Per_Line", "PER_TOTAL", "per line", ""):
            with self.assertRaises(BillingError):
                tax(ch("1.00"), D("0.1"), m)

    def test_negative_rate_is_billing_error(self):
        with self.assertRaises(BillingError):
            tax(ch("1.00"), D("-0.01"))

    def test_zero_rate_and_rate_above_one_are_fine(self):
        self.assertEqual(tax(ch("1.00"), D("0")), D("0.00"))
        self.assertEqual(tax(ch("1.00"), D("2.5")), D("2.50"))

    def test_non_decimal_rate_is_type_error(self):
        with self.assertRaises(TypeError):
            tax(ch("1.00"), 0.1)

    def test_empty_list_is_zero_with_two_places(self):
        self.assertEqual(str(tax([], D("0.1"))), "0.00")
        self.assertEqual(str(tax([], D("0.1"), "per_total")), "0.00")

if __name__ == "__main__":
    unittest.main()
