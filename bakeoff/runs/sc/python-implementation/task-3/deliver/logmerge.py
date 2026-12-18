import re
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True)
class Record:
    timestamp: datetime
    level: str
    source: str
    message: str
    stream: int | None = None
    line: int | None = None


@dataclass(frozen=True)
class MergeResult:
    records: list[Record]
    rejected: list[tuple[int, int]]


_LEVEL_RANK = {"DEBUG": 0, "INFO": 1, "WARN": 2, "ERROR": 3}
_LEVEL_ALIASES = {"WARNING": "WARN"}
_RECORD_LINE = re.compile(
    r"(?P<date>[0-9]{4})-(?P<month>[0-9]{2})-(?P<day>[0-9]{2})"
    r"T(?P<hour>[0-9]{2}):(?P<minute>[0-9]{2}):(?P<second>[0-9]{2})"
    r"(?:\.(?P<fraction>[0-9]{1,6}))?"
    r"(?P<zone>Z|[+-][0-9]{2}:[0-9]{2})"
    r" (?P<level>[^ ]+)"
    r" \[(?P<source>[^\[\]]+)\]"
    r"(?: (?P<message>.*))?"
)
_BLANK_OR_INDENT = " \t"


def _normalize_level(name) -> str | None:
    if not isinstance(name, str) or not name.isascii():
        return None
    upper = _LEVEL_ALIASES.get(name.upper(), name.upper())
    return upper if upper in _LEVEL_RANK else None


def _zone(designator: str) -> timezone:
    if designator == "Z":
        return timezone.utc
    hours, minutes = int(designator[1:3]), int(designator[4:6])
    if hours > 23 or minutes > 59:
        raise ValueError(f"impossible UTC offset: {designator}")
    offset = timedelta(hours=hours, minutes=minutes)
    return timezone(-offset if designator[0] == "-" else offset)


def _timestamp(match: re.Match) -> datetime:
    fraction = match["fraction"] or ""
    try:
        return datetime(
            int(match["date"]), int(match["month"]), int(match["day"]),
            int(match["hour"]), int(match["minute"]), int(match["second"]),
            int(fraction.ljust(6, "0")) if fraction else 0,
            tzinfo=_zone(match["zone"]),
        )
    except ValueError as err:
        raise ValueError(f"impossible timestamp: {err}") from err


def parse_line(line: str) -> Record:
    if not isinstance(line, str):
        raise TypeError(f"line must be a str, got {type(line).__name__}")
    if "\n" in line:
        raise ValueError("a line must not contain a newline character")
    match = _RECORD_LINE.fullmatch(line)
    if match is None:
        raise ValueError(f"not a record line: {line!r}")
    level = _normalize_level(match["level"])
    if level is None:
        raise ValueError(f"unknown level: {match['level']!r}")
    source = match["source"]
    if any(ch.isspace() for ch in source):
        raise ValueError(f"source contains whitespace: {source!r}")
    return Record(_timestamp(match), level, source, match["message"] or "")


def _is_blank(text: str) -> bool:
    return text.strip(_BLANK_OR_INDENT) == ""


def _read_stream(stream_number: int, lines) -> tuple[list[Record], list[tuple[int, int]]]:
    records: list[Record] = []
    rejected: list[tuple[int, int]] = []
    current = None
    for line_number, text in enumerate(lines, start=1):
        if not isinstance(text, str):
            raise TypeError(f"stream {stream_number} line {line_number} is not a str")
        if _is_blank(text):
            continue
        if text[0] in _BLANK_OR_INDENT and "\n" not in text:
            if current is None:
                rejected.append((stream_number, line_number))
                continue
            current = replace(current, message=current.message + "\n" + text.lstrip(_BLANK_OR_INDENT))
            records[-1] = current
            continue
        try:
            parsed = parse_line(text)
        except ValueError:
            rejected.append((stream_number, line_number))
            current = None
            continue
        current = replace(parsed, timestamp=parsed.timestamp.astimezone(timezone.utc), stream=stream_number, line=line_number)
        records.append(current)
    return records, rejected


def _identity(record: Record) -> tuple:
    return (record.timestamp, record.level, record.source, record.message)


def merge(streams: list[list[str]], min_level: str = "DEBUG") -> MergeResult:
    threshold = _normalize_level(min_level)
    if threshold is None:
        raise ValueError(f"unknown min_level: {min_level!r}")

    kept: list[Record] = []
    rejected: list[tuple[int, int]] = []
    seen_in_lower_streams: set = set()
    for stream_number, lines in enumerate(streams):
        records, stream_rejected = _read_stream(stream_number, lines)
        rejected.extend(stream_rejected)
        kept.extend(r for r in records if _identity(r) not in seen_in_lower_streams)
        seen_in_lower_streams.update(_identity(r) for r in records)

    floor = _LEVEL_RANK[threshold]
    visible = [r for r in kept if _LEVEL_RANK[r.level] >= floor]
    visible.sort(key=lambda r: (r.timestamp, r.stream, r.line))
    return MergeResult(records=visible, rejected=sorted(rejected))
