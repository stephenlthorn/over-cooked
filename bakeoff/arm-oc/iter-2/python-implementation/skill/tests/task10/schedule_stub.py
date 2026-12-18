from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, time


class ScheduleError(ValueError):
    pass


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


def occurrences(rule: Rule, start: datetime, end: datetime) -> tuple[datetime, ...]:
    raise NotImplementedError


def count_between(rule: Rule, start: datetime, end: datetime) -> int:
    raise NotImplementedError


def next_after(rule: Rule, instant: datetime) -> datetime | None:
    raise NotImplementedError


def describe(rule: Rule) -> str:
    raise NotImplementedError
