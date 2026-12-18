I've implemented the log merger in `logmerge.py` and written 61 tests for it. All 61 pass with `python3.11 -m unittest -v test_logmerge`. `Record`, `MergeResult`, `parse_line` and `merge` keep exactly the names, fields and signatures from the stub.

**Files**
- `logmerge.py`: the module.
- `test_logmerge.py`: the tests, using `unittest` from the standard library. Each test is named after the rule or decision it checks.
- `IMPLEMENTATION_NOTES.md`: every decision listed, with the test that pins it, plus a table linking each spec rule to its tests.

**Apparent contradiction in the spec**
- **Keep the written offset vs convert to UTC.** The spec says "Timestamps keep the offset they were written with; we never rewrite what the host said", and also "In the merged output all timestamps are converted to UTC". I took them as rules for different functions. `parse_line` keeps the offset as written, and `merge` returns the same instant in UTC. If both should behave the same way, it's a one-line change in `_read_stream()`.

**Ambiguities that change results**
- **Duplicate counts.** Suppose stream 0 has a record once and stream 1 has it twice. I drop both stream-1 copies, because each one has a twin in a lower-numbered stream. That's a literal reading of the spec rather than one-for-one matching.
- **Continuations of dropped records.** A continuation still attaches to a record that is later removed by `min_level` or as a duplicate. It is not rejected.
- **Duplicate matching is exact on source and message.** Case and spacing count, so `[api]` and `[API]` are different records. Instants are compared exactly, so `.5Z` and `.500000Z` are the same.
- **Other leading whitespace.** A line that starts with whitespace other than a space or tab (a non-breaking space, a form feed) counts as neither blank nor a continuation. It is rejected as malformed.
- **Line endings.** A trailing `\r` from Windows-style line endings is kept in the message, since the spec says "as written". A line containing `\n` is malformed.

**Defensive choices** (the full table is in the notes)
- **Non-ASCII look-alikes are malformed.** Level and digit matching is ASCII only, so a dotless `ınfo` (which Python upper-cases to `INFO`) or full-width digits are rejected.
- **Offset bounds.** `+24:00`, `+12:60` and a lowercase `z` or `t` are malformed. `-00:00` is accepted as UTC.
- **Whitespace in the source.** Unicode whitespace in the source, such as a non-breaking space, is malformed.
- **Non-string lines raise `TypeError`,** because that is a programming error, not a bad log line.
- **`min_level` is checked first.** An unknown `min_level` raises `ValueError` even when there are no streams.
- **Inputs.** Your input lists are never modified.

**Independent check:** a separate reviewer, given only the spec and stub, wrote 82 tests without seeing my code. All 82 pass against it, and it reached the same readings on the points above.
