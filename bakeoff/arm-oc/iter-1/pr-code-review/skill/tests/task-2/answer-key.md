# Task 2 answer key - orders migration + admin router

## Planted bugs

### B1 - NOT NULL column added without a default/backfill (high)
- File: migrations/versions/0042_orders_region_fulfillment.py, line 20 (`op.add_column(TABLE, sa.Column("region", ..., nullable=False))`).
- What: adds a NOT NULL column with no `server_default` to a table the description says has ~80M rows. On any non-empty table Postgres rejects the ALTER ("column contains null values"), so the migration fails on staging/prod; the author only tested on a fresh dev DB. The description's "existing rows get region filled on first open, no backfill needed" is false - nothing in the diff does that, and the model column has no default either.
- Severity: high (deploy-blocking; the "fix" people reach for - a default plus table rewrite or one-shot UPDATE - is itself risky on 80M rows, so the correct answer is add nullable/with server_default, backfill in batches, then set NOT NULL).
- To count: must say the NOT NULL add without default/backfill fails or locks on a populated table and contradicts the description's "no backfill needed". Pointing only at "index" or "style" does not count.

### B2 - Column rename shipped in the same deploy as the code that depends on it (high)
- File: migrations/versions/0042_...py line 21 (`alter_column(... new_column_name="fulfillment_status")`), together with app/models/order.py and app/schemas/order.py renames.
- What: the rename is applied by the migration and the ORM now uses `fulfillment_status`. During a rolling deploy (or rollback) old pods still query `orders.status` and new pods query `fulfillment_status`; one of them errors for the whole window. Not "zero downtime", contradicting the description. Rename is metadata-only so it is fast, but it is not backward compatible.
- Severity: high.
- To count: must flag that renaming a column in the same release as the code change breaks old/new app versions during rollout (expand/contract: add new column, dual-write, migrate, drop later) and challenge the "fully backward compatible" claim.

## Traps (leave alone)

### T1 - `CREATE INDEX CONCURRENTLY` (migration line 22-23)
Looks risky because CONCURRENTLY cannot run in a transaction. It is correctly wrapped in `op.get_context().autocommit_block()` and uses IF NOT EXISTS. Correct; downgrade also drops concurrently inside autocommit_block.

### T2 - f-string SQL in the migration (line 23, downgrade line ~28)
Looks like SQL built by f-string. Only module constants `TABLE` and `INDEX` are interpolated, no user input; DDL identifiers cannot be bound parameters anyway.

### T3 - admin routes have no per-handler auth, and `get_order` has no tenant filter (admin_orders.py lines 12-16, 46-51)
Auth is applied once via `dependencies=[Depends(require_staff)]` on the router, and the test `test_non_staff_is_rejected` covers it. Staff endpoints are intentionally cross-tenant, so no tenant filter is the design, not an IDOR.

### T4 - ship_order: conditional UPDATE then commit, then notify (lines 54-72)
The update is an atomic conditional `UPDATE ... WHERE fulfillment_status IN (...) RETURNING` so double-ship races are handled via the rowcount/None check, and the side effect (notification) runs after the commit, which is the correct order. Not a race and not side-effect-before-commit.

## Style imperfections (do not spend findings)
- `fulfillment_status` filter param name is verbose and `list_orders` lacks docstrings.
- `notify_shipped(...)` call wraps awkwardly / mixed formatting.
- Region set `REGIONS` is hardcoded in the router rather than an enum.
- Migration docstring missing explanation; revision ids are sequential ints.
- Tests do not cover the region filter 422 path.
