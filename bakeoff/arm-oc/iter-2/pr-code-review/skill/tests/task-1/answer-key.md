# Task 1 key: invoice payments, attachments, void audit

## (a) Planted bugs

### B1. Attachments router bypasses org membership check (blocking) - AUTH, cross-hunk
- Files: `app/routers/attachments.py` (router declaration ~line 15, all handlers), `app/main.py` (include_router), context in `app/routers/invoices.py` line ~11.
- Class: authorization hole; scoped dependency present on sibling router but not on this one.
- The existing invoices router is declared with `dependencies=[Depends(org_scope)]`, which is what verifies the caller is a member of the `org_id` in the path. The new `attachments` router is a separate `APIRouter` with no such dependency, and its handlers only take `CurrentUser` (authentication, not membership). `_get_invoice` filters by `org_id` and `invoice_id`, but `org_id` is the attacker-controlled path value, so the filter proves nothing.
- Failure scenario: user Mallory (member of org A only) calls `GET /orgs/{B}/invoices/{inv}/attachments` and `GET .../attachments/{id}/download` with org B's ids (UUIDs leak via share links, emails, logs) and reads B's POs; she can also POST uploads into B's invoices. Any authenticated user can read/write any org's attachments.
- Fix: put `dependencies=[Depends(org_scope)]` on the attachments router (and use `Scope`), or use `Scope` in each handler.
- The description's claim ("behave exactly like the existing endpoints with respect to tenancy") is false.

### B2. Payment vs void race: read-modify-write without a lock (blocking) - RACE, spans two endpoints
- Files: `app/services/payments.py` `apply_payment` (~lines 38-58), `app/routers/invoices.py` `void_invoice` (~line 77).
- Class: lost update / TOCTOU between two endpoints touching the same row; also concurrent payments.
- `apply_payment` does `SELECT` (no `FOR UPDATE`), checks `status == "open"` and the balance in Python, then flushes `UPDATE invoices SET paid_cents=..., [status='paid']`. `void_invoice` is a separate atomic UPDATE. Interleaving: payment reads open invoice -> void commits -> payment's UPDATE commits. Result: voided invoice has `paid_cents` increased (money accepted on a void invoice), or on a full payment `status` is overwritten from `void` to `paid` (the ORM UPDATE has no `status = 'open'` predicate).
- Also two concurrent payments on an invoice with balance 100: both read paid=0, each adds 100 -> last writer wins, one payment is recorded in `invoice_payments` but `paid_cents` reflects only one (lost update), or both pass the overpayment check and sum exceeds total if the writes were increments.
- Fix: `select(...).with_for_update()`, or a single atomic `UPDATE invoices SET paid_cents = paid_cents + :amt ... WHERE id=:id AND org_id=:org AND status='open' AND paid_cents + :amt <= total_cents` and check rowcount.
- The description's "single request transaction ... consistent" claim is false: default READ COMMITTED gives no protection to a read-then-write.

### B3. Idempotency lookup not scoped to the org (should-fix) - AUTH / cross-tenant leak
- File: `app/services/payments.py` ~line 27-31.
- The unique constraint is `(org_id, idempotency_key)` but the replay lookup filters only on `idempotency_key`. Org B submitting key `key-12345678` that org A already used gets back org A's `InvoicePayment` (id, invoice_id, amount) with a 201, and their own payment is silently never recorded. Cross-tenant information disclosure plus a silently dropped payment. Keys are client-chosen so collisions are trivially engineered.
- Fix: add `InvoicePayment.org_id == scope.org_id` (and ideally compare invoice_id/amount for replay mismatch).

### B4. Path traversal via client-supplied filename (should-fix; blocking if reviewer judges severity high) - SECURITY
- File: `app/routers/attachments.py` `upload_attachment` ~line 52-55.
- `dest = dest_dir / file.filename` with the raw multipart filename. A filename of `../../../other-org/<invoice>/po.pdf` (or an absolute path, which makes `Path.__truediv__` discard the base) writes anywhere the process can write, including over other tenants' attachments; `storage_path` then also serves it back via download. Should use a generated name (uuid) and keep the original only as metadata.
- Secondary (acceptable to mention alongside): `dest.write_bytes` and `mkdir` are blocking filesystem calls inside an `async def`, and the whole upload is read into memory before the size check.

## (b) Look-alike traps (must NOT be flagged as bugs)

- T1. `void_invoice`: the conditional `UPDATE ... WHERE status='open'` with `rowcount` check is properly atomic. The change only adds audit columns. Not a race by itself (the race is in `apply_payment`).
- T2. `list_invoices`: `text(f"{col} {direction}")` is f-string SQL, but `col` comes from the `_SORTS` dict (`.get` with a constant default) and `direction` is one of two literals. No injection.
- T3. `GET /public/invoices/terms` and `GET /public/invoices/{token}/pdf` have no auth: they are intentionally public (share-token model; terms is static text). The `{token}` lookup is by an unguessable unique token. Route ordering: `/terms` is declared before `/{token}`, so it is not shadowed.
- T4. `payment_terms` is a plain `def` that does blocking `read_text()`; FastAPI runs it in a threadpool. Fine. The PDF endpoint correctly uses `run_in_threadpool` for the CPU-bound renderer.
- T5. `list_invoices` / `get_invoice` / `create_invoice` unscoped-looking `Depends(org_scope)` on the router plus `Scope` in the handler: scoped by `scope.org_id`, not path input. Fine.
- T6. Migration only creates new tables and nullable columns (`voided_at`, `voided_by`) plus an FK on a new nullable column; cheap, no big-table rewrite. `downgrade` drops tables in a valid order.
- T7. `Idempotency-Key` header length validation, `Annotated[str, Header(...)]` usage is correct FastAPI.
- T8. `apply_payment` raising typed exceptions and mapping them in the router; `raise HTTPException(...)` inside `except` without `from` is style only.

## (c) Minor / acceptable to mention, not required

- Offset pagination with `ORDER BY total_cents` has no tiebreaker, so pages can repeat/skip equal rows.
- Same-key concurrent first requests: second hits the unique constraint -> unhandled `IntegrityError` -> 500 instead of replay.
- `_get_invoice` has no type annotation for `session`; helper names (`inv`, `att`, `amt`), long lines in tests, missing docstrings.
- `FileResponse` `filename` header uses the stored name (starlette encodes it).
- Content-type is client-declared (no sniffing).
- Unused `Query`/imports nits.
