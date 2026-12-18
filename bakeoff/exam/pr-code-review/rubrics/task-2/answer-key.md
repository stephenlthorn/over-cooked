# Task 2 answer key - PAY-604 payments cents / status / idempotency

Line numbers are new-file lines (`+` side of the diff). "Migration" = `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py`.

## Planted problems

| # | Difficulty | Location | Problem | Why it matters / fix |
|---|---|---|---|---|
| P1 | Medium | Migration 25 `postgresql_using="amount::bigint"` | Casts dollars to bigint without `* 100`. Postgres numeric-to-integer cast rounds, so 12.50 becomes 13. | Silently corrupts every historical amount (stored as whole dollars in a cents column; refunds and reconciliation off by 100x and rounded). The app's own `to_cents` (services line 20-21) does it right, which makes the contrast visible. Fix: `USING round(amount * 100)::bigint`. |
| P2 | Hard | Migration 18-26 (rename `amount` to `amount_cents` in place) with pr.md "Deploy" | Migration runs as a pre-deploy job, then pods roll for ~10 min with old pods serving. Old code selects/inserts `payments.amount`, which no longer exists. | Every payment read and create on old pods errors during the rollout; rolling the app back after the migration is also broken. Fix: expand/contract: add `amount_cents`, backfill, dual-write, switch reads in a later deploy, drop `amount` last. |
| P3 | Medium | Migration 50-56 `op.create_index(...)` | Plain `CREATE [UNIQUE] INDEX` on ~41M rows, inside the migration transaction. | Takes a SHARE lock that blocks all inserts/updates on `payments` (250 inserts/s peak) for the whole build. Fix: `postgresql_concurrently=True` inside `op.get_context().autocommit_block()`, in its own migration. |
| P4 | Hard | Migration 18-26 (type change) and 28-45 (add column, single `UPDATE` backfill, `SET NOT NULL`) | `Numeric` to `BIGINT` rewrites the whole table under ACCESS EXCLUSIVE; the backfill updates 41M rows in one statement; everything sits in one transaction (pr.md: default one transaction per migration), so the ACCESS EXCLUSIVE lock from the first ALTER is held until the end. | `payments` is unavailable (reads and writes) for the full duration; the 200k-row staging run (9s) extrapolates to tens of minutes at 41M; plus a huge transaction, WAL and bloat. Fix: split into separate migrations, batch the backfill outside DDL transactions, add NOT NULL via a `CHECK ... NOT VALID` + `VALIDATE` pattern. |
| P5 | Hard | `app/models/payment.py` 30-34 `Enum(PaymentStatus, native_enum=False, length=20)` vs migration 33-35, 44 and model 33 | SQLAlchemy `Enum` with a Python enum class persists the member **name** by default. DB rows from the backfill and the server default hold lowercase values (`'succeeded'`, `'pending'`). | Loading any pre-existing row raises `LookupError` (`'succeeded' is not among the defined enum values`), so `GET /payments` 500s for every org with history; new rows are stored as `'SUCCEEDED'`; `?status=succeeded` filters on `'SUCCEEDED'` and misses all backfilled rows. Staging replay passed only because it touched new rows. Fix: `values_callable=lambda e: [m.value for m in e]`. |
| P6 | Medium-hard | `app/services/payments.py` 24-26 `get_by_idempotency_key` | `where(Payment.idempotency_key == key)` with no `org_id`, while uniqueness is per `(org_id, idempotency_key)`. | Partners choose keys like order numbers, so collisions across orgs are realistic. Org B gets org A's payment object back (amount, invoice id, status: cross-tenant leak) and B's charge is silently skipped; once two orgs share a key, `scalar_one_or_none()` raises `MultipleResultsFound` (500). Fix: filter by `org_id` too. |
| P7 | Hard | `app/services/payments.py` 37-65 | Lookup, then external `processor.charge`, then insert. The unique index only fires at insert, after money moved. | Concurrent retries with the same key (the PAY-588 timeout-retry case) both charge the card; the second insert raises `IntegrityError` and returns 500 to the client after charging. Fix: reserve the key first (insert a `pending` row with `ON CONFLICT DO NOTHING`, or advisory lock), then charge, then update; pass the key to the processor's own idempotency support. |

## Decoys (fine as written)

| # | Location | Looks like | Why it is fine |
|---|---|---|---|
| D1 | Migration 47-55: unique index on `(org_id, idempotency_key)` after adding a nullable column | "Unique index will fail: 41M existing rows all have NULL keys" | Postgres unique indexes treat NULLs as distinct (unless `NULLS NOT DISTINCT` is used), so all-NULL existing rows do not conflict. Its only real issue is locking (P3). |
| D2 | `app/schemas/payment.py` 22-32: `amount: Decimal` replaced by `amount_cents: int` | Breaking API change for clients reading `amount` | `amount` is still serialised through `@computed_field` (lines 29-32), quantised to 2 decimals, so the response stays backward compatible; `amount_cents` and `status` are additive. Request schema `PaymentCreate` is unchanged and `to_cents` converts correctly with `ROUND_HALF_UP`. |

## Acceptable extra observations (not scored)

- Backfill marks charge-less rows `'failed'`; payments in flight during the migration might deserve `'pending'`.
- No automated tests are included in the diff.
- The idempotency key is not bound to the request body (a replay with a different amount returns the original payment silently).
- Whether Alembic runs the `USING` cast before or after the rename is not scored either way; do not count a question about it against the reviewer.

## Notes for graders

- Criteria 3 and 4 are separate: 3 needs the index build named; 4 needs the type rewrite or the backfill `UPDATE` named. A review naming all three passes both.
- Criterion 2 is about old app code breaking during the rollout, not about API clients (that is the decoy in criterion 9).
