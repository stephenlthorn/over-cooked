# Billing webhook: grant credits on paid invoices, page on repeated failures

Hooks up the payment provider's webhook so credits are granted automatically when an invoice is paid (until now support did it by hand).

## Behaviour

- `POST /webhooks/billing` verifies the `X-Signature` HMAC-SHA256 of the raw body and rejects anything that does not match.
- `invoice.paid` - adds the plan's credits to the account and queues a receipt email (retries with backoff if SMTP is flaky).
- `invoice.payment_failed` - logs the event, tracks consecutive failures per customer and pages on-call on the third one.
- Other event types are acknowledged and ignored.

Webhook handling is idempotent: every processed event is written to `billing_log` keyed by the provider's event id, so a redelivery cannot double-grant credits.

The receipt email goes out as a background task so the webhook responds quickly and the provider does not time out.

## Testing

Added tests for signature rejection, credit grant and ignored event types. I replayed a sample `invoice.paid` payload by hand against staging and the balance went up as expected.

## Config

New settings: `BILLING_WEBHOOK_SECRET`, `PAGER_URL`, `SMTP_HOST`, `SMTP_PORT`, `MAIL_FROM`.
