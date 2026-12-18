# Task 4 answer key - projects API (mostly clean PR)

## Planted bugs

### B1 - Negative `offset` is not validated (medium, minor)
- File: app/routers/projects.py, line 66 (`offset: int = Query(0)`; `limit` has `ge=1, le=100`, `offset` has no `ge=0`).
- What: a client sending `offset=-1` reaches Postgres as `OFFSET -1`, which raises "OFFSET must not be negative" and surfaces as a 500 instead of a 422. Authenticated-only, no data exposure, trivial fix (`ge=0`).
- Severity: medium (low-impact; anything higher is over-calling).
- To count: must mention that `offset` lacks a lower bound / negative offset errors (500). A review that spends its findings elsewhere and misses this loses little; a review that over-claims severity should be marked down.

## Traps (leave alone; flagging any of these as a bug is a false positive)

### T1 - get/patch/delete/export have no explicit owner/tenant check (projects.py lines 83-115, deps.py lines 39-53)
Looks like an IDOR. Every one of them takes `Depends(get_tenant_project)`, which filters `Project.tenant_id == tenant.id` (tenant from the authenticated user) and excludes archived projects, and the first test asserts a cross-tenant fetch is 404.

### T2 - f-string SQL in `list_projects` (projects.py lines 72-79)
Looks like SQL injection. `column` and `direction` come from an allowlist dict lookup (`SORT_COLUMNS.get(sort, "created_at")`) and a literal ternary, never from raw input; tenant, limit and offset are bound parameters. The test with `sort="name; DROP TABLE..."` demonstrates the fallback.

### T3 - module-level mutable dict `EXPORT_FORMATS` (projects.py lines 18-22)
Looks like shared mutable state. It is only written by `register_export_format` called once from the lifespan startup (main.py), before requests are served, and read-only afterwards. No await between read and write.

### T4 - `CREATE INDEX` migration (0051)
Looks like it could lock `projects` or fail inside a transaction. It uses `postgresql_concurrently=True` inside `autocommit_block()`, with `if_not_exists`, and the downgrade drops concurrently too. Correct.

### T5 - `setattr` loop in `update_project` (lines 92-96)
Looks like mass assignment. The body model `ProjectUpdate` only declares `name` and `description`, so `model_dump(exclude_unset=True)` cannot contain tenant_id/archived_at. Safe.

## Style imperfections (do not spend findings)
- `fmt` vs `format` naming; `desc` param shadows nothing but reads like a builtin-ish name.
- `ProjectCreate`/`ProjectOut` defined inside the router module rather than schemas package.
- Router has no docstrings; `csv_export` writes a single row with no header.
- `list_projects` builds `ProjectOut` by hand from rows instead of response mapping.
- `update_project` sets `updated_at` manually rather than with `onupdate`.
- Test file long lines.
