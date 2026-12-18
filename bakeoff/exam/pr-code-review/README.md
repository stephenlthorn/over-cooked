# PR code review exam (3 tasks, fictional company Orchardline, FastAPI + Postgres + asyncio)
Test-taker sees tasks/task-N/request.txt and tasks/task-N/input/ (pr.md + changes.diff). Graders use rubrics/task-N/rubric.md (12 binary criteria) and answer-key.md.
Task 1 - New API endpoints with auth: public, expiring invoice share links (deps, routes, schemas, service, tests; 342 diff lines).
  Plants: cross-tenant IDOR on create, missing role check, uuid1 token, PDF route skips revoke/expiry, public view leaks internal schema, token logged, max_views race.
  Decoys: unauthenticated public routes (by design), raw text() SQL with bound params.
Task 2 - Schema migration + model change: payments to integer cents, status enum, idempotency keys (migration, model, schema, service, routes; 285 diff lines).
  Plants: amount::bigint without x100, in-place rename breaks rolling deploy, non-concurrent index, table rewrite/backfill locks, Enum names vs values, idempotency lookup not org-scoped, check-then-charge race.
  Decoys: unique index on all-NULL column, PaymentOut "drops amount" (kept via computed_field).
Task 3 - Async background worker: durable webhook dispatcher (config, service outbox, worker entrypoint, dispatcher, tests; 325 diff lines).
  Plants: replicas double-claim rows, blocking getaddrinfo, SSRF via redirects/rebinding, shared AsyncSession under gather, rows stuck in_progress, 4xx/429 marked delivered, HMAC over different bytes. Decoys: background-task set, shared httpx client.
