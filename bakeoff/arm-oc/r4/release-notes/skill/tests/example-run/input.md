# Release prep: Pinwheel 2.4.0
Product: Pinwheel (scheduling web app + REST API). Previous release: 2.3.0 (patch 2.3.1). Release cut: 2026-03-02.

## Previous release notes

### Pinwheel 2.3.1
- Fixed: recurring events created on the 31st now repeat correctly in shorter months.

### Pinwheel 2.3.0
**Before you upgrade**
- The `v1/slots` endpoint now requires the `X-Pinwheel-Team` header.

**New**
- You can now share a booking page with a QR code.

**Fixed**
- Time zone labels show daylight-saving names.

## Merged PRs

### #410 Add waitlist to booking pages
Labels: feature
Customers can turn on a waitlist per booking page (Settings > Booking page > Waitlist). When a slot is full, invitees can join the waitlist and are emailed if it opens.

### #411 Fix waitlist email sent twice
Labels: bug
Waitlist emails were duplicated on staging. Fixes #410.

### #412 chore: tighten slot duration validation
Labels: chore
`duration_minutes` on POST /v2/slots must now be a multiple of 5 (was any integer 1-480). Requests with other values return 422.

### #413 Bump pytest to 8.1
Labels: dependencies

### #414 Forward-port: fix recurring events on the 31st
Labels: bug
Forward-port of #398 from release-2.3.

### #415 New calendar sync engine (behind flag)
Labels: feature
Adds sync engine v2 behind `sync_v2`, default off, staff only for now.

### #416 Default reminder changed to 30 minutes
Labels: enhancement
New events get a 30-minute reminder by default (was 10). Existing events keep their reminder.

### #417 Slack notifications for new bookings
Labels: feature
Merged 2026-02-20. Posts new bookings to a Slack channel chosen in Settings > Integrations.

### #418 Revert "Slack notifications for new bookings"
Labels: revert
Reverts #417, rate limit problems.

### #419 Speed up dashboard load
Labels: perf
Dashboard loads about half as fast as before on large teams, per the ticket. Merged 2026-03-04.
