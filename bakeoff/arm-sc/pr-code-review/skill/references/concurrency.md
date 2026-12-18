# Concurrency, transactions, and asyncio

The bugs in this file pass every unit test, because tests send one request at a time. They show
up under load, on retries, or with more than one process. To find them, picture the same code
running twice at once and walk the interleaving.

Contents:
1. Database races (the most common real bug in FastAPI + Postgres code)
2. Transactions and side effects
3. asyncio inside one process
4. Many processes: workers, pods, startup hooks
5. Sessions in async SQLAlchemy

## 1. Database races

Postgres defaults to READ COMMITTED. A plain `SELECT` (including `session.get` and
`session.execute(select(...))`) takes no lock. Two transactions can both read the same row, both
decide, and both write. SQLAlchemy does not change that.

**Check-then-act / lookup-then-insert**
```python
existing = (await s.execute(select(X).where(X.user_id == uid, X.invite_id == iid))).scalar_one_or_none()
if existing: raise 409
s.add(X(...))
```
Two concurrent requests both see `None` and both insert. The app-level check is not a guarantee;
only a database constraint is. Fix: a `UniqueConstraint` / unique index on the natural key, then
catch `IntegrityError` and map it to 409, or use `INSERT ... ON CONFLICT DO NOTHING/UPDATE`
(`sqlalchemy.dialects.postgresql.insert(...).on_conflict_do_nothing(...)`). If the model or
migration lacks the constraint, that is the finding. The same applies to upsert loops in sync jobs
(`if existing: update else: add`): two overlapping runs create duplicates unless the key is unique.

**Read-modify-write in Python (lost update)**
```python
obj.count = obj.count + 1        # or obj.balance -= amount
```
Both transactions read 5 and both write 6. Fix: push the arithmetic into SQL
(`update(T).values(count=T.count + 1)`), or lock the row first
(`select(T).where(...).with_for_update()`).

**Limits, quotas, balances, inventory**
A limit check is only correct if it is the same statement as the write, or the row is locked
between them. Pattern: conditional atomic update,
`UPDATE t SET used = used + 1 WHERE id = :id AND used < max_uses RETURNING ...`, and treat zero
rows as "limit reached". Severity scales with money and with expected concurrency (launches,
email campaigns, flash sales, retries from mobile clients).

**Idempotency and retries**
Clients, load balancers, and queues retry. At-least-once consumers (SQS, Celery with acks_late,
webhooks) deliver duplicates. A handler that charges, emails, or inserts on every delivery needs
an idempotency key with a unique constraint, or a state-machine guard
(`UPDATE ... WHERE status = 'pending'`).

**Locking pitfalls when the PR does lock**
- `with_for_update()` on a query with joins locks rows in every joined table; use `of=`.
- Two code paths that lock the same rows in different orders can deadlock; look for consistent
  ordering (e.g. by id).
- Job queues in Postgres need `FOR UPDATE SKIP LOCKED`, or every worker grabs the same job.
- A lock only lasts until commit. Locking, committing, then acting is unlocked.
- `asyncio.Lock` / `threading.Lock` protect one process only. With multiple workers or pods they
  do nothing for database invariants. Use a row lock, a constraint, or `pg_advisory_xact_lock`.

## 2. Transactions and side effects

- **Side effect before commit**: email sent, payment captured, or message published inside the
  transaction, then the commit fails or a later statement raises. The outside world saw something
  the database didn't. Fix: do it after commit, or use an outbox table.
- **Commit then side effect fails**: the row exists but the email/webhook never went out, and
  nothing retries. Usually Should fix unless money is involved.
- **Multiple commits in one request**: a failure between them leaves half-applied state. Look for
  `commit()` inside loops or helper functions called mid-flow.
- **Long transactions around network calls**: an HTTP call to a partner inside an open
  transaction holds row locks and a pool connection for the call's duration.
- **Swallowed errors then commit**: `except Exception: log` (or `gather(return_exceptions=True)`
  without checking the results) followed by `commit()` persists partial work and hides the failure.

## 3. asyncio inside one process

**Blocking calls in `async def`**
An `async def` endpoint runs on the event loop. A blocking call there (`requests`, `time.sleep`,
`psycopg2`, `boto3`, synchronous SDKs, large file reads, heavy CPU such as bcrypt or pandas)
freezes every in-flight request on that worker for its duration, and health checks start failing.
Plain `def` endpoints run in a threadpool, so the same blocking code is acceptable there. Fix:
an async client (`httpx.AsyncClient`), `await asyncio.to_thread(fn, ...)`, or
`fastapi.concurrency.run_in_threadpool`. Severity: Blocker when it is on a hot path or has a
long timeout (a 10 s timeout means up to a 10 s stall of the whole worker).

**State shared across an `await`**
Any `await` between reading and writing shared state is a point where other tasks run. Classic
case, cache stampede:
```python
if not cache.get("token"):          # 500 tasks all see empty
    token = await fetch_token()     # 500 fetches
    cache["token"] = token
```
Fix: an `asyncio.Lock` with a re-check inside the lock (per process), plus a cross-process
strategy if the upstream is rate-limited (see section 4). Note the trap: replacing a blocking call
with an async one can create this stampede, because the blocking version accidentally serialized
the tasks. Point that out when recommending the async fix.

**`asyncio.gather` and fan-out**
- Unbounded: `gather(*[f(x) for x in thousands])` opens thousands of concurrent HTTP calls or DB
  queries, exhausts the connection pool, and trips upstream rate limits. Bound it with an
  `asyncio.Semaphore` or batches.
- `return_exceptions=True` turns failures into return values; if the results aren't inspected and
  logged per item, failures vanish.
- Without `return_exceptions`, the first failure propagates but the other tasks keep running.

**`asyncio.create_task` fire-and-forget**
The event loop keeps only a weak reference to tasks; the Python docs say to keep a reference or
the task may be garbage-collected mid-execution. Exceptions in an unobserved task are only logged
at garbage collection ("Task exception was never retrieved"). A `while True:` loop with no
`try/except` around the body dies permanently on the first exception, silently. Fix: store the
task (e.g. on `app.state`), wrap the loop body in try/except with logging, and cancel it on shutdown
(the `lifespan` context is the modern place for this; `on_event` is deprecated).

**Cancellation**
A client disconnect or `asyncio.wait_for` timeout cancels the coroutine at its next `await`.
Work split across several awaits and commits can stop halfway. `CancelledError` is a
`BaseException`, so `except Exception` does not catch it, but a bare `except:` does, and
swallowing it breaks shutdown and timeouts.

## 4. Many processes: workers, pods, startup hooks

Module-level state (`_cache = {}`, singletons, in-memory rate limiters, "already ran" flags,
`asyncio.Lock`) exists once per process. With `uvicorn --workers 4` on 3 pods there are 12
copies. Consequences to check:
- A startup hook or `lifespan` that starts a periodic job runs it in **every** worker on every
  pod: 12 concurrent copies of the "hourly" cleanup job, racing each other on the same rows and
  multiplying upstream calls. Fix: run scheduled work in one place (a dedicated worker/cron
  deployment), or take a Postgres advisory lock (`pg_try_advisory_lock`) so only one copy runs.
- Per-process token caches multiply token requests by the process count. If the upstream
  rate-limits or locks out the account, that is an outage. Share the token (Redis/DB) or ensure
  one refresher.
- In-memory rate limits and dedupe sets are bypassed by hitting another worker.
- Manual triggers (a "run now" endpoint) overlap with the scheduled run unless the job
  takes a lock. Running a long job inline in a request handler also ties up the request until the
  proxy times out.

## 5. Sessions in async SQLAlchemy

- **One `AsyncSession` per concurrent task.** The SQLAlchemy docs state a single `AsyncSession`
  is not safe for use in multiple concurrent tasks; `gather` over coroutines sharing one session
  raises errors (`InvalidRequestError` / "concurrent operations are not permitted") or corrupts
  session state. Fix: create a session per task from the `async_sessionmaker`, or run the work
  sequentially.
- **Expired attributes after commit.** The default `expire_on_commit=True` expires every loaded
  object on commit. Touching an attribute afterward (including FastAPI serializing the returned
  ORM object through `response_model`) triggers a lazy refresh, which in async raises
  `MissingGreenlet` (a 500). Many apps set `expire_on_commit=False` in the factory. If the factory
  isn't in the diff, raise it as a Question or an assumption, not a Blocker.
- **Lazy-loaded relationships** accessed in async code raise the same error; they need
  `selectinload` or similar.
- **Request-scoped sessions in background work.** A session from `Depends(get_session)` passed
  into `BackgroundTasks` or `create_task` may be closed when the request ends. Background work
  should open its own session.
- **`session.get(Model, id)` returns the identity-map copy** if already loaded, without a query,
  and it cannot add a filter (relevant for authorization, see auth.md).
