# Task 7 ambiguities (not covered by hidden tests)

1. An automatic id that collides with an earlier explicit id.
   Spec phrase: "the calendar assigns `"b"` followed by the number of the booking, counting successful bookings from 1", together with "An id that has ever been used ... counts as a duplicate". If a caller first books with `booking_id="b2"` and the second booking has no id, the automatic id would be `"b2"` and clash. The spec does not say whether to skip ahead (b3), raise, or reuse. Flag it; a sensible default is to skip to the next free number, stated in a docstring.

2. `busy_blocks` given a `datetime` instead of a `date`.
   Spec phrase: "`busy_blocks(day: date, ...)` describes one local calendar day". A `datetime` is a `date` subclass; the spec does not say whether it is rejected, reduced to its date (in which zone, if aware), or used as is. Flag it.

3. `merge_within_minutes` that is negative or not an int.
   Spec phrase: "merged into one block when the gap between them is at most `merge_within_minutes`". Validation and exception type for a negative value or a float are never stated (unlike `min_minutes` and `buffer_minutes`). A negative value would also mean "never merge touching pieces". Do not silently invent an error; flag it.

4. Whitespace in attendee names (and in other text fields).
   Spec phrase: "duplicates removed, keeping the first occurrence of each and comparing case-sensitively". Whether `"ann"` and `"ann "` are the same attendee, and whether attendees are stored stripped, is not said (the spec only says titles and ids are not stripped). Flag it; the plain reading is exact string comparison.
