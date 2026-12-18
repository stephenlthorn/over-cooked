import re
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone

LEVELS = {"DEBUG": 10, "INFO": 20, "WARN": 30, "ERROR": 40}
ALIASES = {"WARNING": "WARN"}

TS_RE = re.compile(
    r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.(\d{1,6}))?(Z|[+-]\d{2}:\d{2})\Z"
)
LINE_RE = re.compile(r"(\S+) (\S+) \[([^\s\[\]]+)\](?: (.*))?\Z", re.S)
BLANK = " \t"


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


def _level(text: str) -> str:
    name = text.upper()
    name = ALIASES.get(name, name)
    if name not in LEVELS:
        raise ValueError(f"unknown level: {text!r}")
    return name


def _timestamp(text: str) -> datetime:
    m = TS_RE.match(text)
    if not m:
        raise ValueError(f"malformed timestamp: {text!r}")
    year, month, day, hour, minute, second = (int(g) for g in m.groups()[:6])
    fraction, zone = m.group(7), m.group(8)
    micro = int(fraction.ljust(6, "0")) if fraction else 0
    if zone == "Z":
        tz = timezone.utc
    else:
        sign = 1 if zone[0] == "+" else -1
        hh, mm = int(zone[1:3]), int(zone[4:6])
        if mm > 59:
            raise ValueError(f"malformed offset: {zone!r}")
        try:
            tz = timezone(sign * timedelta(hours=hh, minutes=mm))
        except ValueError as exc:
            raise ValueError(f"malformed offset: {zone!r}") from exc
    try:
        return datetime(year, month, day, hour, minute, second, micro, tzinfo=tz)
    except ValueError as exc:
        raise ValueError(f"impossible timestamp: {text!r}") from exc


def parse_line(line: str) -> Record:
    m = LINE_RE.match(line)
    if not m:
        raise ValueError(f"malformed line: {line!r}")
    ts, level, source, message = m.groups()
    return Record(_timestamp(ts), _level(level), source, message if message is not None else "")


def _is_blank(line: str) -> bool:
    return line.strip(BLANK) == ""


def _read_stream(index: int, lines: list[str]) -> tuple[list[Record], list[tuple[int, int]]]:
    records: list[Record] = []
    rejected: list[tuple[int, int]] = []
    current: Record | None = None
    for number, raw in enumerate(lines, 1):
        if _is_blank(raw):
            continue
        if raw[0] in BLANK:
            if current is None:
                rejected.append((index, number))
            else:
                current = replace(current, message=current.message + "\n" + raw.lstrip(BLANK))
            continue
        if current is not None:
            records.append(current)
        try:
            current = replace(parse_line(raw), stream=index, line=number)
        except ValueError:
            rejected.append((index, number))
            current = None
    if current is not None:
        records.append(current)
    return records, rejected


def _key(r: Record):
    return (r.timestamp.astimezone(timezone.utc), r.level, r.source, r.message)


def merge(streams: list[list[str]], min_level: str = "DEBUG") -> MergeResult:
    if not isinstance(min_level, str):
        raise ValueError("min_level must be a level name")
    threshold = LEVELS[_level(min_level)]
    read = [_read_stream(i, lines) for i, lines in enumerate(streams)]
    all_records = [r for recs, _ in read for r in recs]
    rejected = sorted(item for _, rej in read for item in rej)
    first_stream: dict = {}
    for r in all_records:
        first_stream.setdefault(_key(r), r.stream)
    kept = [
        replace(r, timestamp=r.timestamp.astimezone(timezone.utc))
        for r in all_records
        if first_stream[_key(r)] == r.stream and LEVELS[r.level] >= threshold
    ]
    ordered = sorted(kept, key=lambda r: (r.timestamp, r.stream, r.line))
    return MergeResult(records=ordered, rejected=rejected)
