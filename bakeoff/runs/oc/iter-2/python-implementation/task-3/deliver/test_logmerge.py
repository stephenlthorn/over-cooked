import dataclasses
import unittest
from datetime import datetime, timedelta, timezone

from logmerge import MergeResult, Record, merge, parse_line

UTC = timezone.utc
TS = "2026-04-02T10:15:30Z"


def tz(hours=0, minutes=0):
    return timezone(timedelta(hours=hours, minutes=minutes))


def rec_line(ts=TS, level="INFO", source="api", message="x"):
    return f"{ts} {level} [{source}] {message}"


def at(hour, minute=0, second=0, zone="Z"):
    return f"2026-04-02T{hour:02d}:{minute:02d}:{second:02d}{zone}"


def messages(result):
    return [r.message for r in result.records]


def positions(result):
    return [(r.stream, r.line) for r in result.records]


class LogmergeTestCase(unittest.TestCase):
    def assertMalformed(self, text):
        with self.subTest(line=text):
            with self.assertRaises(ValueError):
                parse_line(text)
            result = merge([[text]])
            self.assertEqual(result.rejected, [(0, 1)])
            self.assertEqual(result.records, [])

    def assertAccepted(self, text):
        parsed = parse_line(text)
        result = merge([[text]])
        self.assertEqual(result.rejected, [], msg=text)
        self.assertEqual(len(result.records), 1, msg=text)
        return parsed


class PublicApiTests(LogmergeTestCase):
    def test_R1_record_is_frozen(self):
        record = parse_line(rec_line())
        with self.assertRaises(dataclasses.FrozenInstanceError):
            record.level = "DEBUG"

    def test_R1_merge_result_is_frozen(self):
        result = merge([])
        with self.assertRaises(dataclasses.FrozenInstanceError):
            result.records = []

    def test_R1_record_stream_and_line_default_to_none(self):
        record = Record(
            timestamp=datetime(2026, 4, 2, tzinfo=UTC),
            level="INFO",
            source="a",
            message="m",
        )
        self.assertIsNone(record.stream)
        self.assertIsNone(record.line)

    def test_R1_merge_result_is_constructible_from_its_two_fields(self):
        result = MergeResult(records=[], rejected=[])
        self.assertEqual(result.records, [])
        self.assertEqual(result.rejected, [])

    def test_R2_record_has_exactly_the_documented_fields_in_order(self):
        names = [f.name for f in dataclasses.fields(Record)]
        self.assertEqual(
            names, ["timestamp", "level", "source", "message", "stream", "line"]
        )

    def test_R2_parsed_timestamp_is_an_aware_datetime(self):
        record = parse_line(rec_line())
        self.assertIsInstance(record.timestamp, datetime)
        self.assertIsNotNone(record.timestamp.utcoffset())

    def test_R2_field_types(self):
        record = merge([[rec_line()]]).records[0]
        self.assertIsInstance(record.level, str)
        self.assertIsInstance(record.source, str)
        self.assertIsInstance(record.message, str)
        self.assertIsInstance(record.stream, int)
        self.assertIsInstance(record.line, int)

    def test_R3_merge_returns_merge_result_with_lists(self):
        result = merge([[rec_line(), "garbage"]])
        self.assertIsInstance(result, MergeResult)
        self.assertIsInstance(result.records, list)
        self.assertIsInstance(result.rejected, list)
        for record in result.records:
            self.assertIsInstance(record, Record)

    def test_R3_rejected_items_are_int_pairs_as_tuples(self):
        result = merge([["garbage"], ["  orphan"]])
        self.assertEqual(len(result.rejected), 2)
        for item in result.rejected:
            self.assertIsInstance(item, tuple)
            self.assertEqual(len(item), 2)
            self.assertIsInstance(item[0], int)
            self.assertIsInstance(item[1], int)

    def test_R3_empty_input_gives_empty_result(self):
        for streams in ([], [[]], [[], []]):
            with self.subTest(streams=streams):
                result = merge(streams)
                self.assertEqual(result.records, [])
                self.assertEqual(result.rejected, [])


class LineShapeTests(LogmergeTestCase):
    def test_R4_single_spaces_between_parts_is_valid(self):
        record = self.assertAccepted("2026-04-02T10:15:30Z INFO [api] hello")
        self.assertEqual(record.message, "hello")

    def test_R4_two_spaces_after_timestamp_is_malformed(self):
        self.assertMalformed(f"{TS}  INFO [api] x")

    def test_R4_two_spaces_after_level_is_malformed(self):
        self.assertMalformed(f"{TS} INFO  [api] x")

    def test_R4_tab_after_timestamp_is_malformed(self):
        self.assertMalformed(f"{TS}\tINFO [api] x")

    def test_R4_tab_after_level_is_malformed(self):
        self.assertMalformed(f"{TS} INFO\t[api] x")

    def test_R4_no_space_between_timestamp_and_level_is_malformed(self):
        self.assertMalformed(f"{TS}INFO [api] x")

    def test_R4_no_space_between_level_and_source_is_malformed(self):
        self.assertMalformed(f"{TS} INFO[api] x")

    def test_R4_two_spaces_after_bracket_is_valid_extra_space_is_message(self):
        record = self.assertAccepted(f"{TS} INFO [api]  x")
        self.assertEqual(record.message, " x")

    def test_R5_spec_sample_line(self):
        record = parse_line("2026-04-02T10:15:30.120+02:00 INFO [api] user login ok")
        self.assertEqual(
            record.timestamp,
            datetime(2026, 4, 2, 10, 15, 30, 120000, tzinfo=tz(2)),
        )
        self.assertEqual(record.level, "INFO")
        self.assertEqual(record.source, "api")
        self.assertEqual(record.message, "user login ok")
        self.assertIsNone(record.stream)
        self.assertIsNone(record.line)

    def test_R5_spec_sample_line_through_merge(self):
        text = "2026-04-02T10:15:30.120+02:00 INFO [api] user login ok"
        result = merge([[text]])
        # 10:15:30.120 at +02:00 is 08:15:30.120 UTC
        self.assertEqual(
            result.records,
            [
                Record(
                    timestamp=datetime(2026, 4, 2, 8, 15, 30, 120000, tzinfo=UTC),
                    level="INFO",
                    source="api",
                    message="user login ok",
                    stream=0,
                    line=1,
                )
            ],
        )

    def test_R6_date_and_time_fields_are_read(self):
        record = parse_line("2026-12-31T23:59:58Z INFO [a] m")
        self.assertEqual(record.timestamp, datetime(2026, 12, 31, 23, 59, 58, tzinfo=UTC))

    def test_R6_lowest_time_of_day_is_accepted(self):
        record = self.assertAccepted("2026-01-01T00:00:00Z INFO [a] m")
        self.assertEqual(record.timestamp, datetime(2026, 1, 1, tzinfo=UTC))

    def test_R6_space_instead_of_T_is_malformed(self):
        self.assertMalformed("2026-04-02 10:15:30Z INFO [a] m")

    def test_R6_slash_date_separators_are_malformed(self):
        self.assertMalformed("2026/04/02T10:15:30Z INFO [a] m")

    def test_R6_two_digit_year_is_malformed(self):
        self.assertMalformed("26-04-02T10:15:30Z INFO [a] m")

    def test_R6_five_digit_year_is_malformed(self):
        self.assertMalformed("12026-04-02T10:15:30Z INFO [a] m")

    def test_R6_single_digit_month_is_malformed(self):
        self.assertMalformed("2026-4-02T10:15:30Z INFO [a] m")

    def test_R6_single_digit_hour_is_malformed(self):
        self.assertMalformed("2026-04-02T1:15:30Z INFO [a] m")

    def test_R6_date_only_is_malformed(self):
        self.assertMalformed("2026-04-02Z INFO [a] m")

    def test_R7_one_fraction_digit_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30.1Z INFO [a] m")
        self.assertEqual(record.timestamp.microsecond, 100000)

    def test_R7_three_fraction_digits_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30.120Z INFO [a] m")
        self.assertEqual(record.timestamp.microsecond, 120000)

    def test_R7_six_fraction_digits_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30.123456Z INFO [a] m")
        self.assertEqual(record.timestamp.microsecond, 123456)

    def test_R7_no_fraction_means_zero_microseconds(self):
        record = self.assertAccepted("2026-04-02T10:15:30Z INFO [a] m")
        self.assertEqual(record.timestamp.microsecond, 0)

    def test_R7_dot_with_zero_digits_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.Z INFO [a] m")

    def test_R7_dot_with_zero_digits_before_numeric_offset_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.+02:00 INFO [a] m")

    def test_R7_seven_fraction_digits_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.1234567Z INFO [a] m")

    def test_R7_seven_fraction_digits_with_numeric_offset_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.1234567+02:00 INFO [a] m")

    def test_R7_eight_fraction_digits_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.12345678Z INFO [a] m")

    def test_R7_comma_as_decimal_separator_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30,5Z INFO [a] m")

    def test_R8_Z_designator_is_utc(self):
        record = self.assertAccepted("2026-04-02T10:15:30Z INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))

    def test_R8_positive_offset(self):
        record = self.assertAccepted("2026-04-02T10:15:30+02:00 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=2))

    def test_R8_negative_offset(self):
        record = self.assertAccepted("2026-04-02T10:15:30-05:30 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=-5, minutes=-30))

    def test_R8_zero_numeric_offset_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30+00:00 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))

    def test_R8_offset_plus_23_59_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30+23:59 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=23, minutes=59))

    def test_R8_offset_minus_23_59_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30-23:59 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), -timedelta(hours=23, minutes=59))

    def test_R8_offset_plus_24_00_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+24:00 INFO [a] m")

    def test_R8_offset_minus_24_00_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30-24:00 INFO [a] m")

    def test_R8_offset_minutes_60_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+01:60 INFO [a] m")

    def test_R8_offset_minutes_59_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:30+01:59 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=1, minutes=59))

    def test_R8_one_digit_offset_hour_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+2:00 INFO [a] m")

    def test_R8_one_digit_offset_minute_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+02:0 INFO [a] m")

    def test_R8_three_digit_offset_minute_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+02:000 INFO [a] m")

    def test_R8_text_after_zone_designator_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30ZZ INFO [a] m")

    def test_R9_missing_zone_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30 INFO [a] m")

    def test_R9_missing_zone_with_fraction_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30.123 INFO [a] m")

    def test_R9_compact_form_with_Z_is_malformed(self):
        self.assertMalformed("20260402T101530Z INFO [a] m")

    def test_R9_compact_offset_without_colon_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+0200 INFO [a] m")

    def test_R9_hour_only_offset_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:30+02 INFO [a] m")

    def test_R9_compact_date_with_extended_time_is_malformed(self):
        self.assertMalformed("20260402T10:15:30Z INFO [a] m")

    def test_R9_extended_date_with_compact_time_is_malformed(self):
        self.assertMalformed("2026-04-02T101530Z INFO [a] m")

    def test_R9_missing_seconds_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15Z INFO [a] m")

    def test_R9_missing_seconds_with_offset_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15+02:00 INFO [a] m")

    def test_R9_month_13_is_malformed(self):
        self.assertMalformed("2026-13-02T10:15:30Z INFO [a] m")

    def test_R9_month_00_is_malformed(self):
        self.assertMalformed("2026-00-02T10:15:30Z INFO [a] m")

    def test_R9_day_00_is_malformed(self):
        self.assertMalformed("2026-04-00T10:15:30Z INFO [a] m")

    def test_R9_day_32_is_malformed(self):
        self.assertMalformed("2026-04-32T10:15:30Z INFO [a] m")

    def test_R9_april_31_is_malformed(self):
        self.assertMalformed("2026-04-31T10:15:30Z INFO [a] m")

    def test_R9_april_30_is_accepted(self):
        self.assertAccepted("2026-04-30T10:15:30Z INFO [a] m")

    def test_R9_feb_29_2028_leap_day_is_accepted(self):
        record = self.assertAccepted("2028-02-29T10:15:30Z INFO [a] m")
        self.assertEqual(record.timestamp, datetime(2028, 2, 29, 10, 15, 30, tzinfo=UTC))

    def test_R9_feb_29_2026_is_malformed(self):
        self.assertMalformed("2026-02-29T10:15:30Z INFO [a] m")

    def test_R9_feb_28_2026_is_accepted(self):
        self.assertAccepted("2026-02-28T10:15:30Z INFO [a] m")

    def test_R9_feb_29_2000_divisible_by_400_is_accepted(self):
        self.assertAccepted("2000-02-29T10:15:30Z INFO [a] m")

    def test_R9_feb_29_2100_divisible_by_100_only_is_malformed(self):
        self.assertMalformed("2100-02-29T10:15:30Z INFO [a] m")

    def test_R9_feb_30_is_malformed(self):
        self.assertMalformed("2028-02-30T10:15:30Z INFO [a] m")

    def test_R9_year_0000_is_malformed(self):
        self.assertMalformed("0000-01-01T00:00:00Z INFO [a] m")

    def test_R9_hour_24_is_malformed(self):
        self.assertMalformed("2026-04-02T24:00:00Z INFO [a] m")

    def test_R9_hour_23_is_accepted(self):
        self.assertAccepted("2026-04-02T23:00:00Z INFO [a] m")

    def test_R9_minute_60_is_malformed(self):
        self.assertMalformed("2026-04-02T10:60:30Z INFO [a] m")

    def test_R9_minute_59_is_accepted(self):
        self.assertAccepted("2026-04-02T10:59:30Z INFO [a] m")

    def test_R9_second_60_is_malformed(self):
        self.assertMalformed("2026-04-02T10:15:60Z INFO [a] m")

    def test_R9_second_59_is_accepted(self):
        record = self.assertAccepted("2026-04-02T10:15:59Z INFO [a] m")
        self.assertEqual(record.timestamp.second, 59)

    def test_R10_parse_line_keeps_the_written_positive_offset(self):
        record = parse_line("2026-04-02T10:00:00+02:00 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=2))
        self.assertEqual(record.timestamp.hour, 10)

    def test_R10_parse_line_keeps_the_written_negative_offset(self):
        record = parse_line("2026-04-02T10:00:00-03:30 INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=-3, minutes=-30))
        self.assertEqual(record.timestamp.hour, 10)

    def test_R10_parse_line_keeps_Z_as_zero_offset(self):
        record = parse_line("2026-04-02T10:00:00Z INFO [a] m")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        self.assertEqual(record.timestamp.hour, 10)

    def test_R11_levels_are_reported_in_upper_case(self):
        for written, expected in (
            ("DEBUG", "DEBUG"),
            ("INFO", "INFO"),
            ("WARN", "WARN"),
            ("ERROR", "ERROR"),
            ("debug", "DEBUG"),
            ("info", "INFO"),
            ("warn", "WARN"),
            ("error", "ERROR"),
            ("Info", "INFO"),
            ("wArN", "WARN"),
            ("eRRor", "ERROR"),
        ):
            with self.subTest(level=written):
                text = rec_line(level=written)
                self.assertEqual(self.assertAccepted(text).level, expected)

    def test_R12_WARNING_is_reported_as_WARN(self):
        self.assertEqual(self.assertAccepted(rec_line(level="WARNING")).level, "WARN")

    def test_R12_lower_and_mixed_case_warning_are_accepted(self):
        for written in ("warning", "Warning", "wArNiNg"):
            with self.subTest(level=written):
                self.assertEqual(self.assertAccepted(rec_line(level=written)).level, "WARN")

    def test_R13_unknown_levels_are_malformed(self):
        for written in ("TRACE", "FATAL", "NOTICE", "CRITICAL", "VERBOSE"):
            self.assertMalformed(rec_line(level=written))

    def test_R13_level_with_extra_characters_is_malformed(self):
        for written in ("INFOX", "XINFO", "WARNINGS", "WARNIN", "INF", "ERRORS"):
            self.assertMalformed(rec_line(level=written))

    def test_R13_numeric_level_is_malformed(self):
        self.assertMalformed(rec_line(level="3"))

    def test_R14_one_character_source_is_accepted(self):
        self.assertEqual(self.assertAccepted(rec_line(source="a")).source, "a")

    def test_R14_source_text_is_kept_as_written(self):
        record = self.assertAccepted(rec_line(source="My-Svc.v2_x/y:z"))
        self.assertEqual(record.source, "My-Svc.v2_x/y:z")

    def test_R14_empty_source_is_malformed(self):
        self.assertMalformed(rec_line(source=""))

    def test_R14_space_inside_source_is_malformed(self):
        self.assertMalformed(rec_line(source="a b"))

    def test_R14_tab_inside_source_is_malformed(self):
        self.assertMalformed(rec_line(source="a\tb"))

    def test_R14_leading_space_inside_brackets_is_malformed(self):
        self.assertMalformed(rec_line(source=" a"))

    def test_R14_trailing_space_inside_brackets_is_malformed(self):
        self.assertMalformed(rec_line(source="a "))

    def test_R14_whitespace_only_source_is_malformed(self):
        self.assertMalformed(rec_line(source=" "))

    def test_R14_open_bracket_inside_source_is_malformed(self):
        self.assertMalformed(rec_line(source="a[b"))

    def test_R14_doubled_open_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [[a] x")

    def test_R14_missing_brackets_is_malformed(self):
        self.assertMalformed(f"{TS} INFO api x")

    def test_R14_missing_closing_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api x")

    def test_R14_missing_opening_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO api] x")

    def test_R15_message_is_kept_exactly(self):
        record = self.assertAccepted(rec_line(message="user login ok"))
        self.assertEqual(record.message, "user login ok")

    def test_R15_internal_double_spaces_are_kept(self):
        self.assertEqual(self.assertAccepted(rec_line(message="a  b   c")).message, "a  b   c")

    def test_R15_trailing_spaces_are_kept(self):
        self.assertEqual(self.assertAccepted(rec_line(message="x  ")).message, "x  ")

    def test_R15_leading_extra_spaces_are_kept(self):
        # three spaces after ']': the first is the separator, two belong to the message
        record = self.assertAccepted(f"{TS} INFO [api]   x")
        self.assertEqual(record.message, "  x")

    def test_R15_tab_inside_message_is_kept(self):
        self.assertEqual(self.assertAccepted(rec_line(message="a\tb")).message, "a\tb")

    def test_R15_brackets_in_message_are_kept(self):
        record = self.assertAccepted(rec_line(message="[b] see [c]"))
        self.assertEqual(record.message, "[b] see [c]")
        self.assertEqual(record.source, "api")

    def test_R15_non_ascii_message_is_kept(self):
        self.assertEqual(self.assertAccepted(rec_line(message="caf\u00e9 \u2713")).message, "caf\u00e9 \u2713")

    def test_R16_line_ending_right_after_bracket_has_empty_message(self):
        record = self.assertAccepted(f"{TS} INFO [api]")
        self.assertEqual(record.message, "")

    def test_R16_single_trailing_space_after_bracket_has_empty_message(self):
        record = self.assertAccepted(f"{TS} INFO [api] ")
        self.assertEqual(record.message, "")

    def test_R16_two_trailing_spaces_after_bracket_is_one_space_message(self):
        record = self.assertAccepted(f"{TS} INFO [api]  ")
        self.assertEqual(record.message, " ")

    def test_R17_character_directly_after_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api]x")

    def test_R17_tab_directly_after_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api]\tx")

    def test_R17_tab_alone_after_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api]\t")

    def test_R17_colon_directly_after_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api]: x")

    def test_R17_second_closing_bracket_directly_after_bracket_is_malformed(self):
        self.assertMalformed(f"{TS} INFO [api]] x")

    def test_R17_second_bracket_group_after_a_space_is_message(self):
        record = self.assertAccepted(f"{TS} INFO [api] [b] msg")
        self.assertEqual(record.message, "[b] msg")

    def test_R18_parse_line_sets_stream_and_line_to_none(self):
        record = parse_line(rec_line())
        self.assertIsNone(record.stream)
        self.assertIsNone(record.line)

    def test_R19_continuation_line_raises_value_error(self):
        for text in ("  continued", "\tcontinued", " " + rec_line()):
            with self.subTest(line=text):
                with self.assertRaises(ValueError):
                    parse_line(text)

    def test_R19_blank_lines_raise_value_error(self):
        for text in ("", " ", "   ", "\t", " \t "):
            with self.subTest(line=text):
                with self.assertRaises(ValueError):
                    parse_line(text)

    def test_R19_arbitrary_text_raises_value_error(self):
        for text in ("hello", "not a record at all", "INFO [api] x"):
            with self.subTest(line=text):
                with self.assertRaises(ValueError):
                    parse_line(text)


class StreamTests(LogmergeTestCase):
    def test_R20_min_level_defaults_to_debug(self):
        result = merge([[rec_line(level="DEBUG", message="d")]])
        self.assertEqual(messages(result), ["d"])

    def test_R20_min_level_may_be_given_positionally(self):
        streams = [[rec_line(level="DEBUG", message="d"), rec_line(level="ERROR", message="e")]]
        self.assertEqual(messages(merge(streams, "ERROR")), ["e"])

    def test_R20_min_level_may_be_given_by_keyword(self):
        streams = [[rec_line(level="DEBUG", message="d"), rec_line(level="ERROR", message="e")]]
        self.assertEqual(messages(merge(streams, min_level="ERROR")), ["e"])

    def test_R21_streams_are_numbered_from_zero_in_order_given(self):
        result = merge(
            [
                [rec_line(ts=at(10), message="a")],
                [rec_line(ts=at(11), message="b")],
                [rec_line(ts=at(12), message="c")],
            ]
        )
        self.assertEqual([(r.message, r.stream) for r in result.records], [("a", 0), ("b", 1), ("c", 2)])

    def test_R21_rejected_uses_zero_based_stream_numbers(self):
        result = merge([[rec_line()], ["garbage"]])
        self.assertEqual(result.rejected, [(1, 1)])

    def test_R21_empty_stream_still_consumes_a_number(self):
        result = merge([[], [rec_line()]])
        self.assertEqual(positions(result), [(1, 1)])

    def test_R22_lines_are_numbered_from_one(self):
        self.assertEqual(positions(merge([[rec_line()]])), [(0, 1)])

    def test_R22_lines_are_numbered_per_stream(self):
        result = merge([[rec_line(ts=at(10), message="a")], [rec_line(ts=at(11), message="b")]])
        self.assertEqual(positions(result), [(0, 1), (1, 1)])

    def test_R22_blank_lines_count_toward_line_numbers(self):
        stream = ["", "   ", rec_line(message="a"), "", "\t", rec_line(ts=at(11), message="b")]
        self.assertEqual(positions(merge([stream])), [(0, 3), (0, 6)])

    def test_R22_rejected_line_numbers_count_blank_lines(self):
        result = merge([["", "", "garbage"]])
        self.assertEqual(result.rejected, [(0, 3)])

    def test_R23_blank_lines_are_ignored_not_rejected(self):
        for blank in ("", " ", "   ", "\t", " \t ", "\t\t"):
            with self.subTest(blank=blank):
                result = merge([[blank]])
                self.assertEqual(result.records, [])
                self.assertEqual(result.rejected, [])

    def test_R23_blank_whitespace_line_is_not_a_continuation(self):
        result = merge([[rec_line(message="x"), "   "]])
        self.assertEqual(messages(result), ["x"])
        self.assertEqual(result.rejected, [])

    def test_R23_blank_line_at_stream_start_is_not_an_orphan(self):
        result = merge([["  ", rec_line()]])
        self.assertEqual(result.rejected, [])
        self.assertEqual(len(result.records), 1)

    def test_R24_continuation_after_blank_line_still_attaches(self):
        result = merge([[rec_line(message="x"), "", "  more"]])
        self.assertEqual(messages(result), ["x\nmore"])
        self.assertEqual(result.rejected, [])

    def test_R24_continuation_after_several_blank_lines_still_attaches(self):
        result = merge([[rec_line(message="x"), "", "  ", "\t", "  more"]])
        self.assertEqual(messages(result), ["x\nmore"])
        self.assertEqual(result.rejected, [])

    def test_R24_blank_line_between_continuations_does_not_split_the_record(self):
        result = merge([[rec_line(message="x"), "  a", "", "  b"]])
        self.assertEqual(messages(result), ["x\na\nb"])

    def test_R25_continuation_is_appended_after_newline(self):
        result = merge([[rec_line(message="x"), "  more"]])
        self.assertEqual(messages(result), ["x\nmore"])

    def test_R25_several_continuations_are_appended_in_order(self):
        result = merge([[rec_line(message="x"), " a", " b", " c"]])
        self.assertEqual(messages(result), ["x\na\nb\nc"])

    def test_R25_leading_tab_continuation(self):
        result = merge([[rec_line(message="x"), "\tmore"]])
        self.assertEqual(messages(result), ["x\nmore"])

    def test_R25_mixed_leading_spaces_and_tabs_are_all_removed(self):
        result = merge([[rec_line(message="x"), " \t  \tmore"]])
        self.assertEqual(messages(result), ["x\nmore"])

    def test_R25_internal_and_trailing_whitespace_of_continuation_is_kept(self):
        result = merge([[rec_line(message="x"), "  a  b  "]])
        self.assertEqual(messages(result), ["x\na  b  "])

    def test_R25_continuation_that_looks_like_a_record_is_just_text(self):
        looks_like_record = "  " + rec_line(ts=at(11), message="y")
        result = merge([[rec_line(message="x"), looks_like_record]])
        self.assertEqual(len(result.records), 1)
        self.assertEqual(result.records[0].message, "x\n" + rec_line(ts=at(11), message="y"))

    def test_R25_continuation_attaches_to_empty_message_record(self):
        result = merge([[f"{TS} INFO [api]", "  more"]])
        self.assertEqual(messages(result), ["\nmore"])

    def test_R25_continuation_attaches_to_the_most_recent_record_only(self):
        result = merge(
            [[rec_line(ts=at(10), message="a"), rec_line(ts=at(11), message="b"), "  c"]]
        )
        self.assertEqual(messages(result), ["a", "b\nc"])

    def test_R26_continuation_at_stream_start_is_rejected(self):
        result = merge([["  orphan", rec_line(message="x")]])
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(messages(result), ["x"])

    def test_R26_continuation_after_only_blank_lines_at_stream_start_is_rejected(self):
        result = merge([["", "  ", "  orphan"]])
        self.assertEqual(result.rejected, [(0, 3)])
        self.assertEqual(result.records, [])

    def test_R26_tab_continuation_at_stream_start_is_rejected(self):
        result = merge([["\torphan"]])
        self.assertEqual(result.rejected, [(0, 1)])

    def test_R27_continuation_after_malformed_line_is_rejected(self):
        result = merge([[rec_line(message="x"), "garbage", "  cont"]])
        self.assertEqual(result.rejected, [(0, 2), (0, 3)])
        self.assertEqual(messages(result), ["x"])

    def test_R27_continuation_after_malformed_line_and_blank_is_rejected(self):
        result = merge([[rec_line(message="x"), "garbage", "", "  cont"]])
        self.assertEqual(result.rejected, [(0, 2), (0, 4)])
        self.assertEqual(messages(result), ["x"])

    def test_R27_continuation_after_record_with_bad_timestamp_is_rejected(self):
        result = merge([[rec_line(ts="2026-04-02T10:15:30", message="x"), "  cont"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 2)])
        self.assertEqual(result.records, [])

    def test_R28_continuation_after_orphan_continuation_is_rejected(self):
        result = merge([["  a", "  b"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 2)])

    def test_R28_three_orphans_in_a_row_are_all_rejected(self):
        result = merge([["  a", "  b", "  c"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 2), (0, 3)])

    def test_R28_orphan_chain_with_blank_between_is_rejected(self):
        result = merge([["  a", "", "  b"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 3)])

    def test_R28_orphan_chain_after_malformed_line_does_not_reach_earlier_record(self):
        result = merge([[rec_line(message="x"), "garbage", "  a", "  b"]])
        self.assertEqual(result.rejected, [(0, 2), (0, 3), (0, 4)])
        self.assertEqual(messages(result), ["x"])

    def test_R28_a_new_record_after_orphans_accepts_continuations_again(self):
        result = merge([["  a", rec_line(message="x"), "  b"]])
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(messages(result), ["x\nb"])

    def test_R29_text_that_is_not_a_record_line_is_malformed(self):
        for text in ("hello", "ERROR something broke", "[api] x", "2026-04-02T10:15:30Z"):
            self.assertMalformed(text)

    def test_R29_malformed_line_between_records_is_rejected_and_records_kept(self):
        result = merge([[rec_line(ts=at(10), message="a"), "garbage", rec_line(ts=at(11), message="b")]])
        self.assertEqual(messages(result), ["a", "b"])
        self.assertEqual(result.rejected, [(0, 2)])

    def test_R30_merge_never_raises_on_malformed_input(self):
        streams = [
            ["", "garbage", "  orphan", "\t", "2026-13-45T99:99:99Z INFO [a] m"],
            ["{}", "\x00", "[[[", "   "],
            ["0001-01-01T00:30:00+01:00 INFO [a] m"],
        ]
        result = merge(streams)
        self.assertEqual(result.records, [])
        self.assertEqual(
            result.rejected,
            [(0, 2), (0, 3), (0, 5), (1, 1), (1, 2), (1, 3), (2, 1)],
        )

    def test_R31_rejected_is_sorted_by_stream_then_line(self):
        result = merge([["bad", rec_line(), "bad2", "bad3"], ["bad4"], ["", "bad5"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 3), (0, 4), (1, 1), (2, 2)])

    def test_R31_rejected_orders_line_numerically_not_textually(self):
        stream = [rec_line(ts=at(10))] * 1 + ["bad"] * 9 + ["", "bad"]
        # lines 2..10 and line 12 are malformed; 10 must sort after 9, 12 after 10
        result = merge([stream])
        self.assertEqual(result.rejected, [(0, n) for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12)])

    def test_R31_rejected_orders_stream_numerically_across_many_streams(self):
        streams = [[] for _ in range(11)]
        streams[10] = ["bad"]
        streams[2] = ["bad"]
        streams[1] = ["bad"]
        self.assertEqual(merge(streams).rejected, [(1, 1), (2, 1), (10, 1)])

    def test_R31_rejected_is_sorted_even_when_orphans_follow_malformed_lines_in_other_streams(self):
        result = merge([["  a"], ["bad", "  b"], ["  c"]])
        self.assertEqual(result.rejected, [(0, 1), (1, 1), (1, 2), (2, 1)])

    def test_R32_record_line_is_where_it_starts(self):
        stream = ["", rec_line(ts=at(10), message="a"), "  c1", "  c2", rec_line(ts=at(11), message="b")]
        result = merge([stream])
        self.assertEqual([(r.message, r.line) for r in result.records], [("a\nc1\nc2", 2), ("b", 5)])

    def test_R32_record_after_malformed_lines_keeps_its_own_line_number(self):
        result = merge([["bad", "  orphan", rec_line()]])
        self.assertEqual(positions(result), [(0, 3)])

    def test_R33_continuation_at_second_stream_start_is_orphan_even_after_a_record(self):
        result = merge([[rec_line(message="x")], ["  cont"]])
        self.assertEqual(result.rejected, [(1, 1)])
        self.assertEqual(messages(result), ["x"])

    def test_R33_continuation_after_blank_at_second_stream_start_is_orphan(self):
        result = merge([[rec_line(message="x")], ["", "  cont"]])
        self.assertEqual(result.rejected, [(1, 2)])
        self.assertEqual(messages(result), ["x"])

    def test_R33_continuations_attach_within_their_own_stream(self):
        result = merge(
            [
                [rec_line(ts=at(10), message="a"), "  a2"],
                [rec_line(ts=at(11), message="b"), "  b2"],
            ]
        )
        self.assertEqual(messages(result), ["a\na2", "b\nb2"])
        self.assertEqual(result.rejected, [])


class DuplicateTests(LogmergeTestCase):
    def test_R34_same_instant_different_offsets_are_the_same_record(self):
        # 10:00:00+02:00 is 08:00:00Z
        result = merge([[rec_line(ts=at(10, zone="+02:00"))], [rec_line(ts=at(8))]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_same_instant_with_offsets_in_the_other_stream_order(self):
        result = merge([[rec_line(ts=at(8))], [rec_line(ts=at(10, zone="+02:00"))]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_spec_example_10_00_plus_2_matches_08_00_Z_and_keeps_lower_stream_text(self):
        result = merge(
            [
                ["2026-04-02T10:00:00+02:00 INFO [api] ping"],
                ["2026-04-02T08:00:00Z INFO [api] ping"],
            ]
        )
        self.assertEqual(len(result.records), 1)
        self.assertEqual(result.records[0].stream, 0)
        self.assertEqual(result.records[0].timestamp, datetime(2026, 4, 2, 8, 0, 0, tzinfo=UTC))

    def test_R34_negative_and_positive_offsets_for_the_same_instant_match(self):
        # 20:00:00-05:30 is 01:30:00Z next day; 03:30:00+02:00 on 04-03 is 01:30:00Z too
        result = merge(
            [
                [rec_line(ts="2026-04-02T20:00:00-05:30")],
                [rec_line(ts="2026-04-03T03:30:00+02:00")],
            ]
        )
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_fraction_digit_count_does_not_change_the_instant(self):
        result = merge(
            [
                [rec_line(ts="2026-04-02T10:00:00.5Z")],
                [rec_line(ts="2026-04-02T10:00:00.500000Z")],
            ]
        )
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_explicit_zero_fraction_equals_no_fraction(self):
        result = merge([[rec_line(ts="2026-04-02T10:00:00Z")], [rec_line(ts="2026-04-02T10:00:00.000Z")]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_instants_one_microsecond_apart_are_not_the_same(self):
        result = merge(
            [
                [rec_line(ts="2026-04-02T10:00:00.000001Z")],
                [rec_line(ts="2026-04-02T10:00:00.000002Z")],
            ]
        )
        self.assertEqual(positions(result), [(0, 1), (1, 1)])

    def test_R34_instants_one_second_apart_are_not_the_same(self):
        result = merge([[rec_line(ts=at(10, 0, 0))], [rec_line(ts=at(10, 0, 1))]])
        self.assertEqual(len(result.records), 2)

    def test_R34_different_level_is_not_a_duplicate(self):
        result = merge([[rec_line(level="INFO")], [rec_line(level="ERROR")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_different_source_is_not_a_duplicate(self):
        result = merge([[rec_line(source="api")], [rec_line(source="db")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_source_comparison_is_case_sensitive(self):
        result = merge([[rec_line(source="api")], [rec_line(source="API")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_different_message_is_not_a_duplicate(self):
        result = merge([[rec_line(message="a")], [rec_line(message="b")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_message_comparison_is_case_sensitive(self):
        result = merge([[rec_line(message="Hello")], [rec_line(message="hello")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_message_trailing_space_difference_is_not_a_duplicate(self):
        result = merge([[rec_line(message="x")], [rec_line(message="x ")]])
        self.assertEqual(len(result.records), 2)

    def test_R34_level_spelling_differences_do_not_hide_a_duplicate(self):
        result = merge([[rec_line(level="warning")], [rec_line(level="WARN")]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_level_case_differences_do_not_hide_a_duplicate(self):
        result = merge([[rec_line(level="info")], [rec_line(level="INFO")]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_continuation_text_is_part_of_identity_when_only_one_has_it(self):
        result = merge([[rec_line(message="x"), "  more"], [rec_line(message="x")]])
        self.assertEqual(positions(result), [(0, 1), (1, 1)])
        self.assertEqual(messages(result), ["x\nmore", "x"])

    def test_R34_continuation_text_is_part_of_identity_when_it_differs(self):
        result = merge([[rec_line(message="x"), "  one"], [rec_line(message="x"), "  two"]])
        self.assertEqual(messages(result), ["x\none", "x\ntwo"])

    def test_R34_identical_continuations_make_a_duplicate_and_leave_no_rejects(self):
        result = merge([[rec_line(message="x"), "  more"], [rec_line(message="x"), "  more"]])
        self.assertEqual(positions(result), [(0, 1)])
        self.assertEqual(result.rejected, [])

    def test_R34_continuation_indentation_does_not_matter_for_identity(self):
        result = merge([[rec_line(message="x"), "  more"], [rec_line(message="x"), "\t\tmore"]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R34_dropped_duplicate_leaves_nothing_in_rejected(self):
        result = merge([[rec_line()], [rec_line()]])
        self.assertEqual(result.rejected, [])

    def test_R35_twin_in_lower_stream_is_dropped_and_lower_stream_kept(self):
        result = merge([[rec_line()], [rec_line()]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R35_record_in_stream_2_with_twin_in_stream_0_is_dropped(self):
        result = merge([[rec_line(message="dup")], [rec_line(message="other")], [rec_line(message="dup")]])
        self.assertEqual([(r.message, r.stream) for r in result.records], [("dup", 0), ("other", 1)])

    def test_R35_record_in_stream_2_with_twin_in_stream_1_is_dropped(self):
        result = merge([[], [rec_line()], [rec_line()]])
        self.assertEqual(positions(result), [(1, 1)])

    def test_R35_twin_in_a_higher_stream_does_not_drop_the_lower_record(self):
        result = merge([[rec_line(ts=at(9), message="only0")], [rec_line(ts=at(9), message="only0")]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R35_twin_detected_regardless_of_line_position(self):
        stream0 = [rec_line(ts=at(9), message="a"), rec_line(ts=at(10), message="dup")]
        stream1 = ["", "", rec_line(ts=at(10), message="dup"), rec_line(ts=at(11), message="b")]
        result = merge([stream0, stream1])
        self.assertEqual(positions(result), [(0, 1), (0, 2), (1, 4)])

    def test_R35_record_dropped_in_middle_stream_is_still_twin_for_higher_stream(self):
        result = merge([[rec_line()], [rec_line()], [rec_line()]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R36_identical_records_in_one_stream_are_all_kept(self):
        result = merge([[rec_line(), rec_line(), rec_line()]])
        self.assertEqual(positions(result), [(0, 1), (0, 2), (0, 3)])

    def test_R36_same_instant_different_offsets_within_one_stream_are_all_kept(self):
        result = merge([[rec_line(ts=at(10, zone="+02:00")), rec_line(ts=at(8))]])
        self.assertEqual(positions(result), [(0, 1), (0, 2)])

    def test_R36_repeats_in_a_higher_stream_are_all_dropped_by_one_lower_twin(self):
        result = merge([[rec_line()], [rec_line(), rec_line()]])
        self.assertEqual(positions(result), [(0, 1)])

    def test_R36_repeats_in_the_lower_stream_are_kept_and_higher_twin_is_dropped(self):
        result = merge([[rec_line(), rec_line()], [rec_line()]])
        self.assertEqual(positions(result), [(0, 1), (0, 2)])

    def test_R36_repeats_in_the_same_stream_are_kept_even_when_separated_by_other_records(self):
        stream = [rec_line(message="a"), rec_line(message="b"), rec_line(message="a")]
        self.assertEqual(positions(merge([stream])), [(0, 1), (0, 2), (0, 3)])


class MinLevelTests(LogmergeTestCase):
    @staticmethod
    def four_levels():
        return [
            [
                rec_line(level="DEBUG", message="d"),
                rec_line(level="INFO", message="i"),
                rec_line(level="WARN", message="w"),
                rec_line(level="ERROR", message="e"),
            ]
        ]

    def test_R37_upper_case_names(self):
        self.assertEqual(messages(merge(self.four_levels(), "INFO")), ["i", "w", "e"])

    def test_R37_lower_case_names(self):
        self.assertEqual(messages(merge(self.four_levels(), "info")), ["i", "w", "e"])

    def test_R37_mixed_case_names(self):
        self.assertEqual(messages(merge(self.four_levels(), "ErRoR")), ["e"])

    def test_R37_warning_spelling_is_accepted(self):
        self.assertEqual(messages(merge(self.four_levels(), "WARNING")), ["w", "e"])

    def test_R37_lower_case_warning_spelling_is_accepted(self):
        self.assertEqual(messages(merge(self.four_levels(), "warning")), ["w", "e"])

    def test_R37_warn_spelling_is_accepted(self):
        self.assertEqual(messages(merge(self.four_levels(), "Warn")), ["w", "e"])

    def test_R37_debug_keeps_everything(self):
        self.assertEqual(messages(merge(self.four_levels(), "debug")), ["d", "i", "w", "e"])

    def test_R37_WARNING_record_passes_a_WARN_threshold(self):
        result = merge([[rec_line(level="WARNING", message="w")]], "WARN")
        self.assertEqual(messages(result), ["w"])
        self.assertEqual(result.records[0].level, "WARN")

    def test_R38_records_below_min_level_are_dropped_and_not_rejected(self):
        result = merge(self.four_levels(), "ERROR")
        self.assertEqual(messages(result), ["e"])
        self.assertEqual(result.rejected, [])

    def test_R38_record_at_exactly_min_level_is_kept(self):
        self.assertEqual(messages(merge(self.four_levels(), "WARN"))[0], "w")

    def test_R38_record_just_below_min_level_is_dropped(self):
        self.assertNotIn("i", messages(merge(self.four_levels(), "WARN")))

    def test_R38_malformed_lines_are_still_rejected_under_a_high_min_level(self):
        result = merge([["garbage", rec_line(level="DEBUG")]], "ERROR")
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(result.records, [])

    def test_R38_below_level_record_still_absorbs_its_continuation(self):
        result = merge([[rec_line(level="DEBUG", message="d"), "  more"]], "INFO")
        self.assertEqual(result.records, [])
        self.assertEqual(result.rejected, [])

    def test_R38_continuation_of_filtered_record_does_not_leak_to_earlier_kept_record(self):
        stream = [
            rec_line(ts=at(10), level="INFO", message="kept"),
            rec_line(ts=at(11), level="DEBUG", message="dropped"),
            "  tail",
        ]
        result = merge([stream], "INFO")
        self.assertEqual(messages(result), ["kept"])
        self.assertEqual(result.rejected, [])

    def test_R38_filtered_lines_still_count_toward_line_numbers(self):
        stream = [rec_line(ts=at(10), level="DEBUG", message="d"), rec_line(ts=at(11), level="ERROR", message="e")]
        self.assertEqual(positions(merge([stream], "ERROR")), [(0, 2)])

    def test_R39_unknown_min_level_raises_value_error(self):
        for name in ("TRACE", "FATAL", "", "WARNIN", "INFOS", "verbose"):
            with self.subTest(min_level=name):
                with self.assertRaises(ValueError):
                    merge(self.four_levels(), name)

    def test_R39_unknown_min_level_raises_even_with_no_streams(self):
        with self.assertRaises(ValueError):
            merge([], "TRACE")

    def test_R39_unknown_min_level_raises_by_keyword(self):
        with self.assertRaises(ValueError):
            merge(self.four_levels(), min_level="nope")

    def test_R43_levels_rank_debug_info_warn_error(self):
        expected = {
            "DEBUG": ["d", "i", "w", "e"],
            "INFO": ["i", "w", "e"],
            "WARN": ["w", "e"],
            "ERROR": ["e"],
        }
        for name, kept in expected.items():
            with self.subTest(min_level=name):
                self.assertEqual(messages(merge(self.four_levels(), name)), kept)


class OrderingTests(LogmergeTestCase):
    def test_R40_orders_by_instant_oldest_first_within_a_stream(self):
        stream = [rec_line(ts=at(10), message="a"), rec_line(ts=at(9), message="b")]
        self.assertEqual(messages(merge([stream])), ["b", "a"])

    def test_R40_orders_by_instant_across_streams(self):
        result = merge(
            [
                [rec_line(ts=at(10), message="a")],
                [rec_line(ts=at(9, 30), message="b")],
                [rec_line(ts=at(11), message="c")],
            ]
        )
        self.assertEqual(messages(result), ["b", "a", "c"])

    def test_R40_orders_by_instant_not_by_local_clock_text(self):
        # 01:00:00+02:00 is 23:00:00Z on 04-01; 00:30:00Z on 04-02 comes after it
        stream = [
            rec_line(ts="2026-04-02T00:30:00Z", message="late"),
            rec_line(ts="2026-04-02T01:00:00+02:00", message="early"),
        ]
        self.assertEqual(messages(merge([stream])), ["early", "late"])

    def test_R40_orders_fractions_of_a_second(self):
        stream = [
            rec_line(ts="2026-04-02T10:00:01Z", message="c"),
            rec_line(ts="2026-04-02T10:00:00.5Z", message="b"),
            rec_line(ts="2026-04-02T10:00:00.25Z", message="a"),
        ]
        self.assertEqual(messages(merge([stream])), ["a", "b", "c"])

    def test_R40_orders_across_year_and_day_boundaries(self):
        stream = [
            rec_line(ts="2027-01-01T00:00:00Z", message="c"),
            rec_line(ts="2026-12-31T23:59:59Z", message="b"),
            rec_line(ts="2026-04-02T10:00:00Z", message="a"),
        ]
        self.assertEqual(messages(merge([stream])), ["a", "b", "c"])

    def test_R41_ties_are_broken_by_stream_number(self):
        # 10:00:00+02:00 and 08:00:00Z are the same instant, messages differ so no dedup
        result = merge(
            [
                [rec_line(ts=at(8), message="s0")],
                [rec_line(ts=at(10, zone="+02:00"), message="s1")],
            ]
        )
        self.assertEqual(messages(result), ["s0", "s1"])

    def test_R41_ties_are_broken_by_stream_number_when_text_order_is_reversed(self):
        result = merge(
            [
                [rec_line(ts=at(10, zone="+02:00"), message="s0")],
                [rec_line(ts=at(8), message="s1")],
            ]
        )
        self.assertEqual(messages(result), ["s0", "s1"])

    def test_R41_ties_within_a_stream_are_broken_by_line_number(self):
        stream = [
            rec_line(ts=at(10, zone="+02:00"), message="first"),
            rec_line(ts=at(8), message="second"),
        ]
        self.assertEqual(messages(merge([stream])), ["first", "second"])

    def test_R41_ties_within_a_stream_by_line_when_text_order_is_reversed(self):
        stream = [
            rec_line(ts=at(8), message="first"),
            rec_line(ts=at(10, zone="+02:00"), message="second"),
        ]
        self.assertEqual(messages(merge([stream])), ["first", "second"])

    def test_R41_stream_number_outranks_line_number(self):
        # all three are 08:00:00Z written with different offsets
        streams = [
            ["", "", "", rec_line(ts=at(9, zone="+01:00"), message="s0l4")],
            [rec_line(ts=at(10, zone="+02:00"), message="s1l1")],
            [rec_line(ts=at(8), message="s2l1")],
        ]
        result = merge(streams)
        self.assertEqual(messages(result), ["s0l4", "s1l1", "s2l1"])
        self.assertEqual(positions(result), [(0, 4), (1, 1), (2, 1)])

    def test_R41_ordering_is_numeric_for_stream_ten_versus_two(self):
        streams = [[] for _ in range(11)]
        streams[10] = [rec_line(ts=at(8), message="s10")]
        streams[2] = [rec_line(ts=at(10, zone="+02:00"), message="s2")]
        self.assertEqual(messages(merge(streams)), ["s2", "s10"])

    def test_R41_ordering_is_numeric_for_line_ten_versus_two(self):
        stream = [rec_line(ts=at(7), message="pad")] + [""] * 8 + [rec_line(ts=at(8), message="l10")]
        stream.insert(1, rec_line(ts=at(10, zone="+02:00"), message="l2"))
        # line 2 is 10:00+02:00, the last line (line 11 after insert) is 08:00Z
        result = merge([stream])
        self.assertEqual([r.message for r in result.records if r.message != "pad"], ["l2", "l10"])


class OutputTests(LogmergeTestCase):
    def test_R42_merged_timestamps_are_in_utc(self):
        result = merge([[rec_line(ts="2026-04-02T10:15:30.120+02:00")]])
        record = result.records[0]
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        # 10:15:30.120 at +02:00 is 08:15:30.120 UTC
        self.assertEqual(record.timestamp, datetime(2026, 4, 2, 8, 15, 30, 120000, tzinfo=UTC))
        self.assertEqual((record.timestamp.hour, record.timestamp.minute), (8, 15))

    def test_R42_Z_timestamps_stay_in_utc(self):
        record = merge([[rec_line(ts="2026-04-02T10:15:30Z")]]).records[0]
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        self.assertEqual(record.timestamp.hour, 10)

    def test_R42_conversion_can_cross_to_the_previous_day(self):
        # 01:00:00+02:00 on 04-02 is 23:00:00Z on 04-01
        record = merge([[rec_line(ts="2026-04-02T01:00:00+02:00")]]).records[0]
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        self.assertEqual((record.timestamp.month, record.timestamp.day, record.timestamp.hour), (4, 1, 23))

    def test_R42_negative_offset_can_cross_to_the_next_day(self):
        # 20:00:00-05:30 on 04-02 is 01:30:00Z on 04-03
        record = merge([[rec_line(ts="2026-04-02T20:00:00-05:30")]]).records[0]
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        self.assertEqual(record.timestamp, datetime(2026, 4, 3, 1, 30, 0, tzinfo=UTC))

    def test_R42_extreme_offset_is_converted(self):
        # 12:00:00+23:59 is 12:00 minus 23h59m = 12:01:00Z on the previous day
        record = merge([[rec_line(ts="2026-04-02T12:00:00+23:59")]]).records[0]
        self.assertEqual(record.timestamp.utcoffset(), timedelta(0))
        self.assertEqual(record.timestamp, datetime(2026, 4, 1, 12, 1, 0, tzinfo=UTC))

    def test_R42_every_output_record_is_in_utc(self):
        streams = [
            [rec_line(ts=at(10, zone="+02:00"), message="a")],
            [rec_line(ts=at(10, zone="-05:00"), message="b"), rec_line(ts=at(10), message="c")],
        ]
        for record in merge(streams).records:
            with self.subTest(message=record.message):
                self.assertEqual(record.timestamp.utcoffset(), timedelta(0))

    def test_R42_merged_record_carries_all_fields(self):
        result = merge([["", rec_line(ts="2026-04-02T10:00:00+02:00", level="warning", source="db", message="slow  query"), "  detail"]])
        self.assertEqual(
            result.records,
            [
                Record(
                    timestamp=datetime(2026, 4, 2, 8, 0, 0, tzinfo=UTC),
                    level="WARN",
                    source="db",
                    message="slow  query\ndetail",
                    stream=0,
                    line=2,
                )
            ],
        )


class AmbiguityDecisionTests(LogmergeTestCase):
    def test_A1_decision_merge_converts_to_utc_while_parse_line_keeps_offset(self):
        text = "2026-04-02T10:15:30+02:00 INFO [api] x"
        parsed = parse_line(text)
        self.assertEqual(parsed.timestamp.utcoffset(), timedelta(hours=2))
        self.assertEqual(parsed.timestamp.hour, 10)
        merged = merge([[text]]).records[0]
        # 10:15:30+02:00 is 08:15:30Z
        self.assertEqual(merged.timestamp.utcoffset(), timedelta(0))
        self.assertEqual(merged.timestamp.hour, 8)
        self.assertEqual(merged.timestamp, datetime(2026, 4, 2, 8, 15, 30, tzinfo=UTC))

    def test_A2_decision_utc_instant_before_year_1_is_rejected_not_raised(self):
        text = "0001-01-01T00:30:00+01:00 INFO [api] x"
        with self.assertRaises(ValueError):
            parse_line(text)
        result = merge([[text]])
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(result.records, [])

    def test_A2_decision_utc_instant_after_year_9999_is_rejected_not_raised(self):
        text = "9999-12-31T23:00:00-01:00 INFO [api] x"
        with self.assertRaises(ValueError):
            parse_line(text)
        result = merge([[text]])
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(result.records, [])

    def test_A2_decision_neighbouring_lines_survive_an_out_of_range_line(self):
        stream = ["0001-01-01T00:30:00+01:00 INFO [api] x", rec_line(message="ok"), "  cont"]
        result = merge([stream])
        self.assertEqual(result.rejected, [(0, 1)])
        self.assertEqual(messages(result), ["ok\ncont"])

    def test_A2_decision_continuation_after_out_of_range_line_is_an_orphan(self):
        result = merge([["0001-01-01T00:30:00+01:00 INFO [api] x", "  cont"]])
        self.assertEqual(result.rejected, [(0, 1), (0, 2)])

    def test_A2_decision_lowest_representable_utc_instant_is_accepted(self):
        # 01:00:00+01:00 on 0001-01-01 is 00:00:00Z on 0001-01-01
        record = self.assertAccepted("0001-01-01T01:00:00+01:00 INFO [api] x")
        self.assertEqual(record.timestamp.utcoffset(), timedelta(hours=1))
        merged = merge([["0001-01-01T01:00:00+01:00 INFO [api] x"]]).records[0]
        self.assertEqual(merged.timestamp, datetime(1, 1, 1, 0, 0, 0, tzinfo=UTC))
        self.assertEqual(merged.timestamp.utcoffset(), timedelta(0))

    def test_A2_decision_one_second_before_lowest_representable_instant_is_rejected(self):
        # 00:59:59+01:00 on 0001-01-01 is 23:59:59Z on 0000-12-31
        self.assertMalformed("0001-01-01T00:59:59+01:00 INFO [api] x")

    def test_A2_decision_highest_representable_utc_instant_is_accepted(self):
        # 22:59:59-01:00 on 9999-12-31 is 23:59:59Z on 9999-12-31
        text = "9999-12-31T22:59:59-01:00 INFO [api] x"
        self.assertAccepted(text)
        merged = merge([[text]]).records[0]
        self.assertEqual(merged.timestamp, datetime(9999, 12, 31, 23, 59, 59, tzinfo=UTC))

    def test_A2_decision_one_second_after_highest_representable_instant_is_rejected(self):
        # 23:00:00-01:00 on 9999-12-31 is 00:00:00Z on 10000-01-01
        self.assertMalformed("9999-12-31T23:00:00-01:00 INFO [api] x")

    def test_A2_decision_Z_timestamps_at_the_calendar_extremes_are_accepted(self):
        for text in (
            "0001-01-01T00:00:00Z INFO [api] x",
            "9999-12-31T23:59:59.999999Z INFO [api] x",
        ):
            with self.subTest(line=text):
                self.assertAccepted(text)



class AuditAdditionTests(LogmergeTestCase):
    def test_R14_non_ascii_whitespace_in_source_is_malformed(self):
        # "no whitespace": a no-break space is whitespace
        self.assertMalformed(rec_line(source="a\u00a0b"))

    def test_R11_non_ascii_level_look_alike_is_malformed(self):
        # dotless i upper-cases to I in Python, but "\u0131nfo" is not the name INFO
        self.assertMalformed(rec_line(level="\u0131nfo"))

    def test_R39_non_ascii_min_level_look_alike_raises(self):
        with self.assertRaises(ValueError):
            merge([], "\u0131nfo")

    def test_R6_lowercase_t_separator_is_malformed(self):
        self.assertMalformed(rec_line(ts="2026-04-02t10:15:30Z"))

    def test_R8_lowercase_z_designator_is_malformed(self):
        self.assertMalformed(rec_line(ts="2026-04-02T10:15:30z"))

    def test_R6_non_ascii_digits_are_malformed(self):
        # Arabic-Indic digit three in the year
        self.assertMalformed(rec_line(ts="202\u0663-04-02T10:15:30Z"))


if __name__ == "__main__":
    unittest.main()
