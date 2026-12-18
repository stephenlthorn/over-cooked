import re
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

FREQS = ("daily", "weekly", "monthly")
WEEKDAY_CODES = ("MO", "TU", "WE", "TH", "FR", "SA", "SU")
MISSING_BYWEEKDAY_DEFAULTS_TO_START = True  # A1: False makes a missing byweekday a ValueError

_LOCAL_DATETIME = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})", re.ASCII)
_LOCAL_DATE = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})", re.ASCII)


@dataclass(frozen=True)
class _Rule:
    tz: ZoneInfo
    start: datetime
    freq: str
    interval: int
    weekdays: tuple
    count: int | None
    until: date | None
    exdates: frozenset


def _parse_local_datetime(text, what: str) -> datetime:
    match = _LOCAL_DATETIME.fullmatch(text) if isinstance(text, str) else None
    if match is None:
        raise ValueError(f"malformed {what}: {text!r}")
    try:
        return datetime(*(int(part) for part in match.groups()))
    except ValueError as exc:
        raise ValueError(f"malformed {what}: {text!r}") from exc


def _parse_local_date(text) -> date:
    match = _LOCAL_DATE.fullmatch(text) if isinstance(text, str) else None
    if match is None:
        raise ValueError(f"malformed until: {text!r}")
    try:
        return date(*(int(part) for part in match.groups()))
    except ValueError as exc:
        raise ValueError(f"malformed until: {text!r}") from exc


def _parse_tz(name) -> ZoneInfo:
    try:
        return ZoneInfo(name)
    except Exception as exc:  # R35: anything zoneinfo rejects
        raise ValueError(f"unknown tz: {name!r}") from exc


def _positive_int(value, what: str) -> int:
    # R38: bool is not an int here
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{what} must be a positive int, got {value!r}")
    return value


def _parse_byweekday(rule: dict, freq: str, start: datetime) -> tuple:
    if freq != "weekly":
        if "byweekday" in rule:
            raise ValueError("byweekday is only allowed on weekly rules")  # R42
        return ()
    if "byweekday" not in rule and MISSING_BYWEEKDAY_DEFAULTS_TO_START:
        return (start.weekday(),)  # R20 / A1
    codes = rule.get("byweekday")
    if not codes:
        raise ValueError("weekly rule needs a non-empty byweekday")  # R41
    unknown = [code for code in codes if code not in WEEKDAY_CODES]
    if unknown:
        raise ValueError(f"unknown weekday code: {unknown[0]!r}")  # R40
    return tuple(sorted({WEEKDAY_CODES.index(code) for code in codes}))  # A2: duplicates collapse


def _required(rule: dict, key: str):
    if key not in rule:
        raise ValueError(f"rule is missing {key!r}")
    return rule[key]


def _parse_rule(rule: dict) -> _Rule:
    tz = _parse_tz(_required(rule, "tz"))
    start = _parse_local_datetime(_required(rule, "start"), "start")
    freq = _required(rule, "freq")
    if freq not in FREQS:
        raise ValueError(f"unknown freq: {freq!r}")
    interval = _positive_int(rule.get("interval", 1), "interval")
    if "count" in rule and "until" in rule:
        raise ValueError("count and until are mutually exclusive")  # R23
    count = _positive_int(rule["count"], "count") if "count" in rule else None
    until = _parse_local_date(rule["until"]) if "until" in rule else None
    exdates = frozenset(_parse_local_datetime(text, "exdate") for text in rule.get("exdates", []))
    weekdays = _parse_byweekday(rule, freq, start)
    return _Rule(tz, start, freq, interval, weekdays, count, until, exdates)


def _check_aware(value: datetime, what: str) -> None:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{what} must be timezone-aware")


class _EndOfCalendar(Exception):
    pass


def _add_months(start: datetime, months: int):
    index = start.month - 1 + months
    year, month = start.year + index // 12, index % 12 + 1
    if year > datetime.max.year:
        raise _EndOfCalendar
    try:
        return start.replace(year=year, month=month)
    except ValueError:
        return None  # R13: month has no such day


def _scheduled(rule: _Rule):
    # Yields scheduled local wall-clock times in order, before any clock-change adjustment;
    # stops when the calendar runs out of representable dates.
    try:
        yield from _scheduled_unbounded(rule)
    except (_EndOfCalendar, OverflowError):
        return


def _scheduled_unbounded(rule: _Rule):
    if rule.freq == "daily":
        step = 0
        while True:
            yield rule.start + timedelta(days=step * rule.interval)  # R11
            step += 1
    elif rule.freq == "monthly":
        step = 0
        while True:
            candidate = _add_months(rule.start, step * rule.interval)  # R12, R14
            if candidate is not None:
                yield candidate
            step += 1
    else:
        first_monday = datetime.combine(
            rule.start.date() - timedelta(days=rule.start.weekday()), rule.start.time()
        )  # R15, R16
        week = 0
        while True:
            monday = first_monday + timedelta(weeks=week * rule.interval)
            for weekday in rule.weekdays:
                candidate = monday + timedelta(days=weekday)
                if candidate >= rule.start:  # R18, R19
                    yield candidate
            week += 1


def _to_instant(local: datetime, tz: ZoneInfo) -> datetime:
    first = local.replace(tzinfo=tz, fold=0)
    if first.astimezone(timezone.utc).astimezone(tz).replace(tzinfo=None) != local:
        return _jump_moment(local, tz)  # R21
    return local.replace(tzinfo=tz, fold=1).astimezone(timezone.utc)  # R22: later of a repeated time


def _jump_moment(local: datetime, tz: ZoneInfo) -> datetime:
    # The first instant whose local wall time is at or after the nonexistent local time.
    low = local.replace(tzinfo=tz, fold=1).astimezone(timezone.utc)
    high = local.replace(tzinfo=tz, fold=0).astimezone(timezone.utc)
    low, high = min(low, high), max(low, high)
    while high - low > timedelta(seconds=1):
        middle = low + (high - low) / 2
        if middle.astimezone(tz).replace(tzinfo=None) >= local:
            high = middle
        else:
            low = middle
    return high.replace(microsecond=0)


def expand(rule: dict, window_start: datetime, window_end: datetime) -> list[datetime]:
    parsed = _parse_rule(rule)
    _check_aware(window_start, "window_start")
    _check_aware(window_end, "window_end")
    if not window_end > window_start:  # R32, after validation (A2)
        return []
    start_utc = window_start.astimezone(timezone.utc)
    end_utc = window_end.astimezone(timezone.utc)

    results = []
    for position, scheduled in enumerate(_scheduled(parsed), start=1):
        if parsed.count is not None and position > parsed.count:  # R25
            break
        if parsed.until is not None and scheduled.date() > parsed.until:  # R26
            break
        instant = _to_instant(scheduled, parsed.tz)
        if instant >= end_utc:  # R24
            break
        if scheduled in parsed.exdates:  # R27-R29
            continue
        if instant >= start_utc:  # R31
            results.append(instant.astimezone(parsed.tz))  # R33
    return results
