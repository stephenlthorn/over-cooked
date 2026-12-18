import unittest
from decimal import Decimal

from throttle import (
    Decision,
    OutOfOrderError,
    SlidingWindowLimiter,
    ThrottleError,
    backoff_delay,
    backoff_schedule,
    next_delay_ms,
    retry_budget,
)

D = Decimal


class LimiterWindow(unittest.TestCase):
    def test_allows_up_to_limit_then_denies(self):
        lim = SlidingWindowLimiter(2, 10)
        self.assertTrue(lim.check("u", 0).allowed)
        self.assertTrue(lim.check("u", 1).allowed)
        self.assertFalse(lim.check("u", 2).allowed)

    def test_spec_example_denied_retry_after(self):
        lim = SlidingWindowLimiter(2, 10)
        lim.check("u", 0)
        lim.check("u", 3)
        self.assertEqual(lim.check("u", 5), Decision(False, D("5")))

    def test_hit_stops_counting_exactly_at_t_plus_window(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        just_before = lim.check("u", D("9.999"))
        self.assertFalse(just_before.allowed)
        self.assertEqual(just_before.retry_after, D("0.001"))
        self.assertTrue(lim.check("u", 10).allowed)

    def test_denied_check_does_not_record_a_hit(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        self.assertFalse(lim.check("u", 5).allowed)
        self.assertTrue(lim.check("u", 10).allowed)

    def test_retry_after_uses_oldest_counted_hit_not_expired_ones(self):
        lim = SlidingWindowLimiter(2, 10)
        lim.check("u", 0)
        lim.check("u", 6)
        lim.check("u", 12)
        d = lim.check("u", 13)
        self.assertEqual(d, Decision(False, D("3")))

    def test_fractional_decimal_window_and_times(self):
        lim = SlidingWindowLimiter(1, D("0.5"))
        lim.check("u", D("1.25"))
        self.assertEqual(lim.check("u", D("1.5")).retry_after, D("0.25"))
        self.assertTrue(lim.check("u", D("1.75")).allowed)

    def test_keys_are_case_sensitive_and_not_stripped(self):
        lim = SlidingWindowLimiter(1, 10)
        for key in ("A", "a", "a ", " a"):
            self.assertTrue(lim.check(key, 0).allowed, key)
        self.assertEqual(len(lim), 4)

    def test_empty_string_is_a_valid_key(self):
        lim = SlidingWindowLimiter(1, 10)
        self.assertTrue(lim.check("", 0).allowed)
        self.assertFalse(lim.check("", 1).allowed)


class LimiterPeekRemaining(unittest.TestCase):
    def test_peek_reports_without_recording_or_creating_key(self):
        lim = SlidingWindowLimiter(1, 10)
        self.assertTrue(lim.peek("u", 0).allowed)
        self.assertTrue(lim.peek("u", 0).allowed)
        self.assertEqual(len(lim), 0)
        self.assertTrue(lim.check("u", 0).allowed)
        self.assertFalse(lim.check("u", 1).allowed)

    def test_peek_denied_matches_denied_check(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        peeked = lim.peek("u", 5)
        self.assertEqual(peeked, Decision(False, D("5")))
        self.assertEqual(lim.check("u", 5), peeked)

    def test_remaining_counts_down_and_unknown_key_gets_full_limit(self):
        lim = SlidingWindowLimiter(3, 10)
        self.assertEqual(lim.remaining("u", 0), 3)
        lim.check("u", 0)
        lim.check("u", 1)
        self.assertEqual(lim.remaining("u", 1), 1)
        lim.check("u", 2)
        lim.check("u", 3)
        self.assertEqual(lim.remaining("u", 3), 0)
        self.assertIsInstance(lim.remaining("u", 3), int)

    def test_remaining_boundary_at_expiry(self):
        lim = SlidingWindowLimiter(2, 10)
        lim.check("u", 0)
        self.assertEqual(lim.remaining("u", 9), 1)
        self.assertEqual(lim.remaining("u", 10), 2)

class LimiterOrdering(unittest.TestCase):
    def test_earlier_timestamp_for_same_key_raises_out_of_order(self):
        lim = SlidingWindowLimiter(5, 10)
        lim.check("u", 10)
        with self.assertRaises(OutOfOrderError):
            lim.check("u", 9)

    def test_equal_timestamp_is_not_out_of_order(self):
        lim = SlidingWindowLimiter(5, 10)
        lim.check("u", 10)
        self.assertTrue(lim.check("u", 10).allowed)

    def test_denied_check_still_advances_the_remembered_timestamp(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        lim.check("u", 5)
        with self.assertRaises(OutOfOrderError):
            lim.check("u", 3)

    def test_peek_and_remaining_enforce_ordering(self):
        lim = SlidingWindowLimiter(5, 10)
        lim.check("u", 5)
        with self.assertRaises(OutOfOrderError):
            lim.peek("u", 4)
        with self.assertRaises(OutOfOrderError):
            lim.remaining("u", 4)

    def test_peek_and_remaining_do_not_advance_the_remembered_timestamp(self):
        lim = SlidingWindowLimiter(5, 100)
        lim.check("u", 0)
        lim.peek("u", 50)
        lim.remaining("u", 60)
        self.assertTrue(lim.check("u", 5).allowed)

    def test_out_of_order_error_wins_over_a_denial(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        lim.check("u", 5)
        with self.assertRaises(OutOfOrderError):
            lim.check("u", 3)

    def test_failed_calls_change_nothing(self):
        lim = SlidingWindowLimiter(2, 10)
        lim.check("u", 10)
        with self.assertRaises(OutOfOrderError):
            lim.check("u", 9)
        with self.assertRaises(ThrottleError):
            lim.check("new", 1.5)
        self.assertEqual(lim.keys(), ("u",))
        self.assertTrue(lim.check("u", 10).allowed)
        self.assertFalse(lim.check("u", 10).allowed)

    def test_forget_clears_history_and_remembered_timestamp(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 10)
        self.assertTrue(lim.forget("u"))
        self.assertTrue(lim.check("u", 1).allowed)

    def test_keys_in_creation_order_and_contains(self):
        lim = SlidingWindowLimiter(5, 10)
        lim.check("b", 0)
        lim.check("a", 1)
        lim.check("b", 2)
        self.assertEqual(lim.keys(), ("b", "a"))
        self.assertIsInstance(lim.keys(), tuple)
        self.assertIn("a", lim)
        self.assertNotIn("zzz", lim)
        self.assertNotIn(5, lim)
        self.assertNotIn(None, lim)


class LimiterErrors(unittest.TestCase):
    def assertThrottle(self, fn):
        with self.assertRaises(ThrottleError) as cm:
            fn()
        self.assertTrue(str(cm.exception).startswith("throttle: "), str(cm.exception))

    def test_non_str_keys_rejected_everywhere_with_prefix(self):
        lim = SlidingWindowLimiter(1, 10)
        for bad in (None, 5, b"a"):
            self.assertThrottle(lambda: lim.check(bad, 0))
            self.assertThrottle(lambda: lim.peek(bad, 0))
            self.assertThrottle(lambda: lim.remaining(bad, 0))
            self.assertThrottle(lambda: lim.forget(bad))

    def test_float_str_none_and_nonfinite_timestamps_rejected(self):
        lim = SlidingWindowLimiter(1, 10)
        for bad in (1.5, "3", None, D("NaN"), D("Infinity"), D("-Infinity")):
            self.assertThrottle(lambda: lim.check("u", bad))
            self.assertThrottle(lambda: lim.peek("u", bad))

    def test_out_of_order_error_is_a_throttle_error_and_value_error_with_prefix(self):
        self.assertTrue(issubclass(OutOfOrderError, ThrottleError))
        self.assertTrue(issubclass(ThrottleError, ValueError))
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 5)
        with self.assertRaises(OutOfOrderError) as cm:
            lim.check("u", 4)
        self.assertTrue(str(cm.exception).startswith("throttle: "))

    def test_bad_window_rejected(self):
        for bad in (0, -1, D("0"), D("-0.5"), 1.5, "10", None, D("NaN")):
            self.assertThrottle(lambda: SlidingWindowLimiter(1, bad))


class LimiterEviction(unittest.TestCase):
    def test_least_recently_checked_key_is_evicted(self):
        lim = SlidingWindowLimiter(5, 100, max_keys=3)
        lim.check("a", 0)
        lim.check("b", 1)
        lim.check("c", 2)
        lim.check("a", 3)
        lim.check("d", 4)
        self.assertEqual(lim.keys(), ("a", "c", "d"))

    def test_eviction_tie_goes_to_earliest_created_key(self):
        lim = SlidingWindowLimiter(5, 100, max_keys=2)
        lim.check("a", 0)
        lim.check("b", 0)
        lim.check("c", 1)
        self.assertEqual(lim.keys(), ("b", "c"))

    def test_denied_check_counts_as_recent_use(self):
        lim = SlidingWindowLimiter(1, 100, max_keys=2)
        lim.check("a", 0)
        lim.check("b", 1)
        self.assertFalse(lim.check("a", 2).allowed)
        lim.check("c", 3)
        self.assertEqual(lim.keys(), ("a", "c"))

    def test_peek_and_remaining_do_not_count_as_recent_use(self):
        lim = SlidingWindowLimiter(5, 100, max_keys=2)
        lim.check("a", 0)
        lim.check("b", 1)
        lim.peek("a", 5)
        lim.remaining("a", 5)
        lim.check("c", 6)
        self.assertEqual(lim.keys(), ("b", "c"))

    def test_all_expired_keys_are_dropped_not_just_enough(self):
        lim = SlidingWindowLimiter(5, 10, max_keys=3)
        lim.check("a", 0)
        lim.check("b", 1)
        lim.check("c", 2)
        lim.check("d", 20)
        self.assertEqual(lim.keys(), ("d",))

    def test_expired_keys_dropped_first_so_live_keys_survive(self):
        lim = SlidingWindowLimiter(5, 10, max_keys=3)
        lim.check("a", 0)
        lim.check("b", 5)
        lim.check("c", 6)
        lim.check("d", 12)
        self.assertEqual(lim.keys(), ("b", "c", "d"))

    def test_checking_an_existing_key_never_evicts(self):
        lim = SlidingWindowLimiter(5, 10, max_keys=2)
        lim.check("a", 0)
        lim.check("b", 1)
        lim.check("a", 50)
        self.assertEqual(lim.keys(), ("a", "b"))

    def test_expired_keys_stay_listed_until_room_is_needed(self):
        lim = SlidingWindowLimiter(5, 10, max_keys=5)
        lim.check("a", 0)
        lim.peek("a", 100)
        lim.remaining("a", 100)
        self.assertEqual(lim.keys(), ("a",))
        lim.check("b", 100)
        self.assertEqual(lim.keys(), ("a", "b"))

    def test_evicted_key_returns_as_a_fresh_key(self):
        lim = SlidingWindowLimiter(1, 100, max_keys=2)
        lim.check("a", 10)
        lim.check("b", 11)
        lim.check("c", 12)
        self.assertNotIn("a", lim)
        self.assertTrue(lim.check("a", 1).allowed)
        self.assertEqual(lim.keys(), ("c", "a"))


class Backoff(unittest.TestCase):
    def test_default_schedule(self):
        self.assertEqual(backoff_schedule(4), (100, 200, 400, 800))

    def test_ties_round_up_not_to_even(self):
        self.assertEqual(backoff_schedule(4, base_ms=3, factor=D("1.5")), (3, 5, 7, 10))
        self.assertEqual(backoff_schedule(2, base_ms=1, factor=D("1.5")), (1, 2))

    def test_each_delay_comes_from_the_exact_value_not_the_rounded_previous_one(self):
        self.assertEqual(backoff_delay(3, base_ms=3, factor=D("1.5")), 7)
        self.assertEqual(backoff_delay(4, base_ms=5, factor=D("1.5")), 17)

    def test_exact_arithmetic_for_huge_values(self):
        self.assertEqual(backoff_delay(3, base_ms=10**20, factor=D("1.1")), 121 * 10**18)

    def test_cap_is_a_ceiling(self):
        self.assertEqual(backoff_schedule(5, cap_ms=500), (100, 200, 400, 500, 500))

    def test_min_is_a_floor(self):
        self.assertEqual(backoff_schedule(4, base_ms=10, min_ms=50), (50, 50, 50, 80))

    def test_cap_beats_floor_when_floor_is_larger(self):
        self.assertEqual(backoff_schedule(3, min_ms=300, cap_ms=200), (200, 200, 200))

    def test_factor_one_gives_constant_delays(self):
        self.assertEqual(backoff_schedule(3, base_ms=70, factor=1), (70, 70, 70))

    def test_factor_below_one_or_float_rejected(self):
        for bad in (D("0.99"), 0, 1.5, 2.0, "2", None):
            with self.assertRaises(ThrottleError):
                backoff_delay(1, factor=bad)

    def test_all_arguments_validated_even_for_zero_retries(self):
        with self.assertRaises(ThrottleError):
            backoff_schedule(0, factor=D("0.5"))
        with self.assertRaises(ThrottleError) as cm:
            backoff_schedule(0, base_ms=-5)
        self.assertTrue(str(cm.exception).startswith("throttle: "))


class RetryBudget(unittest.TestCase):
    def test_longest_prefix_within_budget_inclusive(self):
        self.assertEqual(retry_budget((100, 200, 300), 600), (100, 200, 300))
        self.assertEqual(retry_budget((100, 200, 300), 599), (100, 200))

    def test_stops_at_first_delay_that_does_not_fit(self):
        self.assertEqual(retry_budget((300, 900, 100), 500), (300,))

    def test_zero_delays_fit_even_with_zero_budget(self):
        self.assertEqual(retry_budget((0, 0, 5), 0), (0, 0))
        self.assertEqual(retry_budget((5,), 0), ())

    def test_clip_replaces_first_overflowing_delay_with_remainder(self):
        self.assertEqual(retry_budget((300, 300, 300), 700, clip=True), (300, 300, 100))

    def test_clip_adds_no_zero_length_tail_when_budget_is_exactly_used(self):
        self.assertEqual(retry_budget((300, 300, 300), 600, clip=True), (300, 300))
        self.assertEqual(retry_budget((300, 300), 600, clip=True), (300, 300))

    def test_returns_tuple_accepts_generator_and_does_not_mutate_input(self):
        delays = [100, 200, 300]
        out = retry_budget(delays, 250)
        self.assertEqual(delays, [100, 200, 300])
        self.assertIsInstance(out, tuple)
        self.assertEqual(retry_budget((d for d in (1, 2, 3)), 3), (1, 2))

    def test_negative_delay_anywhere_is_rejected_even_past_the_cutoff(self):
        with self.assertRaises(ThrottleError) as cm:
            retry_budget((100, 900, -1), 500)
        self.assertTrue(str(cm.exception).startswith("throttle: "))

class NextDelay(unittest.TestCase):
    def test_allowed_decision_is_ignored(self):
        self.assertEqual(next_delay_ms(2, Decision(True, D("9"))), 200)

    def test_denied_retry_after_rounds_up_to_next_millisecond(self):
        self.assertEqual(next_delay_ms(1, Decision(False, D("2.0004"))), 2001)

    def test_exact_millisecond_retry_after_is_not_bumped(self):
        self.assertEqual(next_delay_ms(1, Decision(False, D("1.5"))), 1500)
        self.assertEqual(next_delay_ms(1, Decision(False, D("1.000"))), 1000)

    def test_cap_does_not_limit_retry_after(self):
        self.assertEqual(next_delay_ms(6, Decision(False, D("3")), cap_ms=500), 3000)

    def test_backoff_part_is_still_capped_when_it_wins(self):
        self.assertEqual(next_delay_ms(6, Decision(False, D("0.05")), cap_ms=500), 500)

    def test_non_decision_objects_rejected(self):
        for bad in ({"allowed": False}, True, "no", 5):
            with self.assertRaises(ThrottleError) as cm:
                next_delay_ms(1, bad)
            self.assertTrue(str(cm.exception).startswith("throttle: "))

    def test_works_with_a_real_denied_decision_from_the_limiter(self):
        lim = SlidingWindowLimiter(1, 10)
        lim.check("u", 0)
        denied = lim.check("u", D("2.0004"))
        self.assertEqual(next_delay_ms(1, denied), 8000)
        lim2 = SlidingWindowLimiter(1, D("1.0001"))
        lim2.check("u", 0)
        self.assertEqual(next_delay_ms(1, lim2.check("u", 0)), 1001)


if __name__ == "__main__":
    unittest.main()
