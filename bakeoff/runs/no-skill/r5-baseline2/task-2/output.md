Here are the 2027.03 notes, in the same format as February and January. I wrote them from what will actually be live on March 2. Where they disagree, I followed rollout.yaml, the reverts and the post-merge comments over the original PR descriptions. My questions and the things I left out are below the notes.

---

# What's new in Pollen - March 2027 (release 2027.03)

## Action needed
- **Starter plan: the daily email send limit is now 5,000 (was 10,000), starting March 2, 2027.** Sends over the limit wait in a queue until midnight in your workspace's time zone, as they do today. Growth and Scale limits haven't changed. If you're on Starter and regularly send more than 5,000 emails a day, plan your schedule around the new limit or move to Growth.
- **Open tracking now follows only your workspace setting.** The send API (`POST /v3/messages` and `POST /v3/messages/batch`) still accepts `track_opens`, so requests won't fail, but it now ignores the value. If you send `track_opens: false` on some messages, such as password resets, those opens will be tracked whenever open tracking is on in **Settings > Tracking**. If some messages must never have opens tracked, you have to turn off open tracking for the whole workspace in Settings > Tracking.
- **Campaigns that are already scheduled can still reach some contacts twice.** We fixed duplicate sends to contacts who are in more than one of a campaign's segments (see Fixed). The fix covers email campaigns created from March 2 on. For email campaigns scheduled before then, open each one and save it again. Any save refreshes the audience and removes the duplicates. SMS campaigns aren't covered by this fix yet.
- **API: `GET /v3/contacts` now returns 25 contacts per page by default (was 100), and at most 250 (was 1,000).** If you ask for a `limit` above 250, you get 250 back with no error. If your integration reads only the first page, or assumes one request returns everything, follow `next_cursor` until there are no more pages. All other list endpoints already worked this way.
- **Webhooks: new endpoints use a new payload format.** Endpoints you create from March 2 on use payload version `2027-03-01`, which replaces the Unix-seconds `timestamp` field with an ISO 8601 `occurred_at` field on every event type:
  ```diff
   {
     "id": "evt_...",
     "type": "message.delivered",
  -  "timestamp": 1767225600,
  +  "occurred_at": "2027-01-01T00:00:00Z",
     "data": { ... }
   }
  ```
  Existing endpoints stay on `2026-06-01` until an admin chooses **Upgrade payload version** on the endpoint in Settings > Webhooks. **Upgrading can't be undone.** You can't move an endpoint back to `2026-06-01` in the app or through the API, and support can't do it either. Update your receiver to read `occurred_at` before you upgrade an endpoint. If your integration creates webhook endpoints automatically, make sure it can handle the new format.

## New
- **Share templates with your workspace.** Share any saved template with everyone in your workspace from Templates > ... > Share with workspace. Available on all plans.
- **Send-time optimization (US region).** A new scheduling option, "Optimize send time", sends the campaign to each recipient at the hour they usually open email, within 24 hours of the time you schedule. Available on Growth and Scale in US-region workspaces. EU region is coming later.
- **Number, date and yes/no custom fields.** Convert a Text custom field to Number, Date or Yes/No in Settings > Custom fields. You can then build range filters in segments, such as "lifetime_value greater than 500". Available on Growth and Scale. **You can't change a converted field back to Text, and any values that don't fit the new type are cleared.** Before you confirm, the dialog tells you how many values will be cleared. If you need to keep the original values, export your contacts first.
- **Duplicate a campaign to another workspace.** If you belong to more than one workspace, use the campaign's ... menu to copy its content and settings to another workspace. The audience isn't copied.
- **Unsubscribe reasons in campaign reports.** When recipients pick a reason on the unsubscribe page, the campaign report now shows a breakdown of those reasons.
- **Slack notifications when a campaign finishes sending.** Connect Slack in Settings > Integrations to get a message with headline stats.
- **Dark mode preview in the email editor.** Switch the editor canvas between light and dark to check how your email looks in dark-mode inboxes.

## Improved
- Emails can now carry up to 20 MB of attachments in total (was 10 MB).
- The contacts list now loads its first page in under a second for workspaces with up to 5 million contacts (it used to take 4-6 seconds).
- Segment counts now update within a minute after a CSV import finishes, instead of at the next hourly refresh.
- Phone numbers imported by CSV or API are now saved in international (E.164) format, for example `+14155550123`. Numbers without a country code get your workspace's default country, so SMS sends to them no longer fail. Phone numbers already in your workspace aren't changed.
- Hard and soft bounces on a contact's timeline now show the receiving server's reason code.
- Select several campaigns in the campaign list and choose Archive to archive them together. Archived campaigns move to the Archived tab, and you can restore them from there.
- The subject line and preview text fields now have an emoji picker.
- You can now insert contact tags as a merge tag. They appear as a comma-separated list.
- New email editor shortcuts: Cmd/Ctrl+D duplicates the selected block, and Cmd/Ctrl+Shift+Up/Down moves it.

## Fixed
- Fixed contacts receiving the same email campaign twice when they were in more than one of the campaign's segments. Campaigns scheduled before March 2 need one extra step (see Action needed).
- Fixed preview text (the inbox snippet) not showing in Outlook for Windows.
- Fixed the winning variant of an A/B test sending in UTC instead of your workspace's time zone.
- Fixed "Wait until" steps in journeys ignoring daylight saving time changes.
- Fixed the journey editor losing unsaved changes when you switched browser tabs.
- Fixed contact exports missing custom fields added in the last 24 hours.
- Fixed the SMS link shortener dropping the part of a URL after `#`.
- Fixed the SMS character counter miscounting emoji. It now counts segments the way carriers do.
- Fixed report CSV exports using comma decimals in some languages. Numbers now always use a period as the decimal separator. If you had a spreadsheet or script that expected commas, update it.

## For developers
- The webhook payload change, the `/v3/contacts` page size change and the `track_opens` change are all under Action needed above.
- API keys with the read-only scope now get `403` from `POST /v3/webhooks` and `PATCH /v3/webhooks/{id}` (see Security).
- The webhook delivery log in Settings > Webhooks now shows times in your browser's time zone, with UTC on hover.

## Security
- **We fixed an issue where read-only API keys could create and change webhook endpoints** through `POST /v3/webhooks` and `PATCH /v3/webhooks/{id}`. A security researcher reported it through our bug bounty program. Before February 10, 2027, our audit log didn't record which key scope made a change, so **we can't tell which past webhook changes, if any, were made with a read-only key**. Review your endpoints in Settings > Webhooks and delete any you don't recognize.

---

**Notes for you (not part of the notes)**

1. **Please answer this before it goes out: phone number matching on import (#5174).** Hector asked whether a new import of an existing contact, now saved as `+14155550123`, still matches the old record saved as `(415) 555-0123`, or creates a second contact. No one has tested it against existing data. If it doesn't match, customers who re-import lists will get duplicate contacts, or contacts that used to be separate could get merged. That would need an Action needed item. For now the notes only describe the format change. Can engineering test it before March 2?
2. **Left out because it won't be live on March 2:**
   - **Inbox preview (#5179).** The `inbox_preview` flag isn't in rollout.yaml, and the file says unlisted flags keep their current production state. A new flag is presumably off. If release eng is turning it on, tell me and I'll add it.
   - **AI subject line suggestions (#5118).** The flag is off pending content-safety review.
   - **Template marketplace (#5121).** Removed in #5166 pending legal. Only Share with workspace ships.
   - **Countdown timer blocks (#5147).** Reverted in #5163.
3. **Corrections I made against the PR descriptions.** The attachment limit is **20 MB**, not 25 (#5170 lowered it). Webhook payload upgrades are **one-way** (Sam's correction on #5144; the PR says you can switch back). Send-time optimization is **US only** at launch. I didn't give an EU date, because 2027-03-23 is only a target and isn't confirmed.
4. **Plan availability.** rollout.yaml limits send-time optimization and typed custom fields to Growth/Scale and gives shared templates to all plans. Nothing says the other new features are limited to some plans, so I didn't name plans for them. Let me know if any are.
5. **Timing of the Security section.** The bug bounty reporter agreed to disclosure **after the deploy**. Don't send the monthly email or post the changelog before the March 2 deploy has finished. The open-tracking and Starter-limit items were explicitly requested by legal/product (POL-2412) and Finance (POL-2381).
6. **Duplicate-send fix scope.** I put the "re-save already-scheduled campaigns" step under Action needed, because otherwise customers will think the fix is broken. SMS dedup (POL-2402) isn't fixed yet. I mentioned that briefly and didn't give a date.
7. **Left out as internal:** CI, tests, refactors, dependency bumps, internal docs, ops/monitoring changes, removed dead flags/code, and the internal plan identifier rename. None of them change anything customers see.
