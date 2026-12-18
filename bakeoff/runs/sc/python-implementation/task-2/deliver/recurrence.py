import re
from datetime import date, datetime, time, timedelta, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones

_WEEKDAYS = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}
_FREQS = ("daily", "weekly", "monthly")
_KEYS = {"tz", "start", "freq", "interval", "byweekday", "count", "until", "exdates"}
_LOCAL_DT = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})")
_LOCAL_DATE = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
_MARGIN = timedelta(days=2)


@lru_cache(maxsize=1)
def _known_zones() -> frozenset:
    return frozenset(available_timezones())


def _zone(name) -> ZoneInfo:
    if not isinstance(name, str) or name not in _known_zones():
        raise ValueError(f"unknown time zone: {name!r}")
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError) as err:
        raise ValueError(f"unknown time zone: {name!r}") from err


def _parse_local_datetime(text, what: str) -> datetime:
    match = _LOCAL_DT.fullmatch(text) if isinstance(text, str) else None
    if match is None:
        raise ValueError(f"malformed {what}: {text!r} (expected YYYY-MM-DDTHH:MM)")
    try:
        return datetime(*(int(part) for part in match.groups()))
    except ValueError as err:
        raise ValueError(f"malformed {what}: {text!r}") from err


def _parse_local_date(text) -> date:
    match = _LOCAL_DATE.fullmatch(text) if isinstance(text, str) else None
    if match is None:
        raise ValueError(f"malformed until: {text!r} (expected YYYY-MM-DD)")
    try:
        return date(*(int(part) for part in match.groups()))
    except ValueError as err:
        raise ValueError(f"malformed until: {text!r}") from err


def _positive_int(value, what: str) -> int:
    if type(value) is not int or value < 1:
        raise ValueError(f"{what} must be a positive int, got {value!r}")
    return value


def _weekdays(rule: dict, freq: str, start: datetime) -> tuple:
    if "byweekday" not in rule:
        return (start.weekday(),)
    if freq != "weekly":
        raise ValueError("byweekday is only allowed on weekly rules")
    codes = rule["byweekday"]
    if not isinstance(codes, (list, tuple)) or not codes:
        raise ValueError(f"byweekday must be a non-empty list of weekday codes, got {codes!r}")
    unknown = [code for code in codes if not isinstance(code, str) or code not in _WEEKDAYS]
    if unknown:
        raise ValueError(f"unknown weekday code(s): {unknown!r}")
    return tuple(sorted({_WEEKDAYS[code] for code in codes}))


def _validate(rule) -> dict:
    if not isinstance(rule, dict):
        raise TypeError(f"rule must be a dict, got {type(rule).__name__}")
    unknown = sorted(set(rule) - _KEYS, key=str)
    if unknown:
        raise ValueError(f"unknown rule key(s): {unknown!r}")
    missing = [key for key in ("tz", "start", "freq") if key not in rule]
    if missing:
        raise ValueError(f"rule is missing required key(s): {missing!r}")
    zone = _zone(rule["tz"])
    freq = rule["freq"]
    if freq not in _FREQS:
        raise ValueError(f"unknown freq: {freq!r}")
    start = _parse_local_datetime(rule["start"], "start")
    interval = _positive_int(rule.get("interval", 1), "interval")
    if "count" in rule and "until" in rule:
        raise ValueError("count and until are mutually exclusive")
    count = _positive_int(rule["count"], "count") if "count" in rule else None
    until = _parse_local_date(rule["until"]) if "until" in rule else None
    exdates = rule.get("exdates", [])
    if not isinstance(exdates, (list, tuple)):
        raise ValueError(f"exdates must be a list, got {exdates!r}")
    excluded = frozenset(_parse_local_datetime(text, "exdate") for text in exdates)
    weekdays = _weekdays(rule, freq, start)
    return {"zone": zone, "freq": freq, "start": start, "interval": interval, "count": count,
            "until": until, "excluded": excluded, "weekdays": weekdays}


def _check_window_bound(value, name: str) -> datetime:
    if not isinstance(value, datetime):
        raise TypeError(f"{name} must be a datetime, got {type(value).__name__}")
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{name} must be timezone-aware")
    return value.astimezone(timezone.utc)


def _add_months(year: int, month: int, months: int) -> tuple:
    index = year * 12 + (month - 1) + months
    return index // 12, index % 12 + 1


def _scheduled_in_period(spec: dict, n: int) -> list:
    start, interval = spec["start"], spec["interval"]
    if spec["freq"] == "daily":
        return [start + timedelta(days=n * interval)]
    if spec["freq"] == "monthly":
        year, month = _add_months(start.year, start.month, n * interval)
        if year > 9999:
            raise OverflowError("past datetime.max")
        try:
            return [start.replace(year=year, month=month)]
        except ValueError:
            return []
    monday = start.date() - timedelta(days=start.weekday()) + timedelta(weeks=n * interval)
    days = (monday + timedelta(days=weekday) for weekday in spec["weekdays"])
    return [datetime.combine(day, start.time()) for day in days if datetime.combine(day, start.time()) >= start]


def _first_period(spec: dict, window_start_utc: datetime) -> int:
    if spec["count"] is not None:
        return 0
    start = spec["start"]
    local = window_start_utc.astimezone(spec["zone"]).replace(tzinfo=None)
    if local <= start:
        return 0
    if spec["freq"] == "daily":
        units = (local.date() - start.date()).days
    elif spec["freq"] == "weekly":
        units = (local.date() - start.date()).days // 7
    else:
        units = (local.year - start.year) * 12 + (local.month - start.month)
    return max(0, units // spec["interval"] - 2)


def _to_instant(local: datetime, zone: ZoneInfo) -> datetime:
    earlier = local.replace(tzinfo=zone, fold=0)
    later = local.replace(tzinfo=zone, fold=1)
    if earlier.utcoffset() == later.utcoffset():
        return earlier.astimezone(timezone.utc)
    round_trip = earlier.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None)
    if round_trip == local:
        return later.astimezone(timezone.utc)
    return _end_of_gap(earlier, later, zone)


def _end_of_gap(earlier: datetime, later: datetime, zone: ZoneInfo) -> datetime:
    low = later.astimezone(timezone.utc)
    high = earlier.astimezone(timezone.utc)
    offset_after = later.utcoffset()
    while high - low > timedelta(seconds=1):
        middle = low + (high - low) // 2
        if middle.astimezone(zone).utcoffset() == offset_after:
            high = middle
        else:
            low = middle
    return high.replace(microsecond=0)


def _occurrences(spec: dict, window_start_utc: datetime, window_end_utc: datetime):
    n = _first_period(spec, window_start_utc)
    seen = 0
    try:
        stop_at = window_end_utc + _MARGIN
    except OverflowError:
        stop_at = datetime.max.replace(tzinfo=timezone.utc)
    while True:
        try:
            scheduled = _scheduled_in_period(spec, n)
        except OverflowError:
            return
        for local in scheduled:
            if spec["until"] is not None and local.date() > spec["until"]:
                return
            seen += 1
            if spec["count"] is not None and seen > spec["count"]:
                return
            if local in spec["excluded"]:
                continue
            instant = _to_instant(local, spec["zone"])
            if instant >= stop_at:
                return
            yield instant
        n += 1


def expand(rule: dict, window_start: datetime, window_end: datetime) -> list[datetime]:
    spec = _validate(rule)
    start_utc = _check_window_bound(window_start, "window_start")
    end_utc = _check_window_bound(window_end, "window_end")
    if end_utc <= start_utc:
        return []
    found = sorted(instant for instant in _occurrences(spec, start_utc, end_utc) if start_utc <= instant < end_utc)
    return [instant.astimezone(spec["zone"]) for instant in found]
