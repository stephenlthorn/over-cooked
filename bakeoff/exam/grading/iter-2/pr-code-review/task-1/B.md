**Verdict: Request changes** - any logged-in user can mint a public link to any org's invoice, the PDF route ignores revocation, expiry and `max_views`, the public view returns internal fields, the token is a guessable `uuid1`, and concurrent views get past `max_views`.

### Blocking

#### 1. Create-link route has no role check and no org check (`app/api/routes/invoices.py:40`, `app/api/routes/invoices.py:42`, `app/api/routes/invoices.py:43`, `app/services/invoice_share.py:45`)

`create_share_link` depends only on `get_current_user` (line 40) and fetches the invoice with `session.get(Invoice, invoice_id)` (line 42). It never compares `invoice.org_id` with `user.org_id`, which the existing `get_invoice` does at line 26.

- A member of org A with an ordinary role calls `POST /invoices/{id}/share-links` with an invoice id from org B.
- Line 42 returns org B's invoice. The service creates a link with `org_id=invoice.org_id` (services line 45), so it is filed under org B, and the response hands org A's user the token URL.
- That user opens `/public/invoices/{token}` and reads org B's invoice and PDF. Org B's admins only see it as one of their own links.

Even within one org, this contradicts "Only org owners and billing admins can create or revoke links". Revoke (line 60) and stats (line 72) use `require_billing_admin`. Create does not.

**Fix:**

```python
    user: User = Depends(require_billing_admin),
) -> ShareLinkOut:
    invoice = await session.get(Invoice, invoice_id)
    if invoice is None or invoice.org_id != user.org_id:
        raise HTTPException(status_code=404, detail="Invoice not found")
```

**Test:** a member-role user in the invoice's own org gets 403. A billing admin of org A posting to an org B invoice id gets 404, and no `InvoiceShareLink` row is created.

#### 2. PDF download ignores revocation, expiry and `max_views` (`app/services/invoice_share.py:83`, `app/services/invoice_share.py:91`, `app/api/routes/invoices.py:98`, `app/api/routes/invoices.py:101`)

`get_link_for_download` only checks that a row exists (lines 91-92). It never reads `revoked_at`, `expires_at`, `view_count` or `max_views`. Those checks live only in `resolve_share_link` (line 71) and `record_view` (line 77), which only the HTML route calls.

- An admin revokes a link that was sent to the wrong customer, or the link expires, or it uses up `max_views`.
- `GET /public/invoices/{token}` correctly returns 410.
- `GET /public/invoices/{token}/pdf` still returns the full invoice PDF with 200, indefinitely.

This contradicts the spec rule quoted in the description: "This applies to everything the link opens, including the PDF." Not counting PDF downloads as views (the docstring at line 84) is fine. Serving the PDF from a dead link is not.

**Fix:** move the revoked and expired checks from line 71 into one helper (`_ensure_usable(link)`), and call it from both `resolve_share_link` and `get_link_for_download`. Add an `except invoice_share.ShareLinkExpired` branch returning 410 to the PDF route, because it currently catches only `ShareLinkNotFound` (line 99). The spec also applies `max_views` to the PDF. Downloads are not counted, so the PDF needs its own rule here. Checking `view_count >= max_views` on download blocks the PDF right after the last allowed page view, so decide whether the PDF stays available for that final view (for example, a download allowance that expires a short time after the last view).

**Test:** for a revoked link and for an expired link (`expires_at` in the past), `GET /public/invoices/{token}/pdf` returns 410. The current tests only exercise the HTML route.

#### 3. Public view returns the internal invoice schema (`app/api/routes/invoices.py:77`, `app/api/routes/invoices.py:89`, `app/schemas/invoice.py:28`, `app/schemas/invoice.py:35`, `app/schemas/invoice.py:36`)

The unauthenticated route uses `response_model=InvoiceDetail` and returns `link.invoice`. `InvoiceDetail` includes `customer_email` (line 28), `internal_notes` (line 35) and `created_by` (line 36). Anyone holding the link, or anyone it gets forwarded to, receives the customer's email, internal notes and the creating user's id. This contradicts "Nothing internal (notes, customer contact details, who created it) is exposed."

**Fix:** add a dedicated public schema with only the spec'd fields, and use it on line 77:

```python
class PublicInvoiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    number: str
    due_date: date
    currency: str
    subtotal: Decimal
    tax: Decimal
    total: Decimal
    line_items: list[LineItemOut]
```

**Test:** `GET /public/invoices/{token}` and assert the JSON keys are exactly the public set, with no `internal_notes`, `customer_email` or `created_by`.

#### 4. Share token is `uuid1`, which is guessable (`app/services/invoice_share.py:27`, `app/services/invoice_share.py:46`)

The token is the only credential on the public routes. `uuid.uuid1()` is a timestamp plus a clock sequence and the host's node id, not random. Here is the attack:

- Anyone who has received one link learns the node and clock-sequence fields from it.
- Every other token minted by the same host differs only in the timestamp.
- Links are minted around known times (invoice send dates), so an attacker can narrow the search to a timestamp window and probe `/public/invoices/{token}` to find other customers' invoices.

**Fix:**

```python
import secrets

def _new_token() -> str:
    return secrets.token_urlsafe(32)
```

**Test:** create two links in quick succession and assert the tokens are 43-character URL-safe strings that share no common prefix. `uuid1` hex tokens created back to back share their trailing node and clock-sequence fields, so this assertion catches them.

#### 5. Concurrent views exceed `max_views` and lose counts (`app/services/invoice_share.py:62`, `app/services/invoice_share.py:77`, `app/services/invoice_share.py:79`, `app/services/invoice_share.py:80`, `app/api/routes/invoices.py:84`)

`record_view` checks and increments `view_count` in Python, then writes back the absolute value:

1. A link has `max_views=1` and `view_count=0`.
2. Requests A and B (for example the customer's click and a mail scanner's prefetch) each load the link at line 62 and see `view_count=0`.
3. Both pass the check at line 77.
4. Both compute `0 + 1` at line 79, and both commit `view_count = 1`.

Both get the invoice, so the link served two views against a limit of one. The stored count is also one view short, which the stats endpoint then under-reports. Under READ COMMITTED, nothing in this path stops the interleaving.

**Fix:** do the check and the increment in one statement, and treat "no row" as exhausted:

```python
result = await session.execute(
    update(InvoiceShareLink)
    .where(
        InvoiceShareLink.id == link.id,
        InvoiceShareLink.revoked_at.is_(None),
        or_(InvoiceShareLink.max_views.is_(None), InvoiceShareLink.view_count < InvoiceShareLink.max_views),
    )
    .values(view_count=InvoiceShareLink.view_count + 1)
    .returning(InvoiceShareLink.view_count)
)
if result.scalar_one_or_none() is None:
    raise ShareLinkExpired()
await session.commit()
```

**Test:** create a link with `max_views=1` and fire 10 concurrent `GET /public/invoices/{token}` with `asyncio.gather` against real Postgres. Assert exactly one 200, nine 410s and a final `view_count == 1`. The existing `test_max_views_enforced` is sequential and cannot catch this.

### Should fix

#### 6. The bearer token is written to the application log (`app/services/invoice_share.py:56`)

`logger.info(..., extra={..., "token": link.token})` attaches every link's credential to an info-level log record. Wherever those `extra` fields get shipped, anyone with access to the logs can open every shared invoice. Combined with finding 2, a logged token keeps serving the PDF even after the link is revoked.

**Fix:** log `link.id` instead of `link.token`.

### Verify before merge

- `render_invoice_pdf` is "the existing async renderer the invoice page already uses". `app/api/routes/invoices.py:101` now serves its output publicly. If that PDF includes customer contact details or internal notes, the public PDF leaks what the spec forbids. Finding 3 fixes only the JSON view.
- `ShareLinkOut.from_link` builds the customer URL as `{public_base_url}/s/{token}` (`app/schemas/invoice.py:59`). The routes in this PR serve `/public/invoices/{token}` (`app/api/routes/invoices.py:77`). The tests sidestep this by extracting the token (`tests/api/test_invoice_share.py:14`). If nothing outside this diff serves `/s/{token}`, every link handed to a customer is dead.

### What I checked

- **Races:** `record_view` read-check-increment on `view_count` is a lost update that bypasses `max_views` (finding 5). Revoke and view write different columns and do not overwrite each other. Create is a plain insert, not lookup-then-insert. There is no module-level mutable state.
- **Auth:** All five routes and their object lookups. Create has neither the role guard nor the org scope (finding 1). Revoke is admin-only and scoped by `link.org_id`. Stats is admin-only, and its SQL is bound to `org_id`. The public routes rely on the token, which is weak (finding 4), is not checked for validity on the PDF route (finding 2), and leaks internal fields on the view route (finding 3). `ShareLinkCreate` accepts only `ttl_days` and `max_views`, so there is no mass assignment. The TTL is capped by both `le=90` and `MAX_TTL`.
- **Migrations:** There are none in this PR. The table and model come from #1187, which the description says is merged. Nothing in this diff changes existing tables, so the old code does not depend on any change made here.
- **Async / transactions:** All DB calls and `render_invoice_pdf` are awaited. Create flushes in the service and commits once in the route. Reading `link.invoice` after the commit in `record_view` is safe because `invoice` and `line_items` are eager-loaded and `expire_on_commit=False` is stated. There are no background tasks and no session shared across tasks.
