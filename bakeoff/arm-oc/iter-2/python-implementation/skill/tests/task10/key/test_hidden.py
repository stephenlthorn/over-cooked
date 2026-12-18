import dataclasses
import unittest
from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

from schedule import Rule, ScheduleError, count_between, describe, next_after, occurrences

UTC = timezone.utc
NY = "America/New_York"


def u(y, mo, d, h=0, mi=0, s=0):
    return datetime(y, mo, d, h, mi, s, tzinfo=UTC)


def L(y, mo, d, h=0, mi=0, s=0):
    return datetime(y, mo, d, h, mi, s)


def utcs(result):
    return [r.astimezone(UTC) for r in result]


def occ(rule, lo, hi):
    return utcs(occurrences(rule, lo, hi))


def daily(start, tz="UTC", **kw):
    return Rule("daily", start, tz, **kw)


def weekly(start, tz="UTC", **kw):
    return Rule("weekly", start, tz, **kw)


def monthly(start, tz="UTC", **kw):
    return Rule("monthly", start, tz, **kw)


class WindowBoundaries(unittest.TestCase):
    RULE = daily(L(2024, 1, 1, 9), NY)

    def test_occurrences_include_start_and_exclude_end(self):
        r = occ(self.RULE, u(2024, 1, 1, 14), u(2024, 1, 4, 14))
        self.assertEqual(r, [u(2024, 1, 1, 14), u(2024, 1, 2, 14), u(2024, 1, 3, 14)])

    def test_count_between_includes_both_ends(self):
        self.assertEqual(count_between(self.RULE, u(2024, 1, 1, 14), u(2024, 1, 4, 14)), 4)

    def test_equal_start_and_end_gives_empty_occurrences_but_count_one(self):
        t = u(2024, 1, 2, 14)
        self.assertEqual(occurrences(self.RULE, t, t), ())
        self.assertEqual(count_between(self.RULE, t, t), 1)

    def test_start_after_end_is_an_error_in_both_functions(self):
        with self.assertRaises(ScheduleError):
            occurrences(self.RULE, u(2024, 1, 3), u(2024, 1, 2))
        with self.assertRaises(ScheduleError):
            count_between(self.RULE, u(2024, 1, 3), u(2024, 1, 2))

    def test_next_after_is_strictly_after(self):
        self.assertEqual(next_after(self.RULE, u(2024, 1, 1, 14)).astimezone(UTC), u(2024, 1, 2, 14))

    def test_next_after_before_rule_start_gives_first_occurrence(self):
        self.assertEqual(next_after(self.RULE, u(2020, 1, 1)).astimezone(UTC), u(2024, 1, 1, 14))

    def test_occurrences_before_rule_start_are_not_produced(self):
        self.assertEqual(occ(self.RULE, u(2023, 1, 1), u(2024, 1, 1, 14)), [])

class GapHandling(unittest.TestCase):
    def test_daily_gap_time_moves_forward_by_the_gap(self):
        rule = daily(L(2024, 3, 8, 2, 30), NY)
        r = occurrences(rule, u(2024, 3, 8), u(2024, 3, 12))
        self.assertEqual(utcs(r), [u(2024, 3, 8, 7, 30), u(2024, 3, 9, 7, 30), u(2024, 3, 10, 7, 30), u(2024, 3, 11, 6, 30)])
        self.assertEqual((r[2].hour, r[2].minute, r[2].day), (3, 30, 10))

    def test_half_hour_gap_moves_forward_half_an_hour(self):
        rule = daily(L(2024, 10, 5, 2, 10), "Australia/Lord_Howe")
        r = occurrences(rule, u(2024, 10, 4), u(2024, 10, 7))
        self.assertEqual(utcs(r), [u(2024, 10, 4, 15, 40), u(2024, 10, 5, 15, 40), u(2024, 10, 6, 15, 10)])
        self.assertEqual((r[1].hour, r[1].minute), (2, 40))

    def test_gap_collisions_are_reported_once(self):
        rule = daily(L(2024, 3, 10), NY, times=[time(2, 30), time(3, 30)])
        r = occ(rule, u(2024, 3, 10), u(2024, 3, 12))
        self.assertEqual(r, [u(2024, 3, 10, 7, 30), u(2024, 3, 11, 6, 30), u(2024, 3, 11, 7, 30)])

    def test_whole_day_gap_collides_with_next_day_and_is_deduplicated(self):
        rule = daily(L(2011, 12, 29, 9), "Pacific/Apia")
        r = occ(rule, u(2011, 12, 29), u(2012, 1, 1))
        self.assertEqual(r, [u(2011, 12, 29, 19), u(2011, 12, 30, 19), u(2011, 12, 31, 19)])

    def test_weekly_gap_time_moves_forward(self):
        rule = weekly(L(2024, 3, 3, 2, 30), NY)
        self.assertEqual(occ(rule, u(2024, 3, 1), u(2024, 3, 20)), [u(2024, 3, 3, 7, 30), u(2024, 3, 10, 7, 30), u(2024, 3, 17, 6, 30)])

    def test_monthly_gap_time_moves_forward(self):
        rule = monthly(L(2024, 2, 10, 2, 30), NY)
        self.assertEqual(occ(rule, u(2024, 2, 1), u(2024, 4, 20)), [u(2024, 2, 10, 7, 30), u(2024, 3, 10, 7, 30), u(2024, 4, 10, 6, 30)])

    def test_count_between_inclusive_end_hits_shifted_instant(self):
        rule = daily(L(2024, 3, 8, 2, 30), NY)
        t = u(2024, 3, 10, 7, 30)
        self.assertEqual(count_between(rule, t, t), 1)
        self.assertEqual(occurrences(rule, t, t), ())
        self.assertEqual(count_between(rule, u(2024, 3, 10, 7, 31), u(2024, 3, 11, 6, 29)), 0)

    def test_next_after_across_a_gap_day(self):
        rule = daily(L(2024, 3, 8, 2, 30), NY)
        self.assertEqual(next_after(rule, u(2024, 3, 9, 7, 30)).astimezone(UTC), u(2024, 3, 10, 7, 30))
        self.assertEqual(next_after(rule, u(2024, 3, 10, 7, 30)).astimezone(UTC), u(2024, 3, 11, 6, 30))


class OverlapHandling(unittest.TestCase):
    def test_daily_uses_first_occurrence_of_repeated_time(self):
        rule = daily(L(2024, 11, 2, 1, 30), NY)
        self.assertEqual(occ(rule, u(2024, 11, 2), u(2024, 11, 5)), [u(2024, 11, 2, 5, 30), u(2024, 11, 3, 5, 30), u(2024, 11, 4, 6, 30)])

    def test_weekly_uses_first_occurrence_of_repeated_time(self):
        rule = weekly(L(2024, 10, 27, 1, 30), NY)
        self.assertEqual(occ(rule, u(2024, 10, 27), u(2024, 11, 11)), [u(2024, 10, 27, 5, 30), u(2024, 11, 3, 5, 30), u(2024, 11, 10, 6, 30)])

    def test_monthly_uses_second_occurrence_of_repeated_time(self):
        rule = monthly(L(2024, 10, 3, 1, 30), NY)
        self.assertEqual(occ(rule, u(2024, 10, 1), u(2024, 12, 10)), [u(2024, 10, 3, 5, 30), u(2024, 11, 3, 6, 30), u(2024, 12, 3, 6, 30)])

    def test_monthly_next_after_sees_the_second_occurrence(self):
        rule = monthly(L(2024, 10, 3, 1, 30), NY)
        self.assertEqual(next_after(rule, u(2024, 11, 3, 5, 30)).astimezone(UTC), u(2024, 11, 3, 6, 30))
        self.assertEqual(next_after(rule, u(2024, 10, 3, 5, 30)).astimezone(UTC), u(2024, 11, 3, 6, 30))

    def test_monthly_overlap_instants_count_in_window_by_instant(self):
        rule = monthly(L(2024, 10, 3, 1, 30), NY)
        self.assertEqual(occ(rule, u(2024, 11, 3, 5, 30), u(2024, 11, 3, 6, 30)), [])
        self.assertEqual(count_between(rule, u(2024, 11, 3, 5, 30), u(2024, 11, 3, 6, 30)), 1)


class MonthlyRules(unittest.TestCase):
    def test_day_31_clamps_each_month_without_carrying_over(self):
        rule = monthly(L(2024, 1, 31, 12))
        self.assertEqual(
            occ(rule, u(2024, 1, 1), u(2024, 6, 1)),
            [u(2024, 1, 31, 12), u(2024, 2, 29, 12), u(2024, 3, 31, 12), u(2024, 4, 30, 12), u(2024, 5, 31, 12)],
        )

    def test_explicit_month_day_overrides_start_day(self):
        rule = monthly(L(2024, 1, 5, 8), month_day=30)
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 4, 1)), [u(2024, 1, 30, 8), u(2024, 2, 29, 8), u(2024, 3, 30, 8)])

    def test_month_day_before_start_day_skips_the_first_month(self):
        rule = monthly(L(2024, 1, 20, 9), month_day=5)
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 4, 1)), [u(2024, 2, 5, 9), u(2024, 3, 5, 9)])

    def test_interval_counts_months_from_start_month_not_first_occurrence(self):
        rule = monthly(L(2024, 1, 20, 9), month_day=5, interval=2)
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 7, 1)), [u(2024, 3, 5, 9), u(2024, 5, 5, 9)])

    def test_interval_three_crosses_year_boundary(self):
        rule = monthly(L(2023, 11, 15, 10), interval=3)
        self.assertEqual(occ(rule, u(2023, 1, 1), u(2024, 7, 1)), [u(2023, 11, 15, 10), u(2024, 2, 15, 10), u(2024, 5, 15, 10)])

    def test_leap_day_start_with_twelve_month_interval(self):
        rule = monthly(L(2024, 2, 29, 10), interval=12)
        self.assertEqual(
            occ(rule, u(2024, 1, 1), u(2029, 1, 1)),
            [u(2024, 2, 29, 10), u(2025, 2, 28, 10), u(2026, 2, 28, 10), u(2027, 2, 28, 10), u(2028, 2, 29, 10)],
        )

class WeeklyAndDailyRules(unittest.TestCase):
    def test_empty_weekdays_means_weekday_of_start(self):
        rule = weekly(L(2024, 1, 10, 9))
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 1, 25)), [u(2024, 1, 10, 9), u(2024, 1, 17, 9), u(2024, 1, 24, 9)])

    def test_mid_week_start_with_interval_two_drops_earlier_days_of_first_week(self):
        rule = weekly(L(2024, 1, 10, 9), weekdays=(0, 4), interval=2)
        self.assertEqual(
            occ(rule, u(2024, 1, 1), u(2024, 2, 11)),
            [u(2024, 1, 12, 9), u(2024, 1, 22, 9), u(2024, 1, 26, 9), u(2024, 2, 5, 9), u(2024, 2, 9, 9)],
        )

    def test_weeks_run_monday_to_sunday(self):
        rule = weekly(L(2024, 1, 14, 9), weekdays=(0, 6), interval=2)
        self.assertEqual(
            occ(rule, u(2024, 1, 1), u(2024, 2, 12)),
            [u(2024, 1, 14, 9), u(2024, 1, 22, 9), u(2024, 1, 28, 9), u(2024, 2, 5, 9), u(2024, 2, 11, 9)],
        )

    def test_unsorted_duplicate_weekdays_give_sorted_unique_results(self):
        rule = weekly(L(2024, 1, 1, 9), weekdays=[4, 0, 4, 0])
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 1, 13)), [u(2024, 1, 1, 9), u(2024, 1, 5, 9), u(2024, 1, 8, 9), u(2024, 1, 12, 9)])

    def test_times_replace_start_time_and_start_filters_same_day(self):
        rule = daily(L(2024, 1, 1, 12), times=[time(17), time(9)])
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 1, 3)), [u(2024, 1, 1, 17), u(2024, 1, 2, 9), u(2024, 1, 2, 17)])

    def test_weekly_times_on_first_day_before_start_are_dropped(self):
        rule = weekly(L(2024, 1, 8, 12), weekdays=(0,), times=(time(9), time(17)))
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 1, 16)), [u(2024, 1, 8, 17), u(2024, 1, 15, 9), u(2024, 1, 15, 17)])

    def test_irrelevant_fields_are_ignored_even_when_invalid(self):
        self.assertEqual(len(occ(daily(L(2024, 1, 1, 9), weekdays=(9,), month_day=99), u(2024, 1, 1), u(2024, 1, 3))), 2)
        self.assertEqual(len(occ(weekly(L(2024, 1, 1, 9), month_day=99), u(2024, 1, 1), u(2024, 1, 20))), 3)
        self.assertEqual(len(occ(monthly(L(2024, 1, 1, 9), weekdays=(9, -1)), u(2024, 1, 1), u(2024, 3, 20))), 3)


class UntilRules(unittest.TestCase):
    def test_until_is_inclusive(self):
        rule = daily(L(2024, 1, 1, 9), until=L(2024, 1, 3, 9))
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 2, 1)), [u(2024, 1, 1, 9), u(2024, 1, 2, 9), u(2024, 1, 3, 9)])

    def test_until_one_minute_early_excludes_last_day(self):
        rule = daily(L(2024, 1, 1, 9), until=L(2024, 1, 3, 8, 59))
        self.assertEqual(len(occ(rule, u(2024, 1, 1), u(2024, 2, 1))), 2)

    def test_until_equal_to_start_gives_exactly_one_occurrence(self):
        rule = daily(L(2024, 1, 1, 9), until=L(2024, 1, 1, 9))
        self.assertEqual(occ(rule, u(2024, 1, 1), u(2024, 2, 1)), [u(2024, 1, 1, 9)])

    def test_until_is_checked_on_nominal_time_before_gap_shift(self):
        rule = daily(L(2024, 3, 9, 2, 30), NY, until=L(2024, 3, 10, 3, 0))
        self.assertEqual(occ(rule, u(2024, 3, 9), u(2024, 3, 20)), [u(2024, 3, 9, 7, 30), u(2024, 3, 10, 7, 30)])

    def test_until_just_before_nominal_gap_time_excludes_that_day(self):
        rule = daily(L(2024, 3, 9, 2, 30), NY, until=L(2024, 3, 10, 2, 29))
        self.assertEqual(occ(rule, u(2024, 3, 9), u(2024, 3, 20)), [u(2024, 3, 9, 7, 30)])

    def test_next_after_is_none_when_rule_has_run_out(self):
        rule = daily(L(2024, 1, 1, 9), until=L(2024, 1, 3, 9))
        self.assertIsNone(next_after(rule, u(2024, 1, 3, 9)))
        self.assertEqual(next_after(rule, u(2024, 1, 3, 8, 59)).astimezone(UTC), u(2024, 1, 3, 9))

class ReturnShape(unittest.TestCase):
    def test_occurrences_is_a_tuple_of_aware_datetimes_in_rule_zone(self):
        rule = daily(L(2024, 1, 1, 9), "Europe/Paris")
        r = occurrences(rule, u(2024, 1, 1), u(2024, 1, 4))
        self.assertIs(type(r), tuple)
        for item in r:
            self.assertIsNotNone(item.utcoffset())
            self.assertEqual(item.tzinfo.key, "Europe/Paris")
        self.assertEqual((r[0].hour, r[0].utcoffset()), (9, timedelta(hours=1)))

    def test_rule_is_frozen(self):
        rule = daily(L(2024, 1, 1))
        with self.assertRaises(dataclasses.FrozenInstanceError):
            rule.interval = 2

    def test_list_values_in_rule_are_not_modified(self):
        weekdays = [4, 0, 4]
        times = [time(17), time(9), time(9)]
        rule = weekly(L(2024, 1, 1), weekdays=weekdays, times=times)
        occurrences(rule, u(2024, 1, 1), u(2024, 2, 1))
        next_after(rule, u(2024, 1, 1))
        describe(rule)
        self.assertEqual(weekdays, [4, 0, 4])
        self.assertEqual(times, [time(17), time(9), time(9)])


class Describe(unittest.TestCase):
    def test_daily(self):
        self.assertEqual(describe(daily(L(2024, 1, 1, 9))), "daily at 09:00 (UTC)")

    def test_weekly_default_weekday_comes_from_start(self):
        self.assertEqual(describe(weekly(L(2024, 1, 10, 9), "Europe/Paris")), "weekly on Wed at 09:00 (Europe/Paris)")

    def test_full_weekly_example_with_until_and_two_times(self):
        rule = weekly(L(2024, 1, 1, 9), "Europe/Paris", weekdays=(2, 0), interval=1, times=(time(17, 30), time(9)), until=L(2024, 12, 31, 23, 59))
        self.assertEqual(describe(rule), "weekly on Mon,Wed at 09:00 and 17:30 (Europe/Paris), until 2024-12-31 23:59")

    def test_every_n_weeks_lists_days_monday_first(self):
        rule = weekly(L(2024, 1, 1, 8), weekdays=(6, 4, 0), interval=2)
        self.assertEqual(describe(rule), "every 2 weeks on Mon,Fri,Sun at 08:00 (UTC)")

    def test_monthly_uses_month_day_or_start_day(self):
        self.assertEqual(describe(monthly(L(2024, 1, 31, 12))), "monthly on day 31 at 12:00 (UTC)")
        self.assertEqual(describe(monthly(L(2024, 1, 31, 12), month_day=15, interval=3)), "every 3 months on day 15 at 12:00 (UTC)")

    def test_three_times_are_joined_with_and_in_ascending_order(self):
        rule = daily(L(2024, 1, 1), times=(time(17), time(8), time(12, 5)))
        self.assertEqual(describe(rule), "daily at 08:00 and 12:05 and 17:00 (UTC)")

    def test_daily_description_ignores_weekdays(self):
        self.assertEqual(describe(daily(L(2024, 1, 1, 9), weekdays=(1, 2))), "daily at 09:00 (UTC)")

class Validation(unittest.TestCase):
    WIN = (u(2024, 1, 1), u(2024, 1, 5))

    def assertRejected(self, rule):
        with self.assertRaises(ScheduleError) as cm:
            occurrences(rule, *self.WIN)
        self.assertTrue(str(cm.exception).startswith("schedule: "), str(cm.exception))

    def test_unknown_freq(self):
        self.assertRejected(Rule("hourly", L(2024, 1, 1), "UTC"))

    def test_bad_intervals(self):
        for bad in (0, -1, 1.0, "2"):
            self.assertRejected(daily(L(2024, 1, 1), interval=bad))

    def test_aware_rule_start_or_until(self):
        self.assertRejected(daily(u(2024, 1, 1)))
        self.assertRejected(daily(L(2024, 1, 1), until=u(2024, 2, 1)))

    def test_until_before_start(self):
        self.assertRejected(daily(L(2024, 1, 2), until=L(2024, 1, 1, 23, 59)))

    def test_bad_zone_names_become_schedule_errors(self):
        for tz in ("Mars/Olympus", "", "../etc/passwd", 5, None):
            self.assertRejected(daily(L(2024, 1, 1), tz))

    def test_bad_times_entries(self):
        self.assertRejected(daily(L(2024, 1, 1), times=[time(9, tzinfo=UTC)]))
        self.assertRejected(daily(L(2024, 1, 1), times=["09:00"]))

    def test_bad_weekday_only_matters_for_weekly(self):
        self.assertRejected(weekly(L(2024, 1, 1), weekdays=(7,)))
        self.assertRejected(weekly(L(2024, 1, 1), weekdays=(-1,)))

    def test_bad_month_day_only_matters_for_monthly(self):
        self.assertRejected(monthly(L(2024, 1, 1), month_day=0))
        self.assertRejected(monthly(L(2024, 1, 1), month_day=32))

    def test_naive_arguments_are_rejected_by_every_function(self):
        rule = daily(L(2024, 1, 1, 9))
        with self.assertRaises(ScheduleError):
            occurrences(rule, L(2024, 1, 1), u(2024, 1, 5))
        with self.assertRaises(ScheduleError):
            occurrences(rule, u(2024, 1, 1), L(2024, 1, 5))
        with self.assertRaises(ScheduleError):
            count_between(rule, L(2024, 1, 1), L(2024, 1, 5))
        with self.assertRaises(ScheduleError):
            next_after(rule, L(2024, 1, 1))

    def test_rule_errors_apply_to_every_function(self):
        bad = daily(L(2024, 1, 1), interval=0)
        with self.assertRaises(ScheduleError):
            count_between(bad, *self.WIN)
        with self.assertRaises(ScheduleError):
            next_after(bad, u(2024, 1, 1))

    def test_non_rule_argument_is_a_type_error(self):
        with self.assertRaises(TypeError):
            occurrences({"freq": "daily"}, *self.WIN)

if __name__ == "__main__":
    unittest.main()
