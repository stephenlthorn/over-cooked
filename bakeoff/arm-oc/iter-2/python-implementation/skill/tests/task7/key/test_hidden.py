import dataclasses
import unittest
import zoneinfo
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from bookings import Booking, BookingConflict, BookingError, RoomCalendar

NYN = "America/New_York"
NY = ZoneInfo(NYN)
UTC = timezone.utc


def t(h, m=0, day=6, month=5):
    return datetime(2024, month, day, h, m, tzinfo=NY)


def cal(buffer=0):
    return RoomCalendar(NYN, buffer)


class Basics(unittest.TestCase):
    def test_book_returns_booking_with_given_fields(self):
        b = cal().book(t(9), t(10), "Standup", attendees=["ann", "bob"])
        self.assertIsInstance(b, Booking)
        self.assertEqual((b.id, b.start, b.end, b.title, b.attendees), ("b1", t(9), t(10), "Standup", ("ann", "bob")))

    def test_outputs_are_aware_and_expressed_in_calendar_zone(self):
        b = cal().book(datetime(2024, 5, 6, 13, tzinfo=UTC), datetime(2024, 5, 6, 14, tzinfo=UTC))
        self.assertEqual(b.start.utcoffset(), timedelta(hours=-4))
        self.assertEqual((b.start.hour, b.end.hour), (9, 10))

    def test_title_kept_exactly_none_becomes_empty_other_types_rejected(self):
        c = cal()
        self.assertEqual(c.book(t(9), t(10), "  Padded  ").title, "  Padded  ")
        self.assertEqual(c.book(t(11), t(12), None).title, "")
        self.assertEqual(c.book(t(13), t(14)).title, "")
        with self.assertRaises(BookingError):
            c.book(t(15), t(16), 5)

    def test_buffer_must_be_non_negative_int(self):
        for bad in (-1, 1.5, "10"):
            with self.assertRaises(BookingError, msg=repr(bad)) as cm:
                RoomCalendar(NYN, bad)
            self.assertTrue(str(cm.exception).startswith("booking: "))
        RoomCalendar(NYN, 0)


class Validation(unittest.TestCase):
    def test_naive_start_or_end_or_non_datetime_rejected(self):
        c = cal()
        with self.assertRaises(BookingError):
            c.book(datetime(2024, 5, 6, 9), t(10))
        with self.assertRaises(BookingError):
            c.book(t(9), datetime(2024, 5, 6, 10))
        with self.assertRaises(BookingError):
            c.book("2024-05-06T09:00", t(10))

    def test_zero_length_and_reversed_bookings_rejected(self):
        c = cal()
        with self.assertRaises(BookingError):
            c.book(t(9), t(9))
        with self.assertRaises(BookingError):
            c.book(t(10), t(9))

    def test_exactly_24_hours_allowed_and_a_minute_more_rejected(self):
        c = cal()
        c.book(t(9), t(9, day=7))
        with self.assertRaises(BookingError):
            c.book(t(9, day=10), t(9, 1, day=11))

    def test_24_hour_limit_uses_real_elapsed_time_across_spring_forward(self):
        c = cal()
        c.book(datetime(2024, 3, 10, 0, 0, tzinfo=NY), datetime(2024, 3, 11, 1, 0, tzinfo=NY))
        with self.assertRaises(BookingError):
            c.book(datetime(2024, 3, 10, 0, 0, tzinfo=NY), datetime(2024, 3, 11, 1, 1, tzinfo=NY))

    def test_24_hour_limit_uses_real_elapsed_time_across_fall_back(self):
        c = cal()
        with self.assertRaises(BookingError):
            c.book(datetime(2024, 11, 3, 0, 0, tzinfo=NY), datetime(2024, 11, 4, 0, 0, tzinfo=NY))
        c.book(datetime(2024, 11, 3, 0, 0, tzinfo=NY), datetime(2024, 11, 3, 23, 0, tzinfo=NY))

    def test_plain_errors_have_booking_prefix(self):
        c = cal()
        c.book(t(9), t(10), booking_id="x")
        attempts = [
            lambda: c.book(datetime(2024, 5, 6, 9), t(10)),
            lambda: c.book(t(12), t(12)),
            lambda: c.book(t(12), t(12, day=8)),
            lambda: c.book(t(12), t(13), booking_id="x"),
            lambda: c.book(t(12), t(13), booking_id=""),
            lambda: c.cancel("nope"),
            lambda: c.conflicts(t(10), t(9)),
            lambda: c.free_slots(t(9), t(10), 0),
        ]
        for attempt in attempts:
            with self.assertRaises(BookingError) as cm:
                attempt()
            self.assertTrue(str(cm.exception).startswith("booking: "), str(cm.exception))
            self.assertNotIsInstance(cm.exception, BookingConflict)


class ConflictRules(unittest.TestCase):
    def test_touching_bookings_are_fine_with_no_buffer(self):
        c = cal()
        c.book(t(9), t(10))
        c.book(t(10), t(11))
        c.book(t(8), t(9))
        self.assertEqual(len(c.conflicts(t(0), t(23))), 3)

    def test_overlap_raises_booking_conflict(self):
        c = cal()
        c.book(t(9), t(10))
        with self.assertRaises(BookingConflict):
            c.book(t(9, 59), t(11))
        with self.assertRaises(BookingConflict):
            c.book(t(8), t(9, 1))
        with self.assertRaises(BookingConflict):
            c.book(t(9, 15), t(9, 45))

    def test_gap_exactly_equal_to_buffer_is_allowed(self):
        c = cal(15)
        c.book(t(9), t(10))
        c.book(t(10, 15), t(11))

    def test_gap_one_minute_short_of_buffer_conflicts(self):
        c = cal(15)
        c.book(t(9), t(10))
        with self.assertRaises(BookingConflict):
            c.book(t(10, 14), t(11))

    def test_buffer_applies_before_an_existing_booking_too(self):
        c = cal(15)
        c.book(t(10), t(11))
        with self.assertRaises(BookingConflict):
            c.book(t(8), t(9, 46))
        c.book(t(8), t(9, 45))

    def test_conflicting_ids_follow_creation_order_not_time_order(self):
        c = cal()
        c.book(t(11), t(12), booking_id="late")
        c.book(t(9), t(10), booking_id="early")
        with self.assertRaises(BookingConflict) as cm:
            c.book(t(9), t(12))
        self.assertEqual(cm.exception.conflicting_ids, ("late", "early"))
        self.assertIsInstance(cm.exception.conflicting_ids, tuple)

    def test_conflict_message_prefix_and_class_hierarchy(self):
        c = cal()
        c.book(t(9), t(10))
        with self.assertRaises(BookingError) as cm:
            c.book(t(9), t(10))
        self.assertIs(type(cm.exception), BookingConflict)
        self.assertTrue(str(cm.exception).startswith("booking conflict: "))
        self.assertIsInstance(cm.exception, ValueError)

    def test_duplicate_id_wins_over_conflict_and_is_plain_error(self):
        c = cal()
        c.book(t(9), t(10), booking_id="x")
        with self.assertRaises(BookingError) as cm:
            c.book(t(9, 30), t(10, 30), booking_id="x")
        self.assertIs(type(cm.exception), BookingError)

    def test_too_long_wins_over_conflict_and_is_plain_error(self):
        c = cal()
        c.book(t(12), t(13))
        with self.assertRaises(BookingError) as cm:
            c.book(t(9), t(10, day=7))
        self.assertIs(type(cm.exception), BookingError)

    def test_failed_book_leaves_calendar_unchanged(self):
        c = cal(15)
        c.book(t(9), t(10))
        before = (c.conflicts(t(0), t(23)), c.free_slots(t(0), t(23)), c.busy_blocks(date(2024, 5, 6)))
        with self.assertRaises(BookingConflict):
            c.book(t(10), t(11), attendees=["a"], booking_id="y")
        after = (c.conflicts(t(0), t(23)), c.free_slots(t(0), t(23)), c.busy_blocks(date(2024, 5, 6)))
        self.assertEqual(before, after)
        c.book(t(10, 15), t(11), booking_id="y")


class Ids(unittest.TestCase):
    def test_auto_ids_count_bookings_from_one(self):
        c = cal()
        self.assertEqual([c.book(t(h), t(h + 1)).id for h in (9, 10, 11)], ["b1", "b2", "b3"])

    def test_auto_ids_are_not_reused_after_cancel(self):
        c = cal()
        c.book(t(9), t(10))
        c.cancel("b1")
        self.assertEqual(c.book(t(9), t(10)).id, "b2")

    def test_rejected_attempt_does_not_use_up_a_number(self):
        c = cal()
        c.book(t(9), t(10))
        with self.assertRaises(BookingConflict):
            c.book(t(9, 30), t(10, 30))
        with self.assertRaises(BookingError):
            c.book(t(12), t(12))
        self.assertEqual(c.book(t(11), t(12)).id, "b2")

    def test_explicit_booking_counts_toward_the_auto_number(self):
        c = cal()
        c.book(t(9), t(10), booking_id="x")
        self.assertEqual(c.book(t(11), t(12)).id, "b2")

    def test_ids_are_case_sensitive_and_not_stripped(self):
        c = cal()
        c.book(t(9), t(10), booking_id="Room")
        c.book(t(10), t(11), booking_id="room")
        self.assertEqual(c.book(t(11), t(12), booking_id=" x ").id, " x ")
        self.assertEqual(c.cancel(" x ").id, " x ")

    def test_empty_or_non_str_id_rejected(self):
        c = cal()
        for bad in ("", 7):
            with self.assertRaises(BookingError, msg=repr(bad)):
                c.book(t(9), t(10), booking_id=bad)

    def test_cancelled_id_still_counts_as_duplicate(self):
        c = cal()
        c.book(t(9), t(10), booking_id="x")
        c.cancel("x")
        with self.assertRaises(BookingError):
            c.book(t(9), t(10), booking_id="x")

    def test_cancel_returns_the_booking_and_second_cancel_fails(self):
        c = cal()
        made = c.book(t(9), t(10))
        self.assertEqual(c.cancel("b1"), made)
        with self.assertRaises(BookingError):
            c.cancel("b1")
        with self.assertRaises(BookingError):
            c.cancel("never")


class Attendees(unittest.TestCase):
    def test_duplicates_removed_keeping_first_case_sensitive(self):
        b = cal().book(t(9), t(10), attendees=["bob", "Ann", "bob", "ann", "Ann"])
        self.assertEqual(b.attendees, ("bob", "Ann", "ann"))

    def test_generator_accepted_and_stored_as_tuple(self):
        b = cal().book(t(9), t(10), attendees=(n for n in ("a", "b")))
        self.assertIsInstance(b.attendees, tuple)
        self.assertEqual(b.attendees, ("a", "b"))

    def test_callers_list_is_not_modified_or_aliased(self):
        people = ["a", "b", "a"]
        b = cal().book(t(9), t(10), attendees=people)
        people.append("c")
        self.assertEqual(b.attendees, ("a", "b"))
        self.assertEqual(people, ["a", "b", "a", "c"])

    def test_non_str_attendee_rejected(self):
        with self.assertRaises(BookingError):
            cal().book(t(9), t(10), attendees=["a", 3])


class ConflictsQuery(unittest.TestCase):
    def test_booking_ending_exactly_at_query_start_is_reported(self):
        c = cal()
        c.book(t(9), t(10))
        self.assertEqual([b.id for b in c.conflicts(t(10), t(11))], ["b1"])

    def test_booking_starting_exactly_at_query_end_is_reported(self):
        c = cal()
        c.book(t(10), t(11))
        self.assertEqual([b.id for b in c.conflicts(t(9), t(10))], ["b1"])

    def test_point_query_inside_at_start_and_at_end(self):
        c = cal()
        c.book(t(9), t(10))
        for moment in (t(9), t(9, 30), t(10)):
            self.assertEqual(len(c.conflicts(moment, moment)), 1)
        self.assertEqual(c.conflicts(t(10, 1), t(10, 1)), ())

    def test_query_ignores_the_buffer(self):
        c = cal(30)
        c.book(t(9), t(10))
        self.assertEqual(c.conflicts(t(10, 20), t(10, 30)), ())

    def test_query_returns_tuple_in_creation_order(self):
        c = cal()
        c.book(t(14), t(15), booking_id="p")
        c.book(t(9), t(10), booking_id="q")
        c.book(t(11), t(12), booking_id="r")
        r = c.conflicts(t(0), t(23))
        self.assertIsInstance(r, tuple)
        self.assertEqual([b.id for b in r], ["p", "q", "r"])

    def test_query_end_before_start_or_naive_rejected(self):
        c = cal()
        with self.assertRaises(BookingError):
            c.conflicts(t(10), t(9))
        with self.assertRaises(BookingError):
            c.conflicts(datetime(2024, 5, 6, 9), t(10))


class FreeSlots(unittest.TestCase):
    def test_spec_example_with_buffer(self):
        c = cal(15)
        c.book(t(9), t(10))
        c.cancel("b1")
        c.book(t(9), t(10))
        c.book(t(10, 15), t(11))
        self.assertEqual(c.free_slots(t(8), t(12)), [(t(8), t(8, 45)), (t(11, 15), t(12))])

    def test_window_is_half_open_booking_at_window_end_does_not_matter(self):
        c = cal()
        c.book(t(10), t(11))
        self.assertEqual(c.free_slots(t(9), t(10)), [(t(9), t(10))])

    def test_buffer_from_booking_before_the_window_reaches_in(self):
        c = cal(15)
        c.book(t(7), t(7, 50))
        self.assertEqual(c.free_slots(t(8), t(9)), [(t(8, 5), t(9))])

    def test_buffer_from_booking_after_the_window_reaches_in(self):
        c = cal(15)
        c.book(t(9, 10), t(10))
        self.assertEqual(c.free_slots(t(8), t(9)), [(t(8), t(8, 55))])

    def test_gap_between_bookings_too_small_for_two_buffers_is_not_free(self):
        c = cal(15)
        c.book(t(9), t(10))
        c.book(t(10, 20), t(11))
        self.assertEqual(c.free_slots(t(9), t(12)), [(t(11, 15), t(12))])

    def test_min_minutes_is_inclusive(self):
        c = cal()
        c.book(t(9), t(10))
        c.book(t(10, 30), t(11))
        self.assertEqual(c.free_slots(t(9), t(11), 30), [(t(10), t(10, 30))])
        self.assertEqual(c.free_slots(t(9), t(11), 31), [])

    def test_fully_busy_window_gives_empty_list(self):
        c = cal()
        c.book(t(9), t(10))
        self.assertEqual(c.free_slots(t(9), t(10)), [])
        self.assertEqual(c.free_slots(t(9, 15), t(9, 45)), [])

    def test_reversed_or_empty_window_gives_empty_list_not_error(self):
        c = cal()
        self.assertEqual(c.free_slots(t(10), t(10)), [])
        self.assertEqual(c.free_slots(t(11), t(9)), [])

    def test_bad_min_minutes_rejected_even_for_an_empty_window(self):
        for bad in (0, -5, 1.5):
            with self.assertRaises(BookingError, msg=repr(bad)):
                cal().free_slots(t(11), t(9), bad)

    def test_utc_window_gives_local_list_of_tuples(self):
        c = cal()
        c.book(t(9), t(10))
        slots = c.free_slots(datetime(2024, 5, 6, 12, tzinfo=UTC), datetime(2024, 5, 6, 16, tzinfo=UTC))
        self.assertIsInstance(slots, list)
        self.assertEqual(slots, [(t(8), t(9)), (t(10), t(12))])
        for pair in slots:
            self.assertIsInstance(pair, tuple)
            self.assertEqual(pair[0].utcoffset(), timedelta(hours=-4))

class BusyBlocks(unittest.TestCase):
    DAY = date(2024, 5, 6)

    def test_booking_spanning_midnight_is_clipped_on_each_day(self):
        c = cal()
        c.book(t(22), t(2, day=7))
        self.assertEqual(c.busy_blocks(self.DAY), [(t(22), t(0, day=7))])
        self.assertEqual(c.busy_blocks(date(2024, 5, 7)), [(t(0, day=7), t(2, day=7))])

    def test_booking_ending_exactly_at_midnight_is_not_in_next_day(self):
        c = cal()
        c.book(t(23), t(0, day=7))
        self.assertEqual(c.busy_blocks(date(2024, 5, 7)), [])
        self.assertEqual(c.busy_blocks(self.DAY), [(t(23), t(0, day=7))])

    def test_booking_starting_exactly_at_midnight_is_in_that_day_only(self):
        c = cal()
        c.book(t(0, day=7), t(1, day=7))
        self.assertEqual(c.busy_blocks(self.DAY), [])
        self.assertEqual(c.busy_blocks(date(2024, 5, 7)), [(t(0, day=7), t(1, day=7))])

    def test_touching_bookings_merge_even_with_zero_threshold(self):
        c = cal()
        c.book(t(9), t(10))
        c.book(t(10), t(11))
        self.assertEqual(c.busy_blocks(self.DAY), [(t(9), t(11))])

    def test_merge_threshold_is_inclusive(self):
        c = cal()
        c.book(t(9), t(10))
        c.book(t(10, 30), t(11))
        self.assertEqual(c.busy_blocks(self.DAY, 30), [(t(9), t(11))])
        self.assertEqual(c.busy_blocks(self.DAY, 29), [(t(9), t(10)), (t(10, 30), t(11))])

    def test_blocks_sorted_by_start_not_creation_order(self):
        c = cal()
        c.book(t(14), t(15))
        c.book(t(9), t(10))
        self.assertEqual(c.busy_blocks(self.DAY), [(t(9), t(10)), (t(14), t(15))])

    def test_buffer_does_not_widen_blocks(self):
        c = cal(15)
        c.book(t(9), t(10))
        self.assertEqual(c.busy_blocks(self.DAY), [(t(9), t(10))])

    def test_day_is_the_local_day_not_the_utc_day(self):
        c = cal()
        c.book(datetime(2024, 5, 7, 2, tzinfo=UTC), datetime(2024, 5, 7, 3, tzinfo=UTC))
        self.assertEqual(c.busy_blocks(self.DAY), [(t(22), t(23))])
        self.assertEqual(c.busy_blocks(date(2024, 5, 7)), [])

    def test_spring_forward_day_is_23_hours_and_bounded_by_local_midnights(self):
        c = cal()
        start = datetime(2024, 3, 10, 0, 0, tzinfo=NY)
        end = datetime(2024, 3, 11, 0, 0, tzinfo=NY)
        c.book(start, end)
        blocks = c.busy_blocks(date(2024, 3, 10))
        self.assertEqual(len(blocks), 1)
        a, z = blocks[0]
        self.assertEqual((a.astimezone(UTC), z.astimezone(UTC)), (start.astimezone(UTC), end.astimezone(UTC)))
        self.assertEqual(z.astimezone(UTC) - a.astimezone(UTC), timedelta(hours=23))
        self.assertEqual(c.busy_blocks(date(2024, 3, 9)), [])
        self.assertEqual(c.busy_blocks(date(2024, 3, 11)), [])

    def test_booking_across_the_clock_change_is_clipped_to_the_local_day(self):
        c = cal()
        c.book(datetime(2024, 3, 9, 22, 0, tzinfo=NY), datetime(2024, 3, 10, 3, 0, tzinfo=NY))
        blocks = c.busy_blocks(date(2024, 3, 10))
        self.assertEqual(len(blocks), 1)
        a, z = blocks[0]
        self.assertEqual((a.hour, a.utcoffset()), (0, timedelta(hours=-5)))
        self.assertEqual((z.hour, z.utcoffset()), (3, timedelta(hours=-4)))

    def test_fall_back_day_is_25_hours_long_and_keeps_both_offsets(self):
        c = cal()
        c.book(datetime(2024, 11, 3, 0, 0, tzinfo=NY), datetime(2024, 11, 3, 23, 0, tzinfo=NY))
        a, z = c.busy_blocks(date(2024, 11, 3))[0]
        self.assertEqual((a.hour, a.utcoffset()), (0, timedelta(hours=-4)))
        self.assertEqual((z.hour, z.utcoffset()), (23, timedelta(hours=-5)))
        self.assertEqual(z.astimezone(UTC) - a.astimezone(UTC), timedelta(hours=24))

    def test_merging_gap_is_real_elapsed_time_on_fall_back_day(self):
        c = cal()
        c.book(datetime(2024, 11, 3, 0, 0, tzinfo=NY), datetime(2024, 11, 3, 1, 0, tzinfo=NY))
        c.book(datetime(2024, 11, 3, 1, 0, tzinfo=NY, fold=1), datetime(2024, 11, 3, 2, 0, tzinfo=NY))
        self.assertEqual(len(c.busy_blocks(date(2024, 11, 3), 59)), 2)
        self.assertEqual(len(c.busy_blocks(date(2024, 11, 3), 60)), 1)


if __name__ == "__main__":
    unittest.main()
