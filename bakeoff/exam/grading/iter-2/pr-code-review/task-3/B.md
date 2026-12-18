Here are review comments you can post on Ines's PR. It's request changes: four of the findings are blockers. Three of them mean customers still lose events, which this PR is meant to stop. The fourth lets a customer use the worker to reach internal addresses. I reviewed from the diff and description only, with no repo checkout.

---

**Verdict: Request changes** - receivers can never verify the signature, and 4xx/429 responses count as "delivered". One unreachable customer domain stalls the worker and strands its batch. And `follow_redirects=True` gets past the internal-network check, so events still get lost and the SSRF guard can be bypassed.

### Blockers

**1. The signature is computed over different bytes than the ones sent, so no receiver can verify it**
`app/workers/webhook_dispatcher.py:29-32`, `:110-122`

`sign_payload` signs `json.dumps(payload, sort_keys=True)`, but the request body comes from httpx's `json=delivery.payload`. httpx does its own `json.dumps`, which does not sort keys and does not use the same separators. The event dict is built as `id, type, created, data`, while the signed string is ordered `created, data, id, type`. So the raw body never matches the signed string. Every receiver that follows the documented contract (HMAC over `"{t}.{raw request body}"`), including the official SDKs, rejects every webhook. `test_signature_matches_documented_scheme` re-runs `sign_payload`'s own serialization, so it can't catch this.

**Fix:** serialize once, then sign and send those exact bytes:
```python
body = json.dumps(delivery.payload, separators=(",", ":")).encode()
signature = hmac.new(endpoint.secret.encode(), f"{timestamp}.".encode() + body, hashlib.sha256).hexdigest()
response = await self._client.post(endpoint.url, content=body,
    headers={"Content-Type": "application/json", "Orchardline-Signature": f"t={timestamp},v1={signature}", ...})
```
Add a test that captures the request body in `respx` and verifies the header against `request.content`.

**2. Any 4xx, including 429, is recorded as delivered and never retried**
`app/workers/webhook_dispatcher.py:136-141`

Only `>= 500` schedules a retry. Everything else, including a 401 from a failed signature check, 404, 408 and 429, falls through to `status = "delivered"`. The contract says any non-2xx means "not accepted, please retry", and that 429 is honoured. Combined with finding 1, every event to a verifying receiver gets a 401, is marked delivered, and is dropped. That also explains why staging showed "no errors in the logs".

**Fix:** treat only `200 <= status < 300` as delivered and retry everything else. For 429 (and 503), use `Retry-After` when present, clamped to the max backoff. If you want 410 to mean "endpoint gone", make that an explicit `cancelled`, not `delivered`.

**3. Redirects bypass the internal-network check (SSRF)**
`app/workers/webhook_dispatcher.py:35-42`, `:52-56`

`assert_public_destination` only checks the configured URL. The client is created with `follow_redirects=True`, so a customer can point their webhook at `https://attacker.example/hook`, which answers with `302 Location: http://169.254.169.254/latest/meta-data/...` or an internal service. The worker follows the redirect from inside the cluster, over plain http, with no check. Separately, the address filter misses ranges that are not private but are still internal or special: `100.64.0.0/10`, `0.0.0.0`, reserved and multicast addresses, and on older Python IPv4-mapped IPv6 such as `::ffff:10.0.0.8`. And the check resolves DNS separately from httpx, so a DNS-rebinding host can pass the check and then resolve to `10.x` for the real connection.

**Fix:** `follow_redirects=False` (a 3xx is then just a non-2xx and gets retried under finding 2). Reject any address where `not address.is_global`. For rebinding, connect to the IP you validated (a custom transport or resolver that pins it), or enforce egress at the network layer for the `webhook-dispatcher` pods. `socket.getaddrinfo` is also a blocking call on the event loop, which stalls every in-flight delivery in the batch. Use `await loop.getaddrinfo(...)`.

**4. One unreachable endpoint crashes the poll loop and leaves the batch stuck in `in_progress` forever**
`app/workers/webhook_dispatcher.py:79-102`, `:104-133`, `:63-76`

There are three ways a single batch can fail:
- If a customer's domain stops resolving, `socket.getaddrinfo` raises `socket.gaierror`. That is an `OSError`, not `UnsafeDestination` or `httpx.HTTPError`, so it escapes `_deliver`.
- All up to 50 `_deliver` calls share one `AsyncSession` inside `gather`, and each does `await session.get(...)`. SQLAlchemy does not allow concurrent operations on one `AsyncSession`. Once a batch has more than one row, this raises `InvalidRequestError` or corrupts session state. The happy-path test dispatches one row, and one staging replica at a low rate mostly saw batches of one.
- `run()` has no `try/except`, so any of these exceptions, or a DB blip, ends the process.

When that happens, the rows already flipped to `in_progress` (L93-98) are never reset. Nothing in the diff ever reclaims rows by `locked_at`. Every event in that batch is lost silently, including the ones that were actually posted. The dead domain stays in the next batch, so the crash repeats on every restart.

**Fix:**
- Give each delivery its own session (`async with self._session_factory() as s:` inside `_deliver`, loading the delivery by id), or deliver sequentially.
- Catch `Exception` per delivery and route it to `_schedule_retry`.
- Wrap the loop body in `run()` in try/except with logging and a backoff.
- Add a reaper: `UPDATE webhook_deliveries SET status='pending' WHERE status='in_progress' AND locked_at < now() - interval '5 minutes'`.

### Should fix

**5. With 3 replicas, the same delivery is routinely claimed and sent more than once**
`app/workers/webhook_dispatcher.py:81-98`

The claim is a plain `SELECT ... ORDER BY next_attempt_at LIMIT 50` followed by `UPDATE ... WHERE id IN (...)`. The UPDATE does not re-check `status = 'pending'`. All three replicas poll the same head of the queue every 2s, so overlapping claims are the normal case: each replica posts the same event. Retry state also gets overwritten. For example, replica A marks a row `delivered`, then replica B's timeout sets it back to `pending`, and it gets sent again later. `attempts += 1` loses updates, so the 8-attempt cap can be exceeded. The contract allows duplicates, but this multiplies customer traffic and leans hard on every receiver's dedupe. Staging ran one replica, so it couldn't show this.

**Fix:** claim atomically:
```sql
UPDATE webhook_deliveries SET status='in_progress', locked_at=now()
WHERE id IN (SELECT id FROM webhook_deliveries
             WHERE status='pending' AND next_attempt_at <= now()
             ORDER BY next_attempt_at LIMIT 50 FOR UPDATE SKIP LOCKED)
RETURNING *;
```
Write results back with `WHERE id = :id AND status = 'in_progress'`.

### Questions

- `app/services/webhooks.py:14-49` - `enqueue_event` used to fire immediately. Now it only `add_all`s rows and relies on the caller to commit afterwards. Do all existing callers commit *after* calling it? A caller that commits first and then enqueues will silently drop the event. Those call sites aren't in the diff.
- `app/workers/webhook_dispatcher.py:45-46`, `:144-150` - after the increment, the first retry waits 20s, not 10s. With 8 attempts the total retry window is about 42 minutes, so the 1h cap is never reached. An endpoint down for an hour still loses the event permanently. Is that window what the escalating customers need?

<details><summary>What I checked</summary>

- Concurrency: queue claim across 3 replicas (finding 5), the shared `AsyncSession` under `gather` (finding 4), lost updates on `attempts`, the background metric tasks (referenced and drained on shutdown, fine), and SIGTERM handling (the in-flight batch finishes within the 10s timeout, inside the 30s grace).
- Auth / security: signature construction vs. the documented contract (finding 1), the SSRF guard, redirects, address ranges and DNS rebinding (finding 3), the secret comparison (none here; receivers verify).
- Delivery semantics: status-code handling vs. the documented retry contract (finding 2), stranded `in_progress` rows (finding 4), backoff math.
- Migrations / deploy order: none in this PR (the table comes from #1240).
- Not verifiable from the diff: `enqueue_event` call sites and their commit order, indexes on `webhook_deliveries (status, next_attempt_at)`, the httpx version (the signature mismatch holds either way, because only the signed side sorts keys).

</details>
