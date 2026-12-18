# Paykit webhook: credit purchases, receipts, Slack outbox

## Summary

Credits are currently granted by hand from the Paykit dashboard. This PR adds the webhook receiver so a purchase credits the account automatically.

- `POST /webhooks/paykit` (public, authenticated by the Paykit HMAC signature with a 5 minute timestamp tolerance). Reads the raw body, verifies the signature, parses the event.
- **Deduplication**: every event id is inserted into `webhook_events` with a unique `(provider, event_id)` constraint using `INSERT ... ON CONFLICT DO NOTHING`; if the insert did not happen we return `{"status": "duplicate"}` without touching anything. Paykit retries failed deliveries (any non-2xx) for up to 3 days with the same event id, and our handler returns 500 on errors so those retries do happen. `processed_at` is stamped once the event has been handled so we can see in the table what has been processed.
- `checkout.completed`: grants the purchased credits (writes a `credit_ledger` row referencing the event id), enqueues a Slack notification in the `outbox_messages` table in the same transaction as the credit grant, and emails a receipt.
- `subscription.canceled`: enqueues a Slack notification.
- `app/worker.py`: an asyncio loop started from the FastAPI lifespan that drains the outbox, delivering to Slack through the shared `httpx.AsyncClient`. Rows are locked with `FOR UPDATE SKIP LOCKED` per message so running the loop in every gunicorn worker (we run 4) does not double-post. Delivered rows are purged after 14 days.
- Receipts are sent via the internal mailer service, fire-and-forget so the webhook response is not delayed by the mailer (Paykit times out at 10s).
- `consume_credits` just gets a `ref` parameter so usage ledger rows can point at the job that consumed them.

## Notes on safety

- The webhook is idempotent: replays of the same event id are dropped by the unique constraint, so a customer is never credited twice.
- Signature comparison uses `hmac.compare_digest`; the body is verified before it is parsed.
- Credits are an integer column and we add to it in the same transaction that writes the ledger row, so ledger and balance can't drift.
- No new dependencies besides `requests`, which the mailer client already uses elsewhere.

## Testing

- `tests/test_paykit_webhook.py`: grant + ledger + outbox, duplicate delivery, bad signature, stale timestamp, unknown event type.
- Replayed a captured sandbox `checkout.completed` event twice with curl; second call returned `duplicate`.
- Migration `0017` creates two new tables and a partial index; applied and reverted locally.
