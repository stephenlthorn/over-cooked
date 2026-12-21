### Pinwheel 2.4.0
**Before you upgrade**
- `POST /v2/slots` now rejects a `duration_minutes` that is not a multiple of 5 with a 422 error; round durations to 5-minute steps before sending.
- New events now get a 30-minute reminder by default instead of 10 minutes; existing events keep their reminder.

**New**
- You can now add a waitlist to a booking page (Settings > Booking page > Waitlist); invitees are emailed when a full slot opens.
