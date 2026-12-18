# logmerge: implementation notes

## How to run
python3.11 -m unittest -v test_logmerge      # 61 tests, all passing

Public names, dataclass fields and signatures are exactly as in `logmerge_stub.py`.

## Contradictions in the spec
- **A1: offsets kept vs converted to UTC (apparent contradiction, resolved by reading).** The spec says "Timestamps keep the offset they were written with; we never rewrite what the host said", but also "In the merged output all timestamps are converted to UTC". I read these as applying to different functions. `parse_line` returns the timestamp with its written offset, and `merge` returns the same instant converted to UTC. Pinned by `test_R7_A1_offset_kept_as_written` and `test_R31_A1_merge_converts_to_utc`. To change it, edit the `astimezone` call in `_read_stream()`.

## Decisions that change results
| ID | Spec says | Unclear | Input that exposes it | Chose | Pinned by test | To change |
|---|---|---|---|---|---|---|
| A2 | "If a record has a twin in a lower-numbered stream, it is dropped" | The lower stream has fewer copies than a higher one | stream 0: X once; stream 1: X twice | Both stream-1 copies are dropped (literal reading, not one-for-one matching) | test_A2_lower_stream_with_fewer_copies_still_drops_all | `merge()` |
| A3 | Continuation attaches to the most recent record | The record is later filtered by min_level or dropped as a duplicate | DEBUG record + continuation, min_level INFO | The continuation still attaches to it and is not rejected | test_A3_continuation_of_filtered_record_not_rejected | `_read_stream()` |
| A12 | "same ... full message" | Case and whitespace sensitivity; fraction precision | `[api]` vs `[API]`; `.5Z` vs `.500000Z` | Exact comparison (case and whitespace count); instants compared exactly, so .5 equals .500000 | test_A12_* | `_identity()` |
| A7 | Blank = only spaces and tabs; continuation = starts with space or tab | Lines starting with other whitespace (NBSP, form feed) | `" text"` after a record | Malformed: it is neither blank nor a continuation, and not a valid record line | test_A7_other_leading_whitespace_is_not_continuation | `_BLANK_OR_INDENT` |
| A8 | Message "kept exactly as written" | A trailing `\r` from CRLF input; an embedded `\n` | `"... [api] x\r"` | `\r` is kept in the message; a line containing `\n` is malformed | test_A8_crlf_kept_and_newline_rejected | `parse_line()` |

## Defensive choices (inputs the spec did not contemplate)
| ID | Case | Chose | Pinned by test |
|---|---|---|---|
| A4 | Non-ASCII look-alikes: dotless `ı` in a level (its `.upper()` is `INFO`), full-width digits | Malformed: level matching and digits are ASCII only | test_A4_* |
| A5 | Offsets `+24:00` / `+12:60`; lowercase `z` / `t`; `-00:00` | First three malformed; `-00:00` accepted as UTC | test_A5_offset_bounds_and_case |
| A6 | Unicode whitespace (NBSP) in source | Malformed (`str.isspace`) | test_A6_unicode_whitespace_in_source |
| A9 | Non-str line given to `parse_line` or inside a stream | `TypeError` (a programming error, not a bad log line) | test_A9_* |
| A10 | Invalid `min_level` with empty input; non-str `min_level` | `ValueError` in both cases; checked before any processing | test_A10_*, test_R28_unknown_min_level |
| A11 | Streams given as iterables; caller's lists | Iterables accepted; inputs not mutated | test_A11_inputs_not_mutated_and_iterables_accepted |

## Independent check
A separate subagent saw only the spec and the stub and wrote 82 black-box tests. All 82 pass against this implementation, with no failures to triage. It flagged the same readings: UTC only in `merge`, continuations attaching to filtered or duplicate records, and invalid `min_level` raising even with empty input. It made the same choices.

## Requirement traceability
| ID | Requirement | Test(s) |
|---|---|---|
| R1 | exactly one space between parts | test_R1_exactly_one_space_between_parts |
| R2-R6 | timestamp format, fraction 1-6, zone required, compact/missing seconds rejected, impossible values rejected | test_R2_R4_R5_*, test_R3_*, test_R4_zulu, test_R6_* |
| R7 | parse_line keeps written offset | test_R7_A1_offset_kept_as_written |
| R8-R10 | levels, WARNING alias, unknown levels | test_R8_*, test_R9_*, test_R10_* |
| R11 | source rules | test_R11_* |
| R12-R14 | message exact, empty at end, only space/end after `]` | test_R12_*, test_R13_*, test_R14_* |
| R15/R16 | parse_line stream/line None; ValueError incl. blank/continuation | test_R15_*, test_R16_* |
| EX1 | spec example line | test_EX1_spec_example |
| R17/R23 | numbering incl. blank lines; record line = start line | test_R17_R23_* |
| R18 | blank lines ignored, record continues | test_R18_* |
| R19/R20 | continuation and orphans | test_R19_*, test_R20_* |
| R21/R22 | malformed reported, sorted, never raised | test_R21_R22_*, test_R22_* |
| R24-R26 | duplicate identity, lower stream wins, in-stream repeats kept | test_R24_*, test_R25_*, test_R26_* |
| R27/R28 | min_level filter and validation | test_R27_*, test_R28_* |
| R29 | order by instant, stream, line | test_R29_* |
| R30-R32 | MergeResult/Record shapes, UTC output | test_R30_*, test_R31_*, test_R32_* |

## Assumptions about the environment
Python 3.11.x (/opt/homebrew/bin/python3.11), standard library only.
