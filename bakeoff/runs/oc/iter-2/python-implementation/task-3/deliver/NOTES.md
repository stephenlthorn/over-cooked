# logmerge.py - notes

Run the tests from this folder: `python3.11 -m unittest`

## Ambiguities

- **A1 - Keep the written offset or convert to UTC (a contradiction).** The line-format section says "Timestamps keep the offset they were written with; we never rewrite what the host said", while the output section says "In the merged output all timestamps are converted to UTC". Chosen: `parse_line` keeps the offset as written; `merge` returns every timestamp in UTC (same instant). Effect: for the line `2026-04-02T10:15:30+02:00 INFO [api] x`, `parse_line` gives `10:15:30+02:00` and `merge` gives `08:15:30+00:00`. To switch merge to keep the written offset: set `MERGE_OUTPUT_IN_UTC = False` in logmerge.py.
- **A2 - Timestamps whose UTC instant falls outside Python's datetime range** (e.g. `0001-01-01T00:30:00+01:00`, which is year 0 in UTC, or `9999-12-31T23:00:00-01:00`). The local date is possible, but the record cannot be converted to UTC or ordered. Chosen: such a line is malformed (`parse_line` raises `ValueError`, `merge` lists it in `rejected`), so `merge` never raises. To switch: remove the `astimezone` range check in `_parse_timestamp` (merge would then raise `OverflowError` on such lines).

## Changed after the independent audit

- Removed the conversion of non-string arguments (to `parse_line` or `min_level`) into `ValueError`; the spec only covers string input, so those now fail with Python's own `TypeError`/`AttributeError`.
- Added tests for a no-break space inside `[source]`, a non-ASCII level look-alike (`ınfo`), lowercase `t`/`z` in timestamps and non-ASCII digits (all malformed).
