**Verdict: Request changes** - six problems block merge: the migration corrupts every existing amount, it locks the 41M-row `payments` table, it breaks the old pods that keep serving during the rollover, and it writes status values the model cannot read; the idempotency check can still double-charge on a timeout retry, and it can return another org's payment.

### Blocking

#### 1. `amount::bigint` converts dollars to whole dollars, not cents (`migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:25`, `app/schemas/payment.py:32`, `app/services/payments.py:44`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:71`)

The `USING` clause casts the dollar value to an integer without multiplying by 100. It rounds instead:

- A row with `amount = 49.99` becomes `amount_cents = 50`.
- `PaymentOut.amount` (`schemas/payment.py:32`) then reports `0.50`.
- A row with `1200.00` becomes `1200`, which the API reports as `12.00`.

Every historical row is understated about 100x, and the cents are lost for good. New rows are correct, because `to_cents` multiplies by 100 (`services/payments.py:44`), so the column ends up holding two units. The downgrade divides by 100 again (line 71), so rolling back cannot recover the original values.

This contradicts "PaymentOut keeps returning `amount` ... so existing API clients do not break". The 200k-row staging run checked how long the migration took, not the values it produced.

**Fix:** `postgresql_using="round(amount * 100)::bigint"`. In practice this conversion belongs in the batched backfill described in finding 3.

**Test:** a migration test that inserts `49.99`, `0.01` and `1200.00`, runs `upgrade`, and asserts `amount_cents` is `4999`, `1` and `120000`. Then run `downgrade` and assert the original values come back.

#### 2. A timeout retry still double-charges (`app/services/payments.py:38`, `app/services/payments.py:46`, `app/services/payments.py:64`, `app/models/payment.py:21`)

The key is checked first, the processor is charged, and only then is a row with the key inserted. That leaves a window for exactly the PAY-588 case:

1. Request A arrives with key K. The lookup at line 38 finds nothing, and A awaits a slow `processor.charge` (line 46).
2. The partner times out and retries with K. Request B's lookup at line 38 also finds nothing, because A has not inserted its row yet.
3. B charges the card again. **The customer is charged twice.**
4. A inserts its row. When B's row from line 64 is flushed, it violates `uq_payments_org_idempotency_key` with an `IntegrityError` that nothing in this diff handles. The second charge has no payment row, and B fails with an error. The partner sees an error and may retry again.

A charge that succeeds but whose insert or commit never completes (a cancelled request, a pod killed mid-rollover) leaves no row at all, so the next retry charges again for the same reason. This contradicts "a replay returns the original payment instead of charging again": that only holds when the first request has already committed. The staging test was a sequential replay, which cannot show this.

**Fix:** reserve the key before charging, in its own committed transaction:

```python
stmt = (
    insert(Payment)
    .values(org_id=org_id, invoice_id=invoice.id, amount_cents=amount_cents,
            currency=body.currency, status=PaymentStatus.PENDING,
            idempotency_key=idempotency_key)
    .on_conflict_do_nothing(index_elements=["org_id", "idempotency_key"])
    .returning(Payment.id)
)
payment_id = (await session.execute(stmt)).scalar_one_or_none()
await session.commit()
if payment_id is None:
    ...  # another request owns K: return its row, or 409 while it is still PENDING
```

Charge only after winning the insert. Then set `status` to `SUCCEEDED` or `FAILED` and record `processor_charge_id`. If `ProcessorClient.charge` accepts an idempotency key, forward K to it as well, so that a crash between the charge and the update is also covered.

**Test:** against real Postgres, `asyncio.gather` two `create_payment` calls with the same org and key, using a fake processor whose `charge` sleeps. Assert one `charge` call, the same payment id returned to both, and no exception.

#### 3. The migration locks `payments` for the whole rewrite, backfill and index builds (`migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:18`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:29`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:39`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:50`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:56`)

The description says `env.py` runs each migration in one transaction, so every lock below is held until the end:

1. The `numeric` to `bigint` type change at line 18 is not binary-coercible. It takes ACCESS EXCLUSIVE and rewrites all 41M rows and their indexes. Reads and writes on `payments` block from this point on.
2. Still holding that lock, line 29 runs one `UPDATE` over all 41M rows, which writes the table a second time.
3. Line 39 scans the whole table to `SET NOT NULL`.
4. Lines 50 and 56 build two indexes without `CONCURRENTLY`.

9s for 200k rows scales to tens of minutes at 41M rows. At 250 inserts/s, every `POST /payments` and `GET /payments` queues behind the lock until it times out, and partners retry into the same queue. If the Job is killed, everything rolls back and the next attempt starts over. The downgrade (line 64) is another full rewrite under the same lock.

**Fix:** split this into expand/contract steps:

- **`amount_cents`:** add it as a nullable `BIGINT` and keep `amount`. Backfill `round(amount * 100)` in id-range batches outside the DDL transaction, in a separate migration using `autocommit_block()` or a job. New code writes both columns until the backfill is done.
- **`status`:** add it as nullable with the server default. Backfill it in batches. Then add `CHECK (status IS NOT NULL) NOT VALID`, run `VALIDATE CONSTRAINT`, and only then `SET NOT NULL`, which skips the scan.
- **Indexes:** build both with `postgresql_concurrently=True` inside `with op.get_context().autocommit_block():`.
- **`lock_timeout`:** set it on the short DDL steps that remain, so they fail fast instead of queueing traffic.

**Test:** run the migration against a multi-million-row copy while a writer inserts continuously, and assert the writer's maximum latency stays under a bound.

#### 4. Renaming `amount` breaks the old pods that serve for 10 minutes, and any code rollback (`migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:21`, `app/models/payment.py:28`)

The pre-deploy Job commits the rename, and then old pods keep serving for about 10 minutes. Their model still maps `amount`, so on those pods:

- Every `GET /payments` fails with `column "amount" does not exist`.
- Every `POST /payments` charges the card through the old Decimal path first, then fails at the insert. The customer is charged and no row exists.
- The partner retries on the error, and old pods have no idempotency key, so the retry charges again.

Rolling the image back after the migration has run fails the same way until someone runs the downgrade, which is itself a full rewrite (finding 3).

**Fix:** this is the same expand/contract as finding 3. This release adds `amount_cents` and keeps writing `amount`. Reads switch once the backfill is done. `amount` is dropped in a later release.

**Test:** apply the new migration, then run the previous release's insert and list queries against that schema and assert they succeed.

#### 5. Idempotency lookup ignores `org_id`, so one org can get another org's payment (`app/services/payments.py:25`, `app/services/payments.py:26`, `app/services/payments.py:39`, `app/services/payments.py:42`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:53`)

The unique index allows the same key once per org, but the lookup filters on the key alone. It also runs before the invoice ownership check at line 42. Two failures follow:

- **Cross-org leak.** Org A pays with `Idempotency-Key: order-1001`. Org B then sends `order-1001`. Line 25 finds org A's row, and line 40 returns it. Org B receives org A's payment id, invoice id, amount, status and charge id. Org B's own payment is silently never charged, but the response reports success.
- **500 for both orgs.** Once both orgs have a row with that key, `scalar_one_or_none()` at line 26 raises `MultipleResultsFound`. Every retry with that key returns 500 for both orgs.

**Fix:**

```python
async def get_by_idempotency_key(session: AsyncSession, org_id: uuid.UUID, key: str) -> Payment | None:
    result = await session.execute(
        select(Payment).where(Payment.org_id == org_id, Payment.idempotency_key == key)
    )
    return result.scalar_one_or_none()
```

**Test:** org A and org B each create a payment with the same key. Assert each gets its own payment and its own charge, and that retries from both return their own row without raising.

#### 6. Backfilled status values cannot be read by the model (`app/models/payment.py:31`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:33`, `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py:44`, `app/services/payments.py:60`, `app/services/payments.py:78`)

`Enum(PaymentStatus, native_enum=False, length=20)` has no `values_callable`. By default SQLAlchemy stores and reads the member names (`SUCCEEDED`, `REFUNDED`, ...), not the `.value` strings. The migration, however, writes the lowercase values `'succeeded'`, `'refunded'`, `'failed'`, and its server default is `'pending'`. This causes three failures:

- **Loading backfilled rows fails.** `list_payments` raises `LookupError: 'succeeded' is not among the defined enum values`. `GET /payments` returns 500 for every org with historical payments in its latest 100.
- **The column holds two spellings.** New payments are written as `SUCCEEDED` (line 60).
- **The finance filter misses history.** `GET /payments?status=refunded` compares against `'REFUNDED'` (line 78) and never matches a backfilled refund.

**Fix:** `Enum(PaymentStatus, native_enum=False, length=20, values_callable=lambda e: [m.value for m in e])`. This keeps the stored values lowercase, matching the backfill and the `'pending'` server default.

**Test:** after `upgrade`, insert a row with raw SQL `status = 'refunded'`. Call `GET /payments?status=refunded` and assert 200 with that row returned. Also create a payment through the API and assert the raw column value is `'succeeded'`.

### Should fix

#### 7. A reused key with a different body silently returns the old payment (`app/services/payments.py:39`, `app/services/payments.py:40`)

A client that reuses key K for a different invoice or amount gets the earlier payment back with a success status. It is never charged for the new one and believes the new invoice is paid. Nothing ties the key to the request.

**Fix:** on a hit, compare `invoice_id`, `amount_cents` and `currency` with the stored row (or a stored hash of them), and return 422 on mismatch.

#### 8. An empty `Idempotency-Key` header counts as a key (`app/api/routes/payments.py:20`, `app/services/payments.py:37`)

The header has no `min_length`, and the service checks `is not None`. A client that sends an empty `Idempotency-Key:` header stores `""` with its first payment. Every later payment sent with an empty header returns that first payment and is never charged. Until finding 5 is fixed, this applies across orgs too.

**Fix:** `Header(default=None, alias="Idempotency-Key", min_length=1, max_length=64)`.

### Verify before merge

- This diff only ever writes `SUCCEEDED` (`app/services/payments.py:60`). The refund path that sets `refunded_at` is not in the diff. If it does not also set `status = REFUNDED`, refunds issued after this deploy stay `succeeded`, and `GET /payments?status=refunded` (`app/services/payments.py:78`) only finds the backfilled ones.

### What I checked

- **Races:** the idempotency path is lookup, then charge, then insert, so concurrent retries double-charge (finding 2). The lookup is not scoped to the org (finding 5). `list_payments` is read-only. There is no module-level state.
- **Auth:** both routes keep `get_current_user`. `list_payments` and the new status filter are scoped by `user.org_id`. The invoice ownership check at `app/services/payments.py:42` is intact on the charge path, but the replay path skips it and the key lookup crosses orgs (finding 5). `status` cannot be set by the client.
- **Migrations:** each operation was checked against 41M rows, one transaction per migration, and a 10-minute rollover with old pods serving. Results: wrong cents conversion (finding 1), a rewrite plus full-table `UPDATE`, a `NOT NULL` scan and non-concurrent indexes under ACCESS EXCLUSIVE (finding 3), a rename that breaks old pods and rollback (finding 4), and enum spelling (finding 6). Adding nullable `idempotency_key` and the unique index over all-NULL keys are safe apart from the lock. Apart from the enum spelling, the model and the migration agree on names, types and index definitions.
- **Async / transactions:** every coroutine is awaited, there are no background tasks, and there is no shared session. The charge is an external effect with no recorded intent before it (folded into finding 2).
