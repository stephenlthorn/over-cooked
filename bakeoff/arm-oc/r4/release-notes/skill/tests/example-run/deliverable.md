### Pinwheel 2.4.0

**Before you upgrade**
- `POST /v2/slots` now rejects a `duration_minutes` value that is not a multiple of 5 with a 422 error. Round durations to 5-minute steps before sending.
- New events now get a 30-minute reminder by default instead of 10 minutes. Existing events keep their reminder.

**New**
- You can now add a waitlist to a booking page (Settings > Booking page > Waitlist). When a full slot opens, waitlisted invitees are emailed.

---

## For the release manager (not for publication)

Not sure these belong:
- #419 (dashboard speed): merged 2026-03-04, after the 2026-03-02 cut, so I left it out. Its description says "half as fast", which probably means twice as fast; confirm before it goes into 2.4.1 notes.

Style departures: none. The house has no **Fixed** items this time, so that section is omitted rather than left empty.
