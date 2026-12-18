# Task 2 key: orders migration PR (90M-row table, rolling deploy)

Premise stated in the description: `orders` has ~90M rows; migrations run first, then a rolling update, so old pods run against the new schema for minutes. `transaction_per_migration=True` is claimed in env.py.

## (a) Planted bugs

### B1. Column rename shipped in the same release as the code (blocking) - MIGRATION / deploy ordering
- File: `alembic/versions/0053_orders_rename_cleanup.py` (`alter_column(... new_column_name=...)`, ~line 17); code side in `app/models/order.py`, `app/services/orders.py`.
- The migration job runs before the rollout, so for the whole rolling update the old pods (still mapping `orders.customer_ref`) run against a schema where that column no longer exists. Every ORM SELECT/INSERT on `orders` from old pods fails with `UndefinedColumnError: column orders.customer_ref does not exist`. Rollback of the deploy does not help either because the migration already ran. Expand/contract requires: add new column + dual write + backfill in one release, switch reads, and rename/drop in a later release (or use a view/generated column).
- The API-level alias (`customer_ref` still accepted) is irrelevant; the break is at the DB layer.

### B2. Dropping the `region` server default in the same release (blocking) - MIGRATION / deploy ordering
- File: `alembic/versions/0053_orders_rename_cleanup.py` (~line 21, `alter_column("orders", "region", server_default=None)`), paired with 0051 (`nullable=False, server_default="us"`).
- Old pods do not know about `region` (their model does not include it), so their INSERTs rely on the server default. Once 0053 runs, every order creation from an old pod violates the NOT NULL constraint (`null value in column "region"`) until the rollout finishes. The comment "every writer now supplies region explicitly" is only true after the rollout completes. Independent failure mode from B1 (writes of new rows vs reads/writes of the renamed column).
- Fix: drop the default in a later release after all old pods are gone.

### B3. Non-concurrent index on a 90M-row live table (blocking) - MIGRATION / locking
- File: `alembic/versions/0052_orders_indexes_constraints.py` ~line 19, `op.create_index("ix_orders_org_created", ...)` without `postgresql_concurrently=True`.
- `CREATE INDEX` takes a SHARE lock for the whole build: all INSERT/UPDATE/DELETE on orders block for the duration (many minutes on 90M rows), connection pool exhausts, API returns 5xx. The same revision correctly uses CONCURRENTLY for the other index, which makes this one stand out as an omission. The "1M row staging copy took 6s" claim does not scale.

### B4. FK added fully validated on a big table (blocking/should-fix) - MIGRATION / locking
- File: `alembic/versions/0052_orders_indexes_constraints.py` ~line 21, `op.create_foreign_key("fk_orders_customer", "orders", "customers", ["customer_id"], ["id"])`.
- Without `NOT VALID`, Postgres scans all of `orders` while holding SHARE ROW EXCLUSIVE on `orders` (blocks writes) and on `customers`; also held until the transaction commits, and in this revision that transaction already includes the index build. Same migration shows the right pattern for the warehouse FK, so the contrast is the hint. Fix: `ADD CONSTRAINT ... NOT VALID` then `VALIDATE CONSTRAINT` in a separate transaction.
- Note: orphaned `customer_id` values would also make the migration fail midway after taking long locks; should be checked before.

## (b) Look-alike traps (must NOT be flagged)

- T1. `add_column("region", nullable=False, server_default="us")` on a 90M-row table: on PG >= 11 (description says PG 15) a constant default is metadata-only, no rewrite, brief ACCESS EXCLUSIVE. Safe. (The bug is dropping the default later, B2.)
- T2. Warehouse FK: `ADD CONSTRAINT ... NOT VALID` in 0051 and `VALIDATE CONSTRAINT` in 0052 is the correct two-step pattern (VALIDATE takes only SHARE UPDATE EXCLUSIVE, does not block writes), assuming per-migration transactions as stated.
- T3. `ix_orders_external_customer_id` built with `postgresql_concurrently=True` inside `autocommit_block()` is correct (CONCURRENTLY cannot run in a transaction block; `if_not_exists` handles retry after a failed concurrent build that left an INVALID index... mostly; not required to discuss).
- T4. Batched backfill inside `autocommit_block` with `FOR UPDATE SKIP LOCKED`, `LIMIT`, loop until rowcount 0: correct; each batch commits separately. Not "one huge transaction". The `id IN (SELECT ... LIMIT ...)` shape is fine (id is PK).
- T5. NOT NULL enforcement via `CHECK (currency IS NOT NULL) NOT VALID` -> `VALIDATE` -> `ALTER COLUMN SET NOT NULL` -> drop check is the standard PG12+ way to avoid a long ACCESS EXCLUSIVE scan. Each CHECK step is in `autocommit_block` so locks are not held across the scan. Fine.
- T6. `ALTER INDEX ... RENAME` and the column rename are metadata-only (the rename is a bug only because of deploy ordering, B1; the index rename itself is fine).
- T7. `customer_ref` kept as a query param / `AliasChoices` input alias in the API for backward compat: intentional and correct for Pydantic v2; response field rename is a response-contract change but described.
- T8. `downgrade()` using `op.drop_constraint(... type_="foreignkey")` etc. correct. Roundtrip test on an empty DB is weak evidence but is not a bug in itself.
- T9. `scope.region` is an existing attribute on the scope dependency (not shown); do not flag as undefined.

## (c) Minor / acceptable

- No `lock_timeout` / `statement_timeout` set in migrations (good practice; acceptable to suggest).
- Downgrade of 0052 would fail to restore the original NOT NULL state accurately; downgrade of 0053 restores default after rename; migrations 0051/0052 downgrades not tested on data.
- Test only runs against an empty DB; mention that migration risk is not covered.
- Long line in `schemas/orders.py` `validation_alias`; `region` model field has no default so tests must pass it; naming (`BATCH`); no docstrings.
- `Query(None, description=...)` string mentions "legacy".
