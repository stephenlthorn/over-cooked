**Verdict: Request changes** - Not safe to merge: any logged-in user in any org can create a public link to any invoice, and the public view leaks internal fields.

Three description rules do not hold: "only owners and billing admins can create" (#1), "nothing internal is exposed" (#2), and "applies to everything the link opens, including the PDF" (#3).

### Blocking

#### 1. Create endpoint has no role check and no org scoping - `app/api/routes/invoices.py:36-44`
**What happens:** The route depends on `get_current_user`, not `require_billing_admin`, and `session.get(Invoice, invoice_id)` is never compared with `user.org_id`. A plain member of org B posts org A's invoice id, gets a public URL, and reads org A's invoice anonymously.
**Fix:** `user: User = Depends(require_billing_admin)` and `if invoice is None or invoice.org_id != user.org_id: raise HTTPException(404)`.
**Test:** Org B billing admin creates a link for org A's invoice, expect 404; org A member without the role, expect 403.

#### 2. Public view returns internal fields - `app/api/routes/invoices.py:77`
**What happens:** `response_model=InvoiceDetail` serializes `customer_email`, `internal_notes` and `created_by` (`app/schemas/invoice.py:28-36`) to anyone holding the URL.
**Fix:** A `PublicInvoiceOut` schema with number, line items, totals, due date and currency only.
**Test:** GET the public view; assert the JSON keys equal the allowed set and `internal_notes` is absent.

#### 3. PDF ignores revocation, expiry and max_views - `app/services/invoice_share.py:83-93`
**What happens:** `get_link_for_download` checks only that the token exists. After revoke, expiry, or the last allowed view, `/public/invoices/{token}/pdf` (`app/api/routes/invoices.py:98-101`) still returns the full invoice forever.
**Fix:** Call `resolve_share_link` (and the max_views check) here and map `ShareLinkExpired` to 410.
**Test:** Create, revoke, GET `/pdf`; expect 410.

#### 4. Token is predictable - `app/services/invoice_share.py:26-27`
**What happens:** `uuid1()` is a timestamp plus the host MAC. Anyone holding one link can guess tokens minted near the same time and open other customers' invoices.
**Fix:** `return secrets.token_urlsafe(32)`.
**Test:** Two tokens minted back to back must not share the MAC-derived last 12 hex chars.

#### 5. max_views is a lost-update race - `app/services/invoice_share.py:76-80`
**What happens:** Two concurrent views of a `max_views=1` link both read `view_count=0`, both pass the check, both write 1. The limit is exceeded.
**Fix:** `UPDATE invoice_share_links SET view_count = view_count + 1 WHERE id = :id AND (max_views IS NULL OR view_count < max_views) RETURNING view_count`; zero rows means 410.
**Test:** `asyncio.gather` 10 GETs on a `max_views=1` link against Postgres; expect exactly one 200 and `view_count == 1`.

### Non-blocking

#### 6. Live token written to logs - `app/services/invoice_share.py:54-57`
`"token": link.token` puts a working bearer credential in log storage. Log the link id instead.

<details><summary>Checked and clean</summary>

- Races: link creation has no lookup-then-insert; revoke is a single write.
- Authz: revoke and stats use `require_billing_admin` and scope by `org_id`.
- Migrations: none in this PR (table from #1187).
- Async: all DB and PDF calls awaited; no blocking calls; returning `link.invoice` after commit is fine with `expire_on_commit=False` and eager loading.
- Transactions/idempotency: no external side effects.
- Injection/input: stats SQL uses binds only; `ttl_days`/`max_views` bounded; datetimes are timezone-aware.

</details>
