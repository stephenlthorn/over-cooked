# Ledgerly v4.2 - January 12, 2027

## Action required
- **Webhooks: `X-Ledgerly-Sig` is no longer sent.** Webhooks are now signed only with the `Ledgerly-Signature` header (HMAC-SHA256). If your webhook receiver checks only `X-Ledgerly-Sig`, it will reject every event after this release. Update it to verify `Ledgerly-Signature` now. See Webhooks > Verifying signatures.
- **API: `customer_ref` is now `customer_reference` on invoices.** In GET /v2/invoices, GET /v2/invoices/{id} and POST /v2/invoices, responses now return `customer_reference`, and request bodies must send `customer_reference`. The old `customer_ref` key is no longer returned, and requests that send it get a 422 Unprocessable Entity. (Affects API users only.)
- **API: new customers get your account's default payment terms.** Customers created through POST /v2/customers without a `payment_terms` value used to always get Net 30. They now get the default from Settings > Invoicing (Net 15 for accounts created after March 2025), and their invoices' due dates follow those terms. If your integration relied on Net 30, send `payment_terms` explicitly. (Affects API users only.)
- **Safari 15 and Chrome below 109 are no longer supported.** Safari 15 and Chrome versions below 109 now show an "unsupported browser" banner, and some screens, such as the invoice editor and reports, may not display correctly. Update to Safari 16.4 or later, or a current Chrome, Edge or Firefox.
- **Tax summary CSV: column order changed.** In Reports > Tax summary, the `tax_jurisdiction` column now comes before `tax_amount`. If you or your accountant read this file by column position, update that step.

## New
- **Bulk invoice export to CSV.** Select invoices on the Invoices list (or select all that match your filter) and choose Export to CSV. Up to 5,000 invoices go in one file; larger selections are emailed to you as a zip when ready. Available on all plans.
- **Credit notes sync to Xero.** If you have the Xero integration connected, credit notes you create in Ledgerly now sync to Xero. Credit notes created before this release are not synced.
- **AI line-item suggestions for Enterprise.** When you invoice a customer, Ledgerly suggests line items from your past invoices to that customer. It is turned on for some Enterprise accounts, so it may not appear on yours.

## Improvements
- The dashboard loads faster for accounts with more than 10,000 invoices (about 1 second instead of about 6). Dashboard totals (outstanding, overdue, paid this month) now refresh every 5 minutes, so they can take up to 5 minutes to reflect new or newly paid invoices. The Invoices list and Reports are still real-time.

## Fixes
- Fixed invoice PDFs showing the wrong tax total when a line item had a percentage discount. PDFs now match the total shown in the app.

## Security
- We fixed a vulnerability in custom fonts (Brand Kit > Custom fonts, Growth and Enterprise plans) where a specially crafted font file could read files on the servers that render PDFs (CVE-2026-41120). We found no evidence it was used.
- Changing or resetting your password now signs you out everywhere else. Previously, your other browsers and devices stayed signed in for up to 14 days. Expect to sign in again on your other devices after a password change. This was reported through our disclosure program, and we found no evidence it was used against any account.

---

## For the release manager (not for publication)

**Doubts (PR - question - what I did):**
- #1418 - About 140 accounts were still verifying only `X-Ledgerly-Sig` (LED-870), and every event will fail for them on January 12. The notes alone may not reach them in time; consider direct outreach before release. Placed first in Action required.
- #1436 - Release-day flag is `plan=enterprise`, `rollout_percent: 25`, ramp decided after 2027-01-19. Unclear whether 25% means accounts or users. Included as "turned on for some Enterprise accounts" with no promise of a wider ramp; drop the bullet if you prefer to announce only at 100%.
- #1435 - Reviewer was unsure whether anyone parses the Tax summary CSV by position. Listed under Action required as a conditional step so positional parsers are not silently broken; move it to Improvements if you think that over-alarms.
- #1424 - The PR drops "Safari 15 and Chrome below 109"; LED-930 tells customers to use "Safari 16.4 or later". Safari 16.0-16.3 status is not stated. I used the issue's guidance for the action and the PR's list for who sees the banner.
- #1430 - Dashboard totals can now lag up to 5 minutes. The house has no heads-up tier, so I kept this in Improvements with the lag stated plainly rather than under Action required, since nothing needs to be done.
- #1403 - Disclosure level: named the area (custom fonts), the impact class (crafted font could read files on PDF rendering servers), the plans, and the CVE id; left out the mechanism and reproduction details as the security team asked. The input does not say whether any customer action is needed, so unlike v4.1 I wrote no "No action is needed" line. Confirm both with Security.
- #1422 - Input does not say whether customers should take action (for example, change passwords); I added no action and no "No action is needed" line. Confirm with Security.
- #1433 - "Net 15 for accounts created after March 2025" is from the PR; confirm that wording is safe to publish as stated.
- Version - 4.2 is a minor release that removes a header (#1418) and renames an API field (#1407); the house did similar removals in 4.0 and 4.1, so I followed that, but flagging it.

**Style departures:**
- The v4.1 `## Coming up` notice about deprecated `X-Ledgerly-Sig` was dropped because #1418 completes that removal; it is now the first Action required item. No other Coming up items, so the section is omitted as the house does with empty sections.
- Release date in the header (January 12, 2027) is from your message.

**Left out on purpose:** smart reminders (#1409, flag off), multi-currency invoices (#1414, reverted by #1427), dark mode (#1428, no toggle), and internal work (#1404, #1405, #1411, #1412, #1413, #1429). The Xero sync revert (#1420) is not mentioned because the re-land (#1431) ships.
