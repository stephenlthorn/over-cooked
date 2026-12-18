# Merging service logs from several collectors

Owner: Observability team. Status: ready to build.

Each host ships its log lines through one or more collectors, and the collectors overlap. We get one list of raw lines per collector ("stream") and want a single, ordered, de-duplicated list of records plus an account of the lines we could not use. Build it as `logmerge.py`, with the stub in `logmerge_stub.py` as the starting point for the public names.

## Line format

A record line has four parts separated by exactly one space each:

```
<timestamp> <level> [<source>] <message>
```

for example `2026-04-02T10:15:30.120+02:00 INFO [api] user login ok`.

- The timestamp is `YYYY-MM-DDTHH:MM:SS`, optionally followed by a `.` and 1 to 6 fraction digits, and always followed by a zone designator: `Z` or `+HH:MM` / `-HH:MM`. Anything else (no zone, compact forms like `20260402T101530Z`, `+0200`, missing seconds, 7+ fraction digits, an impossible date or time) makes the line malformed. Timestamps keep the offset they were written with; we never rewrite what the host said.
- The level is `DEBUG`, `INFO`, `WARN` or `ERROR`, matched case-insensitively and reported in upper case. `WARNING` is an accepted spelling of `WARN`. Any other level makes the line malformed.
- The source is the text between the brackets: at least one character, no whitespace, no brackets.
- The message is everything after the single space that follows `]`, kept exactly as written, including any extra spaces. If the line ends right after `]`, the message is the empty string. Anything other than a space or the end of the line directly after `]` makes the line malformed.

`parse_line(line)` parses one record line and returns a `Record` with `stream` and `line` set to `None`; it raises `ValueError` if the line is not a valid record line (that includes continuation lines and blank lines, which are only meaningful inside a stream).

## Streams

`merge(streams, min_level="DEBUG")` takes a list of streams, each a list of lines (strings without newline characters). Streams are numbered from 0 in the order given; lines are numbered from 1 within their stream, counting every line including blank ones.

Lines are read in order. A line that is empty or contains only spaces and tabs is ignored completely: it is not malformed, and it does not end the record before it. A line that begins with a space or tab is a continuation of the most recent record in the same stream: its text, with the leading spaces and tabs removed, is appended to that record's message after a `"\n"`. A continuation line with no record to attach to (at the start of a stream, or when the most recent non-blank line was malformed or was itself an orphan continuation) is malformed. Every other line must be a valid record line, or it is malformed.

Malformed lines never raise from `merge`; each one is reported as `(stream, line)` in `rejected`, sorted by stream and then line.

A record's `line` is the line number where it starts.

## Duplicates

Collectors overlap, so the same record can arrive in more than one stream. Two records are the same when they have the same instant (so `10:00:00+02:00` and `08:00:00Z` match), level, source and full message (continuations included). If a record has a twin in a lower-numbered stream, it is dropped. Identical records within one stream are genuine repeats and are all kept.

## Filtering and ordering

`min_level` uses the same names as lines (case-insensitive, `WARNING` accepted); records below it are dropped and are not rejected. An unknown `min_level` raises `ValueError`.

The output records are ordered by instant, oldest first. Records at the same instant are ordered by stream number, then by line number.

## Output

`merge` returns a `MergeResult` with `records` (list of `Record`) and `rejected` (list of `(int, int)` tuples). In the merged output all timestamps are converted to UTC so downstream consumers see one zone.

`Record` fields: `timestamp` (aware `datetime`), `level` (str), `source` (str), `message` (str), `stream` (int or None), `line` (int or None).

Standard library only.
