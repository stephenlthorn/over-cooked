**Verdict: Request changes** - Not safe to merge: every 4xx (including 429) is recorded as delivered, and the signature is computed over different bytes than the body sent.

False description claims: documented signing (#2), honouring 429 (#1), no internal destinations (#3), durable with 3 replicas (#4, #5; staging ran one).

### Blocking

#### 1. Non-2xx below 500 marked delivered - `app/workers/webhook_dispatcher.py:136-139`
**What happens:** Only `>= 500` retries. A 429, 401, 404 or 3xx falls through to `status = "delivered"`; the event is never retried.
**Fix:** `if not 200 <= response.status_code < 300: self._schedule_retry(...)`, honouring `Retry-After` on 429.
**Test:** respx returns 429; assert status `pending`, `attempts == 1`.

#### 2. Signature does not match the sent body - `app/workers/webhook_dispatcher.py:29-32`
**What happens:** `sign_payload` HMACs `json.dumps(payload, sort_keys=True)`, but line 116 sends `json=delivery.payload`, serialized by httpx in insertion order. Receivers verifying over the raw body reject every request; with #1 that rejection counts as delivered.
**Fix:** Serialize once (`body = json.dumps(payload, separators=(",", ":")).encode()`), sign `f"{t}.".encode() + body`, send `content=body` with `Content-Type: application/json`.
**Test:** In respx, recompute the HMAC over `request.content`; compare.

#### 3. Destination check bypassed by redirects - `app/workers/webhook_dispatcher.py:52-54`
**What happens:** `follow_redirects=True`, and `assert_public_destination` (line 113) checks only the first URL. A customer endpoint answers `302 Location: http://169.254.169.254/...` and the worker fetches it. DNS rebinding also passes, since the check resolves separately from the connect.
**Fix:** `follow_redirects=False` (treat 3xx as a failed attempt) and connect to the address you validated.
**Test:** respx: public URL returns 302 to `http://10.0.0.8/`; assert no request to `10.0.0.8`.

#### 4. Replicas claim the same rows - `app/workers/webhook_dispatcher.py:81-98`
**What happens:** The SELECT takes no lock and the UPDATE has no status condition. Three replicas polling every 2s read the same pending batch, all mark it `in_progress`, all deliver.
**Fix:** `.with_for_update(skip_locked=True)` on the SELECT, or `UPDATE ... WHERE status = 'pending' AND id IN (...) RETURNING id`.
**Test:** Two dispatchers run `dispatch_once` concurrently on 10 pending rows; assert 10 POSTs total.

#### 5. Batch failures strand rows in `in_progress` - `app/workers/webhook_dispatcher.py:100-101`
**What happens:** Fifty `_deliver` tasks share one `AsyncSession` (line 105), which does not allow concurrent use, so it raises. `gather` then propagates, line 101 never commits, and the rows stay `in_progress`. Nothing re-selects `in_progress`, so those events are lost.
**Fix:** Load endpoints before the gather, use `return_exceptions=True`, and reclaim `in_progress` rows with stale `locked_at`.
**Test:** Dispatch a 5-delivery batch; assert none remain `in_progress`.

### Non-blocking

#### 6. Blocking DNS on the event loop - `app/workers/webhook_dispatcher.py:39`
`socket.getaddrinfo` blocks the loop, stalling the batch. Use `await loop.getaddrinfo(...)`.

<details><summary>Checked and clean</summary>

* Races: `enqueue_event` only inserts, inside the caller's transaction.
* Authz: no endpoints in this PR.
* Migrations: none (table from #1240).
* Async: metric tasks are referenced and drained on shutdown; SIGTERM handling is correct.
* Transactions/idempotency: one event `id` shared across endpoints, so receiver dedupe works.
* Injection/input: no SQL strings; backoff math capped at 1h.

</details>
