# Comments added to PRs after merge (2027-02-02 to 2027-02-24)
# Exported from GitHub. Comments made during review are not included.

## #5105
- @grace-osei (2027-02-03): Confirmed fixed on staging in Outlook 2021 and Outlook for Microsoft 365.

## #5144 - Webhook payload version 2027-03-01
- @sam-adeyemi (2027-02-17): Correction to the description: switching back is not possible. Once an endpoint is upgraded to `2027-03-01` it can't be moved back to `2026-06-01`, in the UI or the API, and support can't do it either. The "switch between versions at any time" sentence in the description is wrong. New endpoints still start on `2027-03-01`, existing ones still stay on `2026-06-01` until upgraded.
- @owen-castillo (2027-02-17): Thanks. Docs page updated to match.

## #5150 - Move plan limits to the config service
- @tobias-berg (2027-02-18): Finance confirmed the Starter numbers. Growth and Scale unchanged.

## #5156 - Enforce key scope on webhook endpoints API
- @security-team (2027-02-20): Please include this in the customer notes with the review recommendation. Bug bounty reporter has agreed to disclosure after the deploy.

## #5172
- @mei-chen (2027-02-20): Customers have been asking for this one.

## #5174 - Normalize phone numbers to E.164 on import
- @hector-vidal (2027-02-21): Question: import dedup matches on phone number. Existing contacts were stored as typed, e.g. `(415) 555-0123`. After this change a new import of the same person is stored as `+14155550123`. Does that match the old record or create a second contact? I didn't test against existing data, so it could merge contacts that used to be separate or create duplicates.
- @nadia-farouk (2027-02-21): I don't know. We only tested fresh imports. Flagging for whoever writes the release notes.

## #5179 - Inbox preview
- @mei-chen (2027-02-22): Flag `inbox_preview` is ready; release eng will set its launch state.
