# Invoice payments, attachments, and void audit columns

## Summary

Three related additions to the invoices API, bundled because they share one migration and the finance team wants them in the same release:

1. **Payments**: `POST /orgs/{org_id}/invoices/{invoice_id}/payments` records a (possibly partial) payment. Requires an `Idempotency-Key` header so client retries don't double-charge. When paid_cents reaches total_cents the invoice flips to `paid`. Payments are only accepted on `open` invoices and can't exceed the balance.
2. **Attachments**: upload / list / download of supporting documents (POs, remittance CSVs) per invoice. Stored on the shared uploads volume under `{org_id}/{invoice_id}/`. Allowed types are pdf, png, jpeg, csv; 10 MB cap.
3. **Void audit**: `void` now records `voided_at` and `voided_by`.

Also small things: `sort`/`desc` params on the invoice list (whitelisted columns), a public share-link PDF endpoint, and a public `/public/invoices/terms` endpoint for the static payment terms text (the checkout page fetches it before the customer has a share token).

## Why it's safe

- Attachments follow the same `/orgs/{org_id}/invoices/...` layout as the existing invoice routes and filter by `org_id` + `invoice_id` on every lookup, so they behave exactly like the existing endpoints with respect to tenancy.
- `apply_payment` runs inside a single request transaction and commits once, so the balance check and the update are consistent. The idempotency key plus the `(org_id, idempotency_key)` unique constraint covers retries.
- `void` is still the single conditional `UPDATE ... WHERE status = 'open'`, only extended with the audit columns.
- The sort column goes through a whitelist dict, so the `text()` in `ORDER BY` only ever sees constants.

## Testing

- New tests for payments (full, partial, overpay, replay with the same key, void-then-pay) and attachments (upload, list, download, bad type, unknown invoice).
- `pytest -q` is green locally against the docker-compose Postgres 15.
- Ran `alembic upgrade head` / `downgrade -1` on a fresh DB.
- Manually uploaded a PDF through Swagger UI and downloaded it back.

## Notes

`reportlab` is already in requirements (used by the nightly statement job). No new env vars required; `LEDGERLY_UPLOAD_DIR` defaults to the mounted volume path.
