import calendar
import re
from datetime import date, datetime, timedelta, timezone
from itertools import count as counter
from zoneinfo import ZoneInfo

WEEKDAYS = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}
FREQS = {"daily", "weekly", "monthly"}
LOCAL_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}\Z")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")


def _local(text: str) -> datetime:
    if not isinstance(text, str) or not LOCAL_RE.match(text):
        raise ValueError(f"malformed local time: {text!r}")
    return datetime.strptime(text, "%Y-%m-%dT%H:%M")


def _date(text: str) -> date:
    if not isinstance(text, str) or not DATE_RE.match(text):
        raise ValueError(f"malformed date: {text!r}")
    return datetime.strptime(text, "%Y-%m-%d").date()


def _positive_int(value, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive int")
    return value


def _zone(name) -> ZoneInfo:
    try:
        return ZoneInfo(name)
    except Exception as exc:  # ZoneInfoNotFoundError is a KeyError; bad keys give ValueError/TypeError
        raise ValueError(f"unknown time zone: {name!r}") from exc


def _exists(aware: datetime, wall: datetime, zone: ZoneInfo) -> bool:
    return aware.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None, fold=0) == wall


def _resolve(wall: datetime, zone: ZoneInfo) -> datetime:
    first = wall.replace(tzinfo=zone, fold=0)
    second = wall.replace(tzinfo=zone, fold=1)
    if _exists(first, wall, zone) or _exists(second, wall, zone):
        chosen = second if _exists(second, wall, zone) else first
        return chosen.astimezone(timezone.utc).astimezone(zone)
    probe = wall
    while True:
        probe = probe + timedelta(minutes=1)
        candidate = probe.replace(tzinfo=zone, fold=0)
        if _exists(candidate, probe, zone):
            return candidate.astimezone(timezone.utc).astimezone(zone)


def _daily(start: datetime, interval: int):
    for k in counter():
        yield start + timedelta(days=k * interval)


def _weekly(start: datetime, interval: int, weekdays: list[int]):
    monday = start.date() - timedelta(days=start.weekday())
    for k in counter():
        week = monday + timedelta(weeks=k * interval)
        for wd in weekdays:
            day = week + timedelta(days=wd)
            if day >= start.date():
                yield datetime.combine(day, start.time())


def _monthly(start: datetime, interval: int):
    for k in counter():
        months = start.month - 1 + k * interval
        year, month = start.year + months // 12, months % 12 + 1
        if start.day <= calendar.monthrange(year, month)[1]:
            yield start.replace(year=year, month=month)


def _validate(rule: dict):
    zone = _zone(rule.get("tz"))
    start = _local(rule.get("start"))
    freq = rule.get("freq")
    if freq not in FREQS:
        raise ValueError(f"unknown freq: {freq!r}")
    interval = _positive_int(rule.get("interval", 1), "interval")
    total = rule.get("count")
    if total is not None:
        _positive_int(total, "count")
    until = rule.get("until")
    if total is not None and until is not None:
        raise ValueError("count and until are mutually exclusive")
    until_date = _date(until) if until is not None else None
    exdates = {_local(x) for x in rule.get("exdates", [])}
    byweekday = rule.get("byweekday")
    if freq != "weekly" and byweekday is not None:
        raise ValueError("byweekday is only allowed for weekly rules")
    weekdays = []
    if freq == "weekly":
        if byweekday is None:
            weekdays = [start.weekday()]
        else:
            if not byweekday:
                raise ValueError("byweekday must not be empty")
            unknown = [w for w in byweekday if w not in WEEKDAYS]
            if unknown:
                raise ValueError(f"unknown weekday code(s): {unknown}")
            weekdays = sorted({WEEKDAYS[w] for w in byweekday})
    return zone, start, freq, interval, total, until_date, exdates, weekdays


def expand(rule: dict, window_start: datetime, window_end: datetime) -> list[datetime]:
    zone, start, freq, interval, total, until_date, exdates, weekdays = _validate(rule)
    for bound in (window_start, window_end):
        if not isinstance(bound, datetime) or bound.tzinfo is None or bound.utcoffset() is None:
            raise ValueError("window bounds must be timezone-aware datetimes")
    if window_end <= window_start:
        return []
    walls = {
        "daily": lambda: _daily(start, interval),
        "weekly": lambda: _weekly(start, interval, weekdays),
        "monthly": lambda: _monthly(start, interval),
    }[freq]()
    found = []
    for n, wall in enumerate(walls, 1):
        if total is not None and n > total:
            break
        if until_date is not None and wall.date() > until_date:
            break
        instant = _resolve(wall, zone)
        if instant >= window_end:
            break
        if wall not in exdates and instant >= window_start:
            found.append(instant)
    return found
