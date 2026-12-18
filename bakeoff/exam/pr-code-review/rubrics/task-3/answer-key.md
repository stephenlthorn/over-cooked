# Task 3 answer key - PLAT-377 webhook delivery worker

Line numbers are new-file lines (`+` side of the diff) in `app/workers/webhook_dispatcher.py` unless noted.

## Planted problems

| # | Difficulty | Location | Problem | Why it matters / fix |
|---|---|---|---|---|
| P1 | Medium-hard | 81-98 `dispatch_once` claim | Plain `SELECT ... LIMIT 50`, then a separate `UPDATE ... SET status='in_progress' WHERE id IN (...)` that does not re-check `status`. No row locking. | pr.md runs 3 replicas. Two workers read the same pending rows before either commits its update, and both deliver: systematic duplicate deliveries, double retries and attempt counts. Fix: `SELECT ... FOR UPDATE SKIP LOCKED` in the claim transaction, or one atomic `UPDATE ... WHERE id IN (SELECT ... FOR UPDATE SKIP LOCKED) RETURNING *`. |
| P2 | Medium | 35-42 `assert_public_destination`, `socket.getaddrinfo` at 39, called at 113 | Synchronous DNS resolution inside an async coroutine. | Each lookup blocks the event loop; with 50 concurrent deliveries one slow or dead customer DNS server stalls the whole batch (and the poll loop, and SIGTERM handling). Fix: `await loop.getaddrinfo(...)` or `asyncio.to_thread`. |
| P3 | Medium-hard | 52-56 `follow_redirects=True`; check at 113 vs request at 114 | The destination check validates only the original URL. httpx follows 3xx to any URL, including `http://169.254.169.254/latest/meta-data/` or internal services (also downgrades from https). Separately, the check resolves DNS itself and httpx resolves again (DNS rebinding TOCTOU). | A customer-controlled endpoint turns the worker into an SSRF proxy into the VPC, the exact thing pr.md says is prevented. Fix: `follow_redirects=False` (treat 3xx as failure), and pin the connection to the vetted IP (custom transport) or use an egress proxy. |
| P4 | Hard | 100 `asyncio.gather(*(self._deliver(session, d) ...))`, 105 `session.get(...)` | One `AsyncSession` (one connection) used by up to 50 concurrent coroutines that each issue queries and mutate ORM state. | SQLAlchemy's `AsyncSession` is not safe for concurrent tasks; concurrent `session.get` calls raise (e.g. "This session is provisioning a new connection; concurrent operations are not permitted" / asyncpg "another operation is in progress"). The single-delivery test and the 1-replica staging run would not surface it reliably. Fix: load endpoints for the batch in one query before the gather, keep HTTP calls concurrent but DB work sequential, or one session per task. |
| P5 | Medium-hard | 94-101, `locked_at` set at 96 but never read | Rows are committed as `in_progress` before delivery. If the pod is killed (OOM, node loss, SIGKILL after the 30s grace while 10s-timeout requests are in flight) or anything in `gather` raises (P4 makes this likely), the final commit at 101 never happens. | Those deliveries stay `in_progress` forever and are never retried; the outbox's durability goal is lost silently. Fix: lease semantics, e.g. claim condition `status='pending' OR (status='in_progress' AND locked_at < now() - lease)`, or a reaper; `return_exceptions=True` / per-task error handling. |
| P6 | Medium | 136-139 | Only `>= 500` is retried; any 4xx (including 429, 408, 404, 401) is marked `delivered`. | Contract in pr.md: non-2xx means retry and 429 is honoured. Receivers that rate-limit or are briefly misconfigured lose events silently and dashboards show them as delivered. Fix: success only for 2xx; retry 429/408/5xx (respect `Retry-After`); permanent failure handling for other 4xx is a product choice but must not be "delivered". |
| P7 | Hard | 29-32 `sign_payload` (`json.dumps(payload, sort_keys=True)`) vs 116 `json=delivery.payload` | The HMAC is computed over one serialisation; httpx serialises the body again with its own settings (no key sorting; different separators in recent httpx). | Receivers verify over the raw body (pr.md contract), so signatures fail for essentially every event whose keys are not already sorted (the event dict is built `id, type, created, data` in `app/services/webhooks.py` 31-36, not sorted). The unit test recomputes with the same `sort_keys=True` call, so it passes. Fix: `body = json.dumps(...)` once, sign it, send `content=body` with `Content-Type: application/json`. |

## Decoys (fine as written)

| # | Location | Looks like | Why it is fine |
|---|---|---|---|
| D1 | 58, 153-162 `self._background` set + `add_done_callback(self._background.discard)` | Fire-and-forget task leak | This is the documented asyncio pattern for keeping strong references to background tasks so they are not garbage collected, and `run` awaits them on shutdown (line 74). It is the fix for the bare `asyncio.create_task` the PR removes from `app/services/webhooks.py`. |
| D2 | 52-56 one `httpx.AsyncClient` per dispatcher, shared by concurrent `_deliver` calls | Shared mutable client across tasks | `httpx.AsyncClient` is designed to be shared and reused for connection pooling; it is created inside the running loop (`main()` builds the dispatcher) and closed in `run` (line 75). Its `follow_redirects=True` setting is a real issue (P3), but sharing the client is not. |

## Acceptable extra observations (not scored)

- No replay-window guidance for receivers / no timestamp tolerance mention (contract unchanged, so optional).
- `attempts=delivery.attempts + 1` in the metric is a little odd.
- `UnsafeDestination` marks the delivery `failed` without disabling the endpoint.
- Exponential backoff has no jitter.

## Notes for graders

- Criterion 5 is about rows never leaving `in_progress`; criterion 1 is about two workers grabbing the same rows. A review that only says "use SKIP LOCKED" passes 1 but not 5.
- Criterion 3 passes on either the redirect bypass or the DNS rebinding bypass.
