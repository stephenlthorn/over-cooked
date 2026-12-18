# Task 4 key: keyset pagination (subtle-only PR)

Design intent: everything in this PR is correct except one subtle bug in the cursor encoding.

## (a) Planted bug

### B1. Cursor truncates `created_at` to milliseconds, so rows are skipped between pages (blocking-level correctness; at least should-fix) - PAGINATION / precision
- File: `app/pagination.py` `encode_cursor` (~line 13: `int(created_at.timestamp() * 1000)`) combined with `decode_cursor` and the row-value comparison in `app/routers/events.py` `list_events` (~line 55: `tuple_(Event.created_at, Event.id) < tuple_(cursor_ts, cursor_id)`).
- Postgres `timestamptz` has microsecond precision; the cursor keeps only milliseconds, and truncates downward. After the page ends at row R with `created_at = 12:00:00.123456`, the cursor decodes to `12:00:00.123000`. The next page asks for `(created_at, id) < (12:00:00.123000, R.id)`. Every row with `created_at` in `[12:00:00.123000, 12:00:00.123456]` that belongs after R in the ordering (those strictly earlier than R: same instant with smaller id, or earlier microseconds within the same millisecond) is now compared as GREATER than the cursor and is excluded. They are never returned: silent data loss in a paginated audit log / export.
- Concretely: the description's own scenario of batch inserts sharing one `now()` (identical `created_at` with sub-millisecond digits) is where it bites: a page boundary falling inside a tie group of rows with microsecond component drops the remaining rows of that group. Also any two events within the same millisecond.
- Why tests do not catch it: the tie test uses `T0` with zero sub-millisecond digits (and zero sub-second digits), and the coverage test uses whole-second spacing, so truncation is lossless in every test. The cursor roundtrip test also uses `T0`.
- Fix: encode microsecond-precision (e.g. isoformat of the aware datetime, or integer microseconds computed without float, e.g. via `created_at - EPOCH` timedelta arithmetic), or put the raw timestamp string in the cursor. (A float multiply can also be off by one microsecond; prefer integer arithmetic.)
- The description's claim "nothing is skipped or repeated" is the false safety claim.

## (b) Look-alike traps (must NOT be flagged)

- T1. `GET /events/kinds` is a plain `def` returning a constant list. Fine.
- T2. `limit + 1` fetch and `rows[:limit]`, `next_cursor` computed from `items[-1]` (the last returned item, not the extra row): correct.
- T3. Row-value comparison `tuple_(created_at, id) < tuple_(...)` with `ORDER BY created_at DESC, id DESC`: correct direction and tie-break; supported by the DESC index. (The flaw is only in the precision of the cursor values.)
- T4. `decode_cursor` base64 padding re-added via `"=" * (-len % 4)`, exceptions mapped to `InvalidCursor`, `binascii.Error` is a ValueError subclass: correct. Endpoint maps to 400 and `raise ... ` inside except w/o `from` is a style nit.
- T5. `since: AwareDatetime | None`: naive datetimes rejected with 422 (tested); `created_at >= since` inclusive is appropriate.
- T6. Migration `CREATE INDEX CONCURRENTLY` inside `autocommit_block()` with plain `op.execute` and `DROP INDEX CONCURRENTLY IF EXISTS` in downgrade: correct. The model's `Index(...)` with `text("created_at DESC")` matches the migration.
- T7. `export_events` is `async def` and offloads CSV building via `asyncio.to_thread`; the DB query is awaited normally. Correct. `limit(10_000)` cap is a documented behavior.
- T8. Every query is scoped by `scope.org_id` (via `_filtered`); the cursor carries no org info and cannot be used cross-tenant because the org filter is always applied. Do not flag the cursor as forgeable: forging only changes position within the caller's own org.
- T9. `Cache-Control: private, no-store` set via injected `Response`: correct.
- T10. `kind: list[str] = Query(default=[])` mutable default in FastAPI Query: fine.
- T11. Removing the `offset` param is a deliberate, described breaking change with a flagged frontend; not a bug in this diff.
- T12. Same-endpoint ordering of routes (`/kinds`, `/export.csv`, `""`) has no path-parameter shadowing.

## (c) Minor / acceptable

- Export silently truncates at 10k rows without a signal.
- CSV export is vulnerable to spreadsheet formula injection from `payload`/`kind` values (not required).
- `import text` placed after other sqlalchemy imports; helper `make_event` signature; long lines; missing docstrings on router functions; `kind` not validated against `KINDS`.
- No upper bound on number of `kind` values.
- `int()` on the cursor millis raising ValueError is already caught.
