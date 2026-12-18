# Task 7: room booking calendar

Put everything in one module, `bookings.py` (Python 3.11, standard library only; use `zoneinfo`). `bookings_stub.py` shows the signatures, but it is only a sketch: the module you deliver must define every type itself and must not import anything from the stub. Expose exactly these names:

```python
class BookingError(ValueError): ...
class BookingConflict(BookingError):
    conflicting_ids: tuple[str, ...]

@dataclass(frozen=True)
class Booking:
    id: str
    start: datetime
    end: datetime
    title: str
    attendees: tuple[str, ...]

class RoomCalendar:
    def __init__(self, tz: str, buffer_minutes: int = 0) -> None: ...
    def book(self, start: datetime, end: datetime, title: str | None = "", *,
             booking_id: str | None = None, attendees: Iterable[str] = ()) -> Booking: ...
    def cancel(self, booking_id: str) -> Booking: ...
    def conflicts(self, start: datetime, end: datetime) -> tuple[Booking, ...]: ...
    def free_slots(self, window_start: datetime, window_end: datetime,
                   min_minutes: int = 1) -> list[tuple[datetime, datetime]]: ...
    def busy_blocks(self, day: date, merge_within_minutes: int = 0) -> list[tuple[datetime, datetime]]: ...
```

A `RoomCalendar` holds the bookings of one room. `tz` is an IANA zone name; an unknown name is not wrapped, so whatever `zoneinfo` raises propagates. `buffer_minutes` is the changeover time the room needs between two bookings; it must be an int that is 0 or more, otherwise `BookingError`.

## Time values

Every datetime that goes in must be timezone-aware, in any zone; a naive one (or anything that is not a `datetime`) raises `BookingError`. Every datetime that comes out (in a `Booking`, in a slot, in a block) is aware and expressed in the calendar's own zone, so a booking made with UTC datetimes reports local wall-clock times. Wherever the spec talks about lengths and gaps it means real elapsed time between instants, never the difference of wall-clock readings, which matters on a day when the clocks change.

## Booking

A booking occupies the half-open range `[start, end)`: it includes its start and excludes its end. `book` returns the new `Booking`. Two bookings conflict when the gap between them is shorter than the buffer, where the gap is the later start minus the earlier end (negative when they overlap). So with `buffer_minutes=0` a booking that starts exactly when another ends is fine, and with a 15 minute buffer a gap of exactly 15 minutes is fine while 14 is not. On a conflict `book` raises `BookingConflict`, with `conflicting_ids` listing every booking it clashes with in the order those bookings were first made.

`book` checks things in this order and reports the first problem it finds: naive or non-datetime values; `end` not strictly after `start` (a zero-length booking is an error); a booking longer than 24 hours (exactly 24 hours is allowed); a bad or duplicate id; a bad title or attendee; and last, a conflict. Every one of these except the conflict raises plain `BookingError` (not the subclass). So a booking that both reuses an id and clashes with another raises `BookingError`, and a 25-hour booking that would also clash raises `BookingError`.

Every message of a plain `BookingError` starts with the text `booking: ` and every `BookingConflict` message starts with `booking conflict: `.

Ids: `booking_id` must be a non-empty `str`, used exactly as given (case matters, so `"Room"` and `"room"` are different ids, and nothing is stripped). An id that has ever been used by this calendar counts as a duplicate, even if that booking was cancelled since. When `booking_id` is None the calendar assigns `"b"` followed by the number of the booking, counting successful bookings from 1.

`title` is kept exactly as given, with no stripping; None is stored as `""`; any other non-str raises `BookingError`. `attendees` may be any iterable of str (a generator is fine); the booking stores a tuple with duplicates removed, keeping the first occurrence of each and comparing case-sensitively, so a later change to the caller's list cannot reach the booking. A non-str attendee raises `BookingError`.

## Cancelling and querying

`cancel(booking_id)` removes the booking and returns it; an id that is unknown, or already cancelled, raises `BookingError`. The freed time can be booked again at once.

`conflicts(start, end)` is a query, not a booking, and it treats its range as closed: it returns every booking that overlaps `[start, end]` including bookings that merely touch it, so a booking ending exactly at `start`, or starting exactly at `end`, is reported. It ignores the buffer. `start == end` is a valid point query; `end` before `start` raises `BookingError`. The result is a tuple in the order the bookings were first made (not sorted by time).

`free_slots(window_start, window_end, min_minutes=1)` lists the time in the window in which a new booking could be made. Treat each existing booking as busy from its start minus the buffer until its end plus the buffer (the buffer counts on both sides, and also for bookings that lie outside the window but whose buffer reaches into it). The window itself is half-open, `[window_start, window_end)`, and slots are clipped to it. A slot is kept only if it lasts at least `min_minutes` minutes (exactly `min_minutes` is kept). The result is a list of `(start, end)` tuples in ascending order. `min_minutes` must be an int of at least 1, otherwise `BookingError`; arguments are validated before anything else, and then a window whose end is not after its start simply gives `[]`.

`busy_blocks(day, merge_within_minutes=0)` describes one local calendar day (midnight to the next midnight in the calendar's zone, so on a clock-change day the day is 23 or 25 hours long). Each booking that overlaps the day is clipped to it; a booking that ends exactly at the day's first instant is not part of that day, one that starts exactly then is. The clipped pieces are sorted by start and two neighbouring pieces are merged into one block when the gap between them is at most `merge_within_minutes` (so touching pieces merge even with 0). The result is a list of `(start, end)` tuples.

## Notes

A failed `book` call leaves the calendar exactly as it was, and does not use up a booking number: after a rejected attempt the next automatic id is the one the rejected attempt would have got. None of the methods modifies anything the caller passed in. `Booking` values are immutable.

## Example

```python
ny = ZoneInfo("America/New_York")
def t(h, m=0): return datetime(2024, 5, 6, h, m, tzinfo=ny)

cal = RoomCalendar("America/New_York", buffer_minutes=15)
a = cal.book(t(9), t(10))            # id "b1"
cal.cancel("b1")
b = cal.book(t(9), t(10))            # id "b2", ids are not reused
cal.book(t(10, 15), t(11))           # fine: gap is exactly 15 minutes
cal.free_slots(t(8), t(12))          # [(t(8), t(8, 45)), (t(11, 15), t(12))]
```
