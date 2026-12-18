# Tenant-scoped events + member role management

Two related pieces for the team-management work (TEAM-88).

## 1. events.tenant_id (migration 0063)

Reporting queries on `events` currently join through `projects` to find the tenant, which is slow now that the table is in the hundreds of millions of rows. This denormalises `tenant_id` onto `events` and indexes `(tenant_id, created_at)`.

The migration is written to be safe on the live table: the backfill runs in 20k-row batches outside the migration transaction (`autocommit_block`), and the index and NOT NULL are applied only after the backfill so each is a quick metadata step. I ran it on the 5M-row staging copy and it took a few seconds. `events.project_id` is NOT NULL with an FK, so every row has a tenant to backfill from. Writers are updated in a follow-up PR; for now the column is populated by the backfill only.

## 2. Member role management

- `GET /members` - list members of the caller's tenant
- `PATCH /members/{id}/role` - change a member's role (admin only, `member` or `admin`; owner can never be assigned this way)
- `DELETE /members/{id}` - remove a member (admin only, owner cannot be removed)

Both mutating endpoints write an audit log entry. Members are always looked up within the caller's tenant, so ids from other tenants 404.

## Tests

`tests/test_members.py` covers admin and member callers, owner assignment, cross-tenant ids and owner removal. Existing suite green.
