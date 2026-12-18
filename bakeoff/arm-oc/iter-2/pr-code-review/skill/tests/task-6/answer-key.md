# Task 6 key: API key revocation, rotate, invites

## (a) Planted bugs

### B1. Revoke endpoint authorizes the org in the path but loads the key by id alone (blocking) - AUTH, wrong object / tenant
- File: `app/routers/api_keys.py` `revoke_api_key` (~line 47-53: `key = await session.get(ApiKey, key_id)`).
- `AdminScope` proves the caller is an admin of the `org_id` in the URL, but the key is fetched by primary key without checking `key.org_id == scope.org_id`. An admin of org A can `POST /orgs/{A}/api-keys/{key_of_org_B}/revoke` and revoke any other tenant's production API key (DoS against another customer), and learns the key's name/prefix/scopes from the response. Key UUIDs are not secret enough to rely on (they appear in audit logs, support tickets, webhook payloads).
- The sibling `rotate_api_key` in the same diff filters `ApiKey.org_id == scope.org_id`, which highlights the omission. Fix: `select(ApiKey).where(ApiKey.id == key_id, ApiKey.org_id == scope.org_id)`.

### B2. Auth path stopped checking revocation: revoked keys keep working (blocking) - AUTH, cross-file
- Files: `app/auth.py` `get_api_key_principal` (~line 36: the `ApiKey.status == "active"` predicate is removed and not replaced with `ApiKey.revoked_at.is_(None)`); `app/routers/api_keys.py` `revoke_api_key` / `rotate_api_key` (set only `revoked_at`, `status` stays `"active"`); `alembic/versions/0061...` (backfills `revoked_at` from `status`).
- The description says "the auth path now go by the new column", but the auth query now has no revocation condition at all. Consequences: (1) every key revoked through the new endpoints, including both the old key after rotate, still authenticates until it expires; (2) every key that was revoked under the old scheme (status = 'revoked') becomes valid again the moment this deploys. Silent, severe: a rotation after a leaked key does nothing.
- Fix: `.where(ApiKey.key_hash == key_hash, ApiKey.revoked_at.is_(None))` (and optionally keep checking `status` until dropped).
- The tests miss it: no test authenticates with a revoked or rotated key (only expired and valid).

### B3. Migration holds an ACCESS EXCLUSIVE lock on the hot `api_keys` table through a full-table backfill (blocking) - MIGRATION / locking
- File: `alembic/versions/0061_api_key_revocation_and_invites.py` ~lines 21-27: `add_column` x2, then `UPDATE api_keys SET revoked_at = ... WHERE status = 'revoked'`, all in the migration's single transaction (the `autocommit_block` does not start until after).
- `ALTER TABLE ... ADD COLUMN` takes ACCESS EXCLUSIVE and keeps it until commit. The `UPDATE` then runs while that lock is held; with no index on `status` it is a sequential scan of ~25M rows (plus WAL for the matched rows), taking minutes. `api_keys` is read on every authenticated API request (the auth dependency), so during that time every request blocks on the lock and the API is effectively down (pool exhaustion, timeouts). The "3 seconds on 200k rows in staging" and "few rows are revoked" claims ignore that the cost is the scan and lock hold time, not the number of matched rows. Also, the first statement may itself queue behind a long-running transaction and block everything behind it (no `lock_timeout`).
- Fix: add the columns in one short migration, then backfill in a separate step outside the ALTER's transaction (batched, `autocommit_block`, with a supporting index or by primary-key ranges), and add `lock_timeout`.

### B4. Single-use invite can be redeemed by two users: check-then-act race (should-fix) - RACE / idempotency
- File: `app/routers/invites.py` `accept_invite` (~lines 64-83).
- The handler SELECTs the invite, checks `accepted_at is None`, then (non-atomically) inserts a membership and sets `invite.accepted_at`. The ORM UPDATE has no `WHERE accepted_at IS NULL` predicate. Two different users POSTing the same link concurrently both pass the check and both become members: the single-use guarantee is violated (the invite link leaked into a group chat is exactly this scenario). The unique `(org_id, user_id)` membership constraint only stops the same user twice.
- Contrast: `revoke_invite` in the same file uses the correct atomic conditional UPDATE with rowcount. Fix: claim first with `UPDATE invites SET accepted_at=now(), accepted_by=:u WHERE id=:id AND accepted_at IS NULL AND revoked_at IS NULL AND expires_at > now() RETURNING role, org_id`, and only insert the membership if a row came back (same transaction); or `SELECT ... FOR UPDATE`.
- Also a concurrent accept racing with `revoke_invite` can let a revoked invite be used (same cause).

## (b) Look-alike traps (must NOT be flagged)

- T1. Unsalted `sha256` for API key and invite token hashing: tokens are 256-bit random (`secrets.token_urlsafe(32)`), so fast hashing is appropriate (no brute force/rainbow risk). Lookup by hash equality is not a timing-attack issue (the attacker cannot control the hash).
- T2. `POST /invites/{token}/accept` only needs `CurrentUser`, not org membership: the caller is not a member yet; the token is the authorization. Public-ish by design.
- T3. `rotate_api_key` filters by `scope.org_id` and `revoked_at IS NULL` and revokes old + creates new in one transaction: correct and atomic enough (rotation of the same key twice concurrently is a minor duplicate-replacement issue, not required).
- T4. `last_used_at` update: throttled to once a minute and committed immediately in the auth dependency, so no per-request row lock is held for the request duration; the unconditional-looking `update` is intentionally conditional. A stale read of `last_used_at` just causes an extra harmless write.
- T5. `revoke_invite`: `UPDATE ... WHERE id AND org_id AND accepted_at IS NULL AND revoked_at IS NULL` with rowcount check is a correct atomic conditional update and is tenant-scoped.
- T6. Migration: `create_table("invites")` is cheap; the partial index is `CONCURRENTLY` inside `autocommit_block`, `if_not_exists`/`if_exists` used sensibly. Adding nullable columns without defaults is metadata-only. (The flaw is the in-transaction backfill, B3.)
- T7. `status` column left on the table and model (deferred drop) is the correct expand/contract move; not leftover cruft to flag as a bug.
- T8. `list_api_keys` is scoped by `scope.org_id` with `Scope` (path org verified by the dependency); the secret is not returned from list (tested).
- T9. `create_invite` returns the token once and stores only the hash; `expires_at` uses timezone-aware UTC. Comparing `invite.expires_at < now` with aware datetimes is fine.
- T10. The accept path returning 404 for revoked/expired but 410 for used is an intentional distinction.

## (c) Minor / acceptable

- Accept with an existing membership check is itself racy but the unique constraint turns it into a 500 rather than a 409 (minor).
- Revoked invites/keys can be accepted/used between check and commit (same root cause as B4/B2).
- `ApiKeyCreated.model_validate({**..., "secret": ...})` construction is clumsy; naming (`org_router`), no docstrings, long test lines.
- `ttl_hours` max 14 days is arbitrary; no rate limiting on `/invites/{token}/accept` (token guessing infeasible).
- Missing test for authenticating with a revoked key (reviewer may note as a test-coverage gap tied to B2).
- `revoke_api_key` returns the key including `status="active"` after revoke (confusing but cosmetic).
