# Edge-case sweep and Python traps

Use this in step 2 of the workflow. Walk each section that applies to the spec's inputs and rules. For every question, the answer is either "the spec decides it" (an R line), "the spec does not decide it and it matters" (an A line), or "not relevant" (skip). All behaviors below were checked on CPython 3.11.

## Contents
1. Collections and iteration
2. Numbers, boundaries and rounding
3. Strings and parsing bad data
4. Dates, times and time zones
5. Ordering, ties and duplicates
6. Types and API shape
7. Errors

---

## 1. Collections and iteration

Questions:
- Empty input: what is returned? `[]`, `{}`, `0`, `None`, or an error?
- Exactly one element. Exactly the size limit, one over.
- Is the input a list, or any iterable? A generator can be consumed only once: `list()` it first if you need two passes, and make sure "empty generator" works.
- Is the caller's input mutated? (Sorting in place, popping, appending to a passed-in list.) Treat inputs as read-only.
- Nested empties: a list of empty strings, a dict with an empty list value.
- `None` inside the collection.

Traps:
- `def f(x, acc=[])` shares `acc` across calls.
- `max([])` / `min([])` raise `ValueError`; use `default=` or guard empties explicitly.
- `sum([])` is `0` (an `int`), even when the elements would be `Decimal`; use `sum(xs, Decimal(0))` if the type matters.
- `dict` keeps insertion order, `set` does not. Never let set iteration order reach the output.

## 2. Numbers, boundaries and rounding

Questions:
- Every limit in the spec: is it inclusive or exclusive? ("at most 2", "more than 10", "between 1 and 5", "up to"). Test the value at the limit, one step inside, one step outside.
- Zero, negative values, very large values. Does a negative make sense (refunds, offsets) and does the spec say?
- Which rounding mode? "Round down" (floor, or toward zero for negatives? those differ), "round half up", "nearest", "banker's". When the spec says "round" with no mode, that is an ambiguity.
- How many decimal places in the output, and must trailing zeros be kept (`3.30` vs `3.3`)?
- Should invariants hold exactly, e.g. parts summing to the whole after rounding?

Traps:
- `round(2.5) == 2` and `round(0.125, 2) == 0.12`: built-in `round` is banker's rounding on floats, and floats are not exact (`f"{2.675:.2f}" == "2.67"`). For money or any spec that names a rounding rule, use `Decimal(...).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` (or `ROUND_FLOOR`, `ROUND_DOWN`, `ROUND_HALF_EVEN`, matching the spec's words).
- `ROUND_DOWN` is toward zero; `ROUND_FLOOR` is toward negative infinity. They differ only for negatives, which is exactly where specs are vague.
- `Decimal(0.1)` captures the float error (`0.1000000000000000055511...`); build Decimals from `str` or `int`.
- `Decimal` parsing is permissive: `Decimal(" 1.5 ")`, `Decimal("1_000")`, `Decimal("1e2")`, `Decimal("NaN")`, `Decimal("Infinity")`, `Decimal("-0")` all succeed. If the spec says "a number with at most two decimal places", reject non-finite values (`d.is_finite()`) and decide whether exponent forms and whitespace are allowed.
- Counting decimal places: `Decimal("1.50").as_tuple().exponent == -2`, but `Decimal("1E+2").as_tuple().exponent == 2` and `Decimal("1.000")` has exponent -3 while being equal to `1.00`. Decide whether "1.000" violates "at most two decimal places" (ambiguity) and test it.
- Bad numeric strings raise `decimal.InvalidOperation`, which is not a `ValueError`. Translate it.
- `float("nan") != float("nan")`; NaN breaks sorting and comparisons silently. `float("inf")` parses.
- Integer division and modulo floor toward negative infinity: `-7 // 2 == -4`, `-7 % 2 == 1`, while `int(-3.5) == -3`.

## 3. Strings and parsing bad data

Questions:
- Leading/trailing whitespace: stripped, rejected, or significant?
- Empty string, whitespace-only string.
- Case sensitivity of comparisons and keys.
- Malformed input: raise (which exception?), skip, or collect? Does one bad record fail the whole call?
- Unicode: non-ASCII letters, combining characters, full-width digits.
- Line endings (`\r\n`), trailing newline, BOM at the start of a file.

Traps:
- `int(" 5 ")`, `int("5_0")` and `int("٣")` (Arabic-Indic digit) all succeed. If the spec says "digits", validate with a pattern like `re.fullmatch(r"[0-9]+", s)`.
- `\d` in `re` matches any Unicode decimal digit; use `[0-9]` or the `re.ASCII` flag.
- `re.match(r"^\d+$", "12\n")` matches: `$` matches before a trailing newline. Use `re.fullmatch` (or `\Z`).
- `"²".isdigit()` is `True` but `int("²")` fails; `isdecimal()` is the stricter check.
- Case-insensitive comparison: `"ß".lower() == "ß"` but `"ß".casefold() == "ss"`. Use `casefold()` for matching, keep the original for display.
- `s.split()` collapses runs of whitespace and drops empties; `s.split(" ")` does not.
- CSV: open files with `newline=""`; fields may contain commas, quotes and newlines; use the `csv` module, never `split(",")`.
- JSON: `json.loads` accepts `NaN` and `Infinity` by default and turns big decimals into floats (use `parse_float=Decimal` if exactness matters).

## 4. Dates, times and time zones

Questions:
- Naive vs aware: does every input carry an offset? What happens to a naive one?
- Which time zone defines "the day", "the hour", "business hours"? The caller's, UTC, or the data's own offset?
- Boundaries: is midnight the start of the new day? Is an end time inclusive?
- DST: a local time that does not exist (spring-forward gap) or happens twice (fall-back fold). A "day" that is 23 or 25 hours long.
- Ranges spanning month ends, year ends, leap days (Feb 29), and DST transitions.
- Output type: `date` or `datetime`? String format?

Traps:
- Comparing naive with aware datetimes raises `TypeError` for `<`, but `==` silently returns `False`.
- `datetime.fromisoformat` in 3.11 accepts `Z`, fractional seconds, and also basic formats like `20240101T120000` and date-only `2024-01-01` (returning a naive midnight). Check `tzinfo is None` after parsing if offsets are required. Python 3.10 and older reject `Z`.
- `zoneinfo.ZoneInfo("Not/AZone")` raises `ZoneInfoNotFoundError`, a subclass of `KeyError`, not `ValueError`. `ZoneInfo("")` and `ZoneInfo("../x")` raise `ValueError`. Catch both and re-raise what the spec names.
- Zone name case: `ZoneInfo("utc")` works on macOS (case-insensitive filesystem) and fails on most Linux. Do not rely on it in tests.
- Convert instants with `aware_dt.astimezone(tz)`; do not use `replace(tzinfo=...)` on an aware time (that relabels instead of converting). Fixed offsets like `timezone(timedelta(hours=-5))` do not follow DST; use `ZoneInfo`.
- Constructing a local time inside a DST gap does not raise; `datetime(2024, 3, 10, 2, 30, tzinfo=ZoneInfo("America/New_York"))` gets an offset anyway. Use `fold` deliberately and test both transition days if the spec involves local wall-clock times.
- Arithmetic within one `ZoneInfo` is wall-clock arithmetic: noon 2024-03-09 New York plus `timedelta(days=1)` is noon 2024-03-10, which is only 23 real hours later, and subtracting the two gives `1 day` (convert both to UTC first to get 23 h). Decide whether the spec means elapsed time or calendar time. For calendar-day iteration use `date` objects.
- `datetime` is a subclass of `date`: `isinstance(dt_obj, date)` is `True`. Use `type(x) is date` if the distinction matters.
- `datetime.utcnow()` returns a naive time (and is deprecated from 3.12); use `datetime.now(timezone.utc)`. Never call "now" inside logic you need to test; take it as a parameter.

## 5. Ordering, ties and duplicates

Questions:
- Sort order (ascending/descending) and the full tie-break chain. What breaks the last tie? (If nothing, input order is the usual answer, and it is still an ambiguity to log.)
- Case sensitivity in name ordering.
- Duplicates: kept, merged, first wins, last wins, best wins? When merged, which copy's other fields survive (e.g. display spelling)?
- Ranking style for ties: dense ("1223"), competition ("1224"), ordinal ("1234").
- Stability: must equal items keep input order?

Traps:
- `sorted` is stable, so a single sort with a tuple key `(-score, name.casefold(), first_index)` is clearer and safer than chained sorts.
- Default string sort is by code point: `"B" < "a"`. Use a casefold key when the spec says case-insensitive.
- Mixed types (`None` with `int`) raise `TypeError` in sorting.
- Negating a key only works for numbers; for descending strings use `reverse=True` on a separate pass or a wrapper.

## 6. Types and API shape

Questions:
- Exact return type: `list` vs `tuple` vs generator; `Decimal` vs `float`; `date` vs `datetime`; dataclass instances.
- Accepted input types, and what to do with the others.
- Must the function be pure (no printing, no global state, no I/O)?

Traps:
- `bool` is a subclass of `int`: `isinstance(True, int)` is `True`. If the spec excludes booleans, check `type(x) is bool` first (or `type(x) is int`).
- `isinstance(x, float)` misses `Decimal` and `Fraction`; `numbers.Number` includes `bool` and `complex`.
- Frozen dataclasses compare by value: tests can assert whole rows at once.
- Keep the stub's exact signature; tests from the spec author will call it positionally and by keyword.

## 7. Errors

Questions:
- Which exception type for each failure? Does the message need to include anything (e.g. the bad index)?
- Validate everything before side effects or partial results?
- Does a bad element anywhere fail the whole call, even after good ones?

Traps:
- Library exceptions leak through with the wrong type (`InvalidOperation`, `ZoneInfoNotFoundError`, `KeyError`, `IndexError`). Wrap them: `raise ValueError(f"unknown time zone: {name!r}") from err`.
- An `assert` is not validation (stripped under `python -O`).
- `except Exception: pass` hides bugs; catch the narrowest type.
