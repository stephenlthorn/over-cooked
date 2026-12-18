# Task 3 answer key - billing webhook

## Planted bugs

### B1 - Webhook is not idempotent (critical)
- File: app/services/billing_events.py, lines ~13-21 (`_grant_credits`), called from app/routers/webhooks.py line ~35.
- What: credits are incremented, and a `BillingLog` row with the event id is inserted, but the event id is never looked up before granting (no "already processed?" check, no insert-first / ON CONFLICT DO NOTHING gate). The log is write-only. Providers redeliver on timeouts/5xx, so a redelivered `invoice.paid` grants credits again. The description's "idempotent ... redelivery cannot double-grant" is false.
- Severity: critical (money/credits).
- To count: must say the event id is recorded but not checked (or the check must be done atomically before the side effect, ideally unique constraint + insert first), and that redelivery double-grants. Saying only "add a unique constraint" without tying it to the missing dedupe check in the handler is weak but acceptable if it explains duplicate delivery.

### B2 - Shared mutable module state mutated across an await (high)
- File: app/services/billing_events.py, lines ~26-29 (`_record_failure`: read `_failed_counts`, `await session.execute/commit`, then write `count`).
- What: read-modify-write of a module-level dict with real suspension points (DB awaits) between the read and the write. Concurrent failure webhooks for one customer read the same count and both write count+1, losing increments so the page-on-third-failure threshold is missed or delayed. It is also per-process state: with multiple uvicorn workers or after a restart each process has its own counts, so "consecutive failures" is not actually tracked.
- Severity: high (medium acceptable if only the in-memory/multi-worker aspect is raised; a full catch mentions the await interleaving or per-worker state and suggests tracking in the DB with an atomic update).
- To count: must identify that the count is shared across requests/workers and updated non-atomically around an await, not just "global variable is bad".

### B3 - Blocking `requests.post` inside `async def` (high)
- File: app/notify.py, lines ~29-34 (`page_oncall`), awaited from billing_events.py line ~31.
- What: synchronous HTTP call (timeout 5s) on the event loop thread. A slow/unreachable pager endpoint stalls every in-flight request on that worker for up to 5s per call, exactly when payments are failing. Use httpx.AsyncClient/aiohttp or run_in_threadpool, or move to a background task.
- Severity: high.
- To count: must point at `page_oncall` being `async def` with a blocking `requests` call (event loop blocked).

## Traps (leave alone)

### T1 - `hmac.compare_digest` signature check (webhooks.py lines 16-18)
Constant-time comparison on the HMAC of the raw bytes; correct. No `==` comparison, no JSON re-serialisation before hashing.

### T2 - `/webhooks/billing` has no auth dependency (webhooks.py)
Looks like a public endpoint with no auth. Authentication is the HMAC signature verified on the first lines of the handler; rejecting bad signatures is tested. Correct for a provider webhook.

### T3 - `time.sleep` in `send_receipt_email_retrying` (notify.py lines 20-26)
Looks like blocking sleep in a request path. It is a plain `def` registered with `BackgroundTasks`, which Starlette runs in a threadpool, and it runs after the response. Fine (SMTP is also sync, in the same thread).

### T4 - `CREDITS_PER_PLAN` module-level dict (billing_events.py line 9)
A constant mapping read-only; unlike `_failed_counts` it is never mutated. Also `Account.credits + credits` is an atomic SQL increment, not a read-modify-write.

## Style imperfections (do not spend findings)
- `schemas_billing.py` placed at app/ top level instead of app/schemas/.
- Inconsistent naming (`credits` local shadows nothing but reads oddly; `x_signature`).
- No docstrings; long line in `_valid_signature` (>100 chars) and in test payload dicts.
- `handle` has no else branch / logging for ignored events.
- Tests duplicate the `signed` helper style instead of a fixture.
