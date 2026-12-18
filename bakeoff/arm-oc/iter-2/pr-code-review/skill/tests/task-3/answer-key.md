# Task 3 key: Paykit webhook, credits, outbox worker (asyncio)

## (a) Planted bugs

### B1. Dedupe row is committed in its own transaction before processing: failed events are lost (blocking) - IDEMPOTENCY / transaction boundary
- Files: `app/routers/webhooks.py` `_claim_event` (~line 41-49, `await session.commit()`) and the call site in `paykit_webhook` (~line 70-77); `app/services/webhook_processing.py` `handle_event`.
- Class: idempotency gap / transaction boundary splits one logical operation.
- The unique-insert is committed immediately, then `handle_event` runs in later transactions. If handling fails (DB error, `UnknownCustomer` because the account row is not linked yet, a crash/deploy between the two commits, a timeout), the handler returns 500 and Paykit retries - but the retry finds the committed `webhook_events` row, hits the `duplicate` branch, returns 200, and the purchase is never credited. The customer paid and got nothing, silently, and Paykit stops retrying. The `processed_at` column is written but never consulted, so the information needed to do this right exists and is ignored.
- Fix: claim + process + mark processed in one transaction (insert is rolled back if processing fails), or on a duplicate re-process when `processed_at IS NULL` (with a row lock).
- The description's claim that "our handler returns 500 on errors so those retries do happen" is false in effect.

### B2. Credit grant is an ORM read-modify-write racing with the atomic `consume_credits` (blocking) - RACE across files
- Files: `app/services/webhook_processing.py` `grant_credits` (~line 27-29: `account.credits += amount`); `app/services/credits.py` `consume_credits` (atomic `credits = credits - :n`, visible in the diff).
- `account.credits += amount` loads the balance into Python and flushes `UPDATE accounts SET credits = :absolute_value WHERE id = :id`. Any `consume_credits` (a separate request/worker) that commits between the SELECT of `_account_for_customer` and this UPDATE is overwritten: the consumed credits are refunded for free, ledger no longer matches balance. Ledger/balance drift is the opposite of the description's claim ("same transaction that writes the ledger row so ledger and balance can't drift").
- Fix: `UPDATE accounts SET credits = credits + :n WHERE id = :id` (or `SELECT ... FOR UPDATE`).
- Subtle: the same-transaction point does not help because READ COMMITTED does not protect a read-then-write.

### B3. Blocking `requests` call executed on the event loop (should-fix) - ASYNC, hidden in a helper
- File: `app/services/receipts.py` (`_post_to_mailer` is a sync `def` using `requests.post(timeout=10)`, called directly inside `async def send_receipt`, ~line 20-30).
- The call site looks innocuous (`await`-less call to a plain helper). It blocks the whole event loop for up to 10s per receipt (all in-flight webhooks, API requests, and the outbox loop stall). A mailer slowdown during a burst of purchases freezes the service and makes Paykit's own 10s timeout fire, causing retries. Fix: `httpx.AsyncClient` (already available on `app.state.http`) or `await asyncio.to_thread(...)`.

### B4. Fire-and-forget `asyncio.create_task` with no reference or error handling (should-fix) - ASYNC
- File: `app/services/webhook_processing.py` `handle_checkout_completed` (~line 47-48).
- The event loop only keeps a weak reference to tasks; the task can be garbage collected mid-flight, and any exception (mailer 500, `raise_for_status`) is only logged as "Task exception was never retrieved" at GC. There is no retry, so a failed receipt is silently lost, and because of B1 the event is already marked processed. Fix: keep a set of tasks with `add_done_callback(discard)`, or put the receipt in the outbox (which already exists in this PR), which is the transactional, retried way. (Compare with the lifespan code, which does keep a reference.)

## (b) Look-alike traps (must NOT be flagged)

- T1. `consume_credits` (`UPDATE ... WHERE credits >= :n SET credits = credits - :n` with `rowcount` check) is a correct atomic conditional update. The change only adds `ref`.
- T2. `/webhooks/paykit` has no user auth by design; signature verification is the auth. `hmac.compare_digest` is used; timestamp tolerance prevents replay; body is verified as raw bytes before `model_validate_json`. `parts.get("v1", "")` for a missing v1 is handled (compare fails).
- T3. `_deliver` uses `SELECT ... FOR UPDATE SKIP LOCKED` per message, so multiple workers do not double-deliver; holding the row lock across the Slack HTTP call is acceptable here (short timeout, per-row).
- T4. `outbox_loop`: `asyncio.gather(..., return_exceptions=True)`, each `_deliver` opens its own session (no shared `AsyncSession` across concurrent tasks), `CancelledError` is re-raised before the broad `except Exception`, and the lifespan keeps a reference to the loop task, cancels and awaits it. All correct.
- T5. Shared module-level `httpx.AsyncClient` created in lifespan and stored on `app.state`: correct pattern.
- T6. `purge_delivered` uses an f-string in `text()`, but `OUTBOX_TABLE` is `OutboxMessage.__tablename__` (a constant). No injection.
- T7. The outbox row is added in the same transaction as the credit grant (transactional outbox) - correct design.
- T8. `datetime.fromtimestamp(ts, tz=timezone.utc)` is timezone-aware: correct.
- T9. Webhook response path for unknown event types returns 200 and stamps `processed_at`: intended.
- T10. Migration creates only new tables/partial index: safe.
- T11. Using `pg_insert(...).on_conflict_do_nothing(...)` + `rowcount == 1` is a valid atomic dedupe primitive (the flaw is only where it is committed, B1).

## (c) Minor / acceptable

- `_claim_batch` has no lock (fine, `_deliver` locks); no backoff between retries (attempts only increment); `attempts` ORM increment is under the row lock so fine.
- `purge_delivered` every 720 ticks (~1h) and is executed from every worker; harmless.
- Parsing `header.split(",")` of signature is naive (multiple `v1` values from key rotation would be collapsed by `dict`).
- Receipt email idempotency relies on the mailer honoring `idempotency_key`.
- Naming (`l` in test comprehension), missing docstrings, `UnknownCustomer` mapped to 500 rather than 4xx/ack.
- `requests` not in the async stack; dependency note.
