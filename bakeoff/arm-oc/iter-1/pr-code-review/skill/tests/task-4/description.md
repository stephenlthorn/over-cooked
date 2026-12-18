# Projects: detail, update, archive, export, sortable list

Fills out the projects API for the new workspace UI.

- `GET /projects/{id}`, `PATCH /projects/{id}`, `DELETE /projects/{id}` (soft delete, sets `archived_at`)
- `GET /projects/{id}/export?fmt=csv` - single project export; formats are registered at app startup so other modules can plug theirs in later
- `GET /projects` now supports `sort` (name / created / updated), `desc`, `limit` and `offset`
- new `get_tenant_project` dependency that loads a project scoped to the caller's tenant and 404s on anything else (archived projects included), so handlers cannot forget the tenant filter
- migration `0051` adds a `(tenant_id, name)` index for the sorted list; built concurrently because `projects` is hot

PATCH only accepts `name` and `description`; tenant and ids are not writable.

Tests cover cross-tenant access, partial update, archive visibility, a hostile `sort` value and export.
