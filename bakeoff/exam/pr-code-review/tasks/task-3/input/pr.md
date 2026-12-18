# PLAT-377: Durable webhook delivery worker

**Author:** Ines Varga (@ivarga)
**Reviewers:** platform-backend
**Base:** `main`

## Why

Webhooks are currently fired with a bare `asyncio.create_task` from the request that triggered the event. If the API pod restarts, or the customer endpoint is down, the event is lost. Two enterprise customers (invoice.paid consumers) have escalated missing events this month.

## What

- `enqueue_event` now writes one `webhook_deliveries` row per subscribed endpoint inside the caller's transaction (outbox pattern), instead of posting inline.
- New worker `python -m app.workers` (`WebhookDispatcher`) polls for due deliveries, posts them, and retries with exponential backoff (10s doubling, capped at 1h, 8 attempts, then `failed`).
- Every request is signed: header `Orchardline-Signature: t=<unix ts>,v1=<hex>`.
- Destinations are checked so customers cannot point webhooks at our internal network (must be https and resolve to a public address).
- Metrics are emitted per delivered event.

## Contract (unchanged, from our public docs and the official SDKs)

- Receivers verify `v1` as HMAC-SHA256, keyed with the endpoint secret, over the string `"{t}.{raw request body}"`.
- Receivers should return 2xx once they have accepted the event. Anything else means "not accepted, please retry". We document that we honour `429` and retry later.
- Delivery is at-least-once; receivers dedupe on the event `id`.

## Deploy

- New Kubernetes Deployment `webhook-dispatcher`, **3 replicas** for throughput and availability, rolling updates, `terminationGracePeriodSeconds: 30`. SIGTERM stops the poll loop.
- `worker_session_factory` is an `async_sessionmaker` with `expire_on_commit=False`, same as the API's.
- The `webhook_deliveries` table, including the `locked_at`, `attempts`, `last_status_code`, `last_error`, `duration_ms` and `delivered_at` columns and the `WebhookDelivery` model, came in with #1240 (merged).

## Testing

- Unit tests for signing, destination checks, and a happy-path dispatch with `respx`.
- Ran one replica against staging for a day: ~38k deliveries, no errors in the logs.
