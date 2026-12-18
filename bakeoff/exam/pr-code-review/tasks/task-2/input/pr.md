# PAY-604: Store payment amounts as integer cents, add status and idempotency keys

**Author:** Marcus Oyelaran (@moyelaran)
**Reviewers:** payments-core
**Base:** `main`

## Why

1. Floating rounding bugs keep showing up in reconciliation because `payments.amount` is a `Numeric(12,2)` dollar value that gets converted back and forth. The processor works in minor units, so we store cents.
2. Partners retry `POST /payments` on timeouts and we have created duplicate charges three times this quarter (PAY-588). Clients can now send an `Idempotency-Key` header; a replay returns the original payment instead of charging again.
3. Finance wants to filter payments by status (`GET /payments?status=refunded`).

## Changes

- Migration `b7e41c09d2aa`:
  - renames `payments.amount` to `amount_cents` and converts it to `BIGINT`
  - adds `status` (backfilled from `refunded_at` / `processor_charge_id`, then made `NOT NULL`)
  - adds `idempotency_key` with a unique index on `(org_id, idempotency_key)`, plus an `(org_id, status)` index for the finance filter
- `Payment` model gets `amount_cents`, `status` (`PaymentStatus` enum) and `idempotency_key`.
- `create_payment` checks the idempotency key before charging and stores it on the new row.
- `PaymentOut` keeps returning `amount` (now computed from `amount_cents`) so existing API clients do not break; it also adds `amount_cents` and `status`.

## Deploy

- `payments` is about 41M rows, peak around 250 inserts/s during US business hours.
- Standard pipeline: `alembic upgrade head` runs as the pre-deploy Kubernetes Job (our `env.py` uses the default one-transaction-per-migration setup), then the API pods roll over about 10 minutes while old pods keep serving.
- `ProcessorClient.charge` has accepted `amount_cents` since #1102; the Decimal `amount` argument was a compatibility shim and is going away.

## Testing

- Ran the migration against a 200k-row copy of staging: finished in 9s.
- Manually replayed a `POST /payments` with the same `Idempotency-Key` on staging: the second call returned the same payment and the processor dashboard showed one charge.
