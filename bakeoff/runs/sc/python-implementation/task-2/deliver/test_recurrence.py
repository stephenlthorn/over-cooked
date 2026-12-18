import os
import time
import unittest
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from recurrence import expand

NY = ZoneInfo("America/New_York")
UTC = timezone.utc


def utc(*args):
    return datetime(*args, tzinfo=UTC)


def rule(**kw):
    base = {"tz": "America/New_York", "start": "2026-01-05T09:00", "freq": "daily"}
    base.update(kw)
    return base


JAN = (utc(2026, 1, 1), utc(2026, 2, 1))
YEAR = (utc(2026, 1, 1), utc(2027, 1, 1))


def run(r, window=YEAR):
    return expand(r, *window)


def as_utc(results):
    return [x.astimezone(UTC) for x in results]


def local_dates(results):
    return [x.date() for x in results]


class SpecExample(unittest.TestCase):
    def test_EX1_daily_count_three(self):
        got = expand(rule(count=3), *JAN)
        self.assertEqual(as_utc(got), [utc(2026, 1, 5, 14), utc(2026, 1, 6, 14), utc(2026, 1, 7, 14)])
        self.assertEqual([(x.hour, x.minute) for x in got], [(9, 0)] * 3)


class Daily(unittest.TestCase):
    def test_R3_interval(self):
        got = run(rule(interval=3, count=3))
        self.assertEqual(local_dates(got), [date(2026, 1, 5), date(2026, 1, 8), date(2026, 1, 11)])

    def test_R1_interval_defaults_to_one(self):
        self.assertEqual(len(run(rule(until="2026-01-14"))), 10)

    def test_R2_same_wall_clock_across_offset_change(self):
        got = run(rule(start="2026-03-06T09:30", count=4))
        self.assertEqual([(x.hour, x.minute) for x in got], [(9, 30)] * 4)
        self.assertEqual(as_utc(got), [utc(2026, 3, 6, 14, 30), utc(2026, 3, 7, 14, 30), utc(2026, 3, 8, 13, 30), utc(2026, 3, 9, 13, 30)])


class Monthly(unittest.TestCase):
    def test_R4_R5_missing_days_skipped(self):
        got = run(rule(start="2026-01-31T10:00", freq="monthly", count=5), (utc(2026, 1, 1), utc(2027, 1, 1)))
        self.assertEqual(local_dates(got), [date(2026, 1, 31), date(2026, 3, 31), date(2026, 5, 31), date(2026, 7, 31), date(2026, 8, 31)])

    def test_R5_thirtieth_skips_february(self):
        got = run(rule(start="2026-01-30T10:00", freq="monthly", count=2))
        self.assertEqual(local_dates(got), [date(2026, 1, 30), date(2026, 3, 30)])

    def test_R6_interval_counted_from_skipped_month(self):
        got = run(rule(start="2026-01-31T10:00", freq="monthly", interval=3, count=3), (utc(2026, 1, 1), utc(2028, 1, 1)))
        self.assertEqual(local_dates(got), [date(2026, 1, 31), date(2026, 7, 31), date(2026, 10, 31)])

    def test_R6_leap_day_yearly_by_interval_twelve(self):
        got = run(rule(start="2024-02-29T10:00", freq="monthly", interval=12, count=2), (utc(2024, 1, 1), utc(2030, 1, 1)))
        self.assertEqual(local_dates(got), [date(2024, 2, 29), date(2028, 2, 29)])


class Weekly(unittest.TestCase):
    def test_R7_R8_R9_R10_interval_two_any_order(self):
        got = run(rule(start="2026-01-07T09:00", freq="weekly", byweekday=["FR", "MO", "WE"], interval=2, count=5))
        self.assertEqual(local_dates(got), [date(2026, 1, 7), date(2026, 1, 9), date(2026, 1, 19), date(2026, 1, 21), date(2026, 1, 23)])
        self.assertTrue(all((x.hour, x.minute) == (9, 0) for x in got))

    def test_R7_weeks_start_on_monday(self):
        got = run(rule(start="2026-01-11T09:00", freq="weekly", byweekday=["MO", "SU"], interval=2, count=3))
        self.assertEqual(local_dates(got), [date(2026, 1, 11), date(2026, 1, 19), date(2026, 1, 25)])

    def test_R11_start_not_listed_is_not_an_occurrence(self):
        got = run(rule(start="2026-01-07T09:00", freq="weekly", byweekday=["TH"], count=2))
        self.assertEqual(local_dates(got), [date(2026, 1, 8), date(2026, 1, 15)])

    def test_R12_A1_CONTRADICTION_omitted_byweekday_uses_start_weekday(self):
        got = run(rule(start="2026-01-07T09:00", freq="weekly", count=3))
        self.assertEqual(local_dates(got), [date(2026, 1, 7), date(2026, 1, 14), date(2026, 1, 21)])

    def test_A7_duplicate_weekday_codes_deduplicated(self):
        got = run(rule(start="2026-01-05T09:00", freq="weekly", byweekday=["MO", "MO"], count=2))
        self.assertEqual(local_dates(got), [date(2026, 1, 5), date(2026, 1, 12)])


class ClockChanges(unittest.TestCase):
    def test_R13_gap_moves_to_moment_of_jump(self):
        got = run(rule(start="2026-03-07T02:30", count=3))
        self.assertEqual(as_utc(got), [utc(2026, 3, 7, 7, 30), utc(2026, 3, 8, 7, 0), utc(2026, 3, 9, 6, 30)])
        self.assertEqual((got[1].hour, got[1].minute), (3, 0))

    def test_R13_gap_start_and_end_minutes(self):
        for hhmm in ("02:00", "02:59"):
            got = run(rule(start=f"2026-03-08T{hhmm}", count=1))
            with self.subTest(hhmm=hhmm):
                self.assertEqual(as_utc(got), [utc(2026, 3, 8, 7, 0)])

    def test_R13_time_just_after_gap_unchanged(self):
        got = run(rule(start="2026-03-08T03:00", count=1))
        self.assertEqual(as_utc(got), [utc(2026, 3, 8, 7, 0)])

    def test_R14_fold_uses_second_occurrence(self):
        got = run(rule(start="2026-10-31T01:30", count=3))
        self.assertEqual(as_utc(got), [utc(2026, 10, 31, 5, 30), utc(2026, 11, 1, 6, 30), utc(2026, 11, 2, 6, 30)])
        self.assertEqual(got[1].utcoffset(), timedelta(hours=-5))

    def test_R22_fold_window_compared_by_instant_in_same_zone(self):
        r = rule(start="2026-11-01T01:30", count=1)
        first_0145 = datetime(2026, 11, 1, 1, 45, tzinfo=NY, fold=0)
        self.assertEqual(expand(r, datetime(2026, 11, 1, 0, 0, tzinfo=NY), first_0145), [])
        second_0100 = datetime(2026, 11, 1, 1, 0, tzinfo=NY, fold=1)
        self.assertEqual(as_utc(expand(r, second_0100, first_0145 + timedelta(days=1))), [utc(2026, 11, 1, 6, 30)])

    def test_A12_A14_whole_day_gap_until_uses_scheduled_date(self):
        r = {"tz": "Pacific/Apia", "start": "2011-12-29T09:00", "freq": "daily", "until": "2011-12-30"}
        got = expand(r, utc(2011, 12, 1), utc(2012, 1, 31))
        self.assertEqual(as_utc(got), [utc(2011, 12, 29, 19), utc(2011, 12, 30, 10)])
        self.assertEqual((got[1].date(), got[1].hour), (date(2011, 12, 31), 0))


class EndingTheSeries(unittest.TestCase):
    def test_R15_count_and_until_rejected(self):
        with self.assertRaises(ValueError):
            run(rule(count=3, until="2026-02-01"))

    def test_R16_unbounded_far_future_window_is_fast(self):
        t0 = time.perf_counter()
        got = expand(rule(), utc(2400, 6, 1), utc(2400, 6, 4))
        self.assertLess(time.perf_counter() - t0, 1.0)
        self.assertEqual(local_dates(got), [date(2400, 6, 1), date(2400, 6, 2), date(2400, 6, 3)])

    def test_R16_unbounded_weekly_and_monthly_far_future(self):
        weekly = expand(rule(freq="weekly", byweekday=["MO"], interval=3), utc(2300, 1, 1), utc(2300, 3, 1))
        self.assertTrue(weekly)
        self.assertTrue(all((x.date() - date(2026, 1, 5)).days % 21 == 0 for x in weekly))
        monthly = expand(rule(start="2026-01-31T09:00", freq="monthly", interval=2), utc(2300, 1, 1), utc(2301, 1, 1))
        self.assertEqual([x.month for x in monthly], [1, 3, 5, 7])

    def test_R17_count_is_over_whole_series(self):
        got = expand(rule(count=3), utc(2026, 1, 6), utc(2026, 2, 1))
        self.assertEqual(local_dates(got), [date(2026, 1, 6), date(2026, 1, 7)])
        self.assertEqual(expand(rule(count=3), utc(2026, 1, 8), utc(2026, 2, 1)), [])

    def test_R18_until_is_inclusive_by_local_date(self):
        got = run(rule(start="2026-01-05T23:30", until="2026-01-07"))
        self.assertEqual(local_dates(got), [date(2026, 1, 5), date(2026, 1, 6), date(2026, 1, 7)])
        self.assertEqual(got[-1].astimezone(UTC).date(), date(2026, 1, 8))

    def test_A6_until_before_start_is_empty(self):
        self.assertEqual(run(rule(until="2026-01-04")), [])

    def test_R18_until_on_start_date(self):
        self.assertEqual(len(run(rule(until="2026-01-05"))), 1)

    def test_R19_exdate_removes_exact_scheduled_time(self):
        got = run(rule(count=3, exdates=["2026-01-06T09:00"]))
        self.assertEqual(local_dates(got), [date(2026, 1, 5), date(2026, 1, 7)])

    def test_R20_exdates_use_up_count(self):
        got = run(rule(count=3, exdates=["2026-01-05T09:00"]))
        self.assertEqual(len(got), 2)

    def test_R19_exdate_compared_before_gap_adjustment(self):
        removed = run(rule(start="2026-03-07T02:30", count=3, exdates=["2026-03-08T02:30"]))
        self.assertEqual(local_dates(removed), [date(2026, 3, 7), date(2026, 3, 9)])
        kept = run(rule(start="2026-03-07T02:30", count=3, exdates=["2026-03-08T03:00"]))
        self.assertEqual(len(kept), 3)

    def test_A11_exdate_matching_nothing_ignored(self):
        got = run(rule(count=2, exdates=["2026-01-05T09:01", "2027-01-01T09:00"]))
        self.assertEqual(len(got), 2)


class Window(unittest.TestCase):
    def test_R21_naive_window_rejected(self):
        with self.assertRaises(ValueError):
            expand(rule(), datetime(2026, 1, 1), utc(2026, 2, 1))
        with self.assertRaises(ValueError):
            expand(rule(), utc(2026, 1, 1), datetime(2026, 2, 1))

    def test_R22_start_inclusive_end_exclusive(self):
        got = expand(rule(count=3), utc(2026, 1, 5, 14), utc(2026, 1, 7, 14))
        self.assertEqual(as_utc(got), [utc(2026, 1, 5, 14), utc(2026, 1, 6, 14)])

    def test_R22_window_in_other_zone(self):
        tokyo = ZoneInfo("Asia/Tokyo")
        got = expand(rule(count=3), datetime(2026, 1, 6, 23, 0, tzinfo=tokyo), datetime(2026, 1, 6, 23, 1, tzinfo=tokyo))
        self.assertEqual(as_utc(got), [utc(2026, 1, 6, 14)])

    def test_R23_empty_or_reversed_window(self):
        self.assertEqual(expand(rule(), utc(2026, 1, 5), utc(2026, 1, 5)), [])
        self.assertEqual(expand(rule(), utc(2026, 2, 1), utc(2026, 1, 1)), [])

    def test_A9_invalid_rule_raises_even_for_empty_window(self):
        with self.assertRaises(ValueError):
            expand(rule(freq="yearly"), utc(2026, 1, 5), utc(2026, 1, 5))
        with self.assertRaises(ValueError):
            expand(rule(), datetime(2026, 2, 1), utc(2026, 1, 1))

    def test_A10_non_datetime_window_and_rule(self):
        with self.assertRaises(TypeError):
            expand(rule(), date(2026, 1, 1), utc(2026, 2, 1))
        with self.assertRaises(TypeError):
            expand(rule(), utc(2026, 1, 1), "2026-02-01")
        with self.assertRaises(TypeError):
            expand([("tz", "UTC")], *JAN)


class Output(unittest.TestCase):
    def test_R24_list_of_aware_ascending_in_rule_zone(self):
        got = run(rule(start="2026-01-07T09:00", freq="weekly", byweekday=["SU", "WE", "MO"], count=9))
        self.assertIs(type(got), list)
        self.assertEqual(got, sorted(got, key=lambda x: x.astimezone(UTC)))
        for x in got:
            self.assertIs(type(x), datetime)
            self.assertIsInstance(x.tzinfo, ZoneInfo)
            self.assertEqual(x.tzinfo.key, "America/New_York")

    def test_R32_independent_of_machine_zone(self):
        r = rule(start="2026-03-07T02:30", count=4)
        baseline = as_utc(run(r))
        old = os.environ.get("TZ")
        try:
            for tz in ("Asia/Kolkata", "America/Los_Angeles", "UTC"):
                os.environ["TZ"] = tz
                time.tzset()
                with self.subTest(tz=tz):
                    self.assertEqual(as_utc(run(r)), baseline)
        finally:
            if old is None:
                os.environ.pop("TZ", None)
            else:
                os.environ["TZ"] = old
            time.tzset()

    def test_R16_subwindows_agree_with_full_window_property(self):
        rules = [
            rule(freq="weekly", byweekday=["TU", "SA"], interval=3),
            rule(start="2026-01-31T01:30", freq="monthly", interval=2),
            rule(start="2026-03-08T02:15", interval=5),
        ]
        full_window = (utc(2026, 1, 1), utc(2031, 1, 1))
        for r in rules:
            full = expand(r, *full_window)
            for offset_days in range(0, 1800, 97):
                a = full_window[0] + timedelta(days=offset_days, hours=offset_days % 24)
                b = a + timedelta(days=45)
                with self.subTest(rule=r, a=a):
                    self.assertEqual(as_utc(expand(r, a, b)), [x.astimezone(UTC) for x in full if a <= x < b])

    def test_R17_count_matches_until_property(self):
        for r_extra in ({"freq": "daily", "interval": 2}, {"freq": "weekly", "byweekday": ["MO", "TH"]}, {"freq": "monthly"}):
            base = rule(start="2026-01-31T09:00", **r_extra)
            by_until = run(dict(base, until="2026-12-31"))
            by_count = run(dict(base, count=len(by_until)))
            with self.subTest(rule=r_extra):
                self.assertEqual(by_until, by_count)


class Validation(unittest.TestCase):
    def assertRejected(self, **kw):
        with self.assertRaises(ValueError):
            run(rule(**kw))

    def test_R25_unknown_tz(self):
        for tz in ("Mars/Olympus", "", "../etc/passwd", "America/New York"):
            with self.subTest(tz=tz):
                self.assertRejected(tz=tz)

    def test_A4_tz_must_be_exact_iana_name(self):
        for tz in ("utc", "america/new_york", 5, None, "localtime"):
            with self.subTest(tz=tz):
                self.assertRejected(tz=tz)

    def test_R26_unknown_freq(self):
        self.assertRejected(freq="yearly")

    def test_A13_freq_case_sensitive(self):
        self.assertRejected(freq="Daily")

    def test_R27_A5_malformed_start(self):
        for start in ("2026-01-05 09:00", "2026-01-05T9:00", "2026-01-05T09:00:00", "2026-01-05T09:00Z",
                      "2026-13-05T09:00", "2026-02-30T09:00", "2026-01-05T24:00", "2026-01-05", "", None, "２０２６-01-05T09:00"):
            with self.subTest(start=start):
                self.assertRejected(start=start)

    def test_R27_malformed_until(self):
        for until in ("2026-1-7", "2026-01-07T00:00", "07/01/2026", "2026-02-30", 20260107):
            with self.subTest(until=until):
                self.assertRejected(until=until)

    def test_R27_malformed_exdate(self):
        for ex in (["2026-01-06"], ["2026-01-06T9:00"], ["nope"], [None]):
            with self.subTest(ex=ex):
                self.assertRejected(exdates=ex)

    def test_A11_exdates_must_be_a_list(self):
        self.assertRejected(exdates="2026-01-06T09:00")

    def test_R28_bad_interval(self):
        for value in (0, -1, True, False, 1.0, "2", None):
            with self.subTest(value=value):
                self.assertRejected(interval=value)

    def test_R28_bad_count(self):
        for value in (0, -3, True, 2.0, "3", None):
            with self.subTest(value=value):
                self.assertRejected(count=value)

    def test_R28_A8_count_one_is_valid(self):
        self.assertEqual(len(run(rule(count=1))), 1)

    def test_R29_empty_byweekday(self):
        self.assertRejected(freq="weekly", byweekday=[])

    def test_R30_unknown_weekday_code(self):
        for codes in (["XX"], ["mo"], ["MON"], ["MO", "FU"]):
            with self.subTest(codes=codes):
                self.assertRejected(freq="weekly", byweekday=codes)

    def test_A7_byweekday_bare_string_rejected(self):
        self.assertRejected(freq="weekly", byweekday="MO")

    def test_R31_byweekday_on_non_weekly(self):
        for freq in ("daily", "monthly"):
            with self.subTest(freq=freq):
                self.assertRejected(freq=freq, byweekday=["MO"])

    def test_A2_unknown_key_rejected(self):
        self.assertRejected(untill="2026-02-01")

    def test_A3_missing_required_key(self):
        for key in ("tz", "start", "freq"):
            r = rule()
            del r[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                run(r)

    def test_A8_none_values_rejected(self):
        for key in ("until", "exdates", "byweekday"):
            with self.subTest(key=key):
                self.assertRejected(**{key: None})

    def test_R1_rule_not_mutated(self):
        r = rule(freq="weekly", byweekday=["FR", "MO"], exdates=["2026-01-09T09:00"], count=4)
        snapshot = {k: (list(v) if isinstance(v, list) else v) for k, v in r.items()}
        run(r)
        self.assertEqual(r, snapshot)


if __name__ == "__main__":
    unittest.main()
