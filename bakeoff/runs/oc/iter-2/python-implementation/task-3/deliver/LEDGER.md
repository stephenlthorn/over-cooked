# Rule ledger: logmerge

Source: input/spec.md and input/logmerge_stub.py. Quotes are the spec's words.

## Rules

Public API
- R1 Module `logmerge.py` exposing `Record`, `MergeResult`, `parse_line`, `merge` with the stub's names and fields; frozen dataclasses (stub)
- R2 `Record` fields: `timestamp` (aware datetime), `level`, `source`, `message`, `stream` (int or None), `line` (int or None) (Output, stub)
- R3 `MergeResult` has `records` (list of Record) and `rejected` (list of `(int, int)` tuples) (Output)

Line format
- R4 "four parts separated by exactly one space each: <timestamp> <level> [<source>] <message>" - two spaces between parts, or a tab, is malformed (Line format)
- R5 Example `2026-04-02T10:15:30.120+02:00 INFO [api] user login ok` parses (Line format)
- R6 Timestamp is `YYYY-MM-DDTHH:MM:SS` (Line format bullet 1)
- R7 "optionally followed by a . and 1 to 6 fraction digits" - `.` with no digits and 7+ digits are malformed; 1..6 digits accepted (bullet 1)
- R8 "always followed by a zone designator: Z or +HH:MM / -HH:MM" (bullet 1)
- R9 Malformed: "no zone, compact forms like 20260402T101530Z, +0200, missing seconds, 7+ fraction digits, an impossible date or time" (bullet 1)
- R10 "Timestamps keep the offset they were written with; we never rewrite what the host said" - parse_line returns the written offset (bullet 1; see A1 for merge)
- R11 "The level is DEBUG, INFO, WARN or ERROR, matched case-insensitively and reported in upper case" (bullet 2)
- R12 "WARNING is an accepted spelling of WARN" - reported as `WARN` (bullet 2)
- R13 "Any other level makes the line malformed" (bullet 2)
- R14 "The source is the text between the brackets: at least one character, no whitespace, no brackets" (bullet 3)
- R15 "The message is everything after the single space that follows ], kept exactly as written, including any extra spaces" (bullet 4)
- R16 "If the line ends right after ], the message is the empty string" (bullet 4)
- R17 "Anything other than a space or the end of the line directly after ] makes the line malformed" (bullet 4)
- R18 "parse_line(line) ... returns a Record with stream and line set to None" (para after bullets)
- R19 parse_line "raises ValueError if the line is not a valid record line (that includes continuation lines and blank lines)" (para after bullets)

Streams
- R20 `merge(streams, min_level="DEBUG")` (Streams para 1)
- R21 "Streams are numbered from 0 in the order given" (Streams para 1)
- R22 "lines are numbered from 1 within their stream, counting every line including blank ones" (Streams para 1)
- R23 "A line that is empty or contains only spaces and tabs is ignored completely: it is not malformed" (Streams para 2)
- R24 Blank line "does not end the record before it" - a continuation after a blank line still attaches (Streams para 2)
- R25 "A line that begins with a space or tab is a continuation of the most recent record in the same stream: its text, with the leading spaces and tabs removed, is appended to that record's message after a \n" (Streams para 2)
- R26 Orphan continuation "at the start of a stream" is malformed (Streams para 2)
- R27 Continuation is malformed "when the most recent non-blank line was malformed" (Streams para 2)
- R28 Continuation is malformed when the most recent non-blank line "was itself an orphan continuation" (Streams para 2)
- R29 "Every other line must be a valid record line, or it is malformed" (Streams para 2)
- R30 "Malformed lines never raise from merge" (Streams para 3)
- R31 "each one is reported as (stream, line) in rejected, sorted by stream and then line" (Streams para 3)
- R32 "A record's line is the line number where it starts" (Streams para 4)
- R33 Continuations attach within "the same stream" only - a stream's first line being a continuation is not attached to the previous stream's last record (Streams para 2)

Duplicates
- R34 "Two records are the same when they have the same instant (so 10:00:00+02:00 and 08:00:00Z match), level, source and full message (continuations included)" (Duplicates)
- R35 "If a record has a twin in a lower-numbered stream, it is dropped" (Duplicates)
- R36 "Identical records within one stream are genuine repeats and are all kept" (Duplicates)

Filtering and ordering
- R37 "min_level uses the same names as lines (case-insensitive, WARNING accepted)" (Filtering para 1)
- R38 "records below it are dropped and are not rejected" (Filtering para 1)
- R39 "An unknown min_level raises ValueError" (Filtering para 1)
- R40 "ordered by instant, oldest first" (Filtering para 2)
- R41 "Records at the same instant are ordered by stream number, then by line number" (Filtering para 2)

Output
- R42 "In the merged output all timestamps are converted to UTC" (Output; see A1)
- R43 Level order DEBUG < INFO < WARN < ERROR (implied by "below it", Filtering para 1, and the listed order)

Precedence:
- Blank-line check (R23) comes before the continuation check (R25): a line of only spaces/tabs is blank, not a continuation.
- Filtering (R38) never turns a record into a rejection, and a record below min_level still receives its continuations (it is a valid record).
- Duplicate detection (R35) uses the instant, so the offset difference does not matter.

## Ambiguities

- A1 Offset kept or converted. "Timestamps keep the offset they were written with; we never rewrite what the host said" (Line format) vs "In the merged output all timestamps are converted to UTC" (Output). Separating input: `merge([["2026-04-02T10:15:30+02:00 INFO [api] x"]])`: (a) record timestamp `08:15:30+00:00` (UTC); (b) `10:15:30+02:00`. Chosen: `parse_line` keeps the written offset (R10) and `merge` converts to UTC (R42): the Output section is the specific rule for merge results, and the instant is the same either way. Lives in `MERGE_OUTPUT_IN_UTC = True`.
- A2 A valid-looking timestamp whose UTC instant is outside Python's datetime range, e.g. `0001-01-01T00:30:00+01:00` (UTC would be year 0). The spec lists "an impossible date or time" as malformed but the local date here is possible. Separating input: that line in a stream: (a) rejected as malformed; (b) accepted, then merge cannot convert it to UTC (OverflowError). Chosen: (a), treated as an impossible time - parse_line raises ValueError and merge rejects the line - because merge must never raise. Lives in `_parse_timestamp`.

## Walk table

| Parameter / state | size 0/1/many | boundaries | bad data | type look-alikes | text variants | time/zones | ordering/ties | state after drop-out |
|---|---|---|---|---|---|---|---|---|
| line: timestamp | - | R7 | R9, A2 | - | R6, R8, R9 | R10, R42, A1 | - | - |
| line: level | - | - | R13 | - | R11, R12 | - | R43 | - |
| line: source | R14 | R14 | R14 | - | R14 | - | - | - |
| line: message | R16 | R17 | R17 | - | R15 | - | - | - |
| line separators | - | R4 | R4, R17 | - | R4 | - | - | - |
| streams | R21 | R22 | R29, R30 | - | - | - | R21, R41 | R33 |
| blank / continuation lines | R23 | R24 | R26, R27, R28 | - | R23, R25 | - | - | R24, R27, R28 |
| duplicates | R36 | - | - | - | R34 | R34 | R35 | R35 |
| min_level | R20 | R38 | R39 | - | R37 | - | R43 | R38 |
| rejected (output) | R31 | - | - | R3 | - | - | R31 | R31 |
| records (output) | R3 | - | - | R2 | - | R42 | R40, R41 | R32 |
