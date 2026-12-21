## Part 1 - Release notes (customer-facing, ready to publish)

# Wayfarer 7.4 - March 9, 2027

## Before you upgrade
- **Jobs with no activity for 30 days are now closed automatically.** A new setting, Settings > Jobs > "Auto-close jobs with no activity after N days", is **on for all accounts, including existing ones, with N = 30**. It runs nightly, starting the night of March 9. Auto-closed jobs get the status `closed_stale`, are left out of open-job reports, and disappear from technicians' job lists in the app until someone reopens them manually. If you have long-running jobs, such as multi-month maintenance contracts, turn the setting off or raise N before the first nightly run. API and webhook users: job `status` can now be `closed_stale`, so make sure your integration handles it.
- **API: GET /api/v3/jobs/search has been removed.** As announced in Wayfarer 7.0, v3 job search reached its sunset date on March 1, 2027. Calls to it now return 410 Gone. Use GET /api/v4/jobs?query=<text> instead. The v4 response is paginated with a `next_cursor` value instead of a `page` number. (API users only.)
- **API: rate limits now apply per token.** The limit is now 600 requests per minute per API token. Before, it was 1,200 requests per minute per account, shared across all of your tokens. If one token serves several integrations, you may get HTTP 429 responses sooner. Create a separate token for each integration to avoid this. (API users only.)
- **UK and Australia: SMS now comes from a Wayfarer number.** For accounts with a UK or Australian business address, SMS to your customers (such as appointment reminders) now shows a shared Wayfarer phone number instead of your business name. You may want to let your customers know to expect texts from a number.
- **Customer notes no longer display HTML formatting.** Notes that contain HTML, for example text pasted from a CRM with bold text or links, now show the tags as plain text (such as `<b>Gate code</b>`) instead of formatted text. This is part of a security fix (see Security below). You may want to tidy up affected notes.
- **Coming up for iOS: Wayfarer Tech will require iOS 16 or later.** The iOS update for Wayfarer Tech 7.4 isn't available yet; we'll let you know when it is. When it arrives, technician devices on iOS 15 won't be offered it and will stay on Wayfarer Tech 7.3, which keeps working until Wayfarer 7.6 (planned for June 2027). iOS 16 needs an iPhone 8 or later. Please update technician devices to iOS 16, and plan to replace any iPhone 7 or 6s devices before 7.6.

## Security
- We fixed an issue in how customer notes were displayed in the dispatch console that could have let someone run unwanted code in a dispatcher's browser. It was found during our scheduled security testing. We checked existing notes and found no evidence it was misused. No action is needed.

## Dispatch console
- **Reassign several jobs at once.** Shift-click to select jobs on the dispatch board, then drag them onto a technician.
- **Bulk appointment reminders.** Select jobs on the schedule view and send appointment reminder SMS to all of their customers at once, up to 1,000 jobs per batch. Large batches send over a few minutes, and the schedule view shows progress.
- **Live tracking link for your customers.** When a technician starts driving to a job, the customer gets an SMS with a link to a live map showing the technician's ETA. Turn it on in Settings > Notifications > "Send tracking link". SMS delivery is available in the US and Canada.
- **Beta: export timesheets to Paylane.** Export approved technician timesheets to Paylane payroll. Contact Support to turn it on for your account.
- "Optimize routes" now assigns a job only to technicians whose skill tags match the job's required skills. Jobs with no required skills are assigned as before.

## Wayfarer Tech app
- **Offline checklists on Android.** Technicians can complete job checklists with no signal; answers sync when the device is back online. (Android, Wayfarer Tech 7.4. Rolling out from March 9, available to everyone by March 13.)

## Fixes
- Fixed double-clicking "Book" on the customer portal booking form creating two identical jobs.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **Auto-close (#5108) and timing** - the notes email goes out on March 9, the same day as the deploy, and auto-close runs that night (WAY-2240). Admins get only hours to turn it off or raise N. WAY-2240 says customers should act "before 7.4 ships". Consider sending this item (and the v3 search removal) as an advance notice before March 9. I wrote "before the first nightly run" rather than a date that has already passed.
- **iOS 7.4 was rejected by App Review; release date unknown.** I left Live Activities (#5131) out of the notes, because no iOS technician has it. I put the iOS 16 requirement (#5104) in "Before you upgrade" as "coming up", because admins need lead time to update devices and replace iPhone 7/6s (about 4% of the fleet, per WAY-2210; I didn't publish that figure). If iOS is approved before March 9, change the iOS line to say it's available, and add: "**Live Activities on iOS.** Technicians see the current job's address and ETA on the lock screen and Dynamic Island while driving. (iOS, Wayfarer Tech 7.4.)" 7.2 had a "Coming to iOS soon" precedent, but that build was already in review; this one isn't.
- **#5117 stored XSS** - security wording is deliberately general: no mention of the portal booking form, the job drawer or script injection. The PR names the pentest firm (Halvard Security); previous notes don't credit anyone, so I left it out. Confirm the firm hasn't asked for credit or a disclosure delay.
- **#5144 Paylane export** - the PM left it to the notes writer. It's behind a flag that Support turns on by request during beta, so customers can get it, and I included it as "Beta: ... Contact Support". Remove the line if you'd rather announce it in 7.5 when it's self-serve.
- **#5102 skill-tag routing** - this changes what "Optimize routes" does for jobs with required skills (they may go unassigned if no tagged technician matches). I treated it as an improvement under Dispatch console, not a breaking change. Move it to "Before you upgrade" if dispatchers rely on the old behavior.
- **#5106 "As announced in Wayfarer 7.0"** - this comes from WAY-2188. I don't have the 7.0 notes to confirm the wording or the March 1 date.
- **Section order** - previous notes put Security last. I moved it up to sit right after "Before you upgrade", because it's tied to the HTML-notes change.

### Left out on purpose
- #5131 - iOS Live Activities: iOS 7.4 is not approved (see above).
- #5113 - Customer portal online payments: pilot only (6 accounts), GA planned for 7.5. Pilot account names are kept out.
- #5115, #5124 - Technician time-off calendar, reverted (Google Calendar sync failed for large accounts; returning in 7.5).
- #5127, #5129 - Bulk SMS reminders, reverted then re-landed in #5133. Described once, as of #5133.
- #5110 - React 19 upgrade, zero visual diffs.
- #5111 - Test fix.
- #5120 - Notification service refactor, no behavior change.
- #5137 - Staff-only admin impersonation audit page.
- #5142 - CI pipeline split.

### Assumptions and gaps
- Date: web/API deploy on March 9, 2027 (checklist). The Android timing (from March 9, everyone by March 13) comes from the checklist's staged rollout.
- One set of notes for everyone, tagged by platform as in 7.2/7.3. There's no iOS section because nothing new reaches iOS in this release.
- Tracking-link SMS is US/Canada only, so the UK/AU sender change mainly affects appointment reminders. I left the tracking link out of the UK/AU example.
- #5122 was a dependency bump, but it changes what end customers see, so it's in "Before you upgrade".
- No migration steps were invented. Every action comes from a PR or linked issue.
