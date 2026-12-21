Here are the 2027.03 notes, in the same format as the February and January ones. I've described each feature the way it will actually be on March 2, using rollout.yaml, the later partial and full reverts, and the post-merge corrections, rather than the original PR descriptions. A few items need your decision before this goes out. They're listed after the notes.

---

# What's new in Pollen - March 2027 (release 2027.03)

## Action needed

- **Open tracking is now controlled only by your workspace setting.** The `track_opens` field on `POST /v3/messages` and `POST /v3/messages/batch` is still accepted, so requests won't fail, but Pollen now ignores it. If your integration sends `track_opens: false` on some messages, such as password resets or other transactional email, those opens will be tracked if open tracking is on in Settings > Tracking. If you don't want opens tracked on any messages, turn off open tracking in Settings > Tracking. That setting applies to the whole workspace. There is no longer a per-message override.

- **Starter plan: the daily email send limit drops from 10,000 to 5,000 on March 2.** This is part of the Starter pricing update. As before, sends over the daily limit are queued until 00:00 in your workspace time zone the next day. The contact limit (2,500) is unchanged, and Growth and Scale limits are unchanged. If you regularly send more than 5,000 emails a day on Starter, spread your sends out or move to Growth.

- **API: `GET /v3/contacts` now returns at most 250 contacts per page.** The default `limit` changes from 100 to 25, and the maximum from 1,000 to 250. Pollen clamps a higher `limit` to 250 without returning an error. If your integration requests more than 250 at a time, or relies on the default of 100, make sure it follows `next_cursor` until it runs out. Otherwise you'll silently get fewer contacts. All other list endpoints already worked this way.

- **Webhooks: new endpoints use a new payload format, and upgrading an existing endpoint can't be undone.** Webhook payload version `2027-03-01` replaces the Unix-seconds `timestamp` field with an ISO 8601 `occurred_at` field on every event type:
  ```diff
  -  "timestamp": 1767225600,
  +  "occurred_at": "2027-01-01T00:00:00Z",
  ```
  - **Existing endpoints** stay on `2026-06-01`, and nothing changes until an admin chooses Upgrade payload version on the endpoint in Settings > Webhooks.
  - **Endpoints created from March 2 on**, in the app or through the API, start on `2027-03-01`. If your integration creates new endpoints and reads `timestamp`, update it to read `occurred_at` before March 2.
  - **Upgrading is permanent.** Once an endpoint is on `2027-03-01`, nobody can move it back to `2026-06-01`, including in the app, the API or Pollen support. Update and test your receiver before you upgrade an endpoint.

- **Scheduled campaigns: re-save them to get the duplicate-send fix.** We fixed contacts receiving the same campaign twice when they were in more than one of the campaign's segments (see Fixed). Campaigns created from March 2 on get the fix automatically. **Campaigns already scheduled before March 2 can still double-send** until you open them and save them again. Any save picks up the fix. If a scheduled campaign targets more than one segment, open and save it.

- **Review your webhook endpoints.** See Security below.

## New

- **Send-time optimization (Growth and Scale, US region).** A new scheduling option, Optimize send time, delivers the campaign to each recipient at the hour they usually open email, within 24 hours of your scheduled time. This is available in US-region workspaces on Growth and Scale. It isn't available in EU-region workspaces yet. We'll announce when it is.
- **Share templates with your workspace.** Share any saved template with everyone in your workspace from Templates > ... > Share with workspace. Available on all plans.
- **Typed custom fields.** In Settings > Custom fields, you can convert a custom contact field from Text to Number, Date or Yes/No. This lets you filter segments by range, for example "lifetime_value greater than 500". Available on all plans. **Conversion is one-way.** You can't change a converted field back to Text, and values that don't match the new type are cleared. The dialog shows how many values will be cleared before you confirm. If you need the original values, export your contacts first.
- **Slack notifications for finished sends.** Connect Slack in Settings > Integrations to get a message with headline stats when a campaign finishes sending.
- **Duplicate a campaign to another workspace.** If you belong to more than one workspace, copy a campaign's content and settings (not its audience) from the campaign's ... menu.
- **Unsubscribe reasons in campaign reports.** When recipients pick a reason on the unsubscribe page, the campaign report now shows a breakdown.
- **Bulk-archive campaigns.** Select several campaigns in the campaign list and choose Archive. Archived campaigns move to the Archived tab, and you can restore them from there.
- **Dark mode preview.** Switch the editor canvas between light and dark to check how your email looks in dark-mode inboxes.
- **Emoji picker** in the subject line and preview text fields.

## Improved

- **Bigger attachments:** the total attachment size per email goes from 10 MB to 20 MB.
- The contacts list now loads its first page in under a second for workspaces with up to 5 million contacts (was 4-6 seconds).
- Phone numbers imported by CSV or the API are now stored in international (E.164) format, for example `+14155550123`. Numbers without a country code use your workspace's default country. This fixes SMS sends failing for numbers saved without a country code.
- Bounces on a contact's timeline now show the receiving server's reason code.
- You can insert `contact.tags` as a merge tag. Tags are inserted as a comma-separated list.
- Editor keyboard shortcuts: Cmd/Ctrl+D duplicates the selected block, and Cmd/Ctrl+Shift+Up/Down moves it.

## Fixed

- Fixed contacts receiving the same campaign twice when they were in more than one of the campaign's segments. Already-scheduled campaigns need to be saved again to get the fix (see Action needed).
- Fixed preview text (the inbox snippet) not showing in Outlook for Windows.
- Fixed A/B test winner emails being sent on UTC time instead of your workspace time zone.
- Fixed journey "Wait until" steps ignoring daylight saving time changes.
- Fixed the journey editor losing unsaved changes when you switched browser tabs.
- Fixed segment counts staying out of date after a CSV import. They now update within a minute of the import finishing.
- Fixed contact exports missing custom fields added in the last 24 hours.
- Fixed the SMS link shortener dropping the part of a URL after `#`.
- Fixed the SMS character counter miscounting emoji. It now counts them the way carriers do.
- Fixed report CSV exports using a comma as the decimal separator in some locales. Numbers now always use a period (for example `0.42`). If you open these files in a spreadsheet set to a comma-decimal locale, or have scripts that expect commas, check that they read the numbers correctly.

## For developers

- **Breaking changes in this release:** the `track_opens` field is ignored, `/v3/contacts` pagination changed, new webhook endpoints default to payload version `2027-03-01`, and read-only API keys can no longer change webhooks. Details are in Action needed and Security.
- **Phone number format on import.** Contacts imported through the API or CSV store phone numbers in E.164 format (`+14155550123`), not the format they were submitted in. If your integration compares phone numbers as strings, compare them in E.164.
- The webhook delivery log in Settings > Webhooks now shows times in your browser time zone, with UTC on hover.

## Security

- **Read-only API keys could create and change webhook endpoints.** API keys with the read-only scope could create and modify webhook endpoints through `POST /v3/webhooks` and `PATCH /v3/webhooks/{id}`. A webhook endpoint receives your workspace's event data, so a read-only key could have been used to send that data somewhere else. This was reported through our bug bounty program, and it's fixed: these requests now return `403`. Before February 10, 2027, our audit log didn't record which key scope made a webhook change, so **we can't tell whether any past changes were made with a read-only key.** Review your endpoints in Settings > Webhooks and delete any you don't recognize. If an integration was using a read-only key to manage webhooks, give it a key with write access.

---

**Things to decide or check before this goes out:**

1. **Phone normalization and duplicate contacts (#5174). This is unresolved, and I'd settle it before publishing.** Import dedup matches on phone number. Existing contacts are stored as typed, for example `(415) 555-0123`. Hector asked whether a new import of the same person (now stored as `+14155550123`) matches the old record or creates a duplicate, and whether existing contacts get re-normalized. Nadia replied that only fresh imports were tested. The notes describe the format change and say nothing about dedup either way. If imports do create duplicates, or merge contacts that were separate, this belongs in Action needed with guidance. Please get engineering to test it against existing data.
2. **Inbox preview (#5179) is left out.** Mei said release eng would set the launch state for flag `inbox_preview`, but it's not in rollout.yaml, and that file says unlisted flags "keep their current production state". For a new flag, that most likely means off. If it's launching, tell me and I'll add it to New.
3. **Left out because it isn't shipping:** AI subject line suggestions (flag off, waiting on content-safety review), the template marketplace (removed in #5166 pending legal review, so I only describe Share with workspace), and countdown timer blocks (reverted in #5163).
4. **Send-time optimization in the EU.** rollout.yaml gives a March 23 target but says it isn't confirmed, so I wrote "not available yet" with no date. Add the date if it gets confirmed.
5. **Webhook versions.** I followed Sam's Feb 17 correction (upgrading is permanent) rather than the original "switch at any time" PR text. I also called out that endpoints created through the API get the new format, which could break integrations that create endpoints on the fly. That's my inference from "endpoints created after this deploys use 2027-03-01". Please check it with Sam.
6. **Attachment limit** is 20 MB, the final value after #5170. #5133's 25 MB never shipped on its own.
7. **Starter limit.** Finance asked for it to be included, and Tobias confirmed the numbers on Feb 18. I added "move to Growth" as an option. Drop it if you don't want upsell language in the changelog.
8. **Security wording.** Security asked for the review recommendation, and the reporter agreed to disclosure after the deploy, so make sure this doesn't go out (for example in an early email draft) before March 2. I didn't write "no evidence it was used" as in February, because we can't tell. I also added "a read-only key could have been used to send that data somewhere else" to explain why it matters. That's my framing, not from the PR. Remove it if security prefers. Left out as internal: refactors, CI, tests, dependency bumps, internal docs, and the flag cleanups.
