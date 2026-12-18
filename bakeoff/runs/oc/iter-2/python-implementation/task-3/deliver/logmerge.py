import re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

LEVELS = ("DEBUG", "INFO", "WARN", "ERROR")
LEVEL_ALIASES = {"WARNING": "WARN"}
MERGE_OUTPUT_IN_UTC = True  # A1: False keeps each record's written offset in merge output

_TIMESTAMP = (
    r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2}):([0-9]{2})"
    r"(?:\.([0-9]{1,6}))?"
    r"(Z|[+-][0-9]{2}:[0-9]{2})"
)
_RECORD_LINE = re.compile(
    _TIMESTAMP + r" ([A-Za-z]+) \[([^\[\]\s]+)\](?: (.*))?",
    re.DOTALL,
)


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


def _normalise_level(name) -> str:
    if not name.isascii():
        raise ValueError(f"unknown level: {name!r}")
    upper = name.upper()
    level = LEVEL_ALIASES.get(upper, upper)  # R12
    if level not in LEVELS:
        raise ValueError(f"unknown level: {name!r}")  # R13, R39
    return level


def _parse_zone(designator: str) -> timezone:
    if designator == "Z":
        return timezone.utc
    hours, minutes = int(designator[1:3]), int(designator[4:6])
    if minutes > 59:
        raise ValueError(f"impossible offset: {designator}")
    offset = timedelta(hours=hours, minutes=minutes)
    return timezone(-offset if designator[0] == "-" else offset)  # raises for 24:00 and beyond


def _parse_timestamp(groups) -> datetime:
    year, month, day, hour, minute, second, fraction, zone = groups
    microsecond = int(fraction.ljust(6, "0")) if fraction else 0
    stamp = datetime(
        int(year), int(month), int(day), int(hour), int(minute), int(second),
        microsecond, tzinfo=_parse_zone(zone),
    )
    try:
        stamp.astimezone(timezone.utc)  # A2: an instant outside the datetime range is impossible
    except OverflowError as exc:
        raise ValueError("timestamp instant out of range") from exc
    return stamp


def parse_line(line: str) -> Record:
    match = _RECORD_LINE.fullmatch(line)
    if match is None:
        raise ValueError(f"not a record line: {line!r}")
    groups = match.groups()
    try:
        timestamp = _parse_timestamp(groups[:8])
    except ValueError as exc:
        raise ValueError(f"impossible timestamp in line: {line!r}") from exc
    level = _normalise_level(groups[8])
    message = groups[10] if groups[10] is not None else ""  # R16
    return Record(timestamp, level, groups[9], message)  # R10: written offset kept


def _is_blank(line: str) -> bool:
    return all(char in " \t" for char in line)  # R23


def _is_continuation(line: str) -> bool:
    return line[:1] in (" ", "\t")  # R25


def _read_stream(stream_number: int, lines: list) -> tuple:
    records = []
    rejected = []
    target = None
    for line_number, line in enumerate(lines, start=1):  # R22
        if _is_blank(line):
            continue  # R23, R24: blank lines do not reset the target
        if _is_continuation(line):
            if target is None:
                rejected.append((stream_number, line_number))  # R26-R28
                continue
            target["message"] += "\n" + line.lstrip(" \t")
            continue
        try:
            parsed = parse_line(line)
        except ValueError:
            rejected.append((stream_number, line_number))  # R29, R30
            target = None  # R27
            continue
        target = {"record": parsed, "message": parsed.message, "stream": stream_number, "line": line_number}
        records.append(target)
    return records, rejected


def _identity(entry: dict) -> tuple:
    record = entry["record"]
    return (record.timestamp.astimezone(timezone.utc), record.level, record.source, entry["message"])  # R34


def _drop_cross_stream_twins(entries: list) -> list:
    first_stream = {}
    for entry in entries:
        key = _identity(entry)
        first_stream[key] = min(first_stream.get(key, entry["stream"]), entry["stream"])
    return [e for e in entries if first_stream[_identity(e)] == e["stream"]]  # R35, R36


def _output_record(entry: dict) -> Record:
    record = entry["record"]
    timestamp = record.timestamp.astimezone(timezone.utc) if MERGE_OUTPUT_IN_UTC else record.timestamp
    return Record(timestamp, record.level, record.source, entry["message"], entry["stream"], entry["line"])


def merge(streams: list[list[str]], min_level: str = "DEBUG") -> MergeResult:
    threshold = LEVELS.index(_normalise_level(min_level))  # R37, R39
    entries = []
    rejected = []
    for stream_number, lines in enumerate(streams):  # R21
        stream_records, stream_rejected = _read_stream(stream_number, lines)
        entries.extend(stream_records)
        rejected.extend(stream_rejected)

    kept = [
        e for e in _drop_cross_stream_twins(entries)
        if LEVELS.index(e["record"].level) >= threshold  # R38
    ]
    kept.sort(key=lambda e: (e["record"].timestamp.astimezone(timezone.utc), e["stream"], e["line"]))  # R40, R41
    return MergeResult(
        records=[_output_record(e) for e in kept],
        rejected=sorted(rejected),  # R31
    )
