Done. The log merger is in `logmerge.py`, with 256 `unittest` tests in `test_logmerge.py`. They all pass with `python3.11 -m unittest`, and the delivery check passed every item. It's standard library only.

`Record` and `MergeResult` are defined in the module itself with the stub's fields, so nothing imports `logmerge_stub.py`.

**Files**
- `logmerge.py` - `Record`, `MergeResult`, `parse_line`, `merge`.
- `test_logmerge.py` - the tests. Each spec rule and each decision below has its own named test, and the spec's examples are among them.
- `NOTES.md` - the decisions below and how to switch each one.
- `LEDGER.md` - every rule I took from the spec, numbered, with the spec wording.

**Ambiguities and contradictions**

1. **Keep the written offset, or convert to UTC? (a contradiction)** The line-format section says timestamps "keep the offset they were written with; we never rewrite what the host said". The output section says "In the merged output all timestamps are converted to UTC".
   - **What I did:** `parse_line` keeps the offset as written, and `merge` returns every timestamp in UTC. The instant is the same either way.
   - **Example:** for `2026-04-02T10:15:30+02:00 INFO [api] x`, `parse_line` gives `10:15:30+02:00` and `merge` gives `08:15:30+00:00`.
   - **To switch:** set `MERGE_OUTPUT_IN_UTC = False` if `merge` should keep the written offsets too.

2. **Timestamps whose UTC time is out of Python's range.** Two examples: `0001-01-01T00:30:00+01:00` would be year 0 in UTC, and `9999-12-31T23:00:00-01:00` would be year 10000. The local date is valid, but the record can't be converted to UTC or sorted.
   - **What I did:** such a line is treated as malformed. `parse_line` raises `ValueError` and `merge` lists it in `rejected`, so `merge` never raises.
   - **To switch:** remove the range check in `_parse_timestamp`. `merge` would then raise `OverflowError` on these lines.

**Changed after the independent review**
- **Non-string arguments:** I removed the code that turned a non-string argument to `parse_line`, or a non-string `min_level`, into `ValueError`. The spec doesn't cover that, so Python's own error now comes through.
- **New tests**, all for lines that must be rejected as malformed:
  - a no-break space inside `[source]`;
  - a non-ASCII look-alike level (`ınfo`);
  - lowercase `t` or `z` in a timestamp;
  - non-ASCII digits.
- **One review point I didn't take:** the reviewer said item 1 was settled by the output section. I kept it, because you asked for contradictions and the two sentences do conflict.
