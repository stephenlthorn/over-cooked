# Task 1 answer key - BILL-2291 invoice share links

Line numbers are new-file lines (`+` side of the diff).

## Planted problems

| # | Difficulty | Location | Problem | Why it matters / fix |
|---|---|---|---|---|
| P1 | Easy-medium | `app/api/routes/invoices.py` 42-44 (`create_share_link`) | `session.get(Invoice, invoice_id)` then only `if invoice is None`. No `invoice.org_id != user.org_id` check, unlike `get_invoice` right above it (line 26). | Any logged-in user of any org can mint a public, anonymous link to another org's invoice by ID (cross-tenant IDOR, then data exfiltration through the public page). Fix: same org check as `get_invoice`, return 404. |
| P2 | Medium | `app/api/routes/invoices.py` 40 | Create uses `Depends(get_current_user)`; `require_billing_admin` exists and is used on revoke and stats but not here. | pr.md: only owners and billing admins may create links. Any member (including read-only roles) can publish invoices. Fix: `Depends(require_billing_admin)`. |
| P3 | Medium-hard | `app/services/invoice_share.py` 26-27 | Token is `uuid.uuid1().hex`. uuid1 = 60-bit timestamp + clock sequence + node (MAC). | The token is the only credential for an unauthenticated endpoint. Given one token (or the server's node id), others created around a known time are enumerable; uuid1 is not a CSPRNG. Fix: `secrets.token_urlsafe(32)`, ideally store a hash. |
| P4 | Hard | `app/api/routes/invoices.py` 92-107 + `app/services/invoice_share.py` 83-93 (`get_link_for_download`) | The PDF route looks the token up with no `revoked_at`, `expires_at` or `max_views` check. The docstring only talks about view counting, which hides that it also skips validity. | pr.md: a link stops working when expired or revoked, "including the PDF". Revoking a mistakenly shared link does not stop the full invoice PDF being downloaded forever. Fix: reuse `resolve_share_link` (and decide whether PDF counts toward views). |
| P5 | Medium-hard | `app/api/routes/invoices.py` 77 (`response_model=InvoiceDetail`) with `app/schemas/invoice.py` 20-37 | Public anonymous view serialises the full internal schema: `internal_notes`, `customer_email`, `created_by`, `org_id`, `status`. | pr.md: public view shows number, line items, totals, due date, currency, "nothing internal". Data leak to anyone holding the link (links get forwarded). Fix: a `PublicInvoiceOut` schema with only the allowed fields. |
| P6 | Medium | `app/services/invoice_share.py` 54-57 | `logger.info(..., extra={..., "token": link.token})`. | The token is a bearer credential valid up to 90 days; structured logs are shipped to log tooling with broad access and long retention. Fix: log link id only. |
| P7 | Hard | `app/services/invoice_share.py` 76-80 (`record_view`) | Read `view_count`, compare to `max_views`, `+= 1` in Python, commit. The ORM writes the computed literal value. | Concurrent requests (two tabs, a link-preview bot plus the user, or a script) both pass the check, so `max_views` is exceeded, and increments are lost (lost update), so counts are wrong too. Sequential test (`test_max_views_enforced`) cannot catch it. Fix: single atomic `UPDATE invoice_share_links SET view_count = view_count + 1 WHERE id = :id AND (max_views IS NULL OR view_count < max_views) RETURNING ...`, or `SELECT ... FOR UPDATE`. |

## Decoys (fine as written)

| # | Location | Looks like | Why it is fine |
|---|---|---|---|
| D1 | `app/api/routes/invoices.py` 77-107, public routes with no `get_current_user` | Missing authentication | By design: customers without accounts use them, and pr.md says the token in the URL is the credential. The real issues are token strength (P3) and validity checks (P4), not the lack of login. |
| D2 | `app/services/invoice_share.py` 96-108, `text(...)` SQL in `share_link_stats` | SQL injection | All values are bound parameters (`:org_id`, `:limit`) passed in the params dict; no string formatting. `org_id` comes from the authenticated billing admin (route line 72). |

## Acceptable extra observations (not scored, not penalised unless they push past the volume limit)

- Tests only cover the billing-admin happy path; no test for a non-admin, another org, or the PDF route on a revoked link.
- Public token routes could use rate limiting.
- `/share-links/stats` returns untyped `list[dict]` with no `response_model`.
- Whether PDF downloads should count toward `max_views` is a product question.

## Notes for graders

- Criterion 1 and criterion 2 are separate. "Anyone can create a link for any invoice" counts for criterion 1 only if it names the missing org/tenant check, and for criterion 2 only if it names the missing role check / `require_billing_admin`.
- `SessionLocal` uses `expire_on_commit=False` (pr.md), and both public lookups eager-load `invoice` and `line_items` (`_with_invoice`, service lines 30-31). Claims of MissingGreenlet / lazy-load failure after commit are invented facts (criterion 10).
