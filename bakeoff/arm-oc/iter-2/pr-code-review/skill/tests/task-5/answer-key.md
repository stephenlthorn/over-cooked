# Task 5 key: TeamHub seats / credit transfers / usage report (large PR, ~930 diff lines)

## (a) Planted bugs

### B1. Deadlock-prone lock ordering in `transfer_credits` (blocking) - RACE / DEADLOCK
- File: `app/services/transfers.py` `transfer_credits` (~lines 41-46): locks `from_id` row first, then `to_id`.
- Two concurrent opposite transfers (A->B and B->A) each lock their source first and then block waiting on the other's: Postgres detects a deadlock and aborts one with `DeadlockDetected`, surfacing as an unhandled 500 (not mapped in the router). Under load between a few shared accounts (e.g. two teams topping each other up) this is routine, not theoretical.
- The same PR's `consolidate_accounts` sorts ids before locking, which shows the author knows the rule; `transfer_credits` is the inconsistent path (and mixing sorted and unsorted lockers can also deadlock with consolidate).
- Fix: lock both rows in one statement ordered by id (`WHERE id IN (...) ORDER BY id FOR UPDATE`), then pick src/dst. Optionally retry on 40P01.
- The description's "so concurrent transfers cannot double-spend" is true for double-spend but silent about deadlock.

### B2. Entitlements cache is keyed by user id, but the value is per-org (blocking) - AUTH / shared state across requests
- Files: `app/entitlements.py` `cached_entitlements` / `_CACHE` (~lines 46-55) and `require_feature`; interacts with `app/deps.py` `get_scope`, where the org comes from the `X-Org-Id` header, so one user can act in several orgs.
- `_CACHE[user_id] = (expiry, entitlements_of_org_X)`; a request within 60s by the same user with `X-Org-Id: Y` gets org X's entitlements. Concretely: a user who is a member of an enterprise org E and of a free org F calls any gated endpoint for E, then within a minute calls `/reports/usage` with `X-Org-Id: F`: the cache returns E's features and F gets the enterprise-only report (feature gate bypass, and since the report is built from F's own data it is a paywall hole, not a data leak). The reverse direction wrongly denies a paying org for up to 60s. It is also per-process, so behavior differs between workers. Also stale after plan upgrades (acceptable TTL tradeoff, not the bug).
- Fix: key by `org_id` (entitlements depend only on the org), or `(org_id, user_id)` if role-dependent.
- Note the description says seat limits load fresh, which is true and is why only the report gate is affected.

### B3. Report buckets by the database session's timezone, not the org's (should-fix) - TIMEZONE
- File: `app/services/usage_report.py` `daily_usage` (~line 35: `day = func.date(UsageEvent.occurred_at)`).
- The range filter is correctly built in the org's timezone (`_bounds`), but the GROUP BY day uses `date(timestamptz)`, which converts using the connection's `TimeZone` setting (UTC on RDS by default). For an org in `America/Los_Angeles`, an event at 2026-03-01 17:30 local (= 2026-03-02 01:30 UTC) is bucketed into 03-02, so daily totals do not match the invoice (which is cut at local midnight), the first and last local days are wrong, and the bucket for the end day can include events outside the requested local range label while the first local day is under-reported. The description explicitly promises org-timezone numbers.
- Tests pass because the fixture org's timezone is UTC and events are placed at 09:00-15:00 UTC.
- Fix: `func.date(func.timezone(tz_name, UsageEvent.occurred_at))` (AT TIME ZONE), in both select and group by.

### B4. Seat limit check and billing call before the insert, no serialization: TOCTOU across awaits (blocking) - RACE
- File: `app/services/seats.py` `add_seat` (~lines 46-62).
- Sequence: `count_seats` -> compare to limit -> `await billing_client.set_seat_quantity(...)` (network round trip, hundreds of ms) -> insert + commit. Nothing locks the org or the count. Two concurrent invites on a free org with 2 of 3 seats used both read `used = 2`, both pass the check, both tell billing quantity 3, both insert: the org ends at 4 seats on a 3-seat plan and billing believes 3 (under-billing, limit bypass). The long network await widens the window massively; the unique constraint only protects against the same email.
- Secondary: billing is updated before the local commit, so an `IntegrityError` (duplicate email) or commit failure leaves billing at `used + 1` with no seat, contradicting the description's "never have a seat we are not billing for" in the other direction, and there is no compensation.
- Fix: serialize per org (`SELECT ... FROM orgs WHERE id = :id FOR UPDATE` at the start of the transaction, or an advisory lock), insert first, then sync billing from the authoritative count after commit (as `remove_seat` does), or use a conditional insert (`INSERT ... SELECT ... WHERE (SELECT count(*) ...) < :limit`) and check rowcount.

## (b) Look-alike traps (must NOT be flagged)

- T1. `transfer_credits`: `src.balance -= amount; dst.balance += amount` is an ORM read-modify-write, but both rows were loaded with `FOR UPDATE` in the same transaction, so it is safe (the bug is only the lock order). The `CheckConstraint(balance >= 0)` is a backstop.
- T2. `_lock_account` filters by `org_id` as well as id: foreign-org accounts cannot be transferred to (tested, 404). Properly tenant scoped.
- T3. `consolidate_accounts` locks `{sources + target}` sorted by id in one `ORDER BY id FOR UPDATE` statement: the correct deadlock-avoiding pattern. `target_id not in source_ids` is validated by a Pydantic v2 `model_validator`.
- T4. `reports.usage`: `asyncio.gather` over two coroutines each opening its own `AsyncSession` via `_in_new_session` is correct (sharing one `AsyncSession` across gather would be the bug). The router-level `dependencies=[Depends(require_feature(...))]` is fine.
- T5. `PLANS` is a module-level dict shared across requests: static, immutable (`frozenset`, frozen dataclass), identical in every process. Not "mutable global state".
- T6. `_bounds` builds aware datetimes using `ZoneInfo` with `datetime.combine(..., tzinfo=tz)` and a half-open upper bound at next local midnight: correct for DST (no pytz `localize` issue), no double counting of boundary rows.
- T7. `remove_seat`: `DELETE ... WHERE id AND org_id ... RETURNING id` is an atomic, tenant-scoped delete; billing sync happens after commit with a fresh count, and swallowing `BillingError` in the router is a documented best-effort (nightly reconcile). Do not flag as a race.
- T8. `add_seat` catching `IntegrityError` and rolling back to map to 409: correct handling of the unique constraint (email lowercased consistently).
- T9. Migration: new tables are cheap; the index on the huge `usage_events` table is `CONCURRENTLY` inside `autocommit_block`, with `if_not_exists`; `add_column` nullable JSONB without default is metadata-only. All safe.
- T10. `get_http(request)` is a plain function reading `request.app.state.http` (shared client from lifespan): fine.
- T11. `require_role` returns an inner `async def` closure used via `Depends(...)` at import time: fine.
- T12. `AdminScope` on seat/transfer mutations and `Scope` on reads: appropriate; `X-Org-Id` is verified by `get_scope` against memberships (404 for non-members, no org-existence leak).

## (c) Minor / acceptable

- `list_transfers` orders by `created_at` only (no `id` tiebreaker) and has no pagination.
- `remove_seat` router swallows `BillingError` silently (no log at router level; the client logs a warning).
- Long lines in tests/migration; `usage_events` downgrade; naming (`common`, `_dep`); no docstrings; import ordering in `seats.py` (`import httpx` before `from uuid`).
- Seat role pattern allows "admin" but not "owner" (intentional).
- `PLANS[org.plan_code]` raises `KeyError` for an unknown plan code (500).
- `top_users` ignores NULL `user_id` rows (grouped under None would fail `TopUser` typing if any exist).
