# Hunt list

One section per defect class. Each entry gives the shape in a diff, the failure path you must be able to write before reporting it, the fix, and the test that would catch it. Each section ends with look-alikes to leave alone. A pattern match is a lead; it becomes a finding only when you can write the failure path from lines in the diff (plus facts stated in the PR description).

Sources are listed in recipe-card.md. Postgres lock facts are from the ALTER TABLE and explicit-locking pages of the Postgres docs; check them there if the team runs an unusual version.

## S - System facts that change what is a bug (read first, every PR)

The description often states facts about the running system. Write them down before hunting, because they turn correct-looking code into bugs:

| Fact stated | What it breaks |
|---|---|
| More than one worker, pod or replica ("4 uvicorn workers", "3 pods", "autoscaled") | Any in-process state used for correctness: module-level dicts, `functools.lru_cache`, in-memory rate limits, `asyncio.Lock`, dedupe sets, counters. Each process has its own copy; the lock protects nothing across processes |
| A large or hot table ("80M rows", "orders is our busiest table") | Every migration step that scans or rewrites under a strong lock (section M) |
| Old clients still call the old shape ("mobile app still on v1", "partners use the CSV export") | Renamed or removed fields, changed defaults, changed pagination or sort order, newly required params |
| Rolling deploys, blue/green, or "old pods drain for N minutes" | Code and schema must work in both orders: old code with new schema, new code with old schema |
| A retrying caller (payment provider webhooks, queue redelivery, client retries on timeout) | Any non-idempotent effect (section T) |
| A claim of safety ("this is atomic", "wrapped in a transaction so it's safe", "only admins can reach this") | Treat as a hypothesis; find the lines that make it true or false |

If a fact you need is not stated (table size, worker count), do not assume the safe answer for a migration or shared-state finding: say "on a large table" / "with more than one worker" in the failure path.

## R - Races and shared state

Ask for every write: can two requests, tasks, workers or pods run this at once, and what does each read before it writes? Postgres's default isolation is READ COMMITTED: each statement sees data committed before it began, so a read followed by a write in the same transaction does not stop another transaction changing the row in between.

| Bug | Shape | Failure path | Fix | Test |
|---|---|---|---|---|
| R1 Lost update / check-then-act | Value read (ORM load, SELECT), checked or computed in Python, written back as an absolute value: `obj.balance = obj.balance - n`, `if used < quota: used += 1` | Two requests read the same value, both pass the check, the second write overwrites the first (overspend, quota exceeded, counter low). "It's in one transaction" does not help under READ COMMITTED | Atomic conditional UPDATE (`SET x = x - :n WHERE id = :id AND x >= :n`, check rowcount or RETURNING), or `with_for_update()` on the read the decision depends on | `asyncio.gather` N concurrent calls against real Postgres; assert final value |
| R2 Lock on the wrong row | `with_for_update()` on a parent (account, org, invoice) while the row actually updated or the aggregate actually checked is a different row or a SUM over child rows; or a second code path updates the same row without taking the lock | Paths that don't take the same lock still interleave; the lock serializes nothing that matters | Lock the row that holds the invariant, in every path that writes it, or make the write conditional in SQL | Run the two different paths concurrently |
| R3 Lookup-then-insert | `scalar_one_or_none()` then `session.add` if missing | Both requests see "missing" and both insert: duplicates, or a unique violation surfacing as a 500 | Unique constraint plus `INSERT ... ON CONFLICT`, or catch IntegrityError and re-read | Two concurrent creates with the same key |
| R4 ON CONFLICT that does not do what it claims | `on_conflict_do_nothing()` then using the returned row (none is returned on conflict); conflict target that is not the constraint that actually collides; `on_conflict_do_update` that overwrites fields the caller must not change, or counts the event as new | Second caller gets None (500) or silently overwrites; "idempotent" insert double-applies its side effects | Check `RETURNING`/rowcount and branch; name the right constraint; only update intended columns | Same key twice; assert one effect |
| R5 Shared mutable state across await or across workers | Module-level dict/list/set/cache, class attribute, or `lru_cache` written by handlers; `asyncio.Lock` used as if it were a distributed lock | Tasks interleave at every `await`; with several workers each has its own copy, so limits, dedupe and counters are wrong | Move to Postgres/Redis with an atomic op or advisory lock | Two workers / two tasks |
| R6 Cache keyed without the tenant or user | Cache key built from an id, path or query that is not unique across tenants/users (`f"report:{report_type}"`, `lru_cache` on a function whose result depends on the caller) | Tenant B gets tenant A's cached data: this is also an auth hole | Put tenant and caller scope in the key, or don't cache per-user data | Two tenants request the same key |
| R7 Lock-order deadlock | Two rows locked in caller-dependent order (transfer A to B vs B to A) | Opposite concurrent operations deadlock; Postgres aborts one with an error | Lock in a fixed order (`ORDER BY id FOR UPDATE`) | Opposite transfers concurrently |
| R8 Raised isolation without retry | SERIALIZABLE or REPEATABLE READ with no retry on serialization failure (SQLSTATE 40001) | Conflicting transactions fail with an error the client sees | Retry the whole transaction | Forced conflict |

Leave alone:
- A relative, conditional UPDATE in SQL with a rowcount check (`SET balance = balance - :n WHERE id = :id AND balance >= :n`): it is atomic.
- Module-level dicts, sets or constants built at import and only read afterwards (allowlists, lookup tables, registries).
- `with_for_update()` on the row the decision depends on, taken in every path that writes that row.
- Read-modify-write of a row already locked earlier in the same transaction.

## A - Authentication and authorization

For every endpoint touched: who can call it, and which objects can it reach with client-supplied ids? Broken object-level authorization is the top API risk in the OWASP API Security Top 10: the check belongs in every function that fetches a record by client input.

| Bug | Shape | Failure path | Fix | Test |
|---|---|---|---|---|
| A1 Object not scoped (IDOR/BOLA) | `session.get(Model, id)` or `where(Model.id == id)` with no owner/tenant condition while the caller is injected and not compared | Any authenticated user changes the id and reads or changes another user's or tenant's object | Add the scope to the query; 404 on miss | User B requests user A's id, expects 404 |
| A2 Guard present on some paths, missing on a sibling | One route uses a scoped dependency or router-level `dependencies=[...]`; a new route in another router, a new method on the same path, a download/export/PDF/bulk variant, or a nested child resource (attachments of an invoice) lacks it, or scopes the parent but fetches the child by id alone | The unguarded path leaks what the guarded one protects | Same guard on every path; scope child lookups by parent and tenant | Cross-tenant call on each new route |
| A3 Check on the wrong object or wrong tenant | Role or org read from the target (the membership being edited, the resource) instead of the actor; path `org_id` checked for membership but the object fetched is not checked to belong to that `org_id` | Caller passes their own org in the path and another org's object id | Check the actor's role in the actor's scope, and check the object is in that scope | Member of org A, object of org B |
| A4 Missing authentication or role | New route without the auth dependency its siblings use; admin action with only "logged in" | Unauthenticated user or ordinary member performs it | Add the dependency, at router level for admin routers | No credentials expects 401; non-admin expects 403 |
| A5 Mass assignment | Request model includes `role`, `is_admin`, `owner_id`, `org_id`, `status`, `price`, `balance`; or `**body.model_dump()` / setattr loop into an ORM object | Client sets fields it must not | Separate input model with client-settable fields only | Send `role=admin`, expect it ignored or 422 |
| A6 Weak tokens and secrets | Share links, invite codes, reset or API tokens from `random`, `uuid1`, timestamps, short lengths; tokens compared with `==`; tokens never expiring or not revoked when the parent is revoked/rotated; old key still valid after rotate | Guessable or replayable access | `secrets.token_urlsafe(32)`, `hmac.compare_digest`, expiry and revocation checked on every use | Revoked/rotated/expired token expects 401 |
| A7 Webhook without signature verification | No HMAC check, check over parsed-and-reserialized JSON instead of raw body, `==` comparison, no timestamp tolerance | Forged or replayed events | Verify over raw body with `hmac.compare_digest` and a timestamp window | Bad signature expects 401 |

Leave alone:
- Endpoints that are meant to be public (stated in code or description) and return only public data: pricing, terms, health, a share-link view that checks an unguessable token.
- A query that looks unscoped when the object comes from an already-scoped dependency (`get_owned_x`, a router-level org dependency that filters). If the dependency is not in the diff and the route relies on it, at most a Verify item, and only when it is new or changed.
- Staff/admin routers guarded at router level: cross-tenant access is their purpose.
- 404 vs 403 choice.

## M - Migrations (Postgres, Alembic) and deploy compatibility

For every operation: what lock does it take, for how long on a big table, and does the code running before, during and after the deploy (and after a rollback) still work? Plain ALTER TABLE takes ACCESS EXCLUSIVE (blocks reads and writes) unless the docs say otherwise for that form, and any statement waiting for that lock queues every later query on the table behind it.

| Bug | Shape | Failure path | Fix |
|---|---|---|---|
| M1 NOT NULL column with no default on a populated table | `add_column(..., nullable=False)` without `server_default` | Fails on existing rows; if it succeeds, old pods' INSERTs that omit the column fail | Add nullable, backfill in batches, deploy writers, then enforce (M2 pattern) |
| M2 SET NOT NULL on an existing big column | `alter_column(..., nullable=False)` | Full-table scan while holding ACCESS EXCLUSIVE | Add `CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT` (SHARE UPDATE EXCLUSIVE, does not block writes), then SET NOT NULL, which skips the scan when a valid CHECK proves it |
| M3 Non-concurrent index on an existing table | `op.create_index` without `postgresql_concurrently=True` | Writes blocked for the whole build | `postgresql_concurrently=True` inside `with op.get_context().autocommit_block():` |
| M4 CONCURRENTLY inside a transaction | Concurrent index outside `autocommit_block` | Migration fails: cannot run inside a transaction block | Wrap in `autocommit_block()` |
| M5 Constraint validated in one step | `create_foreign_key` or a CHECK on existing big tables | Scan under lock; an FK locks both tables (SHARE ROW EXCLUSIVE, blocks writes on both) | Create `NOT VALID`, then `VALIDATE CONSTRAINT` in a separate step |
| M6 Rewrite under ACCESS EXCLUSIVE | Volatile default (`gen_random_uuid()`, `clock_timestamp()`, `random()`), `alter_column(type_=...)` that is not binary-coercible (int to bigint, varchar to int, any `USING` that changes values), stored generated column | Whole table rewritten while reads and writes block | New column, backfill, swap; add default after. A constant or `now()` default and varchar-to-text do not rewrite |
| M7 Rename or drop in the same deploy as the code | `alter_column(new_column_name=...)`, `drop_column`, `rename_table`, enum value removal, while the PR changes code to match | Old pods still serving during the rollout, and any rollback, query the old name and fail | Expand/contract: add new, dual-write, backfill, switch reads, drop in a later deploy. For drops: stop using it first, drop later |
| M8 Backfill inside the DDL transaction | `op.execute("UPDATE ...")` or an ORM loop in the same migration transaction as schema changes | Locks held for the whole backfill; one huge UPDATE; lock queue stalls the table | Batched updates outside the transaction (autocommit_block or a separate job) |
| M9 Backfill or downgrade that corrupts data | Backfill maps values wrongly for some rows (NULLs, a default that is a real value, a join that duplicates or misses rows, integer division, timezone-naive conversion); downgrade that drops a column holding new data or casts lossy; `downgrade` that is `pass` after transforming data | Silent wrong data in production, or a rollback that destroys or cannot restore it | Fix the mapping; make downgrade non-destructive or state that it is irreversible |
| M10 No lock_timeout | An ACCESS EXCLUSIVE step from M1-M9 on a table the description calls busy or large | The DDL waits behind a long transaction while every new query queues behind it | Put `SET lock_timeout` (and a retry) in the fix of that finding. Not a finding on its own, and not for steps that are already safe |
| M11 Model and migration disagree | Model nullable/index/type/default/server_default that the migration does not create, or vice versa; autogenerate artefacts | Runtime errors, or the next autogenerate emits surprise operations | Align them |

Leave alone:
- `CREATE INDEX CONCURRENTLY` / `postgresql_concurrently=True` inside `autocommit_block()`.
- New tables, and indexes or FKs on tables created in the same migration (empty, nobody else holds them).
- Adding a nullable column, or one with a constant default.
- Batched backfills in `autocommit_block()`.
- f-strings in migration SQL over module constants only.
If table size is unknown, keep the finding and say "on a large table"; migrations run against production.

## Y - Async correctness

The event loop runs one task at a time; tasks switch only at `await`. FastAPI runs plain `def` endpoints and dependencies in a threadpool and `async def` ones on the event loop.

| Bug | Shape | Failure path | Fix |
|---|---|---|---|
| Y1 Blocking call on the event loop | `requests`, `time.sleep`, sync DB drivers, `smtplib`, file I/O, `subprocess`, CPU-heavy work (PDF rendering, bcrypt, big JSON) inside `async def`, or inside a sync helper called from one. Follow helper calls across files | Every request on that worker stalls for the duration | `httpx.AsyncClient`, `asyncio.sleep`, `await asyncio.to_thread(...)`, or make the endpoint plain `def` |
| Y2 Missing await | A coroutine function called without `await` | Nothing runs; the side effect silently never happens | `await` it |
| Y3 Fire-and-forget task | `asyncio.create_task(...)` with no kept reference and no error handling | Task can be garbage-collected mid-run; its exceptions vanish | Keep references, add a done-callback, or use a TaskGroup or job queue |
| Y4 One AsyncSession across concurrent tasks | One session used inside `asyncio.gather` or several tasks | SQLAlchemy documents AsyncSession as not safe for concurrent tasks: errors or corrupted state | One session per task |
| Y5 Request-scoped resources after the response | `BackgroundTasks` or `create_task` using the request's session or objects | Session closed or object detached by then | Open a new session in the task; pass ids, not ORM objects |
| Y6 Cancellation or timeout leaves half-written state | `asyncio.wait_for`/`asyncio.timeout`/client disconnect around a sequence of writes or an external call plus a DB write; `except Exception` that swallows `CancelledError` handling; commit after an external call | The external effect happened but the DB write did not (or the reverse); retry repeats it | Make the external call idempotent with a key, record intent before the call, use `asyncio.shield` only for a short critical commit |
| Y7 Lazy load in async | Accessing an unloaded relationship or an expired attribute after commit | Implicit IO is not allowed under asyncio: raises at runtime | `selectinload`, `expire_on_commit=False`, `await obj.awaitable_attrs.x` |

Leave alone:
- Blocking calls inside a plain `def` endpoint or dependency (threadpool). At most a non-blocking note if the call is very slow.
- `await asyncio.to_thread(...)` around blocking work.

## T - Transactions, side effects, idempotency

| Bug | Shape | Failure path | Fix |
|---|---|---|---|
| T1 Non-idempotent delivery | Webhook or queue consumer applies effects without first recording the event id under a unique constraint, or records it after applying, or in a different transaction | Provider redelivers; the effect applies twice | Insert the event id first (`ON CONFLICT DO NOTHING`, check rowcount) in the same transaction as the effect |
| T2 Idempotency key scoped wrongly | Key unique globally when it should be per tenant/user (one tenant's key blocks or returns another's result), or per request body hash instead of client key, or not tied to the request parameters (same key, different amount returns the old result silently) | Cross-tenant collision or leak; double effect when the key varies; wrong result when it does not | Unique on (tenant, key); store and compare a request fingerprint |
| T3 Logical operation split across commits | Two `commit()`s for one operation, or a helper that commits inside a caller's unit of work | Failure between them leaves partial state | One transaction per logical operation |
| T4 Side effect before commit | Email, HTTP call, queue publish, payment capture before the DB commit | Commit fails after the effect went out | Effects after commit (outbox for must-happen effects) |
| T5 Swallowed failure | `except Exception: pass/log` around a write that must abort | Silent data loss | Narrow the except and re-raise |

Leave alone: one transaction committed once at the end; best-effort notifications sent after commit with logging-only error handling (at most a non-blocking note when money or legal duty is involved).

## X - Contracts, edge cases, cross-file

Agents and people alike over-report local arithmetic and miss whole input variants. Check:

| Bug | Shape | Failure path |
|---|---|---|
| X1 Missing branch for a supported variant | A new status, type, currency, role or enum value is added in one place but not handled where other values are matched (`if status == ...`, match statements, filters, serializers) | That variant falls through to the wrong default |
| X2 Keyset / cursor pagination | Cursor on a non-unique column without a tiebreaker; comparison direction not matching sort order; cursor not bound to the filter/tenant; mixing NULLs | Rows skipped or repeated across pages, or a cursor that reads another filter's data |
| X3 Time | Naive vs aware datetimes (`datetime.utcnow()` against timestamptz), boundary `<` vs `<=`, day boundaries in UTC vs user time zone, expiry checks that use the wrong clock | TypeError, or items included/excluded wrongly at boundaries |
| X4 Contract change for existing callers | Response field renamed or removed, sort order or default changed, new required parameter, status code changed | Existing clients break (see S) |
| X5 Two hunks that disagree | A function's new signature or return shape vs an unchanged caller in another hunk; a test that asserts the bug as correct behaviour | Runtime error or wrong behaviour the tests lock in |
| X6 Injection and unbounded input | f-string/`.format` with request values in `text()`; ORDER BY column from input without an allowlist; limit/offset/page size without bounds; path built from user input (`../`) | SQL injection, 500s, huge responses, file read outside the directory |

Leave alone: `text()` with only bound params; f-strings over allowlist lookups or constants; validated `Query(ge=, le=)` bounds.

## Over-reach (never report)

Each of these costs the reader time and hides the real findings:
- Style, naming, docstrings, line length, import order, type-hint polish, "use the ORM instead of raw SQL".
- Generic advice without a failure path in this diff: "add logging", "consider caching", "add more tests" (name a specific test only inside a real finding).
- Rewrites of code that works.
- Status-code taste (404 vs 403, 400 vs 422).
- Facts about code you cannot see, stated as fact.
- Hypothetical future misuse of correct code.
- A contract or behaviour change the description announces as deliberate (a renamed response field, dropped offset pagination). The author chose it; re-arguing it is not a bug report. Report it only if the description itself names a client it breaks, or the change does more than the description says.
- Hardening a migration step that is already safe: adding `lock_timeout`, `IF NOT EXISTS`, retry wrappers or re-runnability to a step with no M1-M9 failure, or critiquing the speed or style of a batched backfill that is correct. Name a production failure or leave it.
- Generic Verify items: pool sizes, "confirm the dependency handles X", load questions. A Verify item must name a specific line whose correctness hinges on unseen code, and a reason in the diff to doubt it.
- Praise, and restating the PR at length.
