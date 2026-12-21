# Ledgerly v4.1 - December 1, 2026

## Action required
- **API: `invoice.sent_at` is now always UTC.** Previously it used your account time zone. If your integration converts this value, remove the conversion. (Affects API users only.)

## New
- **Recurring invoice templates.** Save any invoice as a template and schedule it weekly, monthly or yearly from Invoices > Recurring. Available on Growth and Enterprise.
- **Partial payments in the customer portal.** Your customers can now pay part of an invoice online when you allow it in Settings > Payments.

## Improvements
- The customer list now remembers your sort order between visits.
- Invoice emails load faster for customers on mobile.

## Fixes
- Fixed an issue where some invoices showed "Overdue" one day early for accounts in time zones west of UTC.
- Fixed the "Mark as paid" button sometimes doing nothing on the first click.

## Security
- We fixed an issue that could let a user with the Viewer role download PDFs of invoices from other teams in the same account. We found no evidence it was used. No action is needed.

## Coming up
- Webhook v1 signatures (`X-Ledgerly-Sig`) are deprecated and will be removed in a future release. Please move to `Ledgerly-Signature` now.

---

# Ledgerly v4.0 - November 3, 2026

## Action required
- **Webhook signatures: please switch to `Ledgerly-Signature`.** We now send a new `Ledgerly-Signature` header (HMAC-SHA256) alongside the old `X-Ledgerly-Sig` header. The old header is deprecated and will be removed in a future release. Update your webhook receiver to verify the new header. See Webhooks > Verifying signatures.
- **New invoice editor is now the only editor.** The classic editor is gone. Saved drafts open in the new editor automatically; nothing is lost.

## New
- **New invoice editor** with live PDF preview, line-item drag and drop, and keyboard shortcuts.
- **Early access: AI payment predictions.** Enterprise accounts in the early-access program can see a predicted pay date on each open invoice. Ask your account manager to join.

## Fixes
- Fixed CSV imports failing when a customer name contained a comma.
