# Task 5 answer key (held-back, hardest) - events tenant migration + member role management

## Planted bugs

### B1 - Index created non-concurrently and NOT NULL set on a huge hot table, inside the migration transaction (high)
- File: migrations/versions/0063_events_tenant_scope.py, lines 36-37 (`op.create_index(...)` with no `postgresql_concurrently`, then `op.alter_column(..., nullable=False)`), both after the autocommit_block ends, so they run in the regular migration transaction.
- What: the backfill is (correctly) batched, which makes the migration look careful, but the index build takes a SHARE lock on `events` that blocks all INSERT/UPDATE/DELETE for the whole build, and `SET NOT NULL` takes ACCESS EXCLUSIVE and does a full table scan to validate. On a table with hundreds of millions of rows (per the description) that is minutes to hours of write outage on the busiest table; the "I tested on 5M rows in a few seconds" claim does not extrapolate. Also, because writers are not updated yet (stated in the description), rows inserted during/after the backfill have NULL tenant_id; the NOT NULL step can fail or, if it passes, the app writing events without tenant_id will start failing - a second reason not to set NOT NULL here.
- Severity: high.
- To count: must say the `create_index` is not concurrent and runs in the transaction on a very large write-hot table (blocks writes), and/or that SET NOT NULL does an exclusive full scan; fix = `postgresql_concurrently=True` inside autocommit_block, and add a CHECK ... NOT VALID + VALIDATE then SET NOT NULL (or defer NOT NULL until writers are updated). Mentioning the unpatched writers leaving NULLs is a bonus (accepted as part of the same finding or separately).

### B2 - Privilege check on the wrong object in change_role (critical)
- File: app/routers/members.py, lines 53-54 (`if member.role not in ADMIN_ROLES: raise 403`).
- What: the role gate inspects the TARGET membership (`member`, fetched by id) instead of the ACTOR (`actor` from `get_membership`, which is injected and then never used for the check). Consequence: any authenticated member of the tenant can change the role of any admin or the owner (e.g. demote the owner to member), while real admins get 403 when trying to promote/demote plain members. `remove_member` right below does it correctly (`actor.role`), which shows the intent. Tests pass because `test_admin_can_demote_admin` happens to target an admin and `test_member_cannot_change_roles` happens to target a plain member.
- Severity: critical (authorization bypass, tenant takeover by demoting owner).
- To count: must state that the check uses `member.role` (target) rather than `actor.role`, and the resulting hole (non-admin can modify admins/owner) and/or the inverted behaviour; ideally notes the tests accidentally agree.

### B3 - Missing `await` on `audit.record` in change_role (high)
- File: app/routers/members.py, line 56 (`audit.record(...)` not awaited; `record` is `async def`, services/audit.py).
- What: calling a coroutine function without await only creates a coroutine object; the AuditLog row is never added to the session, and the code goes on to commit. The role change succeeds with NO audit entry, only a "coroutine was never awaited" RuntimeWarning. `remove_member` awaits it correctly. The description asserts both mutating endpoints write audit entries. Tests do not assert audit rows.
- Severity: high (silent loss of a security audit trail).
- To count: must identify the un-awaited coroutine at line 56 and that the audit entry is never written.

## Traps (leave alone)

### T1 - Backfill UPDATE of the entire events table (migration lines 19-33)
Looks like a giant UPDATE holding locks in one transaction. It runs in 20k-row batches inside `autocommit_block()` (each statement autocommits), selecting by `tenant_id IS NULL` with LIMIT via a subquery so each loop makes progress and terminates when rowcount is 0, and the batch size is bound via `:n`. This part is correct (the problem is only what comes after it, B1).

### T2 - No explicit tenant/owner check on `_tenant_member` consumers (members.py lines 27-33, 53, 69)
Looks like an IDOR (member fetched by id). The lookup filters `Membership.tenant_id == tenant_id` from the caller's tenant, and `test_member_in_other_tenant_is_404` covers it. Fine.

### T3 - `downgrade()` drops the column (migration lines 40-42)
Looks like destructive/irreversible data loss. The column is entirely derived (copy of `projects.tenant_id`) and was created by this same migration, so dropping it loses nothing; the downgrade is symmetric and drops the index first. Fine.

### T4 - `RoleChange` body lets a client send a `role` (members.py line 18)
Looks like mass assignment / privilege escalation. The field is `Literal["member", "admin"]`; "owner" is rejected with 422 (tested), and no other membership fields are writable. Fine (the escalation risk is only B2, which is about who is allowed to call it).

## Style imperfections (do not spend findings)
- `index=False` explicit on the model's `tenant_id` column (odd but harmless) and model column placed before `name`.
- `ADMIN_ROLES` set constant not an enum; `MemberOut` in router module.
- No docstrings anywhere; the migration docstring is thin.
- Test lines over 100 characters; tests use many fixtures not shown.
- `remove_member` audits before delete without comment; 404-vs-403 ordering differs between the two endpoints.
