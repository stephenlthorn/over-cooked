import calendar
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

_UTC = timezone.utc
_FREQS = ("daily", "weekly", "monthly")
_DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


class ScheduleError(ValueError):
    def __init__(self, message: str):
        super().__init__("schedule: " + message)


@dataclass(frozen=True)
class Rule:
    freq: str
    start: datetime
    tz: str
    interval: int = 1
    weekdays: Sequence[int] = ()
    month_day: int | None = None
    times: Sequence[time] = ()
    until: datetime | None = None


def _naive(value) -> bool:
    return isinstance(value, datetime) and value.utcoffset() is None


def _check(rule):
    if not isinstance(rule, Rule):
        raise TypeError("rule must be a Rule")
    if rule.freq not in _FREQS:
        raise ScheduleError("unknown freq")
    if type(rule.interval) is not int or rule.interval < 1:
        raise ScheduleError("interval must be an int >= 1")
    if not _naive(rule.start):
        raise ScheduleError("start must be a naive datetime")
    if rule.until is not None:
        if not _naive(rule.until):
            raise ScheduleError("until must be a naive datetime")
        if rule.until < rule.start:
            raise ScheduleError("until is before start")
    try:
        zone = ZoneInfo(rule.tz)
    except Exception:
        raise ScheduleError("invalid time zone") from None
    try:
        times = tuple(rule.times)
    except TypeError:
        raise ScheduleError("times must be a sequence") from None
    for t in times:
        if not isinstance(t, time) or t.utcoffset() is not None or t.tzinfo is not None:
            raise ScheduleError("times must hold naive time objects")
    weekdays = ()
    if rule.freq == "weekly":
        try:
            weekdays = tuple(rule.weekdays)
        except TypeError:
            raise ScheduleError("weekdays must be a sequence") from None
        for w in weekdays:
            if type(w) is not int or not 0 <= w <= 6:
                raise ScheduleError("weekday out of range")
    if rule.freq == "monthly" and rule.month_day is not None:
        if type(rule.month_day) is not int or not 1 <= rule.month_day <= 31:
            raise ScheduleError("month_day out of range")
    return zone, times, weekdays


def _nominals(rule: Rule, times, weekdays) -> Iterator[datetime]:
    start = rule.start
    tod = sorted(set(times)) or [start.time()]
    k = 0
    while True:
        if rule.freq == "daily":
            dates = [start.date() + timedelta(days=k * rule.interval)]
        elif rule.freq == "weekly":
            monday = start.date() - timedelta(days=start.weekday())
            base = monday + timedelta(weeks=k * rule.interval)
            wds = sorted(set(weekdays)) or [start.weekday()]
            dates = [base + timedelta(days=w) for w in wds]
        else:
            idx = start.year * 12 + start.month - 1 + k * rule.interval
            year, month0 = divmod(idx, 12)
            month = month0 + 1
            day = min(rule.month_day or start.day, calendar.monthrange(year, month)[1])
            dates = [date(year, month, day)]
        for d in dates:
            for t in tod:
                nominal = datetime.combine(d, t)
                if nominal < start:
                    continue
                if rule.until is not None and nominal > rule.until:
                    return
                yield nominal
        k += 1


def _resolve(nominal: datetime, zone, second_of_overlap: bool) -> datetime:
    first = nominal.replace(tzinfo=zone)
    back = first.astimezone(_UTC).astimezone(zone)
    if back.replace(tzinfo=None) != nominal:
        return back
    if second_of_overlap:
        later = nominal.replace(tzinfo=zone, fold=1)
        if later.utcoffset() != first.utcoffset():
            return later.astimezone(_UTC).astimezone(zone)
    return back


def _instants(rule, zone, times, weekdays) -> Iterator[tuple[datetime, datetime]]:
    for nominal in _nominals(rule, times, weekdays):
        yield nominal, _resolve(nominal, zone, rule.freq == "monthly")


def _check_aware(value, name):
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ScheduleError(f"{name} must be an aware datetime")


def _collect(rule, start, end, inclusive_end):
    zone, times, weekdays = _check(rule)
    _check_aware(start, "start")
    _check_aware(end, "end")
    lo, hi = start.astimezone(_UTC), end.astimezone(_UTC)
    if lo > hi:
        raise ScheduleError("start is after end")
    cutoff = hi.astimezone(zone).date() + timedelta(days=2)
    found = {}
    for nominal, inst in _instants(rule, zone, times, weekdays):
        if nominal.date() > cutoff:
            break
        u = inst.astimezone(_UTC)
        if u >= lo and (u <= hi if inclusive_end else u < hi):
            found[u] = inst
    return tuple(found[u] for u in sorted(found))


def occurrences(rule: Rule, start: datetime, end: datetime) -> tuple[datetime, ...]:
    return _collect(rule, start, end, False)


def count_between(rule: Rule, start: datetime, end: datetime) -> int:
    return len(_collect(rule, start, end, True))


def next_after(rule: Rule, instant: datetime) -> datetime | None:
    zone, times, weekdays = _check(rule)
    _check_aware(instant, "instant")
    after = instant.astimezone(_UTC)
    best = None
    best_u = None
    for nominal, inst in _instants(rule, zone, times, weekdays):
        if best is not None and nominal.date() > best.astimezone(zone).date() + timedelta(days=2):
            break
        u = inst.astimezone(_UTC)
        if u > after and (best_u is None or u < best_u):
            best, best_u = inst, u
    return best


def describe(rule: Rule) -> str:
    zone, times, weekdays = _check(rule)
    n = rule.interval
    if rule.freq == "daily":
        head = "daily" if n == 1 else f"every {n} days"
    elif rule.freq == "weekly":
        days = ",".join(_DAYS[w] for w in sorted(set(weekdays)) or [rule.start.weekday()])
        head = ("weekly" if n == 1 else f"every {n} weeks") + f" on {days}"
    else:
        day = rule.month_day or rule.start.day
        head = ("monthly" if n == 1 else f"every {n} months") + f" on day {day}"
    tod = sorted(set(times)) or [rule.start.time()]
    text = head + " at " + " and ".join(t.strftime("%H:%M") for t in tod) + f" ({rule.tz})"
    if rule.until is not None:
        text += ", until " + rule.until.strftime("%Y-%m-%d %H:%M")
    return text
