# Merged pull requests - cobaltridge/wayfarer monorepo, milestone 7.4
# Covers web dispatch console, public API, and the Wayfarer Tech mobile apps (iOS + Android).
# Exported 2027-03-04. 24 PRs. Linked issue details are in linked-issues.md.

### PR #5102: Route optimization: consider technician skill tags
Author: @delphine-moreau
Labels: feature, dispatch, routing
Merged: 2027-02-08
Linked issues: WAY-2150
Description:
"Optimize routes" on the dispatch board now only assigns a job to technicians whose skill tags match the job's required skills.
Jobs with no required skills behave as before.

### PR #5104: Bump iOS deployment target
Author: @kwame-asante
Labels: mobile, ios, build
Merged: 2027-02-09
Linked issues: WAY-2210
Description:
Raises the minimum iOS version for Wayfarer Tech from 15.0 to 16.0. Needed for the Live Activities API used in #5131.
See WAY-2210 for what happens to devices on iOS 15.

### PR #5106: Consolidate search handlers
Author: @ravi-menon
Labels: api, cleanup
Merged: 2027-02-10
Linked issues: WAY-2188
Description:
Merges the two job search code paths into the v4 jobs list endpoint and deletes the v3 handler.
Removes GET /api/v3/jobs/search. See WAY-2188.

### PR #5108: Add job hygiene setting
Author: @delphine-moreau
Labels: feature, jobs, settings
Merged: 2027-02-11
Linked issues: WAY-2240
Description:
New setting under Settings > Jobs: "Auto-close jobs with no activity after N days".
Default for all accounts, including existing ones: ON, N = 30.
Auto-closed jobs get the new status `closed_stale` and are excluded from open-job reports and from the technician app's job list.
Also exposed in the API: `status` can now be `closed_stale` on job objects and webhooks.

### PR #5110: Upgrade dispatch console to React 19
Author: @lena-fischer
Labels: dependencies, frontend
Merged: 2027-02-12
Linked issues: none
Description:
Framework upgrade. No user-facing changes expected; visual regression suite passed with zero diffs.

### PR #5111: Fix flaky e2e test for dispatch board drag
Author: @lena-fischer
Labels: test
Merged: 2027-02-12
Linked issues: none
Description:
Adds an explicit wait for the drop animation.

### PR #5113: Customer portal: online payments
Author: @sofia-reyes
Labels: feature, portal, payments
Merged: 2027-02-15
Linked issues: WAY-2251
Description:
End customers can pay their invoice from the customer portal by card.
Gated by the account-level flag `portal_payments`, which is enabled only for the 6 pilot accounts in WAY-2251. General availability planned for 7.5.

### PR #5115: Technician time-off calendar
Author: @kwame-asante
Labels: feature, scheduling
Merged: 2027-02-16
Linked issues: WAY-2199
Description:
Technicians can request time off in the app; approved time off blocks scheduling on the dispatch board and syncs to Google Calendar.

### PR #5117: Sanitize HTML in customer notes
Author: @ravi-menon
Labels: security, dispatch
Merged: 2027-02-17
Linked issues: WAY-SEC-12, WAY-2262
Description:
Fixes stored XSS (WAY-SEC-12): HTML in a job's customer notes was rendered unescaped in the dispatch console's job drawer.
Someone able to write customer notes (a user with job-edit permission, or an end customer through the portal booking form) could insert script that ran in a dispatcher's browser session.
Found by Halvard Security during our scheduled penetration test. We scanned all customer notes created since 2025-01-01 for script content and found none apart from the pentest's own test payloads.
Notes are now escaped when displayed. Side effect: see WAY-2262.

### PR #5119: Live job tracking link for end customers
Author: @sofia-reyes
Labels: feature, notifications
Merged: 2027-02-18
Linked issues: WAY-2160
Description:
When a technician starts driving to a job, the end customer gets an SMS with a link to a live map showing the technician's ETA.
Turn on in Settings > Notifications > "Send tracking link". Off by default. SMS delivery for this message is US and Canada only at launch.

### PR #5120: Refactor notification service
Author: @ravi-menon
Labels: refactor, notifications
Merged: 2027-02-18
Linked issues: none
Description:
Splits NotificationService into channel-specific senders. No behavior change.

### PR #5122: Bump twilio-node from 4.23.0 to 5.1.0
Author: @depbot
Labels: dependencies, notifications
Merged: 2027-02-19
Linked issues: WAY-2270
Description:
Required because the messaging provider is retiring the API version we used for alphanumeric sender IDs.
Comment from @sofia-reyes: Side effect for UK and Australia accounts: SMS to end customers (appointment reminders, tracking links) will now come from a shared Wayfarer phone number instead of the account's branded sender name.
See WAY-2270 for what support is telling affected accounts.

### PR #5124: Revert "Technician time-off calendar"
Author: @kwame-asante
Labels: revert
Merged: 2027-02-22
Linked issues: WAY-2199
Description:
Reverts #5115. Google Calendar sync failed for accounts with more than 500 technicians. Returning in 7.5.

### PR #5126: Dispatch board: drag to reassign multiple jobs
Author: @lena-fischer
Labels: feature, dispatch
Merged: 2027-02-22
Linked issues: WAY-2177
Description:
Shift-click to select several jobs on the dispatch board, then drag them onto a technician to reassign them all at once.

### PR #5127: Bulk SMS appointment reminders
Author: @sofia-reyes
Labels: feature, notifications
Merged: 2027-02-23
Linked issues: WAY-2182
Description:
Select jobs on the schedule view and send appointment reminder SMS to all their end customers at once.

### PR #5129: Revert "Bulk SMS appointment reminders"
Author: @sofia-reyes
Labels: revert
Merged: 2027-02-24
Linked issues: WAY-2182
Description:
Reverts #5127. Sending to more than 200 jobs at once hit the provider's rate limit and silently dropped messages.

### PR #5131: Live Activities for job ETA on iOS
Author: @kwame-asante
Labels: feature, mobile, ios
Merged: 2027-02-24
Linked issues: WAY-2205
Description:
Technicians on iOS see the current job's address and their ETA on the lock screen and Dynamic Island while driving to a job.
Ships in Wayfarer Tech for iOS 7.4.0.

### PR #5133: Reland bulk SMS reminders with rate limiting
Author: @sofia-reyes
Labels: feature, notifications
Merged: 2027-02-26
Linked issues: WAY-2182
Description:
Re-lands #5127 with queued sending that respects the provider rate limit, which caused the revert in #5129.
Large batches now send over a few minutes instead of instantly; the schedule view shows progress. Up to 1,000 jobs per batch.

### PR #5135: Rate limiter refactor
Author: @ravi-menon
Labels: api, refactor
Merged: 2027-02-26
Linked issues: WAY-2215
Description:
Moves rate limiting from the API gateway into the app so limits can be applied per API token.
Limits are now 600 requests per minute per token. Before, it was 1,200 requests per minute per account, shared across all of the account's tokens.
Accounts that use one token for several integrations may get HTTP 429 sooner. Creating a separate token per integration avoids this.

### PR #5137: Internal admin: impersonation audit page
Author: @lena-fischer
Labels: internal-tools, admin
Merged: 2027-02-27
Linked issues: none
Description:
Adds a page in the Cobalt Ridge staff admin listing every support impersonation session. Staff-only; not visible to customers.

### PR #5139: Fix duplicate jobs when booking form is double-submitted
Author: @sofia-reyes
Labels: bug, portal
Merged: 2027-03-01
Linked issues: WAY-2231
Description:
Double-clicking "Book" on the customer portal booking form created two identical jobs. The button now disables after the first click and the server rejects duplicates within 10 seconds.

### PR #5140: Android: offline mode for job checklists
Author: @kwame-asante
Labels: feature, mobile, android
Merged: 2027-03-01
Linked issues: WAY-2140
Description:
Technicians on Android can complete job checklists with no signal; answers sync when the device is back online.
Ships in Wayfarer Tech for Android 7.4.0.

### PR #5142: CI: split mobile build pipeline
Author: @kwame-asante
Labels: ci, mobile
Merged: 2027-03-02
Linked issues: none
Description:
Separate pipelines for iOS and Android builds.

### PR #5144: Export timesheets to Paylane
Author: @delphine-moreau
Labels: feature, integrations, timesheets
Merged: 2027-03-02
Linked issues: WAY-2255
Description:
Export approved technician timesheets to Paylane payroll.
Behind the account flag `timesheet_export_paylane`, off by default. Support can turn it on for an account on request while it is in beta.
Comment from @mateo-ruiz (PM): Not sure if we should announce this in 7.4 or wait for 7.5 when it is self-serve. Leaving it to whoever writes the notes.
