# Postgres migrations and deploy safety

A migration that runs in one second on a laptop can take the site down in production. The two
reasons are almost always the same: **locks on a big, busy table**, and **old code running
against the new schema during the rollout**. "Tested locally on a fresh DB" proves the SQL
parses; it says nothing about either.

Contents:
1. Locks: the mental model
2. How Alembic runs your migration
3. Operation-by-operation hazards and safe patterns
4. Backfills
5. Deploy order: expand, migrate, contract
6. Other migration smells
7. How to write the finding

## 1. Locks: the mental model

- Most `ALTER TABLE` forms take an **ACCESS EXCLUSIVE** lock: nothing can read or write the table
  while it's held.
- **The lock queue**: if the DDL has to wait for a long-running query (an analytics query, a
  long transaction, autovacuum in wraparound mode), every query that arrives after it queues
  behind the DDL. Even an "instant" DDL can stall all traffic to the table for as long as it waits.
  Fix: `SET lock_timeout = '2s'` (or similar) before the DDL, with retries, so it fails fast
  instead of blocking everyone.
- **Locks last until commit.** Anything that extends the transaction (a backfill, an index build,
  another table's DDL) extends how long the lock blocks traffic.
- Size matters: anything that scans or rewrites the table under a strong lock is proportional to
  table size. Use the row count from the description; if none is given and the table sounds hot
  (orders, logs, messages, audit trails), ask.

## 2. How Alembic runs your migration

- On Postgres, Alembic wraps the migration in a transaction (transactional DDL). Unless the env
  sets `transaction_per_migration=True`, **all pending migrations in one `upgrade` run share one
  transaction**. Every lock taken by any statement is held until the very end.
- So `add_column` + `UPDATE` backfill + `alter_column(nullable=False)` + `create_index` in one
  file means: the ACCESS EXCLUSIVE lock from the first DDL is held for the entire backfill and
  index build. On a large hot table, that's an outage for the whole duration, not a sequence of
  short blips.
- `CREATE INDEX CONCURRENTLY` (and `DROP INDEX CONCURRENTLY`) cannot run inside a transaction.
  In Alembic: `with op.get_context().autocommit_block(): op.create_index(..., postgresql_concurrently=True)`.
  The Alembic docs warn the transaction preceding the block is unconditionally committed, and
  recommend `transaction_per_migration=True` when using autocommit blocks.
- `ALTER TYPE ... ADD VALUE` for enums also needs an autocommit block on older Postgres, and the
  new value can't be used in the same transaction that adds it.

## 3. Operation-by-operation

| Operation | Hazard | Safe pattern |
|---|---|---|
| `ADD COLUMN` nullable, no default | Brief lock only; safe (still set `lock_timeout`) | - |
| `ADD COLUMN ... DEFAULT <constant>` | Metadata-only on PG 11+ | Fine on PG 11+ |
| `ADD COLUMN ... DEFAULT now()` / `gen_random_uuid()` (volatile) | Full table rewrite under ACCESS EXCLUSIVE | Add nullable, backfill in batches, then set default |
| `ADD COLUMN ... NOT NULL` without default | Fails outright if the table has rows | Add nullable, backfill, then enforce NOT NULL safely |
| `SET NOT NULL` (`alter_column(nullable=False)`) | Full-table scan under ACCESS EXCLUSIVE; fails if **any** NULL remains | PG 12+: `ADD CONSTRAINT c CHECK (col IS NOT NULL) NOT VALID`; `VALIDATE CONSTRAINT c` (separate transaction, weaker lock); then `SET NOT NULL` (skips the scan); drop the check. PG 18 adds `SET NOT NULL NOT VALID` + validate |
| Add FK (`create_foreign_key`) | Validates every row while holding locks on **both** tables | `ADD CONSTRAINT ... NOT VALID`, then `VALIDATE CONSTRAINT` in a separate transaction |
| Add CHECK constraint | Full scan under lock | `NOT VALID`, then `VALIDATE` |
| Add UNIQUE constraint | Builds an index under lock | `CREATE UNIQUE INDEX CONCURRENTLY`, then `ADD CONSTRAINT ... UNIQUE USING INDEX` |
| `CREATE INDEX` (no CONCURRENTLY) | Blocks all writes for the whole build | `CONCURRENTLY` in an autocommit block |
| `CREATE INDEX CONCURRENTLY` fails midway | Leaves an INVALID index that slows writes and isn't used; `IF NOT EXISTS` on retry silently skips it | Check `pg_index.indisvalid`, drop and retry |
| `ALTER COLUMN TYPE` | Usually a full rewrite (int->bigint, timestamp->timestamptz). Exceptions: varchar widening, varchar->text | New column, dual-write, backfill, switch, drop |
| `RENAME COLUMN` / `RENAME TABLE` | Instant, but every running pod using the old name breaks immediately | Expand/contract (section 5), or a view during transition |
| `DROP COLUMN` | Instant, but old pods whose ORM models still map the column break (SQLAlchemy selects every mapped column) | Deploy code that stops using it first, drop in a later release |
| `DROP TABLE` / lossy type change / `DELETE` | Irreversible | Backup or explicit sign-off; downgrade can't restore data |

## 4. Backfills

A single `UPDATE big_table SET ...` inside the migration:
- runs as one transaction over every row, holding row locks that block the application's own
  UPDATEs/DELETEs on those rows, and (in Alembic) holding any earlier DDL lock for the whole time;
- writes a huge amount of WAL, causing replica lag and table bloat;
- can't resume if it fails at 90%.

Safe pattern: schema change in one migration; backfill as a separate batched job (by primary key
ranges, a few thousand rows per transaction, resumable, optionally throttled); enforce
constraints in a later migration once the backfill is verified.

Also check the backfill's **coverage**: an `UPDATE ... FROM other_table WHERE join` leaves NULLs
for rows with no match (orphans, rows whose parent has a NULL in the source column). A following
`SET NOT NULL` then fails, and the migration aborts mid-deploy. And rows inserted by still-running
old code after the backfill won't have the value.

## 5. Deploy order: expand, migrate, contract

Find out (from the description, or ask) when migrations run relative to the code rollout. The
common setup: **migrations run first, then pods roll over for several minutes**. During that
window, old code runs against the new schema. If migrations run after deploy, new code runs
against the old schema. Either way, both versions must work with the schema in between.

Check, for every schema change in the PR:
- **Old code inserting** into a table that just got a NOT NULL column with no default: every
  insert from an old pod fails until the rollout finishes. On a high-write table, that's an
  error rate spike or lost writes for the whole rollout.
- **Old code reading/writing a renamed or dropped column**: fails immediately, on every query
  that touches the model (SQLAlchemy names every mapped column in its SELECTs and INSERTs).
- **New code requiring a column that the same PR's migration creates**, if migrations run
  after deploy.
- **Rollback**: if you roll the code back, does the old code still work with the new schema? Does
  `downgrade()` actually restore the old state, and does it lose data?

The safe sequence across separate deploys: **expand** (add nullable column / new column, code
writes both), **migrate** (backfill), **contract** (enforce NOT NULL, switch reads, drop old
column). A PR that does expand and contract in one migration, on a hot table, under a rolling
deploy, is a Blocker even if every individual statement is "correct".

## 6. Other migration smells

- **ORM models imported into migrations** (`from app.models import ...`): the migration breaks
  later when the model changes. Use `sa.table()` / `op` with literal SQL.
- **Autogenerate output used as-is**: autogenerate detects a rename as drop + add (data loss),
  misses server defaults, and won't add constraints the model doesn't declare. If the PR says
  "migration autogenerated" or "in a follow-up", check that the model itself declares the
  constraints the code relies on (a unique constraint that backs a "one per user" rule, for
  example); if the model lacks it, autogenerate will too.
- **Model and migration disagree** (nullable, index, FK, type): the next autogenerate produces a
  surprise diff, or the code assumes a constraint that doesn't exist.
- **Missing `lock_timeout`** on DDL against hot tables.
- **Index on a column used by a new query** is missing on a large table (Should fix: the new
  endpoint will seq-scan).

## 7. How to write the finding

Name the mechanism and the blast radius with the PR's own numbers: "With ~120M rows and ~800
writes/sec, the single-transaction backfill holds ACCESS EXCLUSIVE on `orders` for the entire
UPDATE plus index build; every read and write on `orders` blocks for that whole time." Then give
the concrete safe sequence, split into the separate PRs/deploys it needs. If several steps in the
same migration share the root cause (one transaction, no expand/contract), group them into one or
two findings with the full safe plan rather than one finding per line.
