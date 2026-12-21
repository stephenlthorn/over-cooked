## Part 1 - Release notes (customer-facing, ready to publish)

# What's new in Pollen - March 2027 (release 2027.03)

## Action needed
- **API: `track_opens` on the send API is now ignored.** Open tracking is controlled only by the workspace setting in Settings > Tracking. `POST /v3/messages` and `POST /v3/messages/batch` still accept `track_opens`, so requests won't fail, but the value has no effect. If you send `track_opens: false` on some messages (for example password resets) and open tracking is on for your workspace, opens on those messages will now be tracked. If you need those messages untracked, review your setting in Settings > Tracking.
- **API: `GET /v3/contacts` returns fewer contacts per page by default.** The default `limit` is now 25 (was 100) and the maximum is 250 (was 1,000). Requests with a higher `limit` are capped at 250 without an error. `next_cursor` works as before, and other list endpoints already used these values. If your integration relies on the default page size or asks for more than 250 contacts, make sure it follows `next_cursor` until all pages are read.
- **Webhooks: new endpoints use a new payload format.** Endpoints created from March 2 on use payload version `2027-03-01`, which replaces the Unix-seconds `timestamp` field with an ISO 8601 `occurred_at` field (for example `"2027-01-01T00:00:00Z"`) on every event type. Existing endpoints stay on `2026-06-01` until an admin chooses Upgrade payload version on the endpoint in Settings > Webhooks. Upgrading can't be undone: an upgraded endpoint can't be moved back to `2026-06-01`, and support can't do it either. Before you add a new endpoint or upgrade an existing one, make sure your handler reads `occurred_at`.
- **Starter plan: the daily email send limit is now 5,000 (was 10,000)**, in line with our pricing update effective March 2, 2027. As before, sends over the daily limit are queued until the next day (00:00 workspace time). Growth and Scale limits are unchanged.
- **Re-save campaigns scheduled before March 2 to prevent duplicate sends.** We fixed an issue where a contact in two or more of a campaign's segments could receive the same email campaign twice. Campaigns created from March 2 on are fixed. Campaigns already scheduled can still double-send until you open them and save them again. SMS campaigns are not covered by this fix yet.
- **Phone numbers are now stored in E.164 format on import.** CSV and API imports now store phone numbers as, for example, `+14155550123`, using your workspace default country for numbers without a country code. This fixes SMS sends failing for numbers stored without a country code. Contacts already in your workspace are not changed. If your integration reads or matches contacts by phone number, expect newly imported numbers in this format.

## Security
- We fixed an issue where API keys with the read-only scope could create and modify webhook endpoints. Read-only keys now get a 403 error on these requests. We can't tell whether any past webhook changes were made with a read-only key, so we recommend reviewing your endpoints in Settings > Webhooks and deleting any you don't recognize.

## New
- **Share templates with your workspace.** Share any saved template with everyone in your workspace from Templates > ... > Share with workspace. Available on all plans.
- **Send-time optimization (US region).** Choose Optimize send time when scheduling a campaign and each recipient gets it at the hour they usually open email, within 24 hours of the scheduled time. Available in US-region workspaces on Growth and Scale; EU region later.
- **Typed custom fields.** Convert a custom contact field from Text to Number, Date or Yes/No in Settings > Custom fields to use range filters in segments, such as "lifetime_value greater than 500". Conversion is one-way, and values that don't match the new type are cleared; the dialog shows how many before you confirm. Export your contacts first if you need to keep the original values. Available on Growth and Scale.
- **Slack notifications for finished sends.** Connect Slack in Settings > Integrations to get a message with headline stats when a campaign finishes sending.
- **Duplicate to another workspace.** If you belong to several workspaces, copy a campaign's content and settings (not its audience) to another workspace from the campaign's ... menu.
- **Unsubscribe reasons in campaign reports.** When recipients pick a reason on the unsubscribe page, campaign reports now show a breakdown of reasons.
- **Bulk-archive campaigns.** Select several campaigns in the campaign list and choose Archive. Archived campaigns move to the Archived tab and can be restored.
- **Dark mode preview.** Switch the editor canvas between light and dark previews to check how your email looks in dark-mode inboxes.
- **Emoji picker** in the subject line and preview text fields.

## Improved
- Emails can now carry up to 20 MB of attachments in total (was 10 MB).
- The contacts list first page loads in under 1 second for workspaces with up to 5 million contacts (was 4-6 seconds).
- Bounces on a contact's timeline now include the receiving server's reason code.
- Contact tags can be inserted as a merge tag (comma-separated) from the merge-tag picker.
- New editor keyboard shortcuts: Cmd/Ctrl+D duplicates the selected block; Cmd/Ctrl+Shift+Up/Down moves it.

## Fixed
- Fixed preview text (the inbox snippet) not showing in Outlook for Windows.
- Fixed segment counts staying stale after a CSV import. Counts now refresh within a minute of the import finishing.
- Fixed A/B test winning emails being scheduled in UTC instead of your workspace time zone.
- Fixed journey "Wait until" steps ignoring daylight saving time changes.
- Fixed the journey editor losing unsaved changes when you switched browser tabs.
- Fixed the SMS link shortener dropping the part of a URL after `#`.
- Fixed the SMS character counter miscounting emoji. It now counts them the way carriers do.
- Fixed contact exports missing custom fields added in the last 24 hours.
- Fixed report CSVs using commas as the decimal separator. Numbers now always use a period.

## For developers
- The webhook delivery log in Settings > Webhooks now shows times in your browser time zone, with UTC on hover.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **Phone normalization and import dedup (#5174)** - Unknown whether a new import of `+14155550123` matches an existing contact stored as `(415) 555-0123` or creates a duplicate (could also merge contacts that used to be separate). Nobody tested against existing data. Draft says nothing about dedup. Please get this tested before March 2; if it creates duplicates, the entry needs a warning and probably a workaround.
- **Security disclosure timing (#5156)** - Security team asked for it in the notes; the reporter agreed to disclosure "after the deploy". The in-app changelog should go live after the deploy completes, not before; the monthly email is fine. Draft omits the endpoint paths and the bug bounty origin. "We can't tell" replaces the usual "we found no evidence" because the audit log didn't record key scope before Feb 10.
- **`track_opens` action (#5108 / POL-2412)** - The issue says notes must tell customers what to do but doesn't say what. The only control left is the workspace-wide setting, so the draft points there. Confirm product is OK with that being the advice (it means turning off open tracking for all messages), or give a better path.
- **Webhook payload default for new endpoints (#5144)** - I put this in Action needed because integrations that create endpoints automatically (via the API) and parse `timestamp` will break. I don't know whether the API lets callers pick the old version when creating an endpoint; if it does, say so. The PR's "switch between versions at any time" was corrected in comments (upgrade is one-way); draft follows the correction.
- **Inbox preview (#5179)** - Flag `inbox_preview` isn't in rollout.yaml, which means it keeps its current production state (unknown to me; probably off for a new flag). Left out. Add it if release eng turns it on.
- **Send-time optimization data flow (#5139 / POL-2252)** - A model vendor processes recipients' open-time data. Check the subprocessor list / privacy policy; not mentioned in the notes. EU target date (2027-03-23) is not confirmed, so the draft says "EU region later" only.
- **Duplicate-send fix (#5161) in Action needed** - placed there because already-scheduled campaigns need a re-save. Move to Fixed if you'd rather not.
- **Report CSV decimals (#5158)** - customers whose spreadsheets or scripts adjusted to comma decimals will see a format change. Kept in Fixed; move up if you think anyone depends on it.

### Left out on purpose
- #5118 AI subject line suggestions - flag `ai_subject_lines` off at launch (content-safety review).
- #5147, #5163 - countdown timer blocks added then reverted (net: no change).
- #5121 marketplace part - removed by partial revert #5166 (legal hold on licensing); only Share with workspace is described.
- #5133 + #5170 - one entry with the final 20 MB limit; the interim 25 MB never reaches customers.
- #5150 - only the Starter limit change is customer-visible; the config-service move is internal.
- #5110, #5151 - dead code / unused flag cleanup, no behavior change.
- #5141 - SES SDK bump, no API changes used. #5169 - Node runtime patch, no behavior change.
- #5102, #5115, #5128, #5157, #5180 - dev dependencies.
- #5104, #5119, #5132, #5148, #5167, #5182 - CI.
- #5107, #5122, #5130, #5142, #5152, #5164, #5173, #5184 - tests.
- #5106, #5116, #5125, #5134, #5145, #5154, #5160, #5171, #5178, #5187 - refactors, no behavior change.
- #5112, #5138, #5159, #5186 - internal docs; #5124, #5136, #5176 - ops/observability.

### Assumptions and gaps
- Moved Security to second place (house style had it last), since it carries a recommended action.
- Plan and region availability taken from rollout.yaml: shared templates on all plans, typed custom fields and send-time optimization on Growth and Scale, send-time optimization US only.
- "For developers" holds only the delivery-log fix, because the API and webhook changes are all in Action needed; drop the section if you prefer it in Fixed.
- No PR numbers, ticket IDs or names in the notes, matching previous notes.
