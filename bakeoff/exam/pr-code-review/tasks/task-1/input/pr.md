# BILL-2291: Public, expiring share links for invoices

**Author:** Dana Whitcombe (@dwhitcombe)
**Reviewers:** billing-platform
**Base:** `main`

## What

Lets billing users generate a public link to an invoice so customers without an Orchardline account can view it and download the PDF.

- `POST /invoices/{invoice_id}/share-links` creates a link. Optional `ttl_days` (default 14, max 90) and optional `max_views`.
- `DELETE /share-links/{link_id}` revokes a link.
- `GET /share-links/stats` returns per-invoice link and view counts for the billing dashboard.
- `GET /public/invoices/{token}` and `GET /public/invoices/{token}/pdf` are the customer-facing views. No login, the token in the URL is the credential.

## Rules (from the product spec, BILL-2291)

- Only org owners and billing admins can create or revoke links.
- A link stops working when it expires, when it is revoked, or after `max_views` views if that is set. This applies to everything the link opens, including the PDF.
- The public view shows the invoice number, line items, totals, due date and currency. Nothing internal (notes, customer contact details, who created it) is exposed.

## Notes

- The `invoice_share_links` table, its indexes and the `InvoiceShareLink` model (with the `invoice` relationship) came in with #1187, already merged and applied in staging.
- Our `SessionLocal` is created with `expire_on_commit=False`, so returning ORM objects after a commit is fine.
- `render_invoice_pdf` is the existing async renderer the invoice page already uses.
- The CDN does not cache `/public/*`.

## Testing

- New API tests in `tests/api/test_invoice_share.py` (revocation, max views).
- Manually tested create / view / download / revoke on staging.
