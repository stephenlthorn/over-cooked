# Hunt list

One section per scenario. Each entry: what it looks like in a diff, the failure path you must be able to state before reporting it, the fix, the test that would have caught it, and the look-alikes to leave alone. A pattern match is a lead. It becomes a finding only when you can write the failure path using lines in the diff.

Sources: Postgres docs (explicit locking, transaction isolation), Python asyncio developer docs, FastAPI async docs, OWASP API Security Top 10 2023 (API1 BOLA), strong_migrations README. See recipe-card.md.

## R - Races and shared state

Ask for every write: can two requests (or two tasks, or two pods) run this at once, and what does each read before it writes?

| Bug | Shape in the diff | Failure path to state | Fix | Test |
|-----|-------------------|-----------------------|-----|------|
| R1 Lost update / check-then-act | Value read (ORM load, SELECT), compared or computed in Python, then written back as an absolute value: `obj.balance = obj.balance - n`, `if used < quota: ... used += 1` | Two requests read the same value, both pass the check, the second write overwrites the first. Postgres default READ COMMITTED does not prevent this; wrapping it in "one transaction" does not either | Atomic conditional UPDATE (`SET x = x - :n WHERE id = :id AND x >= :n`, check rowcount / RETURNING), or `select(...).with_for_update()` on the read that decides | `asyncio.gather` N concurrent calls against a real Postgres; assert final value and ledger rows |
| R2 Lookup-then-insert | `scalar_one_or_none()` / `first()` then `session.add(...)` if missing | Two requests both see "missing" and both insert: duplicates or a unique violation surfacing as 500 | Unique constraint plus `INSERT ... ON CONFLICT`, or catch IntegrityError and re-read | Two concurrent creates with the same key |
| R3 Shared mutable state across await | Module-level dict/list/set/cache or object attribute that request handlers or tasks write, with an `await` between the read and the write | Tasks interleave at every `await`; the read-modify-write is not atomic. Also per-process: each worker/pod has its own copy, so counters and dedupe sets are wrong under more than one worker | Move state to Postgres/Redis with an atomic op, or hold an `asyncio.Lock` only for single-process, in-memory-only intent | Two concurrent tasks; assert count |
| R4 Lock order deadlock | Two rows locked/updated in caller-dependent order (A then B vs B then A) | Opposite concurrent operations deadlock; Postgres aborts one (error to client) | Lock rows in a fixed order (`ORDER BY id FOR UPDATE`) | Opposite transfers concurrently |
| R5 Serializable / Repeatable Read without retry | Isolation raised but no retry on SQLSTATE 40001 | Conflicting transaction fails with a serialization error that reaches the client | Retry the whole transaction | Forced conflict |

Leave alone:
- An UPDATE that is relative and conditional in SQL (`SET balance = balance - :n WHERE balance >= :n` with a rowcount check). It is atomic.
- Module-level dicts or constants built at import or startup and only read afterwards (registries, lookup tables, allowlists).
- `with_for_update()` on the row that the decision depends on.
- Read-modify-write where the row is already locked in the same transaction.

## A - Authentication and authorization

For every endpoint touched: who can call it, and which objects can it reach with client-supplied ids? OWASP ranks broken object-level authorization as the top API risk: the check belongs in every function that uses client input to fetch a record.

| Bug | Shape | Failure path | Fix | Test |
|-----|-------|--------------|-----|------|
| A1 IDOR / BOLA | `session.get(Model, id)` or `select(...).where(Model.id == id)` with no owner/tenant condition, while the caller (`user`) is injected but not compared | Any authenticated user changes the id and reads or modifies another user's or tenant's object | Add the scope to the query (`where(Model.id == id, Model.owner_id == user.id)`) and return 404 on miss | User B requests user A's id, expects 404 |
| A2 Endpoint missing authentication | New route with no auth dependency (`get_current_user`, router-level `dependencies=[...]`) while sibling routes have one, and it returns or changes non-public data | Unauthenticated caller reaches it | Add the dependency, at router level for admin routers | Request without credentials expects 401 |
| A3 Missing role check on admin action | Admin/staff router or action with only "logged in" check | Any user performs the admin action | Role dependency | Non-admin expects 403 |
| A4 Check on the wrong object | Role or ownership read from the target (the membership being edited, the resource) instead of the actor; or actor checked against the wrong tenant | Caller escalates by targeting an object that satisfies the check | Check the actor's role in the actor's scope; then separately check the target is in the same scope | Member edits another member's role, expects 403 |
| A5 Mass assignment | Request model includes `role`, `is_admin`, `owner_id`, `tenant_id`, `account_id`, `status`, prices; or `**body.model_dump()` / setattr loop into an ORM object over an unrestricted model | Client sets fields it must not | Separate input model with only client-settable fields | Send `role=admin`, expect ignored or 422 |
| A6 Session id equals param id | `if user.id != user_id` as the only check | Covers only the direct case; nested objects (user's org's records) stay open | Scope every query by the owning chain | Cross-tenant nested id |
| A7 Webhook without signature check, or compare not constant-time | `==` on HMAC digest, or no verification | Forged events | `hmac.compare_digest` on the raw body | Bad signature expects 401 |

Leave alone:
- An endpoint the code or description marks public that returns only static or public data (pricing, health, docs).
- A route whose object comes from a dependency that is already scoped (`get_tenant_project`, `get_owned_x`): the query you see may look unscoped because the scope lives in the dependency. Say "relies on `get_x` scoping (not in diff)" in Verify only if the dependency itself is new or changed.
- Lists already filtered by the caller's id or tenant.
- Staff/admin routers guarded by a router-level dependency (`APIRouter(dependencies=[Depends(require_staff)])`): handlers need no per-route auth, and cross-tenant access is their purpose. Do not question tenant scoping there unless the description says they are tenant-scoped.
- 404 vs 403 choice: not a finding.

## M - Migrations (Postgres, Alembic)

For every operation: what lock does it take, for how long on a large table, and does the code running before, during and after the deploy still work? Old pods keep running the old code while the migration runs and during rollback.

| Bug | Shape | Failure path | Fix |
|-----|-------|--------------|-----|
| M1 NOT NULL column without default on a populated table | `op.add_column(..., nullable=False)` with no `server_default` | Migration fails on existing rows, or if it succeeds, old pods' INSERTs that omit the column fail | Add nullable, backfill in batches, deploy writers, then add a NOT VALID CHECK, VALIDATE, then SET NOT NULL |
| M2 SET NOT NULL on an existing big column | `alter_column(..., nullable=False)` / `SET NOT NULL` | Full table scan while holding an ACCESS EXCLUSIVE lock: reads and writes block for the scan | `ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT` in a later step, then SET NOT NULL (Postgres skips the scan when a valid CHECK proves it) |
| M3 Non-concurrent index on a hot table | `op.create_index` without `postgresql_concurrently=True`, or raw `CREATE INDEX` | SHARE lock blocks INSERT/UPDATE/DELETE for the whole build | `postgresql_concurrently=True` inside `with op.get_context().autocommit_block():` |
| M4 CONCURRENTLY inside a transaction | Concurrent index outside `autocommit_block` | `CREATE INDEX CONCURRENTLY cannot run inside a transaction block`: migration fails | Wrap in `autocommit_block()` |
| M5 Rename or drop in the same deploy as the code change | `alter_column(new_column_name=...)`, `drop_column`, `rename_table` while the PR also changes the code to the new name | Old pods (still serving during rollout) and rollback both query the old name and fail | Expand/contract: add new, dual-write, backfill, switch reads, stop old writes, drop later. For drops: remove code use first, drop in a later deploy |
| M6 Backfill inside the DDL transaction | `op.execute("UPDATE ...")` or ORM loop in the same migration transaction as schema changes | Locks held for the whole backfill; one huge UPDATE; long lock queue behind it stalls all reads | Batched updates outside the transaction (autocommit_block or separate job) |
| M7 Constraint validated in one step | `create_foreign_key` / check constraint on existing big tables | Blocks writes (FK: both tables) while scanning | Create `NOT VALID`, then `VALIDATE CONSTRAINT` separately |
| M8 Volatile default or type change | add_column with a volatile default (`gen_random_uuid()`, `clock_timestamp()`, `random()`), or `alter_column(type_=...)` that is not a pure widening | Table rewrite under ACCESS EXCLUSIVE | Add without default, set default after, backfill; new column for type changes. (A constant or `now()` default does not rewrite on current Postgres.) |
| M9 Lock waits without timeout | Any DDL on a busy table with no `lock_timeout` | DDL waits behind a long transaction; every new query queues behind the DDL | `SET lock_timeout` in the migration (and retry) |
| M10 Downgrade that loses data or cannot run | `downgrade` drops a column holding new data, or `pass` where data was transformed | Rollback silently destroys data or is impossible | State it; make the downgrade non-destructive or document irreversibility |
| M11 Model and migration disagree | Model says `nullable=False`/index/type that the migration does not create, or vice versa | Runtime errors or drift | Align them |

Leave alone:
- `CREATE INDEX CONCURRENTLY` (or `postgresql_concurrently=True`) inside `autocommit_block()`.
- Batched backfill inside `autocommit_block()` with small batches.
- Adding a nullable column, or a column with a constant (non-volatile) default.
- Indexes on a table created in the same migration.
- f-strings in migration SQL that interpolate only module constants (table or index names), not input.
Note: if the size of the table is unknown, say so in the finding ("on a large table this ..."), do not drop the finding; migrations hit production tables.

## Y - Async correctness

The event loop runs one task at a time; tasks switch only at `await`. FastAPI runs plain `def` endpoints and dependencies in a threadpool and `async def` ones on the loop.

| Bug | Shape | Failure path | Fix |
|-----|-------|--------------|-----|
| Y1 Blocking call inside `async def` | `requests.*`, `time.sleep`, `smtplib`, sync DB driver, file I/O, CPU-heavy loops in an `async def` (or a sync helper called from one) | Every other request on that worker stalls for the duration | `httpx.AsyncClient`, `asyncio.sleep`, `await asyncio.to_thread(fn)` / `run_in_executor`, or make the endpoint plain `def` |
| Y2 Missing await | Coroutine function called without `await` (`audit.record(...)` where `record` is `async def`) | Nothing runs; "coroutine was never awaited" warning; the side effect (audit log, write) silently never happens | `await` it; test asserts the side effect |
| Y3 Fire-and-forget task | `asyncio.create_task(...)` with no reference kept and no exception handling | Task may be garbage collected mid-run; its exceptions are never retrieved, so failures vanish | Keep a reference set, add a done-callback that logs, or use a TaskGroup / job queue |
| Y4 Session shared across concurrent tasks | One `AsyncSession` used inside `asyncio.gather` | AsyncSession is not safe for concurrent use: errors or corrupted state | One session per task |
| Y5 Background task uses request-scoped resources | `BackgroundTasks` or `create_task` using the request's DB session after the response | Session closed by then | Open a new session inside the task |

Leave alone:
- Blocking calls inside a plain `def` endpoint or a sync function run via `BackgroundTasks` (FastAPI runs those in the threadpool). At most mention thread-pool sizing if the call is very slow, and only as non-blocking.
- `await` on every coroutine call you can see.

## T - Transactions, side effects, idempotency, time

| Bug | Shape | Failure path | Fix |
|-----|-------|--------------|-----|
| T1 Non-idempotent external delivery | Webhook or queue consumer that applies effects (credits, emails, state changes) without checking a stored event id first, or checks after applying | Provider redelivers (they all retry); the effect applies twice | Insert the event id with a unique constraint first (`ON CONFLICT DO NOTHING`, check rowcount) in the same transaction as the effect |
| T2 Side effect outside the transaction | Email/HTTP call/queue publish before commit, or commit split so half the state is saved | Commit fails after the email went out, or the second half fails leaving partial state | Do side effects after commit (outbox pattern), keep related writes in one transaction |
| T3 Naive vs aware datetimes | `datetime.utcnow()` / `datetime.now()` compared with timestamptz values | TypeError at runtime, or wrong comparisons across time zones | `datetime.now(timezone.utc)` |
| T4 Swallowed failure | `except Exception: pass/log` around a write that must abort | Silent data loss | Narrow except, re-raise |

Leave alone: a single transaction committed once at the end; logging-only excepts around best-effort notifications; a notification or other side effect sent after the commit (that is the correct order; the residual risk that it fails after the commit is a design trade-off, worth at most a non-blocking note when the effect involves money or a legal duty).

## I - Injection and input

| Bug | Shape | Failure path | Fix |
|-----|-------|--------------|-----|
| I1 SQL built from input | f-string or `.format` with a request value inside `text()` / `execute()` | SQL injection | Bind parameters; for identifiers (ORDER BY column), map through an allowlist dict |
| I2 Unbounded or negative input reaching the DB | `Query(...)` without `ge`/`le` on limit/offset/page size | 500 from Postgres (negative OFFSET/LIMIT) or huge result sets | `Query(0, ge=0)`, `Query(50, ge=1, le=200)` |

Leave alone: `text()` with only `:named` binds; f-strings whose interpolated values come from an allowlist dict lookup or module constants.

## Over-reach catalogue (do not report)

Ordinary reviewers drift to what is easy to see. Each of these costs the reader time and hides the real findings:
- Style, naming, docstrings, line length, import order, type-hint polish, "could use the ORM instead of raw SQL".
- Generic advice with no failure path in this diff: "add logging", "consider caching", "add more tests" (name the specific test only as part of a real finding).
- Rewrites of code that works ("use a dependency here", "extract a helper").
- Status-code taste (404 vs 403, 400 vs 422).
- Claims about code you cannot see, stated as fact. Put the question in "Verify before merge" instead.
- Hypotheticals about future misuse of correct code.
- Praise paragraphs and restating what the PR does at length.
