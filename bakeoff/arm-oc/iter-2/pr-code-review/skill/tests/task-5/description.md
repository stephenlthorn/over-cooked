# TeamHub: seat management, credit transfers, advanced usage report

## Summary

Three features for the Team/Enterprise tiers, plus the plumbing they share. Opened as one PR because the enterprise pilot needs all three together and they share the new migration; each lives in its own module so it can be reviewed separately.

### Seats (`/seats`)
- List, invite and remove seats for the org selected by `X-Org-Id`. Invite/remove require owner or admin.
- The plan's `max_seats` comes from the plan catalog (`free` 3, `team` 25, `enterprise` 500). Inviting checks the current seat count against the limit, then tells the billing provider the new seat quantity before creating the local row, so we never have a seat we are not billing for. A unique `(org_id, email)` constraint turns duplicate invites into a 409.
- Removing a seat is a single `DELETE ... RETURNING`; after commit we push the remaining count to billing (best effort, billing reconciles nightly).

### Credit accounts and transfers (`/credits`)
- Orgs can have several credit accounts (per team or per project). Admins can move credits between two accounts, or consolidate several accounts into one.
- Both accounts of a transfer are locked with `SELECT ... FOR UPDATE`, scoped to the caller's org, before balances are changed, so concurrent transfers cannot double-spend. A DB CHECK keeps balances non-negative as a backstop.
- Consolidation locks all involved accounts in id order and writes one `Transfer` per source for the audit trail.

### Advanced usage report (`/reports/usage`)
- Daily unit totals and top users for a date range (max 92 days), in the **org's own timezone** so the numbers match the invoice, which is cut at local midnight. Enterprise-only (`advanced_reports` feature).
- Range bounds are built with `zoneinfo` so DST days are handled. The daily and top-user queries run concurrently, each in its own session.
- Feature gating goes through `require_feature`, which reads entitlements through a small 60 second per-process cache so we don't hit the orgs table on every request of a chatty dashboard. Entitlements for seat limits are always loaded fresh, not from the cache.

### Plumbing
- `require_role` dependency + `AdminScope`.
- Migration `0128`: `orgs.feature_overrides` (nullable JSONB), the three new tables, and an index on `usage_events (org_id, occurred_at)` for the report. `usage_events` is our biggest table, so the index is created `CONCURRENTLY` inside an `autocommit_block`.

## Testing

- Seats: invite, billing sync call, limit on the free plan, duplicate email, member forbidden, remove.
- Transfers: happy path, insufficient credits, foreign-org account (404), consolidation.
- Report: totals and top users, free plan gets 402, range cap.
- `ruff` and `mypy` clean. Migration applied and reverted on a local DB.

## Notes

The billing client uses the app-wide `httpx.AsyncClient` from `app.state`. No new dependencies.
