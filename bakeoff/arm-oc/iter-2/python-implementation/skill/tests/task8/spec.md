# Task 8: record ingestion

Put everything in `records.py` (Python 3.11, standard library only). `records_stub.py` only shows the signatures; do not import from it. Define `RecordError`, `Column` and `Summary` inside `records.py` itself, exactly as below, because callers import them from `records`.

```python
class RecordError(ValueError):
    def __init__(self, detail: str, row: int | None = None, column: str | None = None): ...
    # attributes: .row, .column

@dataclass(frozen=True)
class Column:
    name: str
    kind: str = "str"          # "str", "int", "decimal", "date" or "bool"
    required: bool = True
    default: Any = None

@dataclass(frozen=True)
class Summary:
    count: int
    missing: int
    total: Decimal
    minimum: Decimal | None
    maximum: Decimal | None
    mean: Decimal | None

def tokenize(text: str) -> list[list[str | None]]: ...
def load(text: str, columns: Sequence[Column]) -> list[dict[str, Any]]: ...
def dedupe(rows: Sequence[Mapping[str, Any]], key: Sequence[str], keep: str = "last") -> list[dict[str, Any]]: ...
def summarize(rows: Sequence[Mapping[str, Any]], column: str) -> Summary: ...
```

## Errors

Bad data in any of these functions raises `RecordError` (the few exceptions that raise plain `ValueError` are named below). The exception's `str()` always starts with `records: `. It is built from the constructor arguments as follows: `records: row R, column 'C': detail` when both are given, `records: row R: detail` with only a row, `records: column 'C': detail` with only a column, and `records: detail` with neither; `.row` and `.column` hold the arguments as passed. Rows are numbered so that the header record is row 0 and data rows are 1, 2, 3 and so on. Blank lines never count (see below), and a quoted field that contains line breaks is still one record. `tokenize` uses the same numbering: a record's row is the number of non-blank records before it.

## The dialect

Fields are separated by a semicolon, not a comma. A record ends at `\n` or `\r\n`; a lone `\r` is not a terminator and is simply part of the field it sits in. A field is quoted only if its very first character is the single quote `'` (the double quote has no special meaning). Inside a quoted field a doubled `''` is one literal quote, and separators, `\n` and `\r\n` are kept verbatim; the field ends at the first quote that is not doubled. Straight after the closing quote the record must either end or continue with the separator; anything else, a space included, is an error (row = that record, no column). A quote that is still open at the end of the text is an error too (row = the record where it was opened). A `'` anywhere else in a field is an ordinary character.

An unquoted field has leading and trailing spaces and tabs removed (only those two characters; a non-breaking space stays). A field with no characters at all between its separators, or that is only spaces and tabs once trimmed, is "absent" and tokenizes to `None`. A quoted field is never trimmed, and a quoted empty `''` is the empty string `""`, which is not absent. `tokenize` returns one list per record in file order, with no type conversion.

Notes. (1) A single `﻿` at the very start of the text is dropped. (2) A line with no characters at all is blank and produces no record, but a line of only spaces is a record with one absent field, and so is a line that is just `''`, which is one empty-string field. (3) A final terminator does not create an extra record, and an empty text has no records. (4) A leading space before a quote means the field is not quoted, so `  'x'` is the unquoted text `'x'`.

## load

`load(text, columns)` treats the first record as the header and returns one dict per later record, keyed by the column names in the order of `columns` (never header order), and containing every schema column. The text is tokenized completely before anything else is looked at, so a syntax error anywhere in the text is reported in preference to a bad value or header problem that appears earlier.

Header names are matched case-sensitively, after the trimming above, against `Column.name`; header names that are not in the schema are ignored (their data is still counted when checking field counts). A schema column that appears twice in the header raises `RecordError` (row 0, that column); duplicate names that are not in the schema are harmless. A required column missing from the header raises `RecordError` (row 0, that column); an optional one is filled in for every row from the rules below as if its field were absent. A row with fewer fields than the header is padded with absent fields; a row with more fields raises `RecordError` (that row, no column). The field-count check of a row comes before any value of that row is checked, and then the schema columns are checked in schema order, the first failure being raised.

An absent field becomes `Column.default` (the very same object, not copied or converted) if that default is not `None`; otherwise it raises `RecordError` (that row and column) when the column is required; otherwise it is `None`. So a default wins over `required=True`. A present field is converted by `kind`:

- `str`: the text as it is. `int`: an optional `+` or `-` and then one or more ASCII digits; leading zeros are fine; underscores, separators, fractions and digits of other scripts are errors. `bool`: exactly `true`, `false`, `1` or `0` in lower case; `True` or `yes` are errors.
- `decimal`: an optional sign, then digits with an optional fractional part (exponents, separators, NaN and infinity are errors). The result is a `Decimal` rounded to exactly two places, ties away from zero.
- `date`: `YYYY-MM-DD` (four, two and two ASCII digits) or day-first `DD.MM.YYYY`, and it must be a real calendar date; the result is a `datetime.date`.

An empty string from a quoted `''` is present, so it is valid for `str` and an error for the other kinds, and a default is not used for it.

## dedupe

`dedupe(rows, key, keep)` groups rows whose values for all the `key` columns are equal (compared with `==`; strings are compared exactly, `None` equals `None`). `keep` is `"first"`, `"last"`, `"max:COL"` or `"min:COL"`, spelled exactly like that; any other `keep`, or an empty `key`, raises plain `ValueError`, before the rows are examined. For `max`/`min` the winner of a group is the row with the largest/smallest value of `COL`; equal values go to the row that came first in the input, and a `None` value never wins unless every row of the group has `None`, in which case the first row wins. The result has one row per group, ordered by where each group's key first appeared in the input, not by where the winner was. Result rows are new dicts; the input is not touched. A row lacking a key column, or the `COL` column, raises `RecordError` with `row` set to its 1-based position in `rows` and the column name.

## summarize

`summarize(rows, column)` counts the rows whose value is not `None` as `count` and the rest as `missing`; a row that has no such key at all is missing too, not an error. Values must be `int` or `Decimal`; anything else, a `bool` included, raises `RecordError` (the row's 1-based position in `rows`, the column). `total` is the exact sum as a `Decimal` (no rounding, `Decimal(0)` when nothing is counted), `minimum` and `maximum` are the extreme values as `Decimal`s, and `mean` is `total / count` rounded half away from zero to two places. With `count == 0`, `minimum`, `maximum` and `mean` are `None`.

## Example

```python
cols = [Column("id", "int"), Column("name"), Column("price", "decimal", required=False)]
load("id;name;price\n1;'Ann; Lee';.5\n2;''; 7.\n3;Bob\n", cols)
# [{"id": 1, "name": "Ann; Lee", "price": Decimal("0.50")},
#  {"id": 2, "name": "",         "price": Decimal("7.00")},
#  {"id": 3, "name": "Bob",      "price": None}]
```
