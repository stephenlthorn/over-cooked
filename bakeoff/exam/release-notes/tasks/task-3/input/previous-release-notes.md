# Wayfarer 7.3 - January 26, 2027

## Before you upgrade
- **API: job `scheduled_at` now includes a time zone offset.** Values look like `2027-01-26T09:00:00-05:00` instead of `2027-01-26T09:00:00`. If your integration parses this field, make sure it accepts the offset. (API users only.)

## Dispatch console
- **Recurring jobs.** Create a job that repeats weekly, monthly or on a custom schedule from the job form.
- The dispatch board now shows each technician's current job status color at a glance.

## Wayfarer Tech app
- **Photo markup.** Technicians can draw on job photos before attaching them. (iOS and Android, Wayfarer Tech 7.3.)
- Job checklists load faster on slow connections.

## Fixes
- Fixed job addresses with apartment numbers sometimes opening the wrong location in Maps.
- Fixed reports exporting dates in UTC instead of your account time zone.

## Security
- We fixed an issue where a password reset link stayed valid after it was used. We found no evidence it was misused. No action is needed.

---

# Wayfarer 7.2 - December 8, 2026

## Before you upgrade
- **Wayfarer Tech for Android now requires Android 10 or later.** Devices on Android 9 stay on 7.1 and keep working until 7.5. Please update technician devices.

## Dispatch console
- **Skill tags.** Tag technicians with skills and mark which skills a job needs.

## Wayfarer Tech app
- **Coming to iOS soon: signature capture.** Available now on Android 7.2; the iOS update is in App Store review and will follow in the next few days.

## Fixes
- Fixed duplicate push notifications when a job was reassigned twice quickly.
