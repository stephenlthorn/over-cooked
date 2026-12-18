**Verdict: Request changes** - Not safe to merge: the migration turns every stored dollar amount into the same number of cents and locks `payments` for the whole run.

Description claims that do not hold: a replay "returns the original payment" (#4: concurrent retries double charge); existing clients "do not break" (#1, #2). The 9s staging run scales to about 30 minutes locked at 41M rows (#3).

### Blocking

#### 1. Conversion drops the x100 - `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:25`
**What happens:** `amount::bigint` turns `12.34` into `12`, stored as 12 cents. All 41M rows are 100x too small and rounded.
**Fix:** `postgresql_using="round(amount * 100)::bigint"`.
**Test:** Migration test: seed `amount=12.34`, upgrade, assert `amount_cents == 1234`; downgrade, assert `12.34`.

#### 2. Rename ships with the code change - `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:18-26`
**What happens:** The migration runs before the 10-minute rollout, so old pods still `INSERT ... amount`. They call `processor.charge` first, then the INSERT fails: the customer is charged with no payment row.
**Fix:** Expand/contract: add nullable `amount_cents`, dual-write, backfill, switch reads, drop `amount` later.
**Test:** Run the previous release's payment tests against the migrated schema.

#### 3. Whole migration holds ACCESS EXCLUSIVE on a 41M-row table - `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:29-56`
**What happens:** In one transaction: the type change rewrites the table, the unbatched 41M-row `UPDATE` runs, `SET NOT NULL` scans, then two non-concurrent index builds. Reads and the 250 inserts/s block until commit.
**Fix:** Type change via #2; backfill `status` in batches inside `autocommit_block()`; `CHECK (status IS NOT NULL) NOT VALID`, then `VALIDATE`, then `SET NOT NULL`; `postgresql_concurrently=True` for both indexes inside `autocommit_block()`; set `lock_timeout`.
**Test:** Migrate a production-sized copy under insert load; watch insert latency.

#### 4. Idempotency check-then-charge race - `app/services/payments.py:37-40`
**What happens:** A partner retries while the first request is still in `processor.charge`. Both see no row, both charge; the second INSERT hits the unique index and returns 500 after the money moved. That is PAY-588 again.
**Fix:** Insert a `pending` row with the key first (`ON CONFLICT DO NOTHING`, commit), charge only if the insert won, then set the final status.
**Test:** `asyncio.gather` two same-key POSTs with a slow fake processor; assert one charge.

#### 5. Idempotency lookup ignores org - `app/services/payments.py:24-26`
**What happens:** `where(Payment.idempotency_key == key)` has no `org_id`. Org B sending a key org A used gets org A's payment back. Two orgs sharing a key makes `scalar_one_or_none` raise: 500.
**Fix:** `where(Payment.org_id == org_id, Payment.idempotency_key == key)`.
**Test:** Org A and org B both pay with key `k`; expect two payments.

### Verify before merge
- Are all currencies two-decimal? - if any org bills in JPY or KRW, `to_cents` charges 100x.

<details><summary>Checked and clean</summary>

* Races: none beyond #4.
* Authz: both endpoints keep `get_current_user` and scope by `org_id`; invoice ownership check unchanged.
* Migrations: new columns are nullable or constant-default; downgrade math is correct once #1 is fixed.
* Async: all calls awaited; no blocking calls added.
* Transactions/idempotency: charge then single insert, as before.
* Injection/input: `status` is an enum query param; header capped at 64 chars; `to_cents` uses Decimal with HALF_UP.

</details>
