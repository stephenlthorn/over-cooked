from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

_UTC = timezone.utc


class BookingError(ValueError):
    pass


class BookingConflict(BookingError):
    def __init__(self, message: str, conflicting_ids: tuple[str, ...] = ()):
        super().__init__(message)
        self.conflicting_ids = conflicting_ids


@dataclass(frozen=True)
class Booking:
    id: str
    start: datetime
    end: datetime
    title: str
    attendees: tuple[str, ...]


def _utc(value, name):
    if not isinstance(value, datetime):
        raise BookingError(f"booking: {name} must be a datetime")
    if value.tzinfo is None or value.utcoffset() is None:
        raise BookingError(f"booking: {name} must be timezone-aware")
    return value.astimezone(_UTC)


class RoomCalendar:
    def __init__(self, tz: str, buffer_minutes: int = 0) -> None:
        if isinstance(buffer_minutes, bool) or not isinstance(buffer_minutes, int) or buffer_minutes < 0:
            raise BookingError("booking: buffer_minutes must be an int >= 0")
        self._zone = ZoneInfo(tz)
        self._buf = timedelta(minutes=buffer_minutes)
        self._items: list[Booking] = []
        self._used: set[str] = set()
        self._made = 0

    def _local(self, instant: datetime) -> datetime:
        return instant.astimezone(self._zone)

    def book(self, start, end, title="", *, booking_id=None, attendees: Iterable[str] = ()):
        s, e = _utc(start, "start"), _utc(end, "end")
        if e <= s:
            raise BookingError("booking: end must be after start")
        if e - s > timedelta(hours=24):
            raise BookingError("booking: longer than 24 hours")
        if booking_id is not None:
            if not isinstance(booking_id, str) or booking_id == "":
                raise BookingError("booking: id must be a non-empty str")
            if booking_id in self._used:
                raise BookingError("booking: duplicate id")
        if title is None:
            title = ""
        if not isinstance(title, str):
            raise BookingError("booking: title must be a str")
        people: list[str] = []
        for who in attendees:
            if not isinstance(who, str):
                raise BookingError("booking: attendee must be a str")
            if who not in people:
                people.append(who)
        clashes = [
            b.id for b in self._items
            if s < b.end.astimezone(_UTC) + self._buf and b.start.astimezone(_UTC) < e + self._buf
        ]
        if clashes:
            raise BookingConflict("booking conflict: " + ", ".join(clashes), tuple(clashes))
        new_id = booking_id
        if new_id is None:
            n = self._made + 1
            new_id = f"b{n}"
            while new_id in self._used:
                n += 1
                new_id = f"b{n}"
        booking = Booking(new_id, self._local(s), self._local(e), title, tuple(people))
        self._items.append(booking)
        self._used.add(new_id)
        self._made += 1
        return booking

    def cancel(self, booking_id):
        if not isinstance(booking_id, str):
            raise BookingError("booking: id must be a str")
        for i, b in enumerate(self._items):
            if b.id == booking_id:
                del self._items[i]
                return b
        raise BookingError("booking: unknown id")

    def conflicts(self, start, end):
        s, e = _utc(start, "start"), _utc(end, "end")
        if e < s:
            raise BookingError("booking: end before start")
        return tuple(
            b for b in self._items
            if b.start.astimezone(_UTC) <= e and s <= b.end.astimezone(_UTC)
        )

    def free_slots(self, window_start, window_end, min_minutes=1):
        ws, we = _utc(window_start, "window_start"), _utc(window_end, "window_end")
        if isinstance(min_minutes, bool) or not isinstance(min_minutes, int) or min_minutes < 1:
            raise BookingError("booking: min_minutes must be an int >= 1")
        if we <= ws:
            return []
        busy = sorted(
            (b.start.astimezone(_UTC) - self._buf, b.end.astimezone(_UTC) + self._buf) for b in self._items
        )
        slots = []
        cursor = ws
        for bs, be in busy:
            if bs >= we:
                break
            if bs > cursor:
                slots.append((cursor, bs))
            cursor = max(cursor, be)
            if cursor >= we:
                break
        if cursor < we:
            slots.append((cursor, we))
        need = timedelta(minutes=min_minutes)
        return [(self._local(a), self._local(b)) for a, b in slots if b - a >= need]

    def busy_blocks(self, day, merge_within_minutes=0):
        d0 = datetime.combine(day, time(0), tzinfo=self._zone).astimezone(_UTC)
        d1 = datetime.combine(day + timedelta(days=1), time(0), tzinfo=self._zone).astimezone(_UTC)
        pieces = []
        for b in self._items:
            a = max(b.start.astimezone(_UTC), d0)
            z = min(b.end.astimezone(_UTC), d1)
            if a < z:
                pieces.append((a, z))
        pieces.sort(key=lambda p: p[0])
        gap = timedelta(minutes=merge_within_minutes)
        merged = []
        for a, z in pieces:
            if merged and a - merged[-1][1] <= gap:
                merged[-1] = (merged[-1][0], max(merged[-1][1], z))
            else:
                merged.append((a, z))
        return [(self._local(a), self._local(z)) for a, z in merged]
