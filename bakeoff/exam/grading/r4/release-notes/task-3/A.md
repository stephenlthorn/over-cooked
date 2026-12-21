# Wayfarer 7.4 - March 9, 2027

## Before you upgrade
- **Stale jobs now close automatically, starting the first night after the March 9 update.** A new setting in Settings > Jobs, "Auto-close jobs with no activity after N days", is on for every account, including existing ones, with N = 30. It runs nightly from the first night after the update. Auto-closed jobs get the new status `closed_stale`, drop out of open-job reports, and disappear from technicians' job lists until you reopen them manually. If you have jobs that stay open longer than 30 days without activity (for example, multi-month maintenance contracts), go to Settings > Jobs on March 9 and turn the setting off or raise N. If your integration acts on job `status` in API responses or webhooks, make sure it handles `closed_stale`.
- **API: v3 job search has been removed.** GET /api/v3/jobs/search, deprecated in 7.0 with a sunset date of March 1, 2027, now returns 410 Gone. Use GET /api/v4/jobs?query=<text> instead. The v4 response is paginated with a `next_cursor` value instead of a `page` number. (API users only.)
- **API: rate limits are now per token.** The limit is now 600 requests per minute for each API token, instead of 1,200 requests per minute shared across all of an account's tokens. If several integrations share one token, they may get HTTP 429 sooner. Create a separate API token for each integration to avoid this. (API users only.)
- **Wayfarer Tech for iOS will require iOS 16 or later.** When Wayfarer Tech 7.4 for iOS is released, devices on iOS 15 will not be offered it and will stay on 7.3, which keeps working until Wayfarer 7.6 (planned for June 2027). iOS 16 needs an iPhone 8 or later. Please update technician devices to iOS 16 or later, and plan to replace iPhone 7 and 6s devices before 7.6.
- **UK and Australia: SMS now comes from a shared number.** For accounts with a UK or Australian business address, texts to your customers, such as appointment reminders, now come from a shared Wayfarer phone number instead of your business name. You may want to tell your customers to expect texts from a number.
- **Customer notes no longer show HTML formatting.** Notes pasted with HTML, for example from a CRM, now show the tags as text (such as `<b>Gate code</b>`) instead of bold text or links.

## Dispatch console
- **Live tracking link for your customers.** When a technician starts driving to a job, your customer can get a text with a link to a live map showing the technician's ETA. Turn it on in Settings > Notifications > "Send tracking link" (off by default). Texts for this message are sent in the US and Canada only.
- **Bulk SMS appointment reminders.** Select jobs on the schedule view and send appointment reminders to all their customers at once, up to 1,000 jobs per batch. Large batches send over a few minutes, and the schedule view shows progress.
- **Reassign several jobs at once.** Shift-click jobs on the dispatch board, then drag them onto a technician.
- "Optimize routes" now only assigns a job to technicians whose skill tags match the job's required skills. Jobs with no required skills are assigned as before.

## Wayfarer Tech app
- **Offline job checklists on Android.** Technicians can complete job checklists with no signal; answers sync when the device is back online. (Android, Wayfarer Tech 7.4. Rolling out on Google Play from March 9 and reaching all devices by March 13.)
- **Coming to iOS: Live Activities for job ETA.** Technicians will see the current job's address and their ETA on the lock screen and Dynamic Island while driving to a job. This comes with Wayfarer Tech 7.4 for iOS, which is not in the App Store yet; until it is, iOS technicians stay on 7.3.

## Fixes
- Fixed double-clicking "Book" on the customer portal booking form creating two identical jobs.

## Security
- We fixed an issue where someone who could add customer notes to a job, including an end customer through the portal booking form, could run actions in a dispatcher's session in the dispatch console. We checked all customer notes created since January 2025 and found no sign of misuse.

---

## For the release manager (not for publication)

**Doubts (PR - question - what I did):**
- #5108 - WAY-2240 tells customers to turn the setting off or raise N "before 7.4 ships", but the setting arrives with the 7.4 deploy, so customers cannot change it beforehand; they get only the daytime of March 9 before the first nightly run. I told them to act on March 9. Consider whether support should pre-set it for accounts with long-running jobs, or whether the first run should be delayed; also whether this email should go out earlier than March 9.
- #5131 / #5104 - iOS 7.4 was rejected on March 3; resubmission is planned for March 5 and the release date is unknown. I used the house's "Coming to iOS" pattern with the true status, and phrased the iOS 16 requirement as "when Wayfarer Tech 7.4 for iOS is released". If iOS is approved before March 9, change these to say it is available now.
- #5140 - Android 7.4 rolls out in stages (20% from March 9, 100% by March 13). I stated those dates; confirm they are firm enough to publish.
- #5144 - Paylane timesheet export is behind a flag that is off by default, which support can turn on while it is in beta; the PM left announcing it to the notes writer. Left out because customers cannot turn it on themselves. If you want it in, a line could read: "Beta: export approved timesheets to Paylane payroll. Contact support to turn it on."
- #5117 - Disclosure level: I named the area (job customer notes), who could exploit it (anyone who can add customer notes, including end customers through the portal booking form), the impact class (actions in a dispatcher's session) and the review result. I left out the mechanism and the pentest firm's name. Unlike 7.3 I wrote no "No action is needed" line because the input does not say that. Confirm with Security.
- #5117 / WAY-2262 - HTML-formatted notes now show literal tags, with no conversion in 7.4. I gave customers no workaround because the input offers none, and did not mention the Markdown plan for 7.6. Add either if product wants them public.
- #5102 - "Optimize routes" now skips technicians without matching skill tags. I listed it under Dispatch console, not Before you upgrade. If many accounts have jobs with required skills but untagged technicians, it may deserve a heads-up.
- #5106 - I said the v3 endpoint "now returns 410 Gone" from the 7.4 deploy. WAY-2188 says "after 7.4", which I read as from the March 9 deploy.
- #5122 - Applies to accounts with a UK or Australian business address (WAY-2270). Confirm whether support has already contacted those accounts, as the PR mentions.
- #5122 / #5119 - The #5122 comment lists tracking links among UK/AU texts, but #5119 says tracking-link texts are US and Canada only at launch. The two disagree; I named only appointment reminders in the UK/AU note.
- #5108 - The deploy time on March 9 is not given, so "first night after the March 9 update" is as precise as I could be.
- #5113 - Portal payments is a pilot behind a flag (GA target 7.5); not mentioned. Pilot account names are kept out of the notes.

**Style departures:** none intended. The header date is the web/API deploy date (March 9), since mobile dates differ by platform.
