## Part 1 - Release notes (customer-facing, ready to publish)

# Ledgerly v4.2 - January 12, 2027

## Action required
- **Webhooks: the old `X-Ledgerly-Sig` header is no longer sent.** As announced in v4.0, webhooks are now signed only with the `Ledgerly-Signature` header (HMAC-SHA256). If your webhook receiver checks only `X-Ledgerly-Sig`, it will reject every event after this release. Update your receiver to verify `Ledgerly-Signature` before January 12. See Webhooks > Verifying signatures. (Affects webhook users only.)
- **API: `customer_ref` is now `customer_reference`.** In GET /v2/invoices, GET /v2/invoices/{id} and POST /v2/invoices, the `customer_ref` field is renamed to `customer_reference` in both responses and request bodies, matching the rest of the v2 API. The old name is no longer returned, and requests that still send `customer_ref` get a 422 Unprocessable Entity error. Update your integration to read and send `customer_reference`. (Affects API users only.)
- **API: new customers now get your account's default payment terms.** Customers created through POST /v2/customers without a `payment_terms` value used to always get Net 30. They now inherit your default from Settings > Invoicing (Net 15 for accounts created after March 2025), and their invoices get due dates based on those terms. If your integration relied on Net 30, send `payment_terms` explicitly. (Affects API users only.)
- **Older browsers are no longer supported.** Safari 15 and Chrome versions below 109 now show an "unsupported browser" banner, and some screens, such as the invoice editor and reports, may not display correctly. Please update to Safari 16.4 or later, or a current version of Chrome, Edge or Firefox. This includes older iPads that can't update past Safari 15.
- **Tax summary export: column order changed.** In the Reports > Tax summary CSV, the `tax_jurisdiction` column now comes before `tax_amount`, to match the new accountant template. If you have a spreadsheet or script that reads this file by column position, update it.
- **Dashboard totals now refresh every 5 minutes.** Outstanding, overdue and paid-this-month totals on the dashboard can now lag up to 5 minutes behind newly created or newly paid invoices. In return, the dashboard loads much faster: for accounts with more than 10,000 invoices, from about 6 seconds to about 1 second. The Invoices list and Reports are still real-time, so use those when you need up-to-the-minute numbers.

## Security
- **Changing your password now signs you out everywhere else.** Previously, when you changed or reset your password, your other sessions (other browsers and devices) stayed signed in until they expired, up to 14 days later. Now they are signed out right away. After you change your password, expect to sign in again on your other devices. This was reported through our disclosure program, and we found no evidence it was used against any account. No action is needed.
- **Custom fonts in PDFs.** We updated the PDF component used to render invoices with custom fonts (Brand Kit > Custom fonts) to fix a security issue (CVE-2026-41120). We found no evidence it was used. No action is needed.

## New
- **Bulk export invoices to CSV.** Select invoices on the Invoices list, or use "select all matching filter", and choose Export to CSV. Each file holds up to 5,000 invoices; larger selections are emailed to you as a zip when ready. Available on all plans.
- **Credit notes sync to Xero.** If you have the Xero integration connected, credit notes you create in Ledgerly now sync to Xero. Credit notes created before this release are not synced.

## Fixes
- Fixed invoice PDFs showing the wrong tax total when a line item had a percentage discount. PDFs now match the total shown in the app.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **#1418 webhook header removal** - about 140 accounts were still verifying only `X-Ledgerly-Sig` (LED-870). An email/changelog line may not be enough for them; consider direct outreach before Jan 12. I did not put the account count in the notes. I wrote "Update your receiver ... before January 12"; drop that phrase if the release date might move.
- **#1435 tax summary column reorder** - the reviewer wasn't sure it counts as breaking. Under the "changed output format" rule I put it in Action required. Move it to Improvements if you know nobody parses it by position.
- **#1430 dashboard caching** - I put this in Action required because totals now behave differently (up to 5 min lag), with the speed-up in the same entry. If you'd rather lead with the speed-up, move it to Improvements but keep the lag sentence.
- **#1424 browser support** - the PR drops Safari 15 and Chrome < 109, but recommends "Safari 16.4 or later". It doesn't say whether Safari 16.0-16.3 is supported. I named only what was dropped plus the recommended versions. The "older iPads" phrase comes from LED-930's support note; confirm you're happy to say it.
- **#1422 session handling** - reported by an external researcher via the disclosure program. Nothing says to hold it, so I included it with no technical detail. Confirm the researcher/disclosure timing is fine, and whether they should be credited (previous notes don't credit anyone).
- **#1403 CVE-2026-41120** - included the CVE ID because the input gives it and the security team asked for it to be listed; no reproduction details. Previous notes didn't name plans in security entries. I named the Brand Kit > Custom fonts feature but not plans.
- **Section order** - previous notes put Security near the bottom. I moved it right after Action required, because the session fix changes what users see (sign-outs) and security is the next most important thing for readers. Move it back if you prefer house order.

### Left out on purpose
- #1414, #1427 - Multi-currency invoices, reverted by #1427 (rounding errors in JPY/KRW; planned for 4.3). Net: not shipped.
- #1416, #1420 - Xero credit note sync, reverted then re-landed in #1431. Described once, as of #1431.
- #1409 - Smart payment reminders: `smart_reminders` flag is off on release day (blocked on copy review LED-890).
- #1436 - AI line-item suggestions: on for only 25% of Enterprise accounts on release day, ramp decided after Jan 19. Not something all customers have. If you want a "gradually rolling out to Enterprise" line, the previous notes have no precedent for that.
- #1428 - "Add dark mode": theming groundwork only, no toggle, dark palette not wired up (dark mode planned for 4.3). Title is misleading; nothing customer-visible.
- #1404 - eslint dev dependency bump.
- #1405 - Reconciliation refactor, no behavior change.
- #1411 - Test fix.
- #1412 - CI caching.
- #1413 - Render workers upgraded to Node 22; output byte-identical.
- #1429 - Internal runbook docs.

### Assumptions and gaps
- Version and date taken from the request (v4.2, January 12, 2027). Style matched to v4.1/v4.0 (bold lead-ins, "(Affects API users only.)", no PR numbers). I dropped the "Improvements" and "Coming up" sections because nothing real fills them.
- "Coming up" in v4.1 announced the webhook v1 deprecation. This release completes it, and the entry says "As announced in v4.0", which matches LED-870.
- Xero credit note sync: no plan restriction is stated in the PR, so none is given.
- None of the action-required items is missing migration steps; every action comes straight from the PR or linked issue.
