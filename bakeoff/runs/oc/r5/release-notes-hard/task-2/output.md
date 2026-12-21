# What's new in Pollen - March 2027 (release 2027.03)

## Action needed
- **API: `track_opens` on send requests is now ignored.** Open tracking is controlled only by the workspace setting in Settings > Tracking. `POST /v3/messages` and `POST /v3/messages/batch` still accept `track_opens`, so requests won't fail, but if you send `track_opens: false` on some messages (for example password resets) and your workspace setting is on, opens on those messages are now tracked. If those messages must not be tracked, turn off open tracking in Settings > Tracking (this applies to every message).
- **API: `GET /v3/contacts` returns smaller pages.** The default `limit` is now 25 (was 100) and the maximum is 250 (was 1,000). A higher `limit` is lowered to 250 without an error. If your integration reads contacts in one request or asks for more than 250, page through the results with `next_cursor` until there are no more.
- **Webhooks: new endpoints use payload version `2027-03-01`.** In this version every event has `occurred_at`, an ISO 8601 time such as `"2027-01-01T00:00:00Z"`, instead of `timestamp` in Unix seconds. Endpoints created from March 2 get the new version; existing endpoints stay on `2026-06-01` until an admin chooses Upgrade payload version on the endpoint in Settings > Webhooks. The upgrade cannot be undone, by you or by support. Update your webhook handler to read `occurred_at` before you create a new endpoint or upgrade an existing one.
- **Starter plan: the daily email send limit is now 5,000 (was 10,000).** This takes effect March 2, 2027. Sends over the limit are queued until the next day (00:00 workspace time). Growth and Scale limits are unchanged.
- **Security: review your webhook endpoints.** See Security below.

## New
- **Send-time optimization (US region).** Choose "Optimize send time" when scheduling a campaign and each recipient gets it at the hour they usually open email, within 24 hours of the scheduled time. Available in US-region workspaces on Growth and Scale; EU region later.
- **Typed custom fields.** Convert a custom contact field from Text to Number, Date or Yes/No in Settings > Custom fields, then filter segments by range, such as "lifetime_value greater than 500". Conversion is one-way, and values that don't fit the new type are cleared; the dialog shows how many before you confirm. Export your contacts first if you need the raw values. Available on Growth and Scale.
- **Share templates with your workspace.** Share any saved template with everyone in your workspace from Templates > ... > Share with workspace. Available on all plans.
- **Duplicate a campaign to another workspace.** If you belong to several workspaces, copy a campaign's content and settings (not its audience) from the campaign's ... menu.
- **Unsubscribe reasons in campaign reports.** See why recipients unsubscribed when they pick a reason on the unsubscribe page.
- **Slack notifications.** Connect Slack in Settings > Integrations to get a message with headline stats when a campaign finishes sending.
- **Bulk-archive campaigns.** Select several campaigns in the campaign list and choose Archive. Restore them from the Archived tab.

## Improved
- Emails can now carry up to 20 MB of attachments in total (was 10 MB).
- The contacts list loads its first page in under 1 second for workspaces with up to 5 million contacts (was 4-6 seconds).
- Preview the email editor canvas in dark mode to check how your email looks in dark-mode inboxes.
- Emoji picker in the subject line and preview text fields.
- Contact tags can be inserted as a merge tag (comma-separated).
- Bounces on a contact's timeline now show the receiving server's reason code.
- Email editor keyboard shortcuts: Cmd/Ctrl+D duplicates the selected block, Cmd/Ctrl+Shift+Up/Down moves it.
- Phone numbers in new CSV and API imports are stored in international E.164 format (for example `+14155550123`), using your workspace's default country when a number has no country code. Contacts already in your workspace are not changed.

## Fixed
- Fixed contacts in more than one of a campaign's segments receiving an email campaign twice. Campaigns created from March 2 are fixed; a campaign that is already scheduled keeps its old audience until you edit and save it, so open and save any scheduled campaign that targets several segments. SMS campaigns are not covered by this fix yet.
- Fixed preview text not showing in Outlook for Windows.
- Fixed A/B test winning emails being scheduled in UTC instead of your workspace time zone.
- Fixed journey "Wait until" steps ignoring daylight saving time changes.
- Fixed the journey editor losing unsaved changes when you switched browser tabs.
- Fixed segment counts taking up to an hour to update after a CSV import. They now refresh within a minute.
- Fixed contacts exports missing custom fields added in the last 24 hours.
- Fixed report CSVs using comma decimals for every locale. Numbers now always use a period as the decimal separator.
- Fixed the SMS link shortener dropping the part of a URL after `#`.
- Fixed the SMS character counter miscounting emoji. It now counts segments the way carriers do.
- Fixed the webhook delivery log showing times only in UTC. It now uses your browser time zone, with UTC on hover.

## For developers
- API keys with the read-only scope now get a 403 error from the webhook endpoints API when they try to create or change a webhook endpoint. If an integration manages webhooks with a read-only key, give it a key that is allowed to make changes.

## Security
- We fixed an issue where API keys with the read-only scope could create and modify webhook endpoints. Our records before February 10, 2027 don't show which key scope made a webhook change, so we can't tell whether this was used. Review your endpoints in Settings > Webhooks and delete any you don't recognize.

---

## For the release manager (not for publication)

Not sure about these (PR, question, what I did):
- #5179 (Inbox preview): its flag `inbox_preview` is not in rollout.yaml, and the file says unlisted flags keep their current production state. A new flag is presumably off in production, so I left Inbox preview out. If release eng turns it on for March 2, add it under New.
- #5174 (E.164 phone numbers on import): nobody tested whether a new import of an existing contact (stored as typed, e.g. `(415) 555-0123`) still matches the old record. It could create duplicates or merge contacts. I described the format change only. Please get an answer before March 2; if it creates duplicates, it belongs in Action needed with a workaround.
- #5139 (Send-time optimization): EU is off pending a DPA addendum; the target date (2027-03-23) is marked not confirmed, so I wrote "EU region later" with no date. The issue also says a model vendor processes recipients' open-time data. That is a data-processing change; check with legal whether customers (US included) must be told or the privacy notice updated.
- #5127 (Typed custom fields): the PR does not name plans; Growth and Scale comes from rollout.yaml only.
- #5150 (Starter send limit): Finance asked for it to appear; I stated the new limit, the date and the queuing behavior. The input gives no customer communication beyond this (no grandfathering, no upgrade wording), so I added none. It is a price/plan change for paying customers; confirm Starter customers were told separately.
- #5156 (security): I named the area and impact class and left out the API paths and the bug bounty origin. The input does not give the name of the write-capable key scope, so the For developers line says "a key that is allowed to make changes". No CVE was given.
- #5144 (webhook payload): the PR description said admins could switch versions at any time; the 2027-02-17 comment corrects that (one-way). I followed the comment. Also check the docs page matches, as the comment says it was updated.
- #5161 (duplicate sends): fixed for email only; already-scheduled campaigns need a re-save; SMS dedup is still open. I said all three.
- #5158 (report CSV decimals): a fix, but anyone in a comma-decimal locale whose spreadsheets parsed the old CSVs will see a format change. I kept it in Fixed.
- #5133/#5170 (attachments): net change is 10 MB -> 20 MB; the 25 MB step never ships.
- Not mentioned at all: Template marketplace (#5121 partly reverted by #5166, on hold for legal), Countdown timer blocks (#5147 reverted by #5163), AI subject lines (#5118, flag off).
- The January notes' deadline for US toll-free number verification (March 31, 2027) falls within this month; the February notes did not repeat it, so I did not either. Consider a reminder in the email.

Style departures:
- Action needed has five items, and one is a pointer to Security, so the review recommendation is not missed by readers who stop at the top.

