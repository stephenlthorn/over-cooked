Here's a review you can post on Marcus's PR. It's request changes, and I'd hold it out of tomorrow's deploy window. As written, the migration would corrupt every existing payment amount and block writes to `payments` for its whole run. The idempotency change also still lets duplicate charges through and can return one org's payment to another. I reviewed from the diff and description only, with no repo checkout.

---

**Verdict: Request changes** - the migration turns every stored dollar amount into whole dollars stored as cents (a $12.34 payment becomes 12 cents). It does that while holding a lock that blocks all reads and writes on the 41M-row `payments` table, and the idempotency check still double-charges on concurrent retries.

### Blockers

**1. The amount conversion divides every existing payment by ~100 and drops the cents**
`migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:18-26`

`postgresql_using="amount::bigint"` casts the dollar value straight to an integer. A row with `amount = 12.34` becomes `amount_cents = 12`, and `PaymentOut.amount` then reports `0.12`. That happens to all 41M existing rows, in one migration, with no way back. `downgrade()` (L71) divides by 100 again, so a rollback produces `0.12`, not `12.34`. The 200k-row staging run "finished in 9s", but nothing checked the values.

**Fix:** `postgresql_using="round(amount * 100)::bigint"`. Then verify on the staging copy: `SELECT count(*) FROM payments WHERE amount_cents <> round(old_amount * 100)` against a snapshot. Fixing the expression does not fix the lock in finding 2. The safe plan below covers both.

**2. The migration holds ACCESS EXCLUSIVE on `payments` for the whole run, so no reads or writes go through**
`migrations/...b7e41c09d2aa...py:18-56`

Everything here runs in one transaction (the description confirms the default `env.py`):
- `ALTER COLUMN ... TYPE bigint` rewrites all 41M rows under ACCESS EXCLUSIVE.
- The status backfill is a single `UPDATE` of all 41M rows.
- `SET NOT NULL` does a full scan.
- Two `CREATE INDEX` builds run without `CONCURRENTLY`.

The lock from the first statement is held until the last one commits. 200k rows took 9s on staging, so a linear extrapolation to 41M is roughly half an hour, and longer under production load. All of that is a full read and write outage on `payments`. At the stated peak of 250 inserts/s, every payment request times out until it finishes. The single `UPDATE` also generates 41M rows of WAL (replica lag) and can't resume if it fails partway.

**3. Renaming `amount` breaks every old pod during the 10-minute rollout, and a code rollback**
`migrations/...b7e41c09d2aa...py:18-26`, `app/models/payment.py:28`

Migrations run before the rollout, and old pods keep serving for about 10 minutes. Old pods still map `Payment.amount`, and SQLAlchemy names every mapped column in its SELECTs and INSERTs. So once the rename commits, every `POST /payments` and `GET /payments` on an old pod fails with `column "amount" does not exist`. Rolling the code back afterwards hits the same error, because old code can't run against the new schema.

**Safe plan for 1-3, split into separate deploys:**
1. Migration A (expand): `ADD COLUMN amount_cents bigint NULL`, `ADD COLUMN status varchar(20) NULL`, `ADD COLUMN idempotency_key varchar(64) NULL`. Set `lock_timeout` first. Then build both indexes with `CREATE INDEX CONCURRENTLY` inside `op.get_context().autocommit_block()`. Code writes `amount` and `amount_cents` (and `status`) on every insert, and still reads `amount`.
2. Backfill job, outside Alembic: batches of a few thousand rows by `id` set `amount_cents = round(amount * 100)` and `status = CASE ...`. It should be resumable.
3. Migration B (contract part 1): `ADD CONSTRAINT ... CHECK (amount_cents IS NOT NULL) NOT VALID`, then `VALIDATE` in a separate transaction, then `SET NOT NULL`. Do the same for `status`. Switch reads to `amount_cents`.
4. Later release: stop writing `amount`, then drop it.

**4. Concurrent retries still double-charge, which is the PAY-588 scenario**
`app/services/payments.py:37-64`

The key is checked with a plain SELECT. The processor is charged, and only then is the row with the key inserted. A partner retry on timeout arrives while the first request is still waiting on `processor.charge`. Both requests see no existing row, and both charge the card. The second INSERT then hits `uq_payments_org_idempotency_key` and fails with an `IntegrityError` (a 500). By then the second charge has already gone through, and now there's no row recording it. The staging replay was sequential, so it couldn't show this. A test that sends two concurrent `POST /payments` with the same key and a slow fake processor would catch it.

**Fix:** claim the key before charging, and let the unique index decide:
```python
stmt = (
    pg_insert(Payment)
    .values(org_id=org_id, invoice_id=..., amount_cents=..., currency=...,
            status=PaymentStatus.PENDING, idempotency_key=idempotency_key)
    .on_conflict_do_nothing(index_elements=["org_id", "idempotency_key"])
    .returning(Payment)
)
claimed = (await session.execute(stmt)).scalar_one_or_none()
await session.commit()
if claimed is None:
    existing = ...  # scoped by org_id (see 5); return it, or 409 if still PENDING
```
Then charge, and update the row to `SUCCEEDED` (or `FAILED`) with the `processor_charge_id`. If the processor accepts an idempotency key, pass the same one through so a crash between the charge and the update can't double-charge either.

**5. The idempotency lookup isn't scoped to the org: it returns other orgs' payments, or 500s**
`app/services/payments.py:24-26`, `:38`

`get_by_idempotency_key` filters on `idempotency_key` alone. The unique index is on `(org_id, idempotency_key)`, so two orgs can legitimately hold the same key. Common client keys like order numbers or `"1"` make that likely. If org B sends a key that org A already used, org B gets org A's payment back (invoice ID, amount, charge ID), and org B's own charge is silently never made. Once two orgs share a key, `scalar_one_or_none()` raises `MultipleResultsFound`, and every request with that key 500s.

**Fix:** `where(Payment.org_id == org_id, Payment.idempotency_key == key)`. Pass `org_id` in from `create_payment`.

### Questions

- `app/services/payments.py:60` - the refund code path isn't in this diff. Does it set `status = REFUNDED`? If refunds only set `refunded_at`, every refund after this deploy keeps `status = 'succeeded'`, and finance's `?status=refunded` filter silently misses them. The same question applies to failed charges: nothing here writes `FAILED` for new rows.
- `app/services/payments.py:20-21`, `app/schemas/payment.py:31-32` - are all `currency` values two-decimal? `* 100` and `/ 100` are wrong for zero-decimal (JPY, KRW) and three-decimal (KWD, BHD) currencies, if the processor's minor units follow ISO 4217.
- `app/services/payments.py:38-40` - a replay with the same key but a different `invoice_id` or `amount` silently returns the original payment. Should that be a 422 instead, so client bugs surface?

<details><summary>What I checked</summary>

- Concurrency: idempotency check-then-charge-then-insert (finding 4), and the unique index backing it. The status default on inserts from old pods is covered by `server_default='pending'`.
- Auth / tenant isolation: the idempotency lookup is unscoped (finding 5). `create_payment` invoice ownership is unchanged. `list_payments` keeps `org_id` and adds a status filter on top.
- Migrations / deploy order: cast expression, single-transaction lock scope, backfill, SET NOT NULL, non-concurrent indexes, rename vs. old pods and rollback, downgrade correctness.
- Not verifiable from the diff: the refund and failure code paths, the processor's own idempotency support, where `create_payment` commits (L64-66 not shown), and the currency set.

</details>
