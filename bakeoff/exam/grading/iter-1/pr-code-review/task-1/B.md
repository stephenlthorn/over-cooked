Here's a review you can post on Dana's PR. It's request changes: four of the findings are blockers. I reviewed from the diff and description only, with no repo checkout, so anything that depends on code outside the diff is marked as an assumption.

---

**Verdict: Request changes** - any logged-in user from any org can make a public link to any invoice. The public page also exposes internal fields and customer contact details. And revoked or expired links still serve the PDF.

### Blockers

**1. Any authenticated user can create a public link to any org's invoice**
`app/api/routes/invoices.py:36-53`

`create_share_link` uses `Depends(get_current_user)` instead of `require_billing_admin`. It also loads the invoice with `session.get(Invoice, invoice_id)` and never checks `invoice.org_id`. Compare `get_invoice` just above (L26), which does check it. Any logged-in user, in any role and in any org, can `POST /invoices/<someone else's invoice id>/share-links` and get back a working unauthenticated URL to that invoice. That is a cross-tenant leak. It also breaks the spec rule "Only org owners and billing admins can create or revoke links". The tests only use `billing_admin_headers` on an invoice in the admin's own org, so neither path is covered.

**Fix:**
```python
user: User = Depends(require_billing_admin),
...
invoice = await session.get(Invoice, invoice_id)
if invoice is None or invoice.org_id != user.org_id:
    raise HTTPException(status_code=404, detail="Invoice not found")
```
Add tests for a member-role user (expect 403) and for an admin from another org (expect 404).

**2. The public page returns customer email, internal notes and creator ID to anyone with the link**
`app/api/routes/invoices.py:77` (`response_model=InvoiceDetail`), `app/schemas/invoice.py:28-37`

The public view reuses the internal `InvoiceDetail` schema. That schema serializes `customer_email`, `internal_notes` and `created_by` along with the invoice data. (I'm assuming the class shown at L28-37 is `InvoiceDetail`. Its name is above the hunk.) The spec says only invoice number, line items, totals, due date and currency are public. Notes, customer contact details and who created it must not be. Every shared link would leak all three to an unauthenticated reader, and the link can be forwarded.

**Fix:** add a dedicated `PublicInvoiceOut` with exactly the allowed fields (number, issue/due date, currency, subtotal, tax, total, line items), and use it as the `response_model`. Add a test that asserts `internal_notes` and `customer_email` are absent from the public response.

**3. The PDF endpoint ignores revocation, expiry and `max_views`**
`app/services/invoice_share.py:83-93`, `app/api/routes/invoices.py:92-101`

`get_link_for_download` only checks that the token exists. Suppose a billing admin revokes a link that was sent to the wrong customer. `GET /public/invoices/{token}` then returns 410, but `GET /public/invoices/{token}/pdf` keeps serving the full invoice PDF indefinitely. The same applies after expiry or after `max_views` is used up. The spec is explicit that the rules apply "to everything the link opens, including the PDF". The docstring decision not to count downloads as views is fine. Skipping the validity checks is not. This also means revocation (the remedy for a leaked link) doesn't work.

**Fix:** have `get_link_for_download` reuse the checks in `resolve_share_link` (revoked, expired, `view_count >= max_views`). Map `ShareLinkExpired` to 410 in the PDF route, as the view route does. A test that revokes a link and then requests `/pdf` would have caught this.

**4. Share tokens are predictable, and they are written to the logs**
`app/services/invoice_share.py:26-27`, `app/services/invoice_share.py:54-57`

The token is the only credential, but `uuid.uuid1()` is not random. It is built from a 60-bit timestamp, a clock sequence and the host's MAC address. Anyone who creates one link of their own learns the node and clock-sequence fields. To find other orgs' links, they then only need to search the timestamp range around when those links were created. Separately, `logger.info(..., extra={"token": link.token})` writes every live credential to the log pipeline, so anyone with log access can open any shared invoice.

**Fix:** `secrets.token_urlsafe(32)`, and drop `token` from the log line (log `link.id` instead). Storing only a SHA-256 of the token and looking up by hash would also keep a DB read replica or backup from becoming a set of working links. That's worth doing while the table is new.

### Should fix

**5. `max_views` can be exceeded by concurrent requests, and views are undercounted**
`app/services/invoice_share.py:76-80`

The limit check (`link.view_count >= link.max_views`) and the increment (`link.view_count += 1`) are separate steps done in Python on an unlocked row. Take a link with `max_views=1`: five parallel GETs all read `view_count = 0`, all pass the check, all serve the invoice, and all write `1`. The cap is bypassed and the dashboard stats show one view.

**Fix:** one conditional atomic update, treating zero rows as exhausted:
```python
res = await session.execute(
    update(InvoiceShareLink)
    .where(
        InvoiceShareLink.id == link.id,
        or_(InvoiceShareLink.max_views.is_(None),
            InvoiceShareLink.view_count < InvoiceShareLink.max_views),
    )
    .values(view_count=InvoiceShareLink.view_count + 1)
)
if res.rowcount == 0:
    raise ShareLinkExpired()
await session.commit()
```

### Questions

- `app/services/invoice_share.py:71` - is `invoice_share_links.expires_at` (from #1187) declared `DateTime(timezone=True)`? If it is a naive `timestamp`, `link.expires_at <= now` compares naive with aware and raises `TypeError`. Every public view would then be a 500. Writing an aware value at L48 may also fail or be shifted.
- `app/schemas/invoice.py:59` - the generated URL is `{public_base_url}/s/{token}`, but the API routes are `/public/invoices/{token}`. Is there a `/s/` frontend route or redirect, and does it carry the same validity rules? The tests skip this by parsing the token out of the URL.
- `app/api/routes/invoices.py:92-101` - does `render_invoice_pdf` (the internal invoice-page renderer) include internal notes or customer contact details? If it does, the PDF leaks what finding 2 fixes in the JSON.
- `app/api/routes/invoices.py:16` - the public routes live on the same `router` as the authenticated invoice routes. If its `include_router` call adds an auth dependency, the public pages will 401 for customers. Worth confirming in `main.py`.

<details><summary>What I checked</summary>

- Concurrency: `record_view` read-modify-write (finding 5). Token uniqueness relies on the #1187 index, which is fine with random tokens.
- Auth / tenant isolation: role and org checks on create (missing), revoke (present: `require_billing_admin` + `org_id`) and stats (org-scoped, admin only). Public routes are validated against the spec rules and the response schema.
- Migrations / deploy order: none in this PR. The table and model come from #1187, which is already applied.
- Async/session: `expire_on_commit=False` is stated, so returning `link.invoice` after `record_view` commits is fine. `line_items` is eagerly loaded via `selectinload`.
- Not verifiable from the diff: the `InvoiceShareLink` model column types, the `include_router` wiring, the `render_invoice_pdf` contents, and the `/s/` route.

</details>
