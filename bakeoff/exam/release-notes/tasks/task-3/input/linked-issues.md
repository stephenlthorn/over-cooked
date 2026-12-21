# Linked issues referenced by milestone 7.4 PRs (excerpts, exported 2027-03-04)

## WAY-2210: iOS 15 devices after the 7.4 deployment-target bump
Status: Done
Technicians whose devices are on iOS 15 will not be offered the 7.4 update; the App Store keeps them on Wayfarer Tech 7.3.
7.3 keeps working against the API until Wayfarer 7.6 (planned for June 2027).
iOS 16 requires iPhone 8 or later. Fleet data: about 4% of technician devices are iPhone 7 or 6s and cannot update to iOS 16 at all.
Customer action: update technician devices to iOS 16 or later, and plan to replace iPhone 7 and 6s devices before 7.6.

## WAY-2188: Sunset of v3 job search
Status: Done
GET /api/v3/jobs/search was deprecated in the 7.0 release notes with a sunset date of 2027-03-01.
Integrators must move to GET /api/v4/jobs?query=<text>.
The v4 response is paginated with a `next_cursor` value instead of the v3 `page` number.
After 7.4, calls to /api/v3/jobs/search return 410 Gone.

## WAY-2240: Auto-close stale jobs - customer impact
Status: Done
Auto-close runs nightly, starting the first night after 7.4 is deployed.
Customers with long-running jobs (for example, multi-month maintenance contracts) should turn the setting off or raise N in Settings > Jobs before 7.4 ships.
Auto-closed jobs can be reopened manually, but until they are reopened technicians do not see them in the app.
Integrations that switch on job status should handle the new `closed_stale` value.

## WAY-2262: Customer notes that used HTML formatting
Status: Won't fix in 7.4
Some accounts paste HTML-formatted notes from their CRM (bold text, links). After #5117 these notes show the literal tags, for example `<b>Gate code</b>`, instead of formatted text.
No conversion planned for 7.4. Markdown formatting for notes is planned for 7.6.

## WAY-2270: UK and AU SMS sender change
Status: Done
Affects accounts with a UK or Australian business address that send SMS to end customers.
Messages will show a shared Wayfarer number instead of the branded sender name. Accounts may want to tell their customers to expect texts from a number rather than their business name.

## WAY-2251: Portal payments pilot
Status: In progress
Pilot accounts: Northgate Plumbing, Ember HVAC, Lakeshore Electric, Pinecrest Pest, Summit Roofing, Cedar Valley Pools. GA target 7.5.
