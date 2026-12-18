from collections.abc import Iterable
from datetime import date, datetime


class RoomCalendar:
    def __init__(self, tz: str, buffer_minutes: int = 0) -> None:
        raise NotImplementedError

    def book(self, start: datetime, end: datetime, title: str | None = "", *,
             booking_id: str | None = None, attendees: Iterable[str] = ()):
        raise NotImplementedError

    def cancel(self, booking_id: str):
        raise NotImplementedError

    def conflicts(self, start: datetime, end: datetime) -> tuple:
        raise NotImplementedError

    def free_slots(self, window_start: datetime, window_end: datetime,
                   min_minutes: int = 1) -> list[tuple[datetime, datetime]]:
        raise NotImplementedError

    def busy_blocks(self, day: date, merge_within_minutes: int = 0) -> list[tuple[datetime, datetime]]:
        raise NotImplementedError
