"""Tests for recurrence.expand, written from spec.md and LEDGER.md only.

Run from this folder with: python3.11 -m unittest

Aware datetimes in different zones (or inside a fold/gap) do not compare
reliably with ==, so results are compared by instant (converted to UTC) and,
separately, by local wall clock and zone key.
"""

import os
import time
import unittest
from datetime import datetime, timedelta, timezone
from datetime import time as dtime
from zoneinfo import ZoneInfo

from recurrence import expand

NY = "America/New_York"
UTC = timezone.utc


def make_rule(**overrides):
    rule = {"tz": NY, "start": "2026-01-05T09:00", "freq": "daily"}
    rule.update(overrides)
    return rule


def make_rule_without(key, **overrides):
    rule = make_rule(**overrides)
    del rule[key]
    return rule


def utc_dt(y, m, d, h=0, mi=0):
    return datetime(y, m, d, h, mi, tzinfo=UTC)


def zoned(tz, y, m, d, h=0, mi=0):
    return datetime(y, m, d, h, mi, tzinfo=ZoneInfo(tz))


WIDE_START = utc_dt(2000, 1, 1)
WIDE_END = utc_dt(2100, 1, 1)


def run(rule, start=WIDE_START, end=WIDE_END):
    return expand(rule, start, end)


def to_utc(dt):
    return dt.astimezone(UTC)


def to_wall(dt):
    return dt.replace(tzinfo=None)


class OccurrenceTestCase(unittest.TestCase):
    def assertZone(self, dt, tz):
        self.assertIsInstance(dt, datetime)
        self.assertIsNotNone(dt.tzinfo, "result must be timezone-aware")
        self.assertIsNotNone(dt.utcoffset(), "result must be timezone-aware")
        self.assertEqual(getattr(dt.tzinfo, "key", None), tz)

    def assertAscending(self, result):
        instants = [to_utc(dt) for dt in result]
        self.assertEqual(instants, sorted(instants))
        self.assertEqual(len(instants), len(set(instants)))

    def assertWalls(self, result, walls, tz=NY):
        """Ordinary (non gap, non fold) times: wall clock tuples (y,m,d,h,mi).

        The expected instant is derived independently via ZoneInfo.
        """
        self.assertIsInstance(result, list)
        for dt in result:
            self.assertZone(dt, tz)
        self.assertEqual([to_wall(dt) for dt in result], [datetime(*w) for w in walls])
        expected = [to_utc(datetime(*w, tzinfo=ZoneInfo(tz))) for w in walls]
        self.assertEqual([to_utc(dt) for dt in result], expected)
        self.assertAscending(result)

    def assertMoments(self, result, expected, tz=NY):
        """expected: list of (utc tuple, wall tuple), hard-coded by hand."""
        self.assertIsInstance(result, list)
        for dt in result:
            self.assertZone(dt, tz)
        self.assertEqual(
            [to_utc(dt) for dt in result],
            [datetime(*u, tzinfo=UTC) for u, _ in expected],
        )
        self.assertEqual(
            [to_wall(dt) for dt in result],
            [datetime(*w) for _, w in expected],
        )
        self.assertAscending(result)

    def assertRejected(self, rule, start=WIDE_START, end=WIDE_END):
        with self.assertRaises(ValueError):
            expand(rule, start, end)


# ---------------------------------------------------------------------------
# Shape, example, required keys
# ---------------------------------------------------------------------------


class TestShapeAndExample(OccurrenceTestCase):
    def test_R1_expand_returns_a_list(self):
        result = expand(make_rule(count=2), WIDE_START, WIDE_END)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)

    def test_R1_empty_result_is_still_a_list(self):
        result = expand(make_rule(count=2), utc_dt(2030, 1, 1), utc_dt(2030, 1, 2))
        self.assertEqual(result, [])
        self.assertIsInstance(result, list)

    def test_R44_spec_example(self):
        rule = {
            "tz": "America/New_York",
            "start": "2026-01-05T09:00",
            "freq": "daily",
            "count": 3,
        }
        result = expand(rule, utc_dt(2026, 1, 1), utc_dt(2026, 2, 1))
        # 09:00 EST = 14:00 UTC on 5, 6, 7 January
        self.assertMoments(
            result,
            [
                ((2026, 1, 5, 14, 0), (2026, 1, 5, 9, 0)),
                ((2026, 1, 6, 14, 0), (2026, 1, 6, 9, 0)),
                ((2026, 1, 7, 14, 0), (2026, 1, 7, 9, 0)),
            ],
        )

    def test_R2_tz_selects_the_zone_of_the_results(self):
        result = run(make_rule(tz="Asia/Kolkata", count=1))
        # 09:00 IST (UTC+5:30) = 03:30 UTC
        self.assertMoments(
            result,
            [((2026, 1, 5, 3, 30), (2026, 1, 5, 9, 0))],
            tz="Asia/Kolkata",
        )

    def test_R2_tz_missing_is_rejected(self):
        with self.assertRaises((ValueError, KeyError)):
            run(make_rule_without("tz", count=1))

    def test_R3_start_time_of_day_is_used_for_every_occurrence(self):
        result = run(make_rule(start="2026-01-05T17:45", count=2))
        self.assertWalls(result, [(2026, 1, 5, 17, 45), (2026, 1, 6, 17, 45)])

    def test_R3_start_missing_is_rejected(self):
        with self.assertRaises((ValueError, KeyError)):
            run(make_rule_without("start", count=1))

    def test_R4_all_three_frequencies_are_accepted(self):
        daily = run(make_rule(freq="daily", count=1))
        weekly = run(make_rule(freq="weekly", byweekday=["MO"], count=1))
        monthly = run(make_rule(freq="monthly", count=1))
        for result in (daily, weekly, monthly):
            self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R4_freq_missing_is_rejected(self):
        with self.assertRaises((ValueError, KeyError)):
            run(make_rule_without("freq", count=1))


# ---------------------------------------------------------------------------
# Interval, count, until, exdates, weekday-list basics
# ---------------------------------------------------------------------------


class TestRuleKeys(OccurrenceTestCase):
    def test_R5_interval_defaults_to_one(self):
        implicit = run(make_rule(count=4))
        explicit = run(make_rule(count=4, interval=1))
        expected = [(2026, 1, d, 9, 0) for d in (5, 6, 7, 8)]
        self.assertWalls(implicit, expected)
        self.assertWalls(explicit, expected)

    def test_R5_interval_default_applies_to_weekly(self):
        result = run(make_rule(freq="weekly", byweekday=["MO"], count=3))
        self.assertWalls(
            result,
            [(2026, 1, 5, 9, 0), (2026, 1, 12, 9, 0), (2026, 1, 19, 9, 0)],
        )

    def test_R5_interval_default_applies_to_monthly(self):
        result = run(make_rule(start="2026-01-15T09:00", freq="monthly", count=3))
        self.assertWalls(
            result,
            [(2026, 1, 15, 9, 0), (2026, 2, 15, 9, 0), (2026, 3, 15, 9, 0)],
        )

    def test_R6_byweekday_input_order_does_not_matter(self):
        rule_a = make_rule(freq="weekly", byweekday=["FR", "MO"], count=4)
        rule_b = make_rule(freq="weekly", byweekday=["MO", "FR"], count=4)
        # Mon 5, Fri 9, Mon 12, Fri 16 January
        expected = [(2026, 1, d, 9, 0) for d in (5, 9, 12, 16)]
        self.assertWalls(run(rule_a), expected)
        self.assertWalls(run(rule_b), expected)

    def test_R7_count_is_the_total_number_of_occurrences(self):
        result = run(make_rule(count=5))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7, 8, 9)])

    def test_R7_count_one_yields_only_the_start(self):
        result = run(make_rule(count=1))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R8_until_ends_the_series(self):
        result = run(make_rule(until="2026-01-08"))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7, 8)])

    def test_R9_exdates_list_removes_each_listed_time(self):
        result = run(
            make_rule(
                until="2026-01-08",
                exdates=["2026-01-06T09:00", "2026-01-08T09:00"],
            )
        )
        self.assertWalls(result, [(2026, 1, 5, 9, 0), (2026, 1, 7, 9, 0)])

    def test_R9_empty_exdates_list_removes_nothing(self):
        result = run(make_rule(count=3, exdates=[]))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7)])


# ---------------------------------------------------------------------------
# Daily and monthly stepping
# ---------------------------------------------------------------------------


class TestDailyAndMonthly(OccurrenceTestCase):
    def test_R11_daily_interval_steps_from_start(self):
        result = run(make_rule(interval=3, count=3))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 8, 11)])

    def test_R11_daily_interval_is_anchored_at_start_not_at_window(self):
        # series: 5, 8, 11, 14 January; window begins Wed 7 Jan 00:00 UTC
        rule = make_rule(interval=3, count=4)
        result = run(rule, utc_dt(2026, 1, 7), utc_dt(2026, 1, 12))
        self.assertWalls(result, [(2026, 1, 8, 9, 0), (2026, 1, 11, 9, 0)])

    def test_R12_monthly_repeats_on_day_of_month_of_start(self):
        result = run(make_rule(start="2026-01-15T09:00", freq="monthly", count=3))
        self.assertWalls(
            result,
            [(2026, 1, 15, 9, 0), (2026, 2, 15, 9, 0), (2026, 3, 15, 9, 0)],
        )

    def test_R12_monthly_interval_two(self):
        result = run(
            make_rule(start="2026-01-15T09:00", freq="monthly", interval=2, count=4)
        )
        self.assertWalls(
            result,
            [
                (2026, 1, 15, 9, 0),
                (2026, 3, 15, 9, 0),
                (2026, 5, 15, 9, 0),
                (2026, 7, 15, 9, 0),
            ],
        )

    def test_R12_monthly_crosses_year_end(self):
        result = run(make_rule(start="2026-11-15T09:00", freq="monthly", count=3))
        self.assertWalls(
            result,
            [(2026, 11, 15, 9, 0), (2026, 12, 15, 9, 0), (2027, 1, 15, 9, 0)],
        )

    def test_R13_month_without_the_31st_has_no_occurrence(self):
        # Jan 31, (Feb none), Mar 31, (Apr 30 days), May 31, (Jun 30 days),
        # Jul 31, Aug 31
        result = run(make_rule(start="2026-01-31T09:00", freq="monthly", count=5))
        self.assertWalls(
            result,
            [
                (2026, 1, 31, 9, 0),
                (2026, 3, 31, 9, 0),
                (2026, 5, 31, 9, 0),
                (2026, 7, 31, 9, 0),
                (2026, 8, 31, 9, 0),
            ],
        )

    def test_R13_february_has_no_30th(self):
        # Jan 30, (Feb none), Mar 30, Apr 30
        result = run(make_rule(start="2026-01-30T09:00", freq="monthly", count=3))
        self.assertWalls(
            result,
            [(2026, 1, 30, 9, 0), (2026, 3, 30, 9, 0), (2026, 4, 30, 9, 0)],
        )

    def test_R13_february_29_only_exists_in_leap_years(self):
        # 2026 is not a leap year: Jan 29, (Feb none), Mar 29
        non_leap = run(make_rule(start="2026-01-29T09:00", freq="monthly", count=2))
        self.assertWalls(non_leap, [(2026, 1, 29, 9, 0), (2026, 3, 29, 9, 0)])
        # 2028 is a leap year: Jan 29, Feb 29, Mar 29
        leap = run(make_rule(start="2028-01-29T09:00", freq="monthly", count=3))
        self.assertWalls(
            leap,
            [(2028, 1, 29, 9, 0), (2028, 2, 29, 9, 0), (2028, 3, 29, 9, 0)],
        )

    def test_R13_unbounded_monthly_in_a_window(self):
        # window 1 Feb .. 1 Aug 2026 UTC: Mar 31, May 31, Jul 31
        result = run(
            make_rule(start="2026-01-31T09:00", freq="monthly"),
            utc_dt(2026, 2, 1),
            utc_dt(2026, 8, 1),
        )
        self.assertWalls(
            result,
            [(2026, 3, 31, 9, 0), (2026, 5, 31, 9, 0), (2026, 7, 31, 9, 0)],
        )

    def test_R14_interval_two_from_the_31st(self):
        # months from Jan 2026 in steps of 2: Jan, Mar, May, Jul, Sep(30), Nov(30), Jan 2027
        result = run(
            make_rule(start="2026-01-31T09:00", freq="monthly", interval=2, count=5)
        )
        self.assertWalls(
            result,
            [
                (2026, 1, 31, 9, 0),
                (2026, 3, 31, 9, 0),
                (2026, 5, 31, 9, 0),
                (2026, 7, 31, 9, 0),
                (2027, 1, 31, 9, 0),
            ],
        )

    def test_R14_interval_three_steps_on_from_the_skipped_month(self):
        # months from Jan 2026 in steps of 3: Jan, Apr (30 days: skipped),
        # Jul, Oct, Jan 2027
        result = run(
            make_rule(start="2026-01-31T09:00", freq="monthly", interval=3, count=4)
        )
        self.assertWalls(
            result,
            [
                (2026, 1, 31, 9, 0),
                (2026, 7, 31, 9, 0),
                (2026, 10, 31, 9, 0),
                (2027, 1, 31, 9, 0),
            ],
        )

    def test_R14_long_run_of_skipped_months_then_next_real_one(self):
        # interval 5 from Jan 2026 (month index 0): 5 Jun(30), 10 Nov(30),
        # 15 Apr 2027(30), 20 Sep 2027(30), 25 Feb 2028(29), 30 Jul 2028 (31)
        result = run(
            make_rule(start="2026-01-31T09:00", freq="monthly", interval=5, count=2)
        )
        self.assertWalls(result, [(2026, 1, 31, 9, 0), (2028, 7, 31, 9, 0)])

    def test_R14_leap_day_series_steps_by_twelve_months(self):
        # Feb 29 2028, then Feb 2029/2030/2031 have no 29th, Feb 29 2032 does
        result = run(
            make_rule(start="2028-02-29T09:00", freq="monthly", interval=12, count=2)
        )
        self.assertWalls(result, [(2028, 2, 29, 9, 0), (2032, 2, 29, 9, 0)])


# ---------------------------------------------------------------------------
# Weekly
# ---------------------------------------------------------------------------


class TestWeekly(OccurrenceTestCase):
    def test_R15_weeks_start_on_monday(self):
        # start Sun 4 Jan 2026 sits in the week Mon 29 Dec .. Sun 4 Jan.
        # interval 2 -> weeks starting 29 Dec (first), 12 Jan, 26 Jan.
        # first week: MO 29 Dec is before start (skipped), SU 4 Jan counts.
        # week of 12 Jan: MO 12, SU 18. week of 26 Jan: MO 26, SU 1 Feb.
        # (Sunday-based weeks would give 4, 5, 18, 19 instead.)
        result = run(
            make_rule(
                start="2026-01-04T10:00",
                freq="weekly",
                byweekday=["SU", "MO"],
                interval=2,
                count=5,
            )
        )
        self.assertWalls(
            result,
            [
                (2026, 1, 4, 10, 0),
                (2026, 1, 12, 10, 0),
                (2026, 1, 18, 10, 0),
                (2026, 1, 26, 10, 0),
                (2026, 2, 1, 10, 0),
            ],
        )

    def test_R16_every_interval_th_week_from_the_first_week(self):
        # weeks of 5 Jan, 19 Jan (interval 2): MO+WE each
        result = run(
            make_rule(
                start="2026-01-05T10:00",
                freq="weekly",
                byweekday=["MO", "WE"],
                interval=2,
                count=4,
            )
        )
        self.assertWalls(
            result,
            [
                (2026, 1, 5, 10, 0),
                (2026, 1, 7, 10, 0),
                (2026, 1, 19, 10, 0),
                (2026, 1, 21, 10, 0),
            ],
        )

    def test_R16_first_week_is_the_week_containing_start_not_the_next_monday(self):
        # start Wed 7 Jan: first week is Mon 5 .. Sun 11 Jan.
        # MO 5 Jan is before start (skipped), WE 7 Jan counts; interval 2
        # skips the week of 12 Jan; next used week is 19 Jan: MO 19, WE 21.
        result = run(
            make_rule(
                start="2026-01-07T10:00",
                freq="weekly",
                byweekday=["MO", "WE"],
                interval=2,
                count=3,
            )
        )
        self.assertWalls(
            result,
            [(2026, 1, 7, 10, 0), (2026, 1, 19, 10, 0), (2026, 1, 21, 10, 0)],
        )

    def test_R17_one_occurrence_per_listed_weekday_at_start_time(self):
        result = run(
            make_rule(
                start="2026-01-05T10:00",
                freq="weekly",
                byweekday=["MO", "WE", "FR"],
                count=6,
            )
        )
        self.assertWalls(
            result,
            [(2026, 1, d, 10, 0) for d in (5, 7, 9, 12, 14, 16)],
        )

    def test_R18_days_before_start_in_the_first_week_are_skipped(self):
        # start Wed 7 Jan; MO 5 and TU 6 Jan precede it.
        result = run(
            make_rule(
                start="2026-01-07T10:00",
                freq="weekly",
                byweekday=["MO", "TU", "WE", "TH"],
                count=3,
            )
        )
        self.assertWalls(
            result,
            [(2026, 1, 7, 10, 0), (2026, 1, 8, 10, 0), (2026, 1, 12, 10, 0)],
        )

    def test_R19_start_is_excluded_when_its_weekday_is_not_listed(self):
        # start is Wed 7 Jan; only TH listed -> 8 Jan, 15 Jan
        result = run(
            make_rule(
                start="2026-01-07T10:00",
                freq="weekly",
                byweekday=["TH"],
                count=2,
            )
        )
        self.assertWalls(result, [(2026, 1, 8, 10, 0), (2026, 1, 15, 10, 0)])

    def test_R19_start_is_included_when_its_weekday_is_listed(self):
        rule = make_rule(
            start="2026-01-07T10:00", freq="weekly", byweekday=["WE"], count=1
        )
        window_start = zoned(NY, 2026, 1, 7, 10, 0)
        result = run(rule, window_start, utc_dt(2026, 2, 1))
        self.assertWalls(result, [(2026, 1, 7, 10, 0)])

    def test_R19_start_not_listed_is_not_returned_even_when_window_starts_at_it(self):
        rule = make_rule(
            start="2026-01-07T10:00", freq="weekly", byweekday=["TH"], count=1
        )
        window_start = zoned(NY, 2026, 1, 7, 10, 0)
        result = run(rule, window_start, utc_dt(2026, 2, 1))
        self.assertWalls(result, [(2026, 1, 8, 10, 0)])

    def test_R20_omitted_byweekday_repeats_on_weekday_of_start(self):
        # 7 Jan 2026 is a Wednesday
        result = run(make_rule(start="2026-01-07T10:00", freq="weekly", count=3))
        self.assertWalls(
            result,
            [(2026, 1, 7, 10, 0), (2026, 1, 14, 10, 0), (2026, 1, 21, 10, 0)],
        )

    def test_R20_omitted_byweekday_with_interval_two(self):
        result = run(
            make_rule(start="2026-01-07T10:00", freq="weekly", interval=2, count=3)
        )
        self.assertWalls(
            result,
            [(2026, 1, 7, 10, 0), (2026, 1, 21, 10, 0), (2026, 2, 4, 10, 0)],
        )

    def test_R6_weekly_byweekday_unsorted_gives_ascending_output(self):
        result = run(
            make_rule(
                start="2026-01-05T10:00",
                freq="weekly",
                byweekday=["SU", "FR", "MO"],
                count=7,
            )
        )
        # week 1: MO 5, FR 9, SU 11; week 2: MO 12, FR 16, SU 18; week 3: MO 19
        self.assertWalls(
            result,
            [(2026, 1, d, 10, 0) for d in (5, 9, 11, 12, 16, 18, 19)],
        )


# ---------------------------------------------------------------------------
# Clock changes
# ---------------------------------------------------------------------------


class TestClockChanges(OccurrenceTestCase):
    def test_R10_daily_0930_stays_0930_local_across_spring_forward(self):
        result = run(make_rule(start="2026-03-06T09:30", count=5))
        # 6, 7 March EST (14:30 UTC); 8, 9, 10 March EDT (13:30 UTC)
        self.assertMoments(
            result,
            [
                ((2026, 3, 6, 14, 30), (2026, 3, 6, 9, 30)),
                ((2026, 3, 7, 14, 30), (2026, 3, 7, 9, 30)),
                ((2026, 3, 8, 13, 30), (2026, 3, 8, 9, 30)),
                ((2026, 3, 9, 13, 30), (2026, 3, 9, 9, 30)),
                ((2026, 3, 10, 13, 30), (2026, 3, 10, 9, 30)),
            ],
        )

    def test_R10_daily_0930_stays_0930_local_across_fall_back(self):
        result = run(make_rule(start="2026-10-30T09:30", count=5))
        # 30, 31 Oct EDT (13:30 UTC); 1, 2, 3 Nov EST (14:30 UTC)
        self.assertMoments(
            result,
            [
                ((2026, 10, 30, 13, 30), (2026, 10, 30, 9, 30)),
                ((2026, 10, 31, 13, 30), (2026, 10, 31, 9, 30)),
                ((2026, 11, 1, 14, 30), (2026, 11, 1, 9, 30)),
                ((2026, 11, 2, 14, 30), (2026, 11, 2, 9, 30)),
                ((2026, 11, 3, 14, 30), (2026, 11, 3, 9, 30)),
            ],
        )

    def test_R10_one_series_through_both_changes_in_a_year(self):
        result = run(
            make_rule(start="2026-01-01T09:30"),
            utc_dt(2026, 1, 1),
            utc_dt(2027, 1, 1),
        )
        self.assertEqual(len(result), 365)
        self.assertAscending(result)
        for dt in result:
            self.assertZone(dt, NY)
        self.assertTrue(all(to_wall(dt).time() == dtime(9, 30) for dt in result))
        first_day = datetime(2026, 1, 1)
        self.assertEqual(
            [to_wall(dt).replace(hour=0, minute=0) for dt in result],
            [first_day + timedelta(days=i) for i in range(365)],
        )
        self.assertEqual({to_utc(dt).hour for dt in result}, {13, 14})
        by_date = {to_wall(dt).date(): to_utc(dt) for dt in result}
        self.assertEqual(by_date[datetime(2026, 3, 7).date()], utc_dt(2026, 3, 7, 14, 30))
        self.assertEqual(by_date[datetime(2026, 3, 8).date()], utc_dt(2026, 3, 8, 13, 30))
        self.assertEqual(by_date[datetime(2026, 10, 31).date()], utc_dt(2026, 10, 31, 13, 30))
        self.assertEqual(by_date[datetime(2026, 11, 1).date()], utc_dt(2026, 11, 1, 14, 30))

    def test_R10_daily_interval_two_keeps_local_time_across_the_change(self):
        result = run(make_rule(start="2026-03-06T09:30", interval=2, count=3))
        # 6 March EST, 8 March EDT, 10 March EDT
        self.assertMoments(
            result,
            [
                ((2026, 3, 6, 14, 30), (2026, 3, 6, 9, 30)),
                ((2026, 3, 8, 13, 30), (2026, 3, 8, 9, 30)),
                ((2026, 3, 10, 13, 30), (2026, 3, 10, 9, 30)),
            ],
        )

    def test_R21_spring_gap_moves_to_0300(self):
        result = run(make_rule(start="2026-03-08T02:30", count=1))
        # 03:00 EDT = 07:00 UTC
        self.assertMoments(result, [((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0))])

    def test_R21_whole_gap_hour_maps_to_the_first_time_after_the_gap(self):
        for clock in ("02:00", "02:30", "02:59"):
            with self.subTest(clock=clock):
                result = run(make_rule(start="2026-03-08T" + clock, count=1))
                self.assertMoments(
                    result, [((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0))]
                )

    def test_R21_times_just_outside_the_gap_are_not_moved(self):
        cases = {
            "01:59": ((2026, 3, 8, 6, 59), (2026, 3, 8, 1, 59)),  # 01:59 EST
            "03:00": ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),  # 03:00 EDT
            "03:01": ((2026, 3, 8, 7, 1), (2026, 3, 8, 3, 1)),  # 03:01 EDT
        }
        for clock, moment in cases.items():
            with self.subTest(clock=clock):
                result = run(make_rule(start="2026-03-08T" + clock, count=1))
                self.assertMoments(result, [moment])

    def test_R21_series_only_moves_the_gap_day(self):
        result = run(make_rule(start="2026-03-07T02:30", count=3))
        # 7 Mar 02:30 EST = 07:30 UTC; 8 Mar -> 03:00 EDT = 07:00 UTC;
        # 9 Mar 02:30 EDT = 06:30 UTC
        self.assertMoments(
            result,
            [
                ((2026, 3, 7, 7, 30), (2026, 3, 7, 2, 30)),
                ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
                ((2026, 3, 9, 6, 30), (2026, 3, 9, 2, 30)),
            ],
        )

    def test_R21_weekly_rule_hits_the_gap(self):
        result = run(
            make_rule(
                start="2026-03-01T02:30",
                freq="weekly",
                byweekday=["SU"],
                count=3,
            )
        )
        # Sun 1 Mar 02:30 EST = 07:30 UTC; Sun 8 Mar -> 03:00 EDT = 07:00 UTC;
        # Sun 15 Mar 02:30 EDT = 06:30 UTC
        self.assertMoments(
            result,
            [
                ((2026, 3, 1, 7, 30), (2026, 3, 1, 2, 30)),
                ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
                ((2026, 3, 15, 6, 30), (2026, 3, 15, 2, 30)),
            ],
        )

    def test_R21_monthly_rule_hits_the_gap(self):
        result = run(make_rule(start="2026-01-08T02:30", freq="monthly", count=3))
        # 8 Jan, 8 Feb 02:30 EST = 07:30 UTC; 8 Mar -> 03:00 EDT = 07:00 UTC
        self.assertMoments(
            result,
            [
                ((2026, 1, 8, 7, 30), (2026, 1, 8, 2, 30)),
                ((2026, 2, 8, 7, 30), (2026, 2, 8, 2, 30)),
                ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
            ],
        )

    def test_R21_gap_in_another_zone_moves_to_first_time_after_it(self):
        # London 29 Mar 2026: 01:00 GMT jumps to 02:00 BST; 01:30 does not exist
        result = run(make_rule(tz="Europe/London", start="2026-03-29T01:30", count=1))
        self.assertMoments(
            result,
            [((2026, 3, 29, 1, 0), (2026, 3, 29, 2, 0))],
            tz="Europe/London",
        )

    def test_R22_fall_back_picks_the_second_0130(self):
        result = run(make_rule(start="2026-11-01T01:30", count=1))
        # second 01:30 is EST (UTC-5) = 06:30 UTC (the first, EDT, is 05:30 UTC)
        self.assertMoments(result, [((2026, 11, 1, 6, 30), (2026, 11, 1, 1, 30))])
        self.assertEqual(result[0].utcoffset(), timedelta(hours=-5))

    def test_R22_whole_repeated_hour_maps_to_the_second_pass(self):
        cases = {
            "01:00": ((2026, 11, 1, 6, 0), (2026, 11, 1, 1, 0)),
            "01:30": ((2026, 11, 1, 6, 30), (2026, 11, 1, 1, 30)),
            "01:59": ((2026, 11, 1, 6, 59), (2026, 11, 1, 1, 59)),
        }
        for clock, moment in cases.items():
            with self.subTest(clock=clock):
                result = run(make_rule(start="2026-11-01T" + clock, count=1))
                self.assertMoments(result, [moment])
                self.assertEqual(result[0].utcoffset(), timedelta(hours=-5))

    def test_R22_times_just_outside_the_repeated_hour_are_unambiguous(self):
        cases = {
            "00:59": ((2026, 11, 1, 4, 59), (2026, 11, 1, 0, 59)),  # EDT
            "02:00": ((2026, 11, 1, 7, 0), (2026, 11, 1, 2, 0)),  # EST
        }
        for clock, moment in cases.items():
            with self.subTest(clock=clock):
                result = run(make_rule(start="2026-11-01T" + clock, count=1))
                self.assertMoments(result, [moment])

    def test_R22_weekly_series_through_the_fold(self):
        result = run(
            make_rule(
                start="2026-10-25T01:30",
                freq="weekly",
                byweekday=["SU"],
                count=3,
            )
        )
        # Sun 25 Oct 01:30 EDT = 05:30 UTC; Sun 1 Nov second 01:30 EST = 06:30 UTC;
        # Sun 8 Nov 01:30 EST = 06:30 UTC
        self.assertMoments(
            result,
            [
                ((2026, 10, 25, 5, 30), (2026, 10, 25, 1, 30)),
                ((2026, 11, 1, 6, 30), (2026, 11, 1, 1, 30)),
                ((2026, 11, 8, 6, 30), (2026, 11, 8, 1, 30)),
            ],
        )

    def test_R22_fold_in_another_zone_picks_the_second_pass(self):
        # London 25 Oct 2026: 02:00 BST falls back to 01:00 GMT; second 01:30 = 01:30 UTC
        result = run(make_rule(tz="Europe/London", start="2026-10-25T01:30", count=1))
        self.assertMoments(
            result,
            [((2026, 10, 25, 1, 30), (2026, 10, 25, 1, 30))],
            tz="Europe/London",
        )

    def test_R28_exdate_matches_the_scheduled_time_not_the_moved_one_removed(self):
        rule = make_rule(
            start="2026-03-07T02:30", count=3, exdates=["2026-03-08T02:30"]
        )
        result = run(rule)
        self.assertMoments(
            result,
            [
                ((2026, 3, 7, 7, 30), (2026, 3, 7, 2, 30)),
                ((2026, 3, 9, 6, 30), (2026, 3, 9, 2, 30)),
            ],
        )

    def test_R28_exdate_of_the_adjusted_time_does_not_remove_the_occurrence(self):
        rule = make_rule(
            start="2026-03-07T02:30", count=3, exdates=["2026-03-08T03:00"]
        )
        result = run(rule)
        self.assertMoments(
            result,
            [
                ((2026, 3, 7, 7, 30), (2026, 3, 7, 2, 30)),
                ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
                ((2026, 3, 9, 6, 30), (2026, 3, 9, 2, 30)),
            ],
        )

    def test_R28_exdate_on_the_repeated_hour_removes_the_fold_occurrence(self):
        rule = make_rule(
            start="2026-10-31T01:30", count=3, exdates=["2026-11-01T01:30"]
        )
        result = run(rule)
        # 31 Oct 01:30 EDT = 05:30 UTC; 2 Nov 01:30 EST = 06:30 UTC
        self.assertMoments(
            result,
            [
                ((2026, 10, 31, 5, 30), (2026, 10, 31, 1, 30)),
                ((2026, 11, 2, 6, 30), (2026, 11, 2, 1, 30)),
            ],
        )

    def test_R26_until_on_the_gap_day_includes_the_moved_occurrence(self):
        result = run(make_rule(start="2026-03-07T02:30", until="2026-03-08"))
        self.assertMoments(
            result,
            [
                ((2026, 3, 7, 7, 30), (2026, 3, 7, 2, 30)),
                ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
            ],
        )

    def test_R31_window_boundaries_around_the_moved_occurrence(self):
        rule = make_rule(start="2026-03-08T02:30", count=1)
        moved = utc_dt(2026, 3, 8, 7, 0)
        included = run(rule, moved, moved + timedelta(minutes=1))
        excluded = run(rule, moved - timedelta(minutes=1), moved)
        self.assertMoments(included, [((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0))])
        self.assertEqual(excluded, [])

    def test_R31_window_between_both_passes_of_the_repeated_hour(self):
        rule = make_rule(start="2026-11-01T01:30", count=1)
        # first 01:30 (05:30 UTC) is not an occurrence; second (06:30 UTC) is
        before = run(rule, utc_dt(2026, 11, 1, 5, 0), utc_dt(2026, 11, 1, 6, 0))
        around = run(rule, utc_dt(2026, 11, 1, 5, 0), utc_dt(2026, 11, 1, 7, 0))
        self.assertEqual(before, [])
        self.assertMoments(around, [((2026, 11, 1, 6, 30), (2026, 11, 1, 1, 30))])

    def test_R31_window_in_another_zone_compared_by_instant(self):
        rule = make_rule(start="2026-03-08T02:30", count=1)
        # 16:00 Tokyo (UTC+9) on 8 Mar = 07:00 UTC: start is inclusive
        tokyo_start = zoned("Asia/Tokyo", 2026, 3, 8, 16, 0)
        included = run(rule, tokyo_start, tokyo_start + timedelta(hours=1))
        excluded = run(rule, tokyo_start - timedelta(hours=1), tokyo_start)
        self.assertMoments(included, [((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0))])
        self.assertEqual(excluded, [])


# ---------------------------------------------------------------------------
# Ending the series
# ---------------------------------------------------------------------------


class TestEndingTheSeries(OccurrenceTestCase):
    def test_R23_count_and_until_together_is_a_value_error(self):
        self.assertRejected(make_rule(count=3, until="2026-02-01"))

    def test_R24_unbounded_series_far_in_the_future_only_yields_the_window(self):
        result = run(make_rule(), utc_dt(2040, 1, 1), utc_dt(2040, 1, 3))
        # 09:00 EST on 1 and 2 Jan 2040 = 14:00 UTC; 3 Jan 14:00 UTC is after the window
        self.assertWalls(result, [(2040, 1, 1, 9, 0), (2040, 1, 2, 9, 0)])

    def test_R24_unbounded_series_returns_exactly_the_window_content(self):
        result = run(make_rule(), utc_dt(2026, 1, 5, 14), utc_dt(2026, 1, 8, 14))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7)])

    def test_R25_count_is_counted_from_start_not_from_the_window(self):
        # series: 5, 6, 7, 8, 9 January; window starts Thu 8 Jan 00:00 UTC
        result = run(make_rule(count=5), utc_dt(2026, 1, 8), utc_dt(2026, 2, 1))
        self.assertWalls(result, [(2026, 1, 8, 9, 0), (2026, 1, 9, 9, 0)])

    def test_R25_window_after_the_whole_series_is_empty(self):
        result = run(make_rule(count=5), utc_dt(2026, 1, 10), utc_dt(2026, 2, 1))
        self.assertEqual(result, [])

    def test_R25_count_from_start_for_weekly_series(self):
        # series (count 4): Mon 5, Wed 7, Mon 12, Wed 14; window from 8 Jan
        rule = make_rule(freq="weekly", byweekday=["MO", "WE"], count=4)
        result = run(rule, utc_dt(2026, 1, 8), utc_dt(2026, 3, 1))
        self.assertWalls(result, [(2026, 1, 12, 9, 0), (2026, 1, 14, 9, 0)])

    def test_R26_until_on_an_occurrence_date_includes_it(self):
        result = run(make_rule(until="2026-01-08"))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7, 8)])

    def test_R26_until_the_day_before_an_occurrence_excludes_it(self):
        result = run(make_rule(until="2026-01-07"))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7)])

    def test_R26_until_equal_to_start_date_yields_just_the_start(self):
        result = run(make_rule(until="2026-01-05"))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R26_until_before_start_date_yields_nothing(self):
        self.assertEqual(run(make_rule(until="2026-01-04")), [])

    def test_R26_until_is_a_local_date_even_when_utc_date_is_later(self):
        # 23:30 EST on 6 Jan is 04:30 UTC on 7 Jan, but its local date is 6 Jan
        result = run(make_rule(start="2026-01-05T23:30", until="2026-01-06"))
        self.assertWalls(result, [(2026, 1, 5, 23, 30), (2026, 1, 6, 23, 30)])

    def test_R26_until_on_and_before_a_monthly_occurrence(self):
        on_date = run(
            make_rule(start="2026-01-31T09:00", freq="monthly", until="2026-05-31")
        )
        day_before = run(
            make_rule(start="2026-01-31T09:00", freq="monthly", until="2026-05-30")
        )
        self.assertWalls(
            on_date,
            [(2026, 1, 31, 9, 0), (2026, 3, 31, 9, 0), (2026, 5, 31, 9, 0)],
        )
        self.assertWalls(day_before, [(2026, 1, 31, 9, 0), (2026, 3, 31, 9, 0)])

    def test_R26_until_on_and_before_a_weekly_occurrence(self):
        base = dict(freq="weekly", byweekday=["MO", "WE"])
        on_date = run(make_rule(until="2026-01-14", **base))
        day_before = run(make_rule(until="2026-01-13", **base))
        self.assertWalls(on_date, [(2026, 1, d, 9, 0) for d in (5, 7, 12, 14)])
        self.assertWalls(day_before, [(2026, 1, d, 9, 0) for d in (5, 7, 12)])

    def test_R27_exdate_removes_exactly_the_matching_occurrence(self):
        result = run(make_rule(until="2026-01-08", exdates=["2026-01-06T09:00"]))
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 7, 8)])

    def test_R27_exdate_one_minute_off_removes_nothing(self):
        for exdate in ("2026-01-06T08:59", "2026-01-06T09:01"):
            with self.subTest(exdate=exdate):
                result = run(make_rule(count=3, exdates=[exdate]))
                self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7)])

    def test_R27_exdate_for_a_time_outside_the_series_is_harmless(self):
        result = run(
            make_rule(count=3, exdates=["2025-12-01T09:00", "2026-02-01T09:00"])
        )
        self.assertWalls(result, [(2026, 1, d, 9, 0) for d in (5, 6, 7)])

    def test_R27_exdate_removes_the_start_occurrence_itself(self):
        result = run(make_rule(until="2026-01-07", exdates=["2026-01-05T09:00"]))
        self.assertWalls(result, [(2026, 1, 6, 9, 0), (2026, 1, 7, 9, 0)])

    def test_R29_exdate_uses_up_its_place_in_count(self):
        # 3-occurrence series (5, 6, 7 Jan) with 6 Jan removed -> 2 results, not 3
        result = run(make_rule(count=3, exdates=["2026-01-06T09:00"]))
        self.assertWalls(result, [(2026, 1, 5, 9, 0), (2026, 1, 7, 9, 0)])

    def test_R29_removing_the_first_occurrence_still_counts_it(self):
        result = run(make_rule(count=3, exdates=["2026-01-05T09:00"]))
        self.assertWalls(result, [(2026, 1, 6, 9, 0), (2026, 1, 7, 9, 0)])

    def test_R29_exdates_with_a_window_later_than_the_series_start(self):
        # series 5..9 Jan, 7 Jan removed; window from 7 Jan 00:00 UTC
        rule = make_rule(count=5, exdates=["2026-01-07T09:00"])
        result = run(rule, utc_dt(2026, 1, 7), utc_dt(2026, 2, 1))
        self.assertWalls(result, [(2026, 1, 8, 9, 0), (2026, 1, 9, 9, 0)])

    def test_R34_window_and_exdates_both_filter_the_output(self):
        # series 5..9 Jan, 7 Jan removed; window [6 Jan 00:00Z, 9 Jan 00:00Z)
        rule = make_rule(count=5, exdates=["2026-01-07T09:00"])
        result = run(rule, utc_dt(2026, 1, 6), utc_dt(2026, 1, 9))
        self.assertWalls(result, [(2026, 1, 6, 9, 0), (2026, 1, 8, 9, 0)])


# ---------------------------------------------------------------------------
# Window and output
# ---------------------------------------------------------------------------


class TestWindow(OccurrenceTestCase):
    # one occurrence: 09:00 EST on 5 Jan 2026 = 14:00 UTC
    def _single(self, start, end):
        return run(make_rule(count=1), start, end)

    def test_R30_naive_window_start_is_a_value_error(self):
        self.assertRejected(
            make_rule(count=1), datetime(2026, 1, 1), utc_dt(2026, 2, 1)
        )

    def test_R30_naive_window_end_is_a_value_error(self):
        self.assertRejected(
            make_rule(count=1), utc_dt(2026, 1, 1), datetime(2026, 2, 1)
        )

    def test_R31_window_start_exactly_at_occurrence_includes_it(self):
        result = self._single(utc_dt(2026, 1, 5, 14, 0), utc_dt(2026, 1, 6))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R31_window_start_one_minute_after_occurrence_excludes_it(self):
        result = self._single(utc_dt(2026, 1, 5, 14, 1), utc_dt(2026, 1, 6))
        self.assertEqual(result, [])

    def test_R31_window_start_one_minute_before_occurrence_includes_it(self):
        result = self._single(utc_dt(2026, 1, 5, 13, 59), utc_dt(2026, 1, 6))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R31_window_end_exactly_at_occurrence_excludes_it(self):
        result = self._single(utc_dt(2026, 1, 5), utc_dt(2026, 1, 5, 14, 0))
        self.assertEqual(result, [])

    def test_R31_window_end_one_minute_after_occurrence_includes_it(self):
        result = self._single(utc_dt(2026, 1, 5), utc_dt(2026, 1, 5, 14, 1))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R31_window_end_one_minute_before_occurrence_excludes_it(self):
        result = self._single(utc_dt(2026, 1, 5), utc_dt(2026, 1, 5, 13, 59))
        self.assertEqual(result, [])

    def test_R31_one_minute_window_starting_at_occurrence(self):
        result = self._single(utc_dt(2026, 1, 5, 14, 0), utc_dt(2026, 1, 5, 14, 1))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R31_start_inclusive_end_exclusive_with_neighbouring_occurrences(self):
        # occurrences at 14:00 UTC on 5, 6, 7 Jan; window [6 Jan 14:00, 7 Jan 14:00)
        result = run(
            make_rule(count=3), utc_dt(2026, 1, 6, 14, 0), utc_dt(2026, 1, 7, 14, 0)
        )
        self.assertWalls(result, [(2026, 1, 6, 9, 0)])

    def test_R31_window_in_another_zone_start_boundary_by_instant(self):
        # 23:00 Tokyo (UTC+9) on 5 Jan = 14:00 UTC
        tokyo = "Asia/Tokyo"
        at = self._single(zoned(tokyo, 2026, 1, 5, 23, 0), zoned(tokyo, 2026, 1, 7))
        after = self._single(zoned(tokyo, 2026, 1, 5, 23, 1), zoned(tokyo, 2026, 1, 7))
        self.assertWalls(at, [(2026, 1, 5, 9, 0)])
        self.assertEqual(after, [])

    def test_R31_window_in_another_zone_end_boundary_by_instant(self):
        tokyo = "Asia/Tokyo"
        at = self._single(zoned(tokyo, 2026, 1, 5, 0), zoned(tokyo, 2026, 1, 5, 23, 0))
        after = self._single(zoned(tokyo, 2026, 1, 5, 0), zoned(tokyo, 2026, 1, 5, 23, 1))
        self.assertEqual(at, [])
        self.assertWalls(after, [(2026, 1, 5, 9, 0)])

    def test_R31_wall_clock_of_window_zone_is_not_compared_to_wall_clock_of_rule(self):
        # window end 15:00 Tokyo on 5 Jan = 06:00 UTC, before the 14:00 UTC
        # occurrence even though 15:00 > 09:00 as a bare wall-clock number
        result = self._single(utc_dt(2026, 1, 5), zoned("Asia/Tokyo", 2026, 1, 5, 15, 0))
        self.assertEqual(result, [])

    def test_R31_window_in_fixed_offset_zone(self):
        # UTC-05:00 fixed offset: 09:00 at that offset = 14:00 UTC
        minus_five = timezone(timedelta(hours=-5))
        start = datetime(2026, 1, 5, 9, 0, tzinfo=minus_five)
        result = self._single(start, start + timedelta(hours=1))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R31_window_in_the_rule_zone_at_the_occurrence(self):
        start = zoned(NY, 2026, 1, 5, 9, 0)
        result = self._single(start, start + timedelta(days=1))
        self.assertWalls(result, [(2026, 1, 5, 9, 0)])

    def test_R32_window_end_equal_to_window_start_is_empty(self):
        at = utc_dt(2026, 1, 5, 14, 0)
        self.assertEqual(self._single(at, at), [])

    def test_R32_window_end_before_window_start_is_empty(self):
        result = self._single(utc_dt(2026, 1, 6), utc_dt(2026, 1, 5))
        self.assertEqual(result, [])

    def test_R32_window_end_one_minute_after_start_is_not_empty_when_it_holds_one(self):
        result = self._single(utc_dt(2026, 1, 5, 14, 0), utc_dt(2026, 1, 5, 14, 1))
        self.assertEqual(len(result), 1)

    def test_R32_end_not_after_start_compares_by_instant_across_zones(self):
        # 06:00 UTC and 15:00 Tokyo are the same instant
        same = self._single(utc_dt(2026, 1, 5, 6), zoned("Asia/Tokyo", 2026, 1, 5, 15))
        self.assertEqual(same, [])

    def test_R33_results_are_aware_ascending_and_in_the_rule_zone(self):
        result = run(
            make_rule(tz="Pacific/Auckland", count=4),
            zoned("Asia/Tokyo", 2025, 12, 1),
            zoned("Europe/London", 2026, 3, 1),
        )
        # 09:00 NZDT (UTC+13) on 5..8 Jan 2026
        self.assertWalls(
            result,
            [(2026, 1, d, 9, 0) for d in (5, 6, 7, 8)],
            tz="Pacific/Auckland",
        )

    def test_R33_result_zone_is_rule_zone_even_when_window_is_in_utc(self):
        result = self._single(utc_dt(2026, 1, 1), utc_dt(2026, 2, 1))
        self.assertEqual(len(result), 1)
        self.assertZone(result[0], NY)
        self.assertNotEqual(result[0].tzinfo, UTC)

    def test_R34_occurrences_outside_the_window_are_not_returned(self):
        result = run(make_rule(count=10), utc_dt(2026, 1, 7), utc_dt(2026, 1, 9))
        self.assertWalls(result, [(2026, 1, 7, 9, 0), (2026, 1, 8, 9, 0)])


# ---------------------------------------------------------------------------
# Validation: each case on its own
# ---------------------------------------------------------------------------


class TestValidation(OccurrenceTestCase):
    # R35 tz

    def test_R35_unknown_tz_name(self):
        self.assertRejected(make_rule(tz="Mars/Olympus_Mons", count=1))

    def test_R35_empty_tz_name(self):
        self.assertRejected(make_rule(tz="", count=1))

    def test_R35_tz_that_zoneinfo_rejects_as_absolute_path(self):
        self.assertRejected(make_rule(tz="/etc/localtime", count=1))

    def test_R35_tz_that_zoneinfo_rejects_as_parent_path(self):
        self.assertRejected(make_rule(tz="../UTC", count=1))

    # R36 freq

    def test_R36_unknown_freq(self):
        self.assertRejected(make_rule(freq="yearly", count=1))

    def test_R36_freq_in_the_wrong_case(self):
        self.assertRejected(make_rule(freq="DAILY", count=1))

    def test_R36_empty_freq(self):
        self.assertRejected(make_rule(freq="", count=1))

    # R37 malformed strings

    def test_R37_start_without_a_time(self):
        self.assertRejected(make_rule(start="2026-01-05", count=1))

    def test_R37_start_that_is_not_a_date(self):
        self.assertRejected(make_rule(start="next tuesday", count=1))

    def test_R37_start_empty(self):
        self.assertRejected(make_rule(start="", count=1))

    def test_R37_start_with_month_thirteen(self):
        self.assertRejected(make_rule(start="2026-13-05T09:00", count=1))

    def test_R37_start_on_a_day_that_does_not_exist(self):
        for start in ("2026-02-30T09:00", "2026-02-29T09:00", "2026-04-31T09:00"):
            with self.subTest(start=start):
                self.assertRejected(make_rule(start=start, count=1))

    def test_R37_start_with_hour_out_of_range(self):
        self.assertRejected(make_rule(start="2026-01-05T25:00", count=1))

    def test_R37_start_with_minute_out_of_range(self):
        self.assertRejected(make_rule(start="2026-01-05T09:60", count=1))

    def test_R37_start_with_seconds_does_not_match_the_format(self):
        self.assertRejected(make_rule(start="2026-01-05T09:00:00", count=1))

    def test_R37_start_with_an_offset_suffix_does_not_match_the_format(self):
        for start in ("2026-01-05T09:00Z", "2026-01-05T09:00+05:00"):
            with self.subTest(start=start):
                self.assertRejected(make_rule(start=start, count=1))

    def test_R37_until_that_is_not_a_date(self):
        self.assertRejected(make_rule(until="soon"))

    def test_R37_until_in_the_wrong_order(self):
        self.assertRejected(make_rule(until="01/08/2026"))

    def test_R37_until_with_a_time_part(self):
        self.assertRejected(make_rule(until="2026-01-08T09:00"))

    def test_R37_until_with_month_thirteen(self):
        self.assertRejected(make_rule(until="2026-13-01"))

    def test_R37_until_on_a_day_that_does_not_exist(self):
        self.assertRejected(make_rule(until="2026-02-30"))

    def test_R37_exdate_without_a_time(self):
        self.assertRejected(make_rule(count=3, exdates=["2026-01-06"]))

    def test_R37_exdate_that_is_not_a_date(self):
        self.assertRejected(make_rule(count=3, exdates=["garbage"]))

    def test_R37_exdate_on_a_day_that_does_not_exist(self):
        self.assertRejected(make_rule(count=3, exdates=["2026-02-30T09:00"]))

    def test_R37_exdate_with_hour_out_of_range(self):
        self.assertRejected(make_rule(count=3, exdates=["2026-01-06T25:00"]))

    def test_R37_one_bad_exdate_among_good_ones(self):
        self.assertRejected(
            make_rule(count=3, exdates=["2026-01-06T09:00", "not-a-time"])
        )

    # R38 interval and count

    def test_R38_interval_zero(self):
        self.assertRejected(make_rule(interval=0, count=2))

    def test_R38_interval_negative(self):
        self.assertRejected(make_rule(interval=-1, count=2))

    def test_R38_interval_float(self):
        self.assertRejected(make_rule(interval=1.5, count=2))

    def test_R38_interval_float_with_integer_value(self):
        self.assertRejected(make_rule(interval=2.0, count=2))

    def test_R38_interval_string(self):
        self.assertRejected(make_rule(interval="2", count=2))

    def test_R38_interval_true_is_not_an_int(self):
        self.assertRejected(make_rule(interval=True, count=2))

    def test_R38_interval_false_is_not_an_int(self):
        self.assertRejected(make_rule(interval=False, count=2))

    def test_R38_count_zero(self):
        self.assertRejected(make_rule(count=0))

    def test_R38_count_negative(self):
        self.assertRejected(make_rule(count=-1))

    def test_R38_count_float(self):
        self.assertRejected(make_rule(count=2.5))

    def test_R38_count_float_with_integer_value(self):
        self.assertRejected(make_rule(count=3.0))

    def test_R38_count_string(self):
        self.assertRejected(make_rule(count="3"))

    def test_R38_count_true_is_not_an_int(self):
        self.assertRejected(make_rule(count=True))

    def test_R38_count_false_is_not_an_int(self):
        self.assertRejected(make_rule(count=False))

    # R39 (same rule as R23, different inputs)

    def test_R39_count_one_with_until_is_still_a_value_error(self):
        self.assertRejected(make_rule(count=1, until="2026-12-31"))

    def test_R39_count_and_until_on_a_weekly_rule(self):
        self.assertRejected(
            make_rule(freq="weekly", byweekday=["MO"], count=2, until="2026-02-01")
        )

    # R40 weekday codes

    def test_R40_unknown_weekday_code(self):
        self.assertRejected(make_rule(freq="weekly", byweekday=["XX"], count=2))

    def test_R40_lowercase_weekday_code(self):
        self.assertRejected(make_rule(freq="weekly", byweekday=["mo"], count=2))

    def test_R40_full_weekday_name(self):
        self.assertRejected(make_rule(freq="weekly", byweekday=["MON"], count=2))

    def test_R40_empty_string_weekday_code(self):
        self.assertRejected(make_rule(freq="weekly", byweekday=[""], count=2))

    def test_R40_one_bad_code_among_valid_ones(self):
        self.assertRejected(
            make_rule(freq="weekly", byweekday=["MO", "FR", "XX"], count=2)
        )

    # R41 / R42 byweekday presence

    def test_R41_empty_byweekday_on_a_weekly_rule(self):
        self.assertRejected(make_rule(freq="weekly", byweekday=[], count=2))

    def test_R42_byweekday_on_a_daily_rule(self):
        self.assertRejected(make_rule(freq="daily", byweekday=["MO"], count=2))

    def test_R42_byweekday_on_a_monthly_rule(self):
        self.assertRejected(make_rule(freq="monthly", byweekday=["MO"], count=2))


# ---------------------------------------------------------------------------
# Machine zone independence
# ---------------------------------------------------------------------------


@unittest.skipUnless(hasattr(time, "tzset"), "needs time.tzset (POSIX)")
class TestMachineZoneIndependence(OccurrenceTestCase):
    def _use_machine_zone(self, zone):
        previous = os.environ.get("TZ")

        def restore():
            if previous is None:
                os.environ.pop("TZ", None)
            else:
                os.environ["TZ"] = previous
            time.tzset()

        self.addCleanup(restore)
        os.environ["TZ"] = zone
        time.tzset()

    def test_R43_results_do_not_depend_on_the_machine_time_zone(self):
        expected = [
            ((2026, 3, 7, 7, 30), (2026, 3, 7, 2, 30)),
            ((2026, 3, 8, 7, 0), (2026, 3, 8, 3, 0)),
            ((2026, 3, 9, 6, 30), (2026, 3, 9, 2, 30)),
        ]
        for zone in ("UTC", "Pacific/Auckland", "America/Los_Angeles", "Asia/Kolkata"):
            with self.subTest(machine_zone=zone):
                self._use_machine_zone(zone)
                result = expand(
                    make_rule(start="2026-03-07T02:30", count=3),
                    utc_dt(2026, 3, 1),
                    utc_dt(2026, 4, 1),
                )
                self.assertMoments(result, expected)

    def test_R43_fold_result_does_not_depend_on_the_machine_time_zone(self):
        for zone in ("UTC", "Pacific/Auckland", "America/Los_Angeles"):
            with self.subTest(machine_zone=zone):
                self._use_machine_zone(zone)
                result = expand(
                    make_rule(start="2026-11-01T01:30", count=1),
                    zoned("Asia/Tokyo", 2026, 10, 1),
                    zoned("Asia/Tokyo", 2026, 12, 1),
                )
                self.assertMoments(
                    result, [((2026, 11, 1, 6, 30), (2026, 11, 1, 1, 30))]
                )

    def test_R43_naive_machine_clock_is_never_consulted_for_the_window(self):
        for zone in ("UTC", "Pacific/Auckland"):
            with self.subTest(machine_zone=zone):
                self._use_machine_zone(zone)
                result = expand(
                    make_rule(count=1),
                    utc_dt(2026, 1, 5, 14, 0),
                    utc_dt(2026, 1, 5, 14, 1),
                )
                self.assertWalls(result, [(2026, 1, 5, 9, 0)])


# ---------------------------------------------------------------------------
# Ambiguities: pin the chosen reading
# ---------------------------------------------------------------------------


class TestChosenReadings(OccurrenceTestCase):
    def test_A1_decision_missing_byweekday_defaults_to_the_start_weekday(self):
        # reading (a): Wed 7 and Wed 14 Jan (reading (b) would raise ValueError)
        rule = {"tz": "UTC", "start": "2026-01-07T10:00", "freq": "weekly", "count": 2}
        result = expand(rule, utc_dt(2026, 1, 1), utc_dt(2026, 2, 1))
        self.assertWalls(
            result,
            [(2026, 1, 7, 10, 0), (2026, 1, 14, 10, 0)],
            tz="UTC",
        )

    def test_A1_decision_empty_byweekday_list_still_raises(self):
        self.assertRejected(
            {
                "tz": "UTC",
                "start": "2026-01-07T10:00",
                "freq": "weekly",
                "byweekday": [],
                "count": 2,
            }
        )

    def test_R17_repeated_weekday_code_gives_one_occurrence_per_listed_weekday(self):
        # 'an occurrence on each listed weekday': MO listed twice is still one Monday -> Mon 5, Mon 12 Jan
        result = run(
            make_rule(
                start="2026-01-05T10:00",
                freq="weekly",
                byweekday=["MO", "MO"],
                count=2,
            )
        )
        self.assertWalls(result, [(2026, 1, 5, 10, 0), (2026, 1, 12, 10, 0)])
        instants = [to_utc(dt) for dt in result]
        self.assertEqual(len(instants), len(set(instants)))

    def test_A2_decision_invalid_rule_beats_the_empty_window_rule(self):
        # reading (a): ValueError (reading (b): [])
        at = utc_dt(2026, 1, 5, 14, 0)
        with self.assertRaises(ValueError):
            expand(make_rule(freq="yearly"), at, at)

    def test_A2_decision_invalid_rule_beats_a_reversed_window(self):
        with self.assertRaises(ValueError):
            expand(make_rule(freq="yearly"), utc_dt(2026, 1, 6), utc_dt(2026, 1, 5))

    def test_A2_decision_count_and_until_beats_the_empty_window_rule(self):
        at = utc_dt(2026, 1, 5, 14, 0)
        with self.assertRaises(ValueError):
            expand(make_rule(count=2, until="2026-02-01"), at, at)

    def test_A2_decision_naive_window_beats_the_empty_window_rule(self):
        naive = datetime(2026, 1, 5, 14, 0)
        with self.assertRaises(ValueError):
            expand(make_rule(count=1), naive, naive)

    def test_A2_decision_naive_start_with_earlier_aware_end_is_a_value_error(self):
        with self.assertRaises(ValueError):
            expand(make_rule(count=1), datetime(2026, 1, 6), utc_dt(2026, 1, 5))



class TestAuditAdditions(OccurrenceTestCase):
    def test_R21_gap_in_a_30_minute_dst_zone_moves_to_the_jump(self):
        # Lord Howe 2026-10-04: 02:00 +10:30 jumps to 02:30 +11:00; 02:15 -> 02:30 +11 = 15:30 UTC on 3 Oct
        rule = {"tz": "Australia/Lord_Howe", "start": "2026-10-04T02:15", "freq": "daily", "count": 1}
        result = run(rule)
        self.assertEqual([to_utc(dt) for dt in result], [utc_dt(2026, 10, 3, 15, 30)])
        self.assertEqual(to_wall(result[0]), datetime(2026, 10, 4, 2, 30))

    def test_R22_fold_in_a_30_minute_dst_zone_takes_the_second(self):
        # Lord Howe 2026-04-05: 02:00 +11 goes back to 01:30 +10:30; second 01:45 is +10:30 = 15:15 UTC on 4 Apr
        rule = {"tz": "Australia/Lord_Howe", "start": "2026-04-05T01:45", "freq": "daily", "count": 1}
        result = run(rule)
        self.assertEqual([to_utc(dt) for dt in result], [utc_dt(2026, 4, 4, 15, 15)])

    def test_R24_unbounded_monthly_rule_with_window_at_the_end_of_time_terminates(self):
        # the series runs out of representable dates in year 9999; the call must still return
        rule = make_rule(start="2026-01-31T09:00", freq="monthly")
        result = expand(rule, utc_dt(9999, 1, 1), datetime(9999, 12, 31, 23, 59, tzinfo=UTC))
        self.assertEqual(
            [to_wall(dt) for dt in result],
            [datetime(9999, m, 31, 9, 0) for m in (1, 3, 5, 7, 8, 10, 12)],
        )


if __name__ == "__main__":
    unittest.main()
