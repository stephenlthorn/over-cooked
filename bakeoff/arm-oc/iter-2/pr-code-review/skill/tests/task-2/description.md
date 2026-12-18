# Orders: region/currency/warehouse columns, customer_ref -> external_customer_id, org+created index

## Summary

Prep work for the EU launch and the warehouse integration. Orders need a region, a currency, and a link to a warehouse, and we are finally cleaning up the confusing `customer_ref` name now that it holds the ID from the customer's own system.

Schema changes, split into three revisions so each one is easy to review and roll back:

- **0051 expand**: add `region` (NOT NULL, default `'us'`), `currency` (nullable), `warehouse_id` (nullable) with a `NOT VALID` FK to `warehouses`.
- **0052 indexes/constraints**: `(org_id, created_at)` index for the new "recent orders" dashboard query, FK `orders.customer_id -> customers.id`, validate the warehouse FK, concurrent index on the external customer id, backfill `currency` to `USD` in batches of 20k, then enforce NOT NULL on `currency` using the check-constraint trick.
- **0053 contract**: rename `customer_ref` to `external_customer_id` (index renamed to match) and drop the temporary `region` default since the app always sets it now.

App changes: model, service, router and schemas updated for the new names. The public API still accepts `customer_ref` as an input alias (and the `customer_ref` query param on list) so API clients are unaffected. Responses now return `external_customer_id`, `region` and `currency`.

## Rollout

Standard process: the migration job runs `alembic upgrade head` first, then the Deployment rolls out the new image with the usual rolling update (maxSurge 25%, maxUnavailable 0), so there is no downtime.

## Why this is fine for production

- Postgres 15: adding a column with a constant default is metadata-only, so the `orders` table (about 90M rows in prod) is not rewritten.
- `env.py` already sets `transaction_per_migration=True`, so each revision commits on its own.
- Backfill is batched with `SKIP LOCKED` inside `autocommit_block`, and the NOT NULL is enforced via a validated CHECK so Postgres skips the full scan.
- The warehouse FK uses `NOT VALID` then `VALIDATE` in the next revision.

## Testing

- Unit tests for the order service with the new fields.
- A roundtrip test: `upgrade head`, `downgrade 0050`, `upgrade head` on an empty database.
- Ran the three migrations against a staging copy trimmed to 1M rows: about 6 seconds total.
- Verified the API still accepts the old `customer_ref` body field.
