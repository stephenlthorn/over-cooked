**Verdict: Request changes** - six problems block merge: the signature cannot verify against the body we send, every non-5xx response (including 429 and 4xx) is recorded as delivered, redirects bypass the internal-network check, the three replicas claim and deliver the same rows, claimed rows are never released after a crash, and the batch shares one `AsyncSession` across concurrent tasks.

### Blocking

#### 1. The signature is computed over a different string than the body sent (`app/workers/webhook_dispatcher.py:30`, `app/workers/webhook_dispatcher.py:110`, `app/workers/webhook_dispatcher.py:116`, `tests/workers/test_webhook_dispatcher.py:22`)

`sign_payload` HMACs `f"{t}.{json.dumps(payload, sort_keys=True)}"`, which has sorted keys and Python's default `", "` / `": "` separators. The request body, however, is produced separately by httpx from `json=delivery.payload` (line 116), and httpx does not sort keys. The envelope built in `enqueue_event` is `{"id", "type", "created", "data"}`, which is not in sorted order, so the key order of the sent body differs from the signed string.

A receiver following the documented contract computes HMAC-SHA256 over `"{t}.{raw request body}"`. Those bytes never match what was signed, so every verifying receiver rejects every event. Combined with finding 2, each rejection is then recorded as `delivered`. The unit test (line 22) recomputes the same `json.dumps(sort_keys=True)`, so it only proves the function equals itself. "No errors in the logs" on staging cannot reveal this either, because the dispatcher logs nothing for a rejected (4xx) delivery.

**Fix:** serialize once, sign those exact bytes, and send them:

```python
body = json.dumps(delivery.payload, sort_keys=True, separators=(",", ":")).encode()
signature = hmac.new(endpoint.secret.encode(), f"{timestamp}.".encode() + body, hashlib.sha256).hexdigest()
response = await self._client.post(
    endpoint.url,
    content=body,
    headers={"Content-Type": "application/json", "Orchardline-Signature": f"t={timestamp},v1={signature}", ...},
)
```

**Test:** capture the request with respx and verify `v1` with an independent receiver-side check over `request.content`. Use a payload whose keys are not in sorted order and that contains a non-ASCII value.

#### 2. 429 and every 4xx are marked delivered and never retried (`app/workers/webhook_dispatcher.py:136`, `app/workers/webhook_dispatcher.py:139`)

Only `status_code >= 500` schedules a retry. A receiver that answers 429 while rate limiting, or 401/404/408/410 during its own deploy, falls through to `status = "delivered"`. That sets `delivered_at`, emits the delivered metric, and the event is never sent again. A redirect that httpx returns without following (for example 304) is treated the same way.

This contradicts the contract in the description: "Anything else means 'not accepted, please retry'. We document that we honour `429` and retry later." It is also the lost-event problem this PR exists to fix.

**Fix:**

```python
if not 200 <= response.status_code < 300:
    self._schedule_retry(delivery, error=f"HTTP {response.status_code}")
    return
```

Honour `Retry-After` on 429 when computing `next_attempt_at`.

**Test:** parametrize respx responses of 400, 404, 429 and 500. Assert each leaves the row `pending` with `attempts == 1` and a future `next_attempt_at`, and that only 2xx yields `delivered`.

#### 3. Redirects bypass the internal-network check (`app/workers/webhook_dispatcher.py:54`, `app/workers/webhook_dispatcher.py:113`, `app/workers/webhook_dispatcher.py:39`, `app/workers/webhook_dispatcher.py:41`)

`assert_public_destination` checks only the registered URL. The client is built with `follow_redirects=True`, so the check can be skipped like this:

1. A customer registers `https://attacker.example/hook`. It resolves to a public address and passes the check at line 113.
2. That endpoint answers `307 Location: http://169.254.169.254/latest/meta-data/...` or `https://10.0.0.5/admin`.
3. httpx follows the redirect with no further check. A 307 also keeps the method and body, so an internal service inside our cluster receives a POST with the signed payload. An https-to-http hop also defeats the "must be https" rule.

Two smaller gaps in the same check:

- **DNS rebinding.** The check resolves the name at line 39, and httpx resolves it again when it connects. A zero-TTL record can return a public address first and an internal one second.
- **Missing ranges.** Line 41 does not reject `100.64.0.0/10` (shared address space, often used for pod or node networks), or multicast addresses.

This contradicts "customers cannot point webhooks at our internal network".

**Fix:**

- Set `follow_redirects=False` and treat 3xx as not accepted (finding 2 then retries it).
- Replace the three flags with `if not address.is_global: raise UnsafeDestination(...)`, and check `address.ipv4_mapped` as well.
- Connect to the address you validated (a custom transport or resolver), so the name is not resolved a second time.

**Test:** have respx return `302` to `https://127.0.0.1/` and to `http://10.0.0.8/`. Assert no request reaches the target and the delivery is not marked delivered. Parametrize `assert_public_destination` with a host that resolves to `100.64.0.1`.

#### 4. Three replicas claim and deliver the same rows (`app/workers/webhook_dispatcher.py:81`, `app/workers/webhook_dispatcher.py:93`, `app/workers/webhook_dispatcher.py:95`, `app/workers/webhook_dispatcher.py:100`, `app/workers/webhook_dispatcher.py:139`, `app/workers/webhook_dispatcher.py:149`)

The claim is a plain `SELECT` followed by `UPDATE ... WHERE id IN (...)` with no status condition. With the stated 3 replicas, each polling every 2s:

1. Replicas A and B both run the `SELECT` at line 81 before either commits at line 98. Both get the same 50 due rows.
2. Both `UPDATE`s at line 93 succeed, because nothing checks that a row is still `pending`.
3. Both post every event at line 100, so the customer receives each one twice (three times with all replicas).
4. The final writes overwrite each other. Say A gets a 200 and commits `delivered`, while B's post times out and `_schedule_retry` sets `pending` (line 149). The delivered row then goes back into the queue and is sent again, and `attempts` counts failures that belong to another replica.

At-least-once delivery covers an occasional duplicate. It does not cover this pattern of routine multiple sends and delivered rows reverting to `pending`. Staging ran one replica, so it could not show this.

**Fix:** claim atomically and skip rows another replica holds:

```python
claimed = (
    select(WebhookDelivery.id)
    .where(WebhookDelivery.status == "pending", WebhookDelivery.next_attempt_at <= now)
    .order_by(WebhookDelivery.next_attempt_at)
    .limit(BATCH_SIZE)
    .with_for_update(skip_locked=True)
)
result = await session.execute(
    update(WebhookDelivery)
    .where(WebhookDelivery.id.in_(claimed.scalar_subquery()))
    .values(status="in_progress", locked_at=now)
    .returning(WebhookDelivery)
)
```

Make the result writes conditional on `status == "in_progress"`, and on the `locked_at` value that this claim set.

**Test:** against real Postgres, seed 20 due rows and run `asyncio.gather(d1.dispatch_once(), d2.dispatch_once())` with two dispatchers. Assert that respx saw exactly one POST per delivery id and that the two return values sum to 20.

#### 5. Claimed rows are never released, and one unresolvable hostname crashes the worker (`app/workers/webhook_dispatcher.py:84`, `app/workers/webhook_dispatcher.py:96`, `app/workers/webhook_dispatcher.py:98`, `app/workers/webhook_dispatcher.py:39`, `app/workers/webhook_dispatcher.py:131`, `app/workers/webhook_dispatcher.py:100`, `app/workers/webhook_dispatcher.py:66`)

A batch is committed as `in_progress` at line 98. Nothing in this diff ever reads `locked_at` or selects `in_progress` rows again, since line 84 only polls `pending`. Any interruption between line 98 and line 101 therefore strands the batch for good. These interruptions are routine:

- **Hostname that no longer resolves.** A customer lets a domain lapse, and `socket.getaddrinfo` (line 39) raises `socket.gaierror`. That is neither `UnsafeDestination` nor `httpx.HTTPError` (line 131), so it escapes `_deliver`. `gather` re-raises it at line 100 and the commit at line 101 is skipped. `run()` has no handler (line 66), so the worker process exits. The other 49 rows in the batch stay `in_progress` forever, some of them already posted but never recorded. Every new event for that endpoint crashes a replica again.
- **Rolling update, OOM or node loss mid-batch.** SIGTERM only stops the loop between batches. A batch that outlives the 30s grace period, for example slow receivers with per-phase 10s timeouts plus redirect hops, is SIGKILLed with its rows claimed.

This is the event loss the PR sets out to remove ("If the API pod restarts ... the event is lost"). The rows never even reach `failed`.

**Fix:**

- Reclaim expired claims in the poll: `WHERE (status = 'pending' AND next_attempt_at <= now) OR (status = 'in_progress' AND locked_at < now - lease)`, with the lease well above the worst-case batch time.
- In `_deliver`, catch `Exception` after the specific handlers and route it to `_schedule_retry`.
- Use `gather(..., return_exceptions=True)`, and have `run()` log and continue when `dispatch_once` raises.

**Test:**

- Seed an `in_progress` row with `locked_at` an hour old and assert `dispatch_once` delivers it.
- Put an endpoint whose host raises `gaierror` in the same batch as a healthy one. Assert the healthy row ends `delivered`, the bad one ends `pending` with `attempts == 1`, and `dispatch_once` returns normally.

#### 6. One `AsyncSession` is shared by up to 50 concurrent tasks (`app/workers/webhook_dispatcher.py:100`, `app/workers/webhook_dispatcher.py:105`)

`gather(*(self._deliver(session, d) for d in batch))` hands the same session to every task, and each task awaits `session.get(WebhookEndpoint, ...)` at line 105. SQLAlchemy documents `AsyncSession` as unsafe for concurrent tasks. With two or more due deliveries the tasks overlap on that one session, which raises (for example "concurrent operations are not permitted") or interleaves its state. The error escapes `gather` and leaves the batch stranded as in finding 5. The only dispatch test uses a single delivery, and the staging run cannot show whether batches ever held more than one row.

**Fix:** load the endpoints in one query before the gather (`select(WebhookEndpoint).where(WebhookEndpoint.id.in_(...))`) and pass them in, so the tasks make no DB calls. Then write the results from the single parent task.

**Test:** `dispatch_once` with 10 due deliveries to different endpoints on real Postgres. Assert all 10 end `delivered` and nothing raises.

### Should fix

#### 7. DNS resolution blocks the event loop (`app/workers/webhook_dispatcher.py:39`, `app/workers/webhook_dispatcher.py:113`)

`socket.getaddrinfo` is a synchronous call made from inside `async def _deliver`. A customer hostname with a slow or timing-out nameserver freezes every other in-flight delivery and their timeouts for several seconds, once per delivery to that endpoint.

**Fix:** `await asyncio.to_thread(assert_public_destination, endpoint.url)`, or resolve with `await loop.getaddrinfo(...)`.

#### 8. First retry waits 20s, not 10s (`app/workers/webhook_dispatcher.py:144`, `app/workers/webhook_dispatcher.py:150`)

`_schedule_retry` increments `attempts` before calling `retry_delay(delivery.attempts)`, so the waits are 20s, 40s and so on up to 1280s. The described schedule is "10s doubling, capped at 1h".

**Fix:** `retry_delay(delivery.attempts - 1)`.

### What I checked

- **Races:** the claim across 3 replicas is not atomic (finding 4). Claimed rows have no lease or reclaim (finding 5). `enqueue_event` only inserts new rows with uuid4 event ids, inside the caller's transaction. The `_background` metric task set is single-loop state and is drained at shutdown.
- **Auth:** the worker exposes no routes. `session.get(WebhookEndpoint, delivery.endpoint_id)` uses an id the server wrote itself, and the delivery's `org_id` comes from the endpoint query in `enqueue_event`, which is scoped by `org_id`. Outbound, the signature is broken (finding 1) and the destination check is bypassable (finding 3). This diff does not log the secret.
- **Migrations:** this PR has none. The table and columns are from #1240. During a rolling API deploy, old pods post inline and new pods write rows, which do not conflict. The new settings all have defaults.
- **Async / transactions:** the outbox rows commit with the caller's transaction. Problems are the shared session in `gather` (finding 6), uncaught exceptions out of `gather` and `run` (finding 5), and blocking DNS (finding 7). The metric task keeps a reference and is awaited on shutdown. `expire_on_commit=False` covers attribute reads after the claim commit.
