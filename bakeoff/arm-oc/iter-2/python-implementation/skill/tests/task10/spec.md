# Task 10: recurring schedules in local time

Put the code in `schedule.py` (Python 3.11, standard library only; use `zoneinfo`). `schedule_stub.py` shows the intended shapes, but your module must be self-contained: define `ScheduleError` and `Rule` in `schedule.py` itself and do not import anything from the stub. Expose exactly these names:

```python
class ScheduleError(ValueError): ...

@dataclass(frozen=True)
class Rule:
    freq: str                          # "daily", "weekly" or "monthly"
    start: datetime                    # naive local wall-clock datetime, the anchor
    tz: str                            # IANA zone name
    interval: int = 1
    weekdays: Sequence[int] = ()       # weekly only; Monday is 0
    month_day: int | None = None       # monthly only; 1 to 31
    times: Sequence[time] = ()         # naive local times of day
    until: datetime | None = None      # naive local, inclusive

def occurrences(rule: Rule, start: datetime, end: datetime) -> tuple[datetime, ...]: ...
def count_between(rule: Rule, start: datetime, end: datetime) -> int: ...
def next_after(rule: Rule, instant: datetime) -> datetime | None: ...
def describe(rule: Rule) -> str: ...
```

A `Rule` describes something that happens at the same local wall-clock time again and again ("every second Tuesday at 09:30 in Paris"). The functions turn it into real instants. `start`, `end` and `instant` below are aware datetimes in any zone; do not confuse them with `Rule.start`, which is naive local time.

## Which local times a rule produces

Call these the nominal times. Each nominal time is a date plus a time of day. The times of day are the entries of `rule.times` (each used exactly as given, seconds and microseconds included), or, when `times` is empty, the time of day of `Rule.start`. When `times` is given it replaces that time of day completely; `Rule.start` then only anchors the dates and filters. Order within `times` and repeated entries do not matter.

Dates come in periods counted from `Rule.start`, period k = 0, 1, 2, ... For `daily`, period k is the single date `start.date() + k * interval` days. For `weekly`, period k is the week that lies `k * interval` weeks after the week containing `Rule.start`, and the dates in it are the weekdays listed in `weekdays` (when `weekdays` is empty, just the weekday of `Rule.start`); weeks run from Monday to Sunday. For `monthly`, period k is the month `k * interval` months after the month of `Rule.start`, and the date in it is `month_day` (when `month_day` is None, the day of month of `Rule.start`) clamped to the length of that month; the clamping is done afresh for every month from the rule's day, so a rule on the 31st is on the 29th of February 2024 and then on the 31st of March again.

Any nominal time earlier than `Rule.start` is dropped, whichever period it falls in. Any nominal time later than `until` is dropped and ends the rule; `until` itself is included. This comparison is made on the nominal local times, before any daylight-saving adjustment below. `weekdays` is only read for `weekly` rules and `month_day` only for `monthly` rules; for other frequencies they are ignored completely, even if they hold nonsense.

## From nominal time to instant

A nominal time is read in the zone `rule.tz`. If it exists exactly once on that date it is simply that instant. If the clocks skip it (it falls in a gap) the occurrence moves forward by the length of the gap, so 02:30 on a day when 02:00 jumps to 03:00 becomes 03:30, and 02:10 on a day when 02:00 jumps to 02:30 becomes 02:40. If it happens twice (it falls in an overlap) the first occurrence is used, with one exception: `monthly` rules use the second occurrence. Different nominal times can end up as the same instant after a gap shift; each instant is reported once. Results are sorted by instant, earliest first.

Every returned datetime is aware and expressed in the zone of `rule.tz`, and collections are returned as tuples.

## The functions

`occurrences(rule, start, end)` returns the occurrences that are at or after `start` and strictly before `end`. `count_between(rule, start, end)` counts the occurrences from `start` to `end` with both ends included. `next_after(rule, instant)` returns the first occurrence strictly after `instant`, or `None` if the rule has run out. In `occurrences` and `count_between`, `start == end` is allowed (the first gives an empty tuple); `start` later than `end` is an error. Windows are compared as instants, so the zone `start` and `end` are written in does not matter, and a gap-shifted occurrence counts at its shifted instant.

`describe(rule)` returns a one-line English summary: the frequency part, then `" at "` and the times of day, then `" ("` plus the zone name plus `")"`, then, only if there is an `until`, `", until "` and that datetime as `YYYY-MM-DD HH:MM`. The frequency part is `daily` or `every N days`; `weekly on Mon,Wed` or `every N weeks on Mon,Wed` (weekday names `Mon Tue Wed Thu Fri Sat Sun`, comma-separated without spaces, in Monday-first order); `monthly on day D` or `every N months on day D`. Words like `daily` and `weekly` are used when `interval` is 1. Times are written `HH:MM` (no seconds), in ascending order and joined by `" and "`, as in `weekly on Mon,Wed at 09:00 and 17:30 (Europe/Paris), until 2024-12-31 23:59`. The defaults for an empty `weekdays`, a None `month_day` and an empty `times` are the ones used above.

## Errors

All functions check the rule first, then their other arguments. A bad value raises `ScheduleError`, a `ValueError` subclass whose message always starts with `"schedule: "`. Bad values are: a `freq` that is not one of the three; an `interval` that is not an int of at least 1; a `Rule.start` or `until` that is aware (they must be naive); an `until` earlier than `Rule.start` (equal is fine and yields one occurrence at most); a `tz` that is not a valid zone name, however the failure arises (the `zoneinfo` exception must not escape); any entry of `times` that is not a naive `datetime.time`; for weekly rules a weekday outside 0 to 6; for monthly rules a `month_day` outside 1 to 31; a naive `start`, `end` or `instant`; and `start` later than `end`. A first argument that is not a `Rule` raises `TypeError`. Nothing the caller passes in, including list values inside the rule, may be modified.

## Examples

```python
# monthly, interval 2, start 2024-01-20 09:00 UTC, month_day=5
# first occurrence is 2024-03-05 09:00, then 2024-05-05 09:00
# daily at 02:30 America/New_York: on 2024-03-10 it is reported as 03:30 local (07:30 UTC)
# monthly on the 3rd at 01:30 America/New_York: 2024-11-03 is reported at 06:30 UTC
```
