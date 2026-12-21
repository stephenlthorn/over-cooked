# What's new in Pollen - February 2027 (release 2027.02)

## Action needed
- **API: `GET /v3/campaigns/{id}/stats` returns rates as decimals.** `open_rate` and `click_rate` are now `0.42` instead of `42`. If your integration shows these as percentages, multiply by 100.

## New
- **Journeys: branch on SMS reply.** Send contacts down different paths depending on whether they reply YES or NO. Available on Growth and Scale.
- **Saved report views.** Save filters and columns on any report and come back to them from Reports > Saved views.

## Improved
- The campaign editor autosaves every 10 seconds instead of every 60.
- Segment builder suggestions now include custom fields.

## Fixed
- Fixed scheduled campaigns occasionally showing "Sending" after they had finished.
- Fixed CSV imports rejecting files saved with a byte order mark.

## For developers
- New `contact.updated` webhook event.
- `POST /v3/contacts/batch` now accepts up to 1,000 contacts per request (was 500).

## Security
- We fixed an issue where workspace members with the Viewer role could see API key prefixes in Settings > API. We found no evidence it was used. No action is needed.

---

# What's new in Pollen - January 2027 (release 2027.01)

## Action needed
- **SMS: US toll-free numbers must be verified by March 31, 2027.** Unverified toll-free numbers will stop sending after that date. Start verification in Settings > SMS > Numbers.

## New
- **Smart segments (US region).** Segments that update themselves from engagement, such as "engaged in the last 30 days". Available in US-region workspaces on all plans; EU region later this year.

## Improved
- Campaign reports load about twice as fast.

## Fixed
- Fixed merge tags with accented characters rendering as question marks in some inboxes.

## For developers
- Webhook deliveries now retry on HTTP 429 responses, respecting `Retry-After`.
