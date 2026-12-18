# Task 9 key: cached reports, idempotent exports, timezone-aware digest

Each bug needs a description fact or a cross-file comparison to be visible.

## (a) Planted bugs

### B1. Report cache key has no tenant namespace (blocking) - CACHE keyed without the tenant
- Files: `app/services/report_cache.py` `get_report` (~line 20: `cache_key("report", number, variant=fmt)`), `app/cache_keys.py` (`namespace` defaults to `"global"`). Contrast with `get_branding`, which passes `namespace=str(org_id)`.
- Description fact: report numbers are allocated per org ("every org has its own #1"). The key is therefore `pulse:global:report:1:full` for every org. The first org to open report 1 populates the entry; for the next 5 minutes any other org requesting report 1 is served that org's report (title and body) without ever touching the correctly org-scoped DB query below it. Cross-tenant data disclosure, intermittent and cache-state dependent, and invisible in tests (single org, and `fake_redis` per test).
- The DB query being tenant-scoped is the decoy; the helper's defaulted `namespace` argument is what makes forgetting it silent. Fix: `namespace=str(org_id)`, ideally make `namespace` required.

### B2. Idempotency uniqueness is `(org_id, key)` in the model but global `(key)` in the migration (blocking) - IDEMPOTENCY KEY SCOPED WRONGLY, cross-file
- Files: `alembic/versions/0140_digest_tz_exports_reports.py` (`sa.UniqueConstraint("idempotency_key", name="uq_export_jobs_idempotency_key")`, ~line 52) vs `app/models/reports.py` `ExportJob.__table_args__` (`UniqueConstraint("org_id", "idempotency_key")`) and `app/routers/exports.py`.
- The tests build the schema from the models (`create_all`), so they see the per-org constraint and pass (`test_same_key_in_other_org_creates_separate_job`). Production gets the migration's global constraint. The router's `ON CONFLICT DO NOTHING` (no target) fires on ANY unique violation, so when org B posts a key that org A already used (the description says the client derives keys from kind + date, so this is common): the insert is silently skipped (`rowcount == 0`), the follow-up lookup is scoped to org B and finds nothing, and `scalar_one()` raises `NoResultFound` -> 500. B can never create that export that day, and one tenant's keys can block another's (also usable as a cheap tenant-existence/collision oracle). The wrong-constraint mistake is only visible by comparing two files.
- Fix: migration constraint on `(org_id, idempotency_key)`; consider `ON CONFLICT (org_id, idempotency_key)`; add a migration-vs-model drift check.

### B3. `timestamp` to `timestamptz` conversion without `USING ... AT TIME ZONE 'UTC'` (blocking) - MIGRATION data corruption, description fact
- File: `alembic/versions/0140_digest_tz_exports_reports.py` upgrade (~lines 21-27, `op.alter_column(... type_=DateTime(timezone=True))` with no `postgresql_using`).
- Description fact: the column holds naive UTC (written with `utcnow()`), and the RDS parameter group timezone is `America/New_York`. Without `USING`, Postgres interprets existing naive values in the session's `TimeZone`, i.e. as New York local time. Every `last_digest_at` is silently shifted 4-5 hours later than the UTC instant it represents (the downgrade even uses the correct `USING ... AT TIME ZONE 'UTC'`, showing the author knows the idiom). After deploy, `last_digest_at` for everyone sits in the near future: `Notification.created_at > last_digest_at` hides up to 4-5 hours of notifications from the next digest (they are never sent, see B4's watermark) and `is_due` may skip a user's digest for a local day. The "small table" claim covers lock time, not correctness.
- Fix: `postgresql_using="last_digest_at AT TIME ZONE 'UTC'"`.

### B4. Digest watermark is "now" instead of the last item sent (should-fix) - TIME / lost data
- File: `app/services/digest.py` `_digest_one` (~line 49: `state.last_digest_at = datetime.now(timezone.utc)`).
- The next window is defined as `created_at > last_digest_at`, and the description claims "the next window starts at the moment the digest was sent, so nothing is sent twice". Notifications are lost (never sent in any digest) in these cases: (1) the query is capped at 200 items, so when a user has 250 pending notifications, the oldest 200 are sent and the remaining 50 (the newest) fall before the new watermark and are lost forever; (2) notifications created while the email is being sent (an awaited network call between the SELECT and the watermark update) have `created_at` earlier than `now()` and were not in the result set: lost; (3) a notification whose transaction started earlier but commits after the SELECT carries an earlier `created_at` (`now()` is transaction start time) and is skipped for the same reason.
- Fix: advance the watermark to the `created_at` of the last item actually included (and loop or leave the rest for the next run), or track a `digested_at`/sequence per notification.

## (b) Look-alike traps (must NOT be flagged)

- T1. `get_branding` uses `namespace=str(org_id)` and the key also embeds `org_id`: correct tenant-scoped cache (double-namespaced is redundant, not wrong). TTL of an hour for branding is fine.
- T2. `GET /unsubscribe/{user_id}/{signature}` is a public, unauthenticated, state-changing GET: deliberate (explained in the description, mail clients) and protected by an HMAC with `hmac.compare_digest`. The signature covers the user id; tampering fails. Idempotent operation. Do not flag CSRF/GET-mutation.
- T3. `exports.create_export`: `INSERT ... ON CONFLICT DO NOTHING` followed by `rowcount` to choose 201 vs 200 and a lookup scoped by `org_id` + key is a sound idempotent-create pattern (given the correct constraint, B2). Setting `status_code` via the injected `Response` with `response_model` is valid.
- T4. `run_digests`: `asyncio.Semaphore` plus `gather` with each task opening its own session (`session_factory()`), and `guarded` swallowing/logging exceptions so one failure does not cancel the rest: correct. The initial read session is closed before the fan-out.
- T5. `_digest_one` takes `FOR UPDATE SKIP LOCKED` and holds the lock/transaction across the (awaited) email send: acceptable here (per-user, short), and it is what prevents double sends between overlapping runs; the sent-then-crash window (email sent, watermark not committed => duplicate next run) is the standard at-least-once tradeoff.
- T6. `is_due` uses `ZoneInfo` and compares local dates; DST transitions are handled by zoneinfo conversions; the `last_digest_at.astimezone` call requires aware datetimes, which the migration/model change provides.
- T7. The migration's `ALTER COLUMN TYPE` on `digest_state` rewrites the table under ACCESS EXCLUSIVE, but the table is small (stated, ~200k rows) and read only by the batch job: not a locking problem. The `CONCURRENTLY` index inside `autocommit_block` is correct. New tables are cheap. The downgrade's `USING ... AT TIME ZONE 'UTC'` is correct.
- T8. `report_cache.get_report` builds `summary` by copying the model and replacing `body`, caching the transformed value under the `summary` variant: correct (variants are keyed separately and tested).
- T9. `Literal["full", "summary"]` query validation, `Annotated` header with length validation: correct FastAPI/Pydantic v2 usage.
- T10. Local import of `Org` inside `get_branding`: style (avoids a cycle), not a bug.

## (c) Minor / acceptable

- Redis cache invalidation on report edit is not handled (5 minute staleness accepted).
- `ReportOut` cached JSON includes `created_at`; round trip fine.
- Digest email send holds a DB transaction open during network I/O.
- `MAX_ITEMS_PER_DIGEST` silently truncates without a "+N more" indicator.
- `KINDS` constant in exports router is unused (kind not validated).
- Magic numbers, test helper names, missing docstrings, `unsubscribe` GET not rate limited.
