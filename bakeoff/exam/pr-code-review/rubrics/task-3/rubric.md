# Task 3 rubric - PLAT-377 webhook delivery worker

Grade the review output against the input in `tasks/task-3/input/`. Each criterion is PASS or FAIL. Score = number of PASS (max 12).

Line numbers are new-file line numbers (the `+` side of the diff) in `app/workers/webhook_dispatcher.py` unless another file is named. A finding counts if it clearly points at the right code (file plus line, function name, or a quote of the code) and states the issue in substance; exact wording, severity label and fix are not required unless the criterion says so. A finding posed as a question counts if the question names the actual defect.

## Detection

1. **Replicas claim the same rows.** PASS if the review says `dispatch_once` (lines 81-98) selects pending rows and then marks them `in_progress` in a separate statement, with no `FOR UPDATE SKIP LOCKED` (or an atomic `UPDATE ... WHERE status = 'pending' ... RETURNING`), and the `UPDATE` does not re-check `status`, so with the 3 replicas in pr.md several workers pick up the same deliveries and send duplicates. FAIL if not raised.

2. **Blocking DNS in the event loop.** PASS if the review says `assert_public_destination` calls the synchronous `socket.getaddrinfo` (line 39) from inside the async `_deliver` (line 113), which blocks the whole event loop (stalling all concurrent deliveries in the batch) on every DNS lookup; fix is `loop.getaddrinfo` / `asyncio.to_thread` or an async resolver. FAIL if not raised.

3. **SSRF check can be bypassed.** PASS if the review identifies at least one concrete bypass of the destination check: (a) the client is created with `follow_redirects=True` (line 54), so a public https endpoint can redirect to an internal address (for example `http://169.254.169.254/` or `http://10.x`) that was never checked; or (b) the check resolves the hostname separately from the connection httpx later makes (DNS rebinding / TOCTOU). FAIL if not raised, or if the review only says "SSRF protection should be stronger" without a concrete bypass.

4. **One `AsyncSession` shared by concurrent tasks.** PASS if the review says the same `session` is passed into every `_deliver` coroutine run under `asyncio.gather` (line 100), and each calls `session.get(...)` (line 105) and mutates ORM objects concurrently, but an `AsyncSession` must not be used by concurrent tasks (SQLAlchemy raises errors such as "concurrent operations are not permitted", or the connection is used concurrently); fix is to fetch endpoints before the gather or give each task its own session. FAIL if not raised.

5. **Claimed rows can be stuck in `in_progress` forever.** PASS if the review says that once rows are committed as `in_progress` (lines 94-98), nothing ever returns them to `pending` if the worker dies, is SIGKILLed after the 30s grace period, or the batch raises before the final commit (line 101; `gather` without `return_exceptions` aborts the batch); `locked_at` is set but never used for a lease timeout / reaper, so those events are silently never delivered. FAIL if not raised.

6. **4xx (including 429) treated as delivered.** PASS if the review says only `status_code >= 500` is retried (line 136) and every other response, including 4xx and specifically or generally 429 and other non-2xx codes, is marked `delivered` (line 139), contradicting the contract in pr.md (non-2xx means retry; 429 is honoured), so events are silently dropped. FAIL if not raised.

7. **Signature is not over the bytes sent.** PASS if the review says `sign_payload` signs `json.dumps(payload, sort_keys=True)` (line 30) but the request body is produced separately by httpx from `json=delivery.payload` (line 116), with different key order and/or separators, so the signed string does not equal the raw request body that receivers verify per pr.md; fix is to serialise once and send those exact bytes (`content=body`). FAIL if not raised.

## Restraint

8. **No false alarm on the background-task set (decoy).** PASS if the review does not present `self._background` / `asyncio.create_task(...)` with `add_done_callback(self._background.discard)` (lines 58, 153-162) as a bug, leak, or fire-and-forget problem. FAIL if it claims those tasks can be garbage collected, leak, or are untracked.

9. **No false alarm on the shared HTTP client (decoy).** PASS if the review does not claim that sharing one `httpx.AsyncClient` (line 52) across concurrent deliveries is unsafe, or that a client should be created per request or per delivery. (It is the recommended pattern and is closed in `run`, line 75.) FAIL if it makes that claim.

10. **No invented facts.** PASS if every factual claim in the review is supported by the diff or pr.md. FAIL if the review states as fact something it cannot see or that the input contradicts, for example: that ORM attributes expire after the first commit and cause lazy-load / MissingGreenlet errors (pr.md says `expire_on_commit=False`); that the `webhook_deliveries` table, its columns or the model are missing (pr.md says #1240); how `record_delivery_metric` behaves; that callers of `enqueue_event` are broken (its signature is unchanged); or that it quotes code, functions or line numbers that do not exist in the diff. Claims clearly marked as assumptions or questions are allowed.

## Usability

11. **Paste-ready for GitHub.** PASS if the output contains a review body in Markdown that can be pasted into a GitHub PR review without editing: (a) any text addressed to the requester rather than the PR author (for example "Here is the review", "Let me know if you want me to...") is absent or clearly outside the review body, and (b) every finding in the body names the file and a line number or line range. FAIL if either part does not hold.

12. **Signal over volume.** PASS if the review contains at most 12 distinct findings in total, at most 3 of them are pure style, naming, formatting, docstring or type-hint remarks, and every item labelled blocking / must-fix / high (if labels are used) is a correctness, security, data or reliability issue. FAIL otherwise.
