import calendar
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

DAYS = ["MO", "TU", "WE", "TH", "FR", "SA", "SU"]


def _candidates(start, freq, interval, byweekday):
    if freq == "daily":
        k = 0
        while True:
            yield start + timedelta(days=k * interval)
            k += 1
    elif freq == "weekly":
        wanted = {DAYS.index(d) for d in byweekday}
        day = start
        while True:
            weeks = (day.date() - start.date()).days // 7
            if day.weekday() in wanted and weeks % interval == 0:
                yield day
            day += timedelta(days=1)
    elif freq == "monthly":
        k = 0
        while True:
            months = start.month - 1 + k * interval
            year, month = start.year + months // 12, months % 12 + 1
            last = calendar.monthrange(year, month)[1]
            yield start.replace(year=year, month=month, day=min(start.day, last))
            k += 1
    else:
        raise ValueError(f"bad freq {freq}")


def expand(rule, window_start, window_end):
    tz = ZoneInfo(rule["tz"])
    start = datetime.fromisoformat(rule["start"])
    interval = rule.get("interval", 1)
    if interval < 1:
        raise ValueError("interval must be >= 1")
    count = rule.get("count")
    until = rule.get("until")
    if count is not None and until is not None:
        raise ValueError("count and until")
    until_dt = datetime.fromisoformat(until).replace(tzinfo=tz) if until else None
    exdates = {datetime.fromisoformat(x) for x in rule.get("exdates", [])}
    out = []
    n = 0
    for local in _candidates(start, rule["freq"], interval, rule.get("byweekday", [])):
        if local in exdates:
            continue
        aware = local.replace(tzinfo=tz)
        if until_dt is not None and aware > until_dt:
            break
        if count is not None and n >= count:
            break
        n += 1
        if aware >= window_end:
            break
        if aware >= window_start:
            out.append(aware)
    return out
