import copy
import dataclasses
import unittest
from datetime import datetime, timedelta, timezone

from logmerge import MergeResult, Record, merge, parse_line

UTC = timezone.utc
PLUS2 = timezone(timedelta(hours=2))


def line(ts="2026-04-02T10:00:00Z", level="INFO", source="api", message="hello"):
    return f"{ts} {level} [{source}] {message}"


def utc(*args):
    return datetime(*args, tzinfo=UTC)


def keys(result):
    return [(r.stream, r.line) for r in result.records]


class ParseLineFormat(unittest.TestCase):
    def test_EX1_spec_example(self):
        r = parse_line("2026-04-02T10:15:30.120+02:00 INFO [api] user login ok")
        self.assertEqual(r, Record(datetime(2026, 4, 2, 10, 15, 30, 120000, tzinfo=PLUS2), "INFO", "api", "user login ok", None, None))

    def test_R7_A1_offset_kept_as_written(self):
        r = parse_line("2026-04-02T10:15:30-05:30 INFO [api] x")
        self.assertEqual(r.timestamp.utcoffset(), -timedelta(hours=5, minutes=30))
        self.assertEqual((r.timestamp.hour, r.timestamp.minute), (10, 15))

    def test_R4_zulu(self):
        r = parse_line(line())
        self.assertEqual(r.timestamp, utc(2026, 4, 2, 10))
        self.assertEqual(r.timestamp.utcoffset(), timedelta(0))

    def test_R15_stream_and_line_none(self):
        r = parse_line(line())
        self.assertIsNone(r.stream)
        self.assertIsNone(r.line)

    def test_R3_fraction_digits_one_to_six(self):
        for frac, micros in ((".1", 100000), (".12", 120000), (".123456", 123456), (".000001", 1)):
            with self.subTest(frac=frac):
                self.assertEqual(parse_line(line(ts=f"2026-04-02T10:00:00{frac}Z")).timestamp.microsecond, micros)

    def test_R3_bad_fractions(self):
        for frac in (".1234567", ".", ".1a"):
            with self.subTest(frac=frac), self.assertRaises(ValueError):
                parse_line(line(ts=f"2026-04-02T10:00:00{frac}Z"))

    def test_R2_R4_R5_bad_timestamp_forms(self):
        bad = [
            "2026-04-02T10:00:00",
            "20260402T101530Z",
            "2026-04-02T10:00:00+0200",
            "2026-04-02T10:00Z",
            "2026-04-02 10:00:00Z",
            "2026-4-02T10:00:00Z",
            "2026-04-02T10:00:00+02",
            "2026-04-02T10:00:00UTC",
            "2026-04-02T10:00:00ZZ",
        ]
        for ts in bad:
            with self.subTest(ts=ts), self.assertRaises(ValueError):
                parse_line(line(ts=ts))

    def test_R6_impossible_date_or_time(self):
        for ts in ("2026-02-30T10:00:00Z", "2026-13-01T10:00:00Z", "2026-04-02T24:00:00Z", "2026-04-02T10:60:00Z",
                   "2026-04-02T10:00:60Z", "2025-02-29T10:00:00Z", "0000-01-01T00:00:00Z"):
            with self.subTest(ts=ts), self.assertRaises(ValueError):
                parse_line(line(ts=ts))

    def test_R6_leap_day_valid(self):
        self.assertEqual(parse_line(line(ts="2024-02-29T10:00:00Z")).timestamp.day, 29)

    def test_A5_offset_bounds_and_case(self):
        for ts in ("2026-04-02T10:00:00+24:00", "2026-04-02T10:00:00+12:60", "2026-04-02T10:00:00z", "2026-04-02t10:00:00Z"):
            with self.subTest(ts=ts), self.assertRaises(ValueError):
                parse_line(line(ts=ts))
        self.assertEqual(parse_line(line(ts="2026-04-02T10:00:00+23:59")).timestamp.utcoffset(), timedelta(hours=23, minutes=59))
        self.assertEqual(parse_line(line(ts="2026-04-02T10:00:00-00:00")).timestamp.utcoffset(), timedelta(0))

    def test_A4_non_ascii_digits_rejected(self):
        with self.assertRaises(ValueError):
            parse_line(line(ts="２０２６-04-02T10:00:00Z"))


class ParseLineFields(unittest.TestCase):
    def test_R8_level_case_insensitive_reported_upper(self):
        for given, expected in (("info", "INFO"), ("Debug", "DEBUG"), ("eRrOr", "ERROR"), ("WARN", "WARN"), ("warn", "WARN")):
            with self.subTest(given=given):
                self.assertEqual(parse_line(line(level=given)).level, expected)

    def test_R9_warning_is_warn(self):
        for given in ("WARNING", "warning", "Warning"):
            with self.subTest(given=given):
                self.assertEqual(parse_line(line(level=given)).level, "WARN")

    def test_R10_unknown_levels(self):
        for level in ("TRACE", "FATAL", "ERR", "INFOO", "", "WARNINGS"):
            with self.subTest(level=level), self.assertRaises(ValueError):
                parse_line(line(level=level))

    def test_A4_level_matching_is_ascii_only(self):
        with self.assertRaises(ValueError):
            parse_line(line(level="ınfo"))

    def test_R11_bad_sources(self):
        for raw in ("2026-04-02T10:00:00Z INFO [] m", "2026-04-02T10:00:00Z INFO [a b] m",
                    "2026-04-02T10:00:00Z INFO [a\tb] m", "2026-04-02T10:00:00Z INFO [[a] m",
                    "2026-04-02T10:00:00Z INFO api m", "2026-04-02T10:00:00Z INFO [api m"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_line(raw)

    def test_A6_unicode_whitespace_in_source(self):
        with self.assertRaises(ValueError):
            parse_line(line(source="a b"))

    def test_R11_source_punctuation_allowed(self):
        self.assertEqual(parse_line(line(source="svc-1.eu/x:9")).source, "svc-1.eu/x:9")

    def test_R12_message_kept_exactly(self):
        for msg in ("  two leading", "trailing  ", "a  b\tc", "[not] a [source]", "ü ✓"):
            with self.subTest(msg=msg):
                self.assertEqual(parse_line(line(message=msg)).message, msg)

    def test_R13_message_empty_at_end_of_line(self):
        self.assertEqual(parse_line("2026-04-02T10:00:00Z INFO [api]").message, "")
        self.assertEqual(parse_line("2026-04-02T10:00:00Z INFO [api] ").message, "")

    def test_R14_bad_char_after_bracket(self):
        for raw in ("2026-04-02T10:00:00Z INFO [api]x", "2026-04-02T10:00:00Z INFO [api]\tx", "2026-04-02T10:00:00Z INFO [api]] x"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_line(raw)

    def test_R1_exactly_one_space_between_parts(self):
        for raw in ("2026-04-02T10:00:00Z  INFO [api] m", "2026-04-02T10:00:00Z INFO  [api] m",
                    " 2026-04-02T10:00:00Z INFO [api] m", "2026-04-02T10:00:00Z\tINFO [api] m",
                    "2026-04-02T10:00:00Z INFO[api] m"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_line(raw)

    def test_R16_blank_and_continuation_lines_raise(self):
        for raw in ("", "   ", "\t", "  continued text", "\tcontinued"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_line(raw)

    def test_A8_crlf_kept_and_newline_rejected(self):
        self.assertEqual(parse_line(line(message="x\r")).message, "x\r")
        with self.assertRaises(ValueError):
            parse_line(line(message="a\nb"))

    def test_A9_non_str_line(self):
        with self.assertRaises(TypeError):
            parse_line(None)


class Streams(unittest.TestCase):
    def test_R30_empty_input(self):
        self.assertEqual(merge([]), MergeResult([], []))
        self.assertEqual(merge([[], []]), MergeResult([], []))

    def test_R17_R23_line_numbers_count_blank_lines(self):
        res = merge([["", line(message="a"), "   ", line(message="b")], [line(message="c")]])
        self.assertEqual(sorted(keys(res)), [(0, 2), (0, 4), (1, 1)])

    def test_R18_blank_lines_ignored_and_do_not_end_record(self):
        res = merge([[line(message="a"), "", " \t ", "  more"]])
        self.assertEqual(res.rejected, [])
        self.assertEqual([r.message for r in res.records], ["a\nmore"])

    def test_R19_continuation_appended_with_leading_ws_stripped(self):
        res = merge([[line(message="head"), "   one", "\t\t two  ", line(ts="2026-04-02T10:00:01Z", message="next")]])
        self.assertEqual([r.message for r in res.records], ["head\none\ntwo  ", "next"])
        self.assertEqual(res.records[0].line, 1)

    def test_R19_continuation_on_empty_message_record(self):
        res = merge([["2026-04-02T10:00:00Z INFO [api]", "  body"]])
        self.assertEqual(res.records[0].message, "\nbody")

    def test_R20_orphan_continuations(self):
        res = merge([["  orphan at start", "  second orphan", "garbage", "  after garbage", line(), "  ok"]])
        self.assertEqual(res.rejected, [(0, 1), (0, 2), (0, 3), (0, 4)])
        self.assertEqual([r.message for r in res.records], ["hello\nok"])

    def test_R20_blank_then_orphan_still_orphan(self):
        res = merge([["bad line", "", "  orphan"]])
        self.assertEqual(res.rejected, [(0, 1), (0, 3)])

    def test_R20_continuation_does_not_cross_streams(self):
        res = merge([[line()], ["  orphan"]])
        self.assertEqual(res.rejected, [(1, 1)])
        self.assertEqual(res.records[0].message, "hello")

    def test_R21_R22_malformed_lines_reported_never_raise(self):
        res = merge([[line(), "nonsense", line(level="TRACE")], ["2026-04-02T10:00:00 INFO [a] no zone", line()]])
        self.assertEqual(res.rejected, [(0, 2), (0, 3), (1, 1)])

    def test_R22_rejected_sorted_by_stream_then_line(self):
        res = merge([["x", "y"], ["z"], ["  w", "q"]])
        self.assertEqual(res.rejected, [(0, 1), (0, 2), (1, 1), (2, 1), (2, 2)])
        self.assertTrue(all(type(item) is tuple for item in res.rejected))

    def test_A7_other_leading_whitespace_is_not_continuation(self):
        res = merge([[line(), " nbsp", "\fformfeed"]])
        self.assertEqual(res.rejected, [(0, 2), (0, 3)])
        self.assertEqual(res.records[0].message, "hello")

    def test_A9_non_str_line_in_stream(self):
        with self.assertRaises(TypeError):
            merge([[line(), None]])


class Duplicates(unittest.TestCase):
    def test_R24_R25_same_instant_different_offset_dropped(self):
        res = merge([[line(ts="2026-04-02T08:00:00Z")], [line(ts="2026-04-02T10:00:00+02:00")]])
        self.assertEqual(keys(res), [(0, 1)])

    def test_R25_twin_in_lower_stream_wins_regardless_of_position(self):
        res = merge([[line(message="other"), line(message="dup")], [line(message="dup")], [line(message="dup")]])
        self.assertEqual(sorted(keys(res)), [(0, 1), (0, 2)])

    def test_R24_differences_make_records_distinct(self):
        base = dict(ts="2026-04-02T10:00:00Z", level="INFO", source="api", message="m")
        variants = [dict(base, ts="2026-04-02T10:00:00.000001Z"), dict(base, level="WARN"), dict(base, source="web"), dict(base, message="m ")]
        for v in variants:
            res = merge([[line(**base)], [line(**v)]])
            with self.subTest(v=v):
                self.assertEqual(len(res.records), 2)

    def test_R24_continuations_count_toward_identity(self):
        res = merge([[line(), "  tail A"], [line(), "  tail B"], [line(), "  tail A"]])
        self.assertEqual(sorted(keys(res)), [(0, 1), (1, 1)])

    def test_R24_level_spelling_normalised_before_compare(self):
        res = merge([[line(level="WARN")], [line(level="warning")]])
        self.assertEqual(keys(res), [(0, 1)])

    def test_A12_fraction_precision_same_instant(self):
        res = merge([[line(ts="2026-04-02T10:00:00.5Z")], [line(ts="2026-04-02T10:00:00.500000Z")]])
        self.assertEqual(keys(res), [(0, 1)])

    def test_A12_source_case_significant(self):
        res = merge([[line(source="api")], [line(source="API")]])
        self.assertEqual(len(res.records), 2)

    def test_R26_repeats_within_stream_kept(self):
        res = merge([[line(), line(), line()]])
        self.assertEqual(keys(res), [(0, 1), (0, 2), (0, 3)])

    def test_A2_lower_stream_with_fewer_copies_still_drops_all(self):
        res = merge([[line()], [line(), line()]])
        self.assertEqual(keys(res), [(0, 1)])

    def test_R25_dropped_duplicates_are_not_rejected(self):
        res = merge([[line()], [line()]])
        self.assertEqual(res.rejected, [])


class Filtering(unittest.TestCase):
    STREAM = [line(level=lvl, message=lvl) for lvl in ("DEBUG", "INFO", "WARN", "ERROR")]

    def test_R27_min_level_thresholds(self):
        for min_level, expected in (("DEBUG", 4), ("INFO", 3), ("WARN", 2), ("ERROR", 1)):
            with self.subTest(min_level=min_level):
                res = merge([self.STREAM], min_level=min_level)
                self.assertEqual(len(res.records), expected)
                self.assertEqual(res.rejected, [])

    def test_R27_min_level_case_insensitive_and_warning(self):
        for min_level in ("warn", "Warning", "WARNING"):
            with self.subTest(min_level=min_level):
                self.assertEqual([r.level for r in merge([self.STREAM], min_level=min_level).records], ["WARN", "ERROR"])

    def test_R27_default_is_debug(self):
        self.assertEqual(len(merge([self.STREAM]).records), 4)

    def test_R28_unknown_min_level(self):
        for bad in ("TRACE", "", "inf", "WARN ", None, 3):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                merge([self.STREAM], min_level=bad)

    def test_A10_min_level_validated_even_with_no_streams(self):
        with self.assertRaises(ValueError):
            merge([], min_level="LOUD")

    def test_A3_continuation_of_filtered_record_not_rejected(self):
        res = merge([[line(level="DEBUG"), "  detail"]], min_level="INFO")
        self.assertEqual(res.records, [])
        self.assertEqual(res.rejected, [])


class Ordering(unittest.TestCase):
    def test_R29_by_instant_across_offsets(self):
        res = merge([[line(ts="2026-04-02T11:00:00+02:00", message="09Z")], [line(ts="2026-04-02T08:30:00Z", message="0830Z")]])
        self.assertEqual([r.message for r in res.records], ["0830Z", "09Z"])

    def test_R29_ties_by_stream_then_line(self):
        ts = "2026-04-02T10:00:00Z"
        res = merge([[line(ts=ts, message="s0b"), line(ts="2026-04-02T09:00:00Z", message="early"), line(ts=ts, message="s0a")],
                     [line(ts="2026-04-02T12:00:00+02:00", message="s1")]])
        self.assertEqual([(r.stream, r.line) for r in res.records], [(0, 2), (0, 1), (0, 3), (1, 1)])

    def test_R29_out_of_order_stream_is_sorted(self):
        res = merge([[line(ts=f"2026-04-02T10:00:0{s}Z", message=str(s)) for s in (5, 1, 3)]])
        self.assertEqual([r.message for r in res.records], ["1", "3", "5"])

    def test_R29_order_property(self):
        streams = [[line(ts=f"2026-04-02T{(i * 7 + s) % 24:02d}:{(i * 13) % 60:02d}:00+0{s}:00", message=f"{s}-{i}") for i in range(30)] for s in range(4)]
        res = merge(streams)
        sort_keys = [(r.timestamp, r.stream, r.line) for r in res.records]
        self.assertEqual(sort_keys, sorted(sort_keys))
        self.assertEqual(len(res.records), 120)


class Output(unittest.TestCase):
    def test_R31_A1_merge_converts_to_utc(self):
        res = merge([[line(ts="2026-04-02T10:15:30.120+02:00")]])
        ts = res.records[0].timestamp
        self.assertEqual(ts.utcoffset(), timedelta(0))
        self.assertEqual((ts.hour, ts.minute, ts.microsecond), (8, 15, 120000))
        self.assertIs(ts.tzinfo, UTC)

    def test_R30_R32_result_types(self):
        res = merge([[line(), "bad"]])
        self.assertIsInstance(res, MergeResult)
        self.assertIs(type(res.records), list)
        self.assertIs(type(res.rejected), list)
        r = res.records[0]
        self.assertEqual(r, Record(utc(2026, 4, 2, 10), "INFO", "api", "hello", 0, 1))
        self.assertIs(type(r.stream), int)
        self.assertIs(type(r.line), int)

    def test_R32_records_are_frozen(self):
        with self.assertRaises(dataclasses.FrozenInstanceError):
            parse_line(line()).level = "ERROR"

    def test_A11_inputs_not_mutated_and_iterables_accepted(self):
        streams = [[line(), "  more"], [line()]]
        before = copy.deepcopy(streams)
        merge(streams)
        self.assertEqual(streams, before)
        res = merge(iter([iter([line()]), (x for x in [line(message="b")])]))
        self.assertEqual(len(res.records), 2)


if __name__ == "__main__":
    unittest.main()
