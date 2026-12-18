import copy
import unittest
from datetime import date
from decimal import Decimal

from records import Column, RecordError, Summary, dedupe, load, summarize, tokenize

D = Decimal
PREFIX = "records: "


def err(testcase, fn, *args, **kwargs):
    with testcase.assertRaises(RecordError) as cm:
        fn(*args, **kwargs)
    return cm.exception


class Errors(unittest.TestCase):
    def test_record_error_is_value_error(self):
        self.assertTrue(issubclass(RecordError, ValueError))

    def test_message_formats_and_attributes(self):
        both = RecordError("boom", 3, "age")
        self.assertEqual(str(both), "records: row 3, column 'age': boom")
        self.assertEqual((both.row, both.column), (3, "age"))
        self.assertEqual(str(RecordError("boom", 3)), "records: row 3: boom")
        self.assertEqual(str(RecordError("boom", column="age")), "records: column 'age': boom")
        self.assertEqual(str(RecordError("boom")), "records: boom")
        self.assertEqual((RecordError("boom").row, RecordError("boom").column), (None, None))

class TokenizeDialect(unittest.TestCase):
    def test_final_terminator_adds_no_record(self):
        self.assertEqual(tokenize("a\nb\n"), tokenize("a\nb"))
        self.assertEqual(tokenize("a\nb\n"), [["a"], ["b"]])

    def test_lone_cr_is_part_of_the_field(self):
        self.assertEqual(tokenize("a\rb;c"), [["a\rb", "c"]])
        self.assertEqual(tokenize("a\r"), [["a\r"]])

    def test_zero_length_lines_are_skipped_including_crlf_ones(self):
        self.assertEqual(tokenize("\n\na\r\n\r\nb\n\n"), [["a"], ["b"]])

    def test_whitespace_only_line_is_a_record_with_one_absent_field(self):
        self.assertEqual(tokenize("a\n  \t\nb"), [["a"], [None], ["b"]])

    def test_quoted_field_keeps_separator_and_line_breaks(self):
        self.assertEqual(tokenize("'a;b'\n'x\r\ny'\n'p\nq'"), [["a;b"], ["x\r\ny"], ["p\nq"]])

    def test_doubled_quote_is_one_literal_quote(self):
        self.assertEqual(tokenize("'it''s'"), [["it's"]])
        self.assertEqual(tokenize("''''"), [["'"]])
        self.assertEqual(tokenize("'a'''"), [["a'"]])

    def test_leading_space_before_quote_means_unquoted(self):
        self.assertEqual(tokenize("  'x;y'  "), [["'x", "y'"]])
        self.assertEqual(tokenize("  'x'  "), [["'x'"]])

    def test_unquoted_fields_trim_spaces_and_tabs_only(self):
        self.assertEqual(tokenize(" \ta b\t ;c"), [["a b", "c"]])
        self.assertEqual(tokenize(" a "), [[" a "]])

    def test_quoted_fields_are_never_trimmed(self):
        self.assertEqual(tokenize("'  a  ';' '"), [["  a  ", " "]])

    def test_leading_bom_is_dropped(self):
        self.assertEqual(tokenize("﻿a;b"), [["a", "b"]])

    def test_unterminated_quote_reports_row_where_it_opened(self):
        e = err(self, tokenize, "a\nb\n'oops;x\nmore")
        self.assertEqual((e.row, e.column), (2, None))
        self.assertTrue(str(e).startswith("records: row 2: "))

    def test_text_after_closing_quote_is_an_error(self):
        e = err(self, tokenize, "a\n'x'y")
        self.assertEqual((e.row, e.column), (1, None))

    def test_blank_lines_do_not_advance_error_row_numbers(self):
        e = err(self, tokenize, "a\n\n\nb\n\n'x'z")
        self.assertEqual(e.row, 2)


COLS = [
    Column("id", "int"),
    Column("name"),
    Column("price", "decimal", required=False),
    Column("when", "date", required=False),
    Column("ok", "bool", required=False),
]


class LoadStructure(unittest.TestCase):
    def test_spec_example(self):
        cols = [Column("id", "int"), Column("name"), Column("price", "decimal", required=False)]
        rows = load("id;name;price\n1;'Ann; Lee';.5\n2;''; 7.\n3;Bob\n", cols)
        self.assertEqual(
            rows,
            [
                {"id": 1, "name": "Ann; Lee", "price": D("0.50")},
                {"id": 2, "name": "", "price": D("7.00")},
                {"id": 3, "name": "Bob", "price": None},
            ],
        )

    def test_dict_keys_follow_schema_order_not_header_order(self):
        rows = load("ok;name;id\ntrue;X;1\n", COLS)
        self.assertEqual(list(rows[0]), ["id", "name", "price", "when", "ok"])

    def test_header_names_are_case_sensitive(self):
        e = err(self, load, "ID;name\n1;X\n", COLS)
        self.assertEqual((e.row, e.column), (0, "id"))

    def test_duplicate_schema_header_is_an_error(self):
        e = err(self, load, "id;id;name\n1;2;X\n", COLS)
        self.assertEqual((e.row, e.column), (0, "id"))

    def test_duplicate_unknown_header_is_harmless(self):
        self.assertEqual(len(load("id;x;x;name\n1;a;b;X\n", COLS)), 1)

    def test_required_column_missing_from_header(self):
        e = err(self, load, "id\n1\n", COLS)
        self.assertEqual((e.row, e.column), (0, "name"))

    def test_optional_column_missing_from_header_is_none_in_every_row(self):
        rows = load("id;name\n1;X\n2;Y\n", COLS)
        self.assertEqual([r["price"] for r in rows], [None, None])

    def test_optional_missing_column_with_default_uses_default(self):
        cols = [Column("id", "int"), Column("tag", required=False, default="n/a")]
        self.assertEqual(load("id\n1\n", cols), [{"id": 1, "tag": "n/a"}])

    def test_short_row_missing_required_value_is_an_error(self):
        e = err(self, load, "id;name\n1\n", COLS)
        self.assertEqual((e.row, e.column), (1, "name"))

    def test_long_row_is_an_error_without_column(self):
        e = err(self, load, "id;name\n1;X\n2;Y;extra\n", COLS)
        self.assertEqual((e.row, e.column), (2, None))

    def test_field_count_is_checked_before_values_of_the_row(self):
        e = err(self, load, "id;name\nbad;X;extra\n", COLS)
        self.assertEqual((e.row, e.column), (1, None))

    def test_columns_are_checked_in_schema_order_not_header_order(self):
        cols = [Column("id", "int"), Column("n", "int")]
        e = err(self, load, "n;id\nbad;bad\n", cols)
        self.assertEqual(e.column, "id")

    def test_syntax_error_later_beats_bad_value_earlier(self):
        e = err(self, load, "id;name\nx;A\n2;B\n3;'oops", COLS)
        self.assertEqual((e.row, e.column), (3, None))

    def test_row_numbers_skip_blank_lines_and_count_multiline_records_once(self):
        e = err(self, load, "id\n\n1\n\n'7\n'\nx\n", [Column("id", "int")])
        self.assertEqual((e.row, e.column), (2, "id"))

class LoadAbsentAndDefaults(unittest.TestCase):
    def test_default_wins_over_required(self):
        cols = [Column("id", "int"), Column("n", "int", required=True, default=0)]
        self.assertEqual(load("id;n\n1;\n2;  \n", cols), [{"id": 1, "n": 0}, {"id": 2, "n": 0}])

    def test_default_is_the_same_object_and_not_converted(self):
        marker = ["x"]
        cols = [Column("id", "int"), Column("n", "int", default=marker), Column("s", "int", default="n/a")]
        rows = load("id;n;s\n1;;\n", cols)
        self.assertIs(rows[0]["n"], marker)
        self.assertEqual(rows[0]["s"], "n/a")

    def test_whitespace_only_unquoted_counts_as_absent(self):
        e = err(self, load, "id;name\n1;   \n", COLS)
        self.assertEqual((e.row, e.column), (1, "name"))

    def test_quoted_empty_does_not_use_the_default(self):
        cols = [Column("id", "int"), Column("name", default="dflt")]
        self.assertEqual(load("id;name\n1;''\n2;\n", cols)[0]["name"], "")
        self.assertEqual(load("id;name\n1;''\n2;\n", cols)[1]["name"], "dflt")

    def test_quoted_empty_is_an_error_for_non_str_kinds(self):
        e = err(self, load, "id;name\n'';X\n", COLS)
        self.assertEqual((e.row, e.column), (1, "id"))

class LoadConversions(unittest.TestCase):
    def one(self, kind, cell):
        cols = [Column("v", kind)]
        return load(f"v\n{cell}\n", cols)[0]["v"]

    def bad(self, kind, cell):
        e = err(self, load, f"v\n{cell}\n", [Column("v", kind)])
        self.assertEqual((e.row, e.column), (1, "v"), msg=cell)
        self.assertTrue(str(e).startswith("records: row 1, column 'v': "))

    def test_int_forms(self):
        self.assertEqual(self.one("int", "+7"), 7)
        self.assertEqual(self.one("int", "-0"), 0)
        self.assertEqual(self.one("int", "007"), 7)
        self.assertEqual(self.one("int", " 12 "), 12)
        self.assertIsInstance(self.one("int", "5"), int)

    def test_int_rejects_everything_else(self):
        for cell in ("1_000", "1,000", "1.0", "0x10", "1e3", "٣", "--1", "+", "5-", "'  5'"):
            self.bad("int", cell)

    def test_decimal_rounds_half_up_away_from_zero_to_two_places(self):
        self.assertEqual(str(self.one("decimal", "2.675")), "2.68")
        self.assertEqual(str(self.one("decimal", "-2.675")), "-2.68")
        self.assertEqual(str(self.one("decimal", "2.665")), "2.67")
        self.assertEqual(str(self.one("decimal", "0.004")), "0.00")

    def test_decimal_shapes_from_the_example_and_plain_forms(self):
        self.assertEqual(str(self.one("decimal", ".5")), "0.50")
        self.assertEqual(str(self.one("decimal", "7.")), "7.00")
        self.assertEqual(str(self.one("decimal", "12")), "12.00")
        self.assertEqual(str(self.one("decimal", "-3.1")), "-3.10")
        self.assertEqual(str(self.one("decimal", "+3")), "3.00")

    def test_decimal_rejects_exponents_separators_and_specials(self):
        for cell in ("1e3", "1,5", "NaN", "Infinity", ".", "--1", "1.2.3", "1 2"):
            self.bad("decimal", cell)

    def test_date_iso_and_day_first_forms(self):
        self.assertEqual(self.one("date", "2024-02-29"), date(2024, 2, 29))
        self.assertEqual(self.one("date", "29.02.2024"), date(2024, 2, 29))
        self.assertEqual(self.one("date", "03.04.2024"), date(2024, 4, 3))

    def test_date_rejects_impossible_and_other_shapes(self):
        for cell in ("2023-02-29", "2024-13-01", "2024/01/05", "20240105", "01-02-2024", "2024-1-05", "31.04.2024", "2024-01-05T00:00"):
            self.bad("date", cell)

    def test_bool_is_case_sensitive_and_limited(self):
        self.assertIs(self.one("bool", "true"), True)
        self.assertIs(self.one("bool", "1"), True)
        self.assertIs(self.one("bool", "false"), False)
        self.assertIs(self.one("bool", "0"), False)
        for cell in ("True", "TRUE", "yes", "no", "2", "t"):
            self.bad("bool", cell)


class Dedupe(unittest.TestCase):
    def rows(self):
        return [
            {"k": "a", "v": 1, "t": 5},
            {"k": "b", "v": 2, "t": 1},
            {"k": "a", "v": 3, "t": 9},
            {"k": "a", "v": 4, "t": 9},
        ]

    def test_keep_last_is_default_and_order_is_first_appearance_of_key(self):
        out = dedupe(self.rows(), ["k"])
        self.assertEqual([(r["k"], r["v"]) for r in out], [("a", 4), ("b", 2)])

    def test_keep_first(self):
        out = dedupe(self.rows(), ["k"], keep="first")
        self.assertEqual([(r["k"], r["v"]) for r in out], [("a", 1), ("b", 2)])

    def test_max_ties_go_to_earliest_and_position_is_first_key_appearance(self):
        out = dedupe(self.rows(), ["k"], keep="max:t")
        self.assertEqual([(r["k"], r["v"]) for r in out], [("a", 3), ("b", 2)])

    def test_none_never_wins_max_or_min(self):
        rows = [{"k": 1, "t": None, "id": "x"}, {"k": 1, "t": 3, "id": "y"}, {"k": 1, "t": None, "id": "z"}]
        self.assertEqual(dedupe(rows, ["k"], keep="max:t")[0]["id"], "y")
        self.assertEqual(dedupe(rows, ["k"], keep="min:t")[0]["id"], "y")

    def test_all_none_gives_first_row(self):
        rows = [{"k": 1, "t": None, "id": "x"}, {"k": 1, "t": None, "id": "y"}]
        self.assertEqual(dedupe(rows, ["k"], keep="max:t")[0]["id"], "x")

    def test_string_keys_are_case_sensitive(self):
        rows = [{"k": "a", "v": 1}, {"k": "A", "v": 2}]
        self.assertEqual(len(dedupe(rows, ["k"])), 2)

    def test_numerically_equal_decimals_group_together(self):
        rows = [{"k": D("1.5"), "v": 1}, {"k": D("1.50"), "v": 2}]
        self.assertEqual([r["v"] for r in dedupe(rows, ["k"])], [2])

    def test_result_rows_are_copies_and_input_untouched(self):
        rows = self.rows()
        snapshot = copy.deepcopy(rows)
        out = dedupe(rows, ["k"], keep="first")
        self.assertEqual(rows, snapshot)
        out[0]["v"] = 999
        self.assertEqual(rows, snapshot)
        self.assertIsNot(out[0], rows[0])
        self.assertIsInstance(out, list)

    def test_bad_keep_values_raise_value_error(self):
        for bad in ("First", "LAST", "MAX:t", "middle", "max", "max :t", ""):
            with self.assertRaises(ValueError, msg=repr(bad)) as cm:
                dedupe([], ["k"], keep=bad)
            self.assertNotIsInstance(cm.exception, RecordError)

    def test_empty_key_raises_value_error_even_for_empty_rows(self):
        with self.assertRaises(ValueError):
            dedupe([], [])

    def test_missing_key_column_reports_one_based_row_position(self):
        e = err(self, dedupe, [{"k": 1}, {"k": 2}, {"x": 3}], ["k"])
        self.assertEqual((e.row, e.column), (3, "k"))
        self.assertTrue(str(e).startswith(PREFIX))

class Summarize(unittest.TestCase):
    def test_basic_numbers(self):
        s = summarize([{"x": 1}, {"x": D("2.50")}, {"x": 4}], "x")
        self.assertEqual((s.count, s.missing), (3, 0))
        self.assertEqual(s.total, D("7.5"))
        self.assertEqual((s.minimum, s.maximum), (D("1"), D("4")))
        self.assertEqual(str(s.mean), "2.50")
        self.assertIsInstance(s, Summary)

    def test_none_and_absent_key_are_both_missing(self):
        s = summarize([{"x": None}, {}, {"x": 5}], "x")
        self.assertEqual((s.count, s.missing), (1, 2))

    def test_total_is_exact_not_rounded(self):
        s = summarize([{"x": D("0.001")}, {"x": D("0.001")}, {"x": D("0.001")}], "x")
        self.assertEqual(s.total, D("0.003"))

    def test_mean_rounds_half_up_to_two_places(self):
        s = summarize([{"x": D("0.01")}, {"x": D("0.00")}], "x")
        self.assertEqual(str(s.mean), "0.01")

    def test_mean_rounds_negative_ties_away_from_zero(self):
        s = summarize([{"x": D("-0.01")}, {"x": D("0.00")}], "x")
        self.assertEqual(str(s.mean), "-0.01")

    def test_bool_is_not_numeric(self):
        e = err(self, summarize, [{"x": 1}, {"x": True}], "x")
        self.assertEqual((e.row, e.column), (2, "x"))
        self.assertTrue(str(e).startswith(PREFIX))

if __name__ == "__main__":
    unittest.main()
