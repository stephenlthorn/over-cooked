# Task 8 key: payouts worker (asyncio timeouts, leases, reservations)

## (a) Planted bugs

### B1. Treating a client-side timeout as a definitive failure (blocking) - ASYNC cancellation / half-written state
- File: `app/services/payouts.py` `process_payout`, the `except TimeoutError:` branch (~line 150) calling `_mark_failed`.
- `asyncio.timeout` cancels the awaiting coroutine; it says nothing about whether RailPay received and executed the request. After 30s the request body has usually been sent, so the provider may complete the payout seconds later. We then record `failed`, the reservation stops counting (the funds look available, the balance is never debited), and the merchant is told to retry. Net effect: money leaves, balance untouched, and the merchant pays out again. The ambiguous outcome must be left as `processing` (retried with the SAME idempotency key, or reconciled by querying the provider), not terminal. The description's justification ("safe because of the Idempotency-Key") only holds if the key is stable and the retry reuses it (see B4); marking `failed` and asking the user to re-request creates a new payout with a new key anyway.
- Contrast: `ProviderUnavailable` (also unknown outcome) is retried in-loop, which is at least consistent; the timeout branch is the odd one out.

### B2. Lease shorter than the worst-case processing time, no fencing (blocking) - the fix reintroduces double processing on an edge case
- Files: `app/config.py` (`payout_lease_seconds = 60`, `provider_timeout_seconds = 30`, `payout_max_attempts = 3`), `app/services/payouts.py` `claim_next` (stale reclaim, ~lines 90-110) and `process_payout` retry loop (backoff `10, 20`).
- Description facts: 30s timeout, 3 attempts, 10s/20s backoff. A single claim can legitimately run up to 3 x 30 + 10 + 20 = 110 seconds (slow 5xx responses), longer than the 60s lease, and the worker never heartbeats/renews `claimed_at`. At t=60s another worker reclaims the "stale" row (SKIP LOCKED does not help: the first worker holds no row lock, it committed the claim long ago), and both talk to the provider for the same payout. `_mark_paid`'s `WHERE status = 'processing'` does not fence by claim, so both can succeed, and the account is debited by whichever commits (the second UPDATE of the payout row matches 0 rows only if the first already set `paid`; in the interleaving where the first worker is still in-flight both provider calls were already made). Combined with B4 (random key per call) the provider cannot dedupe. The kill -9 test in the description only exercises the intended path (dead worker), not a slow live one.
- Fix: lease comfortably above the max attempt time, renew the lease while working (heartbeat), and fence the final update on `(id, claimed_at)` or a claim token/attempt number.

### B3. Reservation guarded with `FOR SHARE` instead of `FOR UPDATE` (blocking) - TRANSACTIONS / write skew, "locks the parent but..."
- File: `app/services/payouts.py` `request_payout` (~line 45: `.with_for_update(read=True)`).
- `read=True` emits `FOR SHARE`, which multiple transactions can hold at once. Two concurrent requests for the same account both take the share lock, both compute `held` (neither sees the other's uncommitted INSERT), both pass the balance check, and both insert. The account is over-reserved (available balance negative); later the worker's debit hits `ck_payout_accounts_balance` and the second payout fails, or the merchant is promised money it does not have. The description says requests "line up behind each other", which is false for a share lock. (Also, even with FOR UPDATE the design depends on the lock being on the account row because the thing inserted is a different row, which is why the lock mode matters.)
- Fix: `with_for_update()` (exclusive), or a serializable transaction with retry, or an atomic reservation counter on the account row.

### B4. Idempotency key generated per attempt (blocking) - IDEMPOTENCY KEY SCOPED WRONGLY
- File: `app/services/payouts.py` `process_payout` (~line 144: `idempotency_key=uuid.uuid4().hex` inside the retry loop).
- The key must identify the payout (e.g. `payout-{payout.id}`) so that every retry, every worker re-claim and every post-timeout re-send maps to one provider-side operation. A fresh random key per call makes the header meaningless: a 5xx that actually committed on the provider, followed by the 10s-backoff retry, pays twice; so does a lease re-claim (B2). The description relies on the header for safety.

## (b) Look-alike traps (must NOT be flagged)

- T1. `cancel_payout`: `UPDATE ... WHERE status = 'reserved'` with rowcount is an atomic conditional transition, tenant-scoped; its interaction with `claim_next` is serialized by the row lock the claim takes (`reserved -> processing` under `FOR UPDATE SKIP LOCKED`), so a cancel and a claim cannot both win.
- T2. `claim_next` uses `FOR UPDATE SKIP LOCKED` with `ORDER BY created_at LIMIT 1` and commits the status change immediately: correct claim pattern (the flaw is only the lease, B2). `payout.attempts += 1` happens under the row lock so no lost update.
- T3. `_consumer` re-raises `asyncio.CancelledError` before the broad `except Exception` and uses `async with async_session_factory()` per iteration (no shared session between consumers); `TaskGroup` usage is correct (a crashing consumer is impossible here because exceptions are logged, so the group does not tear down siblings). Lifespan cancels the runner and awaits it with `return_exceptions=True`.
- T4. `asyncio.timeout(...)` (3.11+) and `except TimeoutError` (alias of `asyncio.TimeoutError` on 3.11+): correct syntax for the Python version in use; the httpx client timeout (35s) intentionally exceeds the asyncio timeout (30s).
- T5. `_mark_paid` debits with a relative `balance_cents = balance_cents - amount` in the same transaction as the status change, and rolls back if the conditional status UPDATE matched nothing: correct and atomic. The `CHECK (balance_cents >= 0)` is a backstop.
- T6. `ProviderRejected` for 4xx marking failure immediately is right (definitive); `ProviderUnavailable` for 5xx/transport is correctly treated as unknown.
- T7. `list_payouts` orders by `created_at DESC, id` with `limit` capped by `min(limit, 200)`: fine (no offset).
- T8. Migration: all new tables; the partial index and CHECK are created with the tables (no big-table locking). `server_default` values are fine.
- T9. `request_payout` computes `held` from active payouts in SQL (`coalesce(sum)`), not in Python: correct aggregate.
- T10. `AdminScope` on create/cancel and `Scope` on list: appropriate; account lookup filters by `org_id`.

## (c) Minor / acceptable

- No metrics or alert for payouts that hit `payout_max_attempts` and stay `processing`; they are never finalized (stuck forever after 3 claims). Worth a mention but not a planted bug.
- `_mark_failed` failure path does not log; `last_error` is truncated; magic numbers (`BACKOFF_SECONDS`).
- `_consumer` sleeps 0 between payouts; `IDLE_SLEEP_SECONDS` poll rather than LISTEN/NOTIFY.
- `from_attributes` schema exposes `failure_reason` raw provider text to merchants.
- Long test names, helper `_account`, unused import `or_` style (it is used), no docstrings.
