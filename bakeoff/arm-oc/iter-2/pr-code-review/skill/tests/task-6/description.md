# API key revocation timestamps, last-used tracking, rotate, and org invite links

## Summary

Follow-up to the API key work. Customers asked for (1) a way to see when a key was last used, (2) a rotate button, and (3) shareable single-use invite links so admins don't have to enter each teammate's email.

### API keys
- Replaces the old `status` string (`active`/`revoked`) with a `revoked_at` timestamp so we know *when* a key died. `status` stays on the table for now (we'll drop it in a cleanup PR) but nothing new reads it; the list endpoint and the auth path now go by the new column.
- New `POST /orgs/{org_id}/api-keys/{key_id}/revoke` (admin only) and `POST .../rotate` (admin only; creates a replacement with the same name/scopes/expiry and revokes the old one in a single transaction, returns the new secret once).
- `last_used_at` is stamped by the API key auth dependency. To avoid writing on every request it only updates when the previous value is more than a minute old, and it commits right away so we are not holding a row lock for the rest of the request.
- Secrets are `gw_` + 32 random url-safe bytes; only the SHA-256 is stored (the tokens are high entropy, so no need for a slow hash or salt).

### Invites
- `POST /orgs/{org_id}/invites` (admin) returns a single-use link token valid for `ttl_hours` (default 72, max 14 days). Only the hash is stored.
- `POST /invites/{token}/accept` is called by a logged-in user to join the org with the invite's role. It is deliberately not tied to an org membership (the caller is not a member yet).
- `DELETE /orgs/{org_id}/invites/{id}` revokes an unused invite with a single conditional UPDATE.

### Migration 0061
- Adds `revoked_at` and `last_used_at` to `api_keys` and carries over already-revoked keys (`status = 'revoked'`) into `revoked_at`.
- Creates `invites`.
- Adds a partial index on `(org_id, created_at) WHERE revoked_at IS NULL`, built CONCURRENTLY in an `autocommit_block`.

`api_keys` has grown to about 25M rows now that the device-pairing flow mints a key per paired device, but only a small percentage are revoked, so the backfill touches few rows.

## Testing

- New tests for create/list/revoke/rotate, member forbidden, expired keys, last-used stamping, invite accept, double-accept (410), revoke, existing member (409), unknown token.
- Migration applied/reverted on staging (about 200k keys) in 3 seconds.
- Checked in Swagger that the secret only appears in the create/rotate responses.
