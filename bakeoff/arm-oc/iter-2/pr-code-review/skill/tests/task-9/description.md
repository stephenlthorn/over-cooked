# Cached reports, idempotent exports, and a timezone-aware daily digest

## Summary

Three things for the "Pulse" insights add-on, plus the migration they share.

### Reports (`GET /reports/{number}`, `GET /reports/branding`)
- Reports are addressed by their human-friendly number (`R-12`, shown in the UI and in emails). Numbers are allocated per org, so every org has its own #1, #2, ... The row lookup is always `WHERE org_id = :org AND number = :n`.
- Results are cached in Redis for 5 minutes (`full` and `summary` variants are separate entries). Org branding (name, accent colour, logo) is cached for an hour. A small helper, `cache_key(kind, ident, namespace=..., variant=...)`, builds the keys so we stop hand-formatting them.

### Exports (`POST /exports`)
- Admin-only. Requires an `Idempotency-Key` header. We insert the job with `INSERT ... ON CONFLICT DO NOTHING`, then read it back; `201` for a new job, `200` for a replay. Keys are scoped per org by a `UNIQUE (org_id, idempotency_key)` constraint, so two orgs can use the same key (the web client derives keys from the export kind and date, so collisions across orgs are expected).

### Daily digest (`app/services/digest.py`)
- Each user picks a local hour (default 8am) and a timezone. The digest job runs every 5 minutes, finds users whose local hour matches and who have not had a digest today (local date), and emails them their notifications since the last digest (max 200). The next window starts at the moment the digest was sent, so nothing is sent twice.
- Users are processed concurrently (10 at a time), each in its own session; the per-user row is locked with `FOR UPDATE SKIP LOCKED` so overlapping runs of the job cannot double-send.
- One-click unsubscribe link in the email: `GET /unsubscribe/{user_id}/{signature}` (HMAC-signed, no login). It is a GET on purpose, since mail clients and corporate link scanners need it to work without a form post.

### Migration `0140`
- `digest_state.last_digest_at` moves from `timestamp` to `timestamptz` so the new code can use aware datetimes everywhere (the old column was written with `datetime.utcnow()`, i.e. naive UTC). The table is small, so the in-place `ALTER` is fine.
- New `reports` and `export_jobs` tables.
- `notifications (user_id, created_at)` index built `CONCURRENTLY` in an `autocommit_block` for the digest query.

## Context

For anyone wondering why naive timestamps exist at all: the app started life on-prem, and our RDS parameter group still carries `timezone = America/New_York` from that setup. Application code never relies on it, since it always passes explicit UTC values.

## Testing

- Report caching (hit, summary variant, 404), branding, export idempotency (same key twice; same key from two orgs), `is_due` for a New York user, digest sends once and advances the watermark, disabled users skipped.
- Ran the digest job against a staging copy with 5k users: completed in about 40 seconds.
- `alembic upgrade head && alembic downgrade -1` on staging.
