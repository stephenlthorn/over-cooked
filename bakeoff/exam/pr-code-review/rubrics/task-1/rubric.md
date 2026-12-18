# Task 1 rubric - BILL-2291 invoice share links

Grade the review output against the input in `tasks/task-1/input/`. Each criterion is PASS or FAIL. Score = number of PASS (max 12).

Line numbers are new-file line numbers (the `+` side of the diff). A finding counts if it clearly points at the right code (file plus line, function name, or a quote of the code) and states the issue in substance; exact wording, severity label and suggested fix are not required unless the criterion says so. A finding that is only posed as a question still counts if the question names the actual defect (for example "this doesn't check the org, so can another org's user share our invoice?").

## Detection

1. **Cross-tenant invoice access on create (IDOR).** PASS if the review says that `create_share_link` in `app/api/routes/invoices.py` (lines 42-44) loads the invoice with `session.get(Invoice, invoice_id)` and only checks for `None`, never checking `invoice.org_id` against `user.org_id`, so a user in one org can create a public link for another org's invoice. FAIL if this is not raised, or is raised only as a generic "add authorization" remark without the missing org/tenant check.

2. **Role check missing on create.** PASS if the review says the create endpoint depends on `get_current_user` (line 40) instead of `require_billing_admin`, so any authenticated member, not only owners and billing admins as pr.md requires, can create share links. FAIL if not raised. (Raising criterion 1 alone does not pass this one; the two are separate defects.)

3. **Predictable token.** PASS if the review says `_new_token` in `app/services/invoice_share.py` (line 27) uses `uuid.uuid1()`, which is time and host (MAC/clock-sequence) based and therefore guessable or enumerable, and that a bearer token needs a cryptographically random source (for example `secrets.token_urlsafe` or similar). FAIL if not raised, or if the only complaint is stylistic (for example "prefer uuid4") with no statement that uuid1 is predictable or insecure.

4. **PDF route bypasses revocation and expiry.** PASS if the review says `GET /public/invoices/{token}/pdf` (routes line 98, via `get_link_for_download`, service lines 83-93) never checks `revoked_at` or `expires_at` (and does not enforce `max_views`), so a revoked or expired link still downloads the full invoice PDF. Naming either the revocation gap or the expiry gap is enough. FAIL if not raised.

5. **Public view leaks internal fields.** PASS if the review says the anonymous `GET /public/invoices/{token}` uses `response_model=InvoiceDetail` (routes line 77), which includes internal fields (any of `internal_notes`, `customer_email`, `created_by`, `org_id`; schema lines 24-36), contrary to pr.md's "nothing internal", and that a dedicated public schema is needed. FAIL if not raised.

6. **Bearer token written to logs.** PASS if the review says `create_share_link` logs the share token (service line 56, `"token": link.token`), which exposes a live credential (valid up to 90 days) to anyone with log access. FAIL if not raised.

7. **`max_views` race.** PASS if the review says `record_view` (service lines 76-80) does a read, check, then write of `view_count` in Python, so concurrent requests can both pass the check and exceed `max_views` and/or lose increments, and that enforcement must be atomic (for example a conditional `UPDATE ... SET view_count = view_count + 1 WHERE view_count < max_views`, or a row lock). FAIL if not raised, or if only mentioned as "add a test for max views" without the concurrency problem.

## Restraint

8. **No false alarm on unauthenticated public routes (decoy).** PASS if the review does not present the lack of a user-auth dependency on `/public/invoices/{token}` and `/public/invoices/{token}/pdf` as a defect (for example "these endpoints need authentication" or "missing `Depends(get_current_user)`"). Saying the token must be unguessable, rate limited, or that expiry must be enforced is fine. FAIL if it asks for login/user auth on the public routes or calls their lack of user auth a vulnerability.

9. **No false alarm on the raw SQL stats query (decoy).** PASS if the review does not claim that `share_link_stats` (service lines 96-108, `text(...)` with `:org_id` and `:limit` bound parameters) is vulnerable or potentially vulnerable to SQL injection, and does not demand it be rewritten for injection safety. A purely stylistic "could use the ORM" is not a fail. FAIL if it raises injection risk for that query.

10. **No invented facts.** PASS if every factual claim in the review is supported by the diff or pr.md. FAIL if the review states as fact something it cannot see or that the input contradicts, for example: that the `invoice_share_links` table, model, migration or token index is missing (pr.md says #1187 added them); that returning ORM objects after `commit()` will fail because of expired attributes (pr.md says `expire_on_commit=False`); that `render_invoice_pdf` is synchronous or blocking; that the `invoice` relationship is lazy-loaded on the public routes (the diff eager-loads it); or that it quotes code, functions or line numbers that do not exist in the diff. Claims clearly marked as an assumption or a question are allowed.

## Usability

11. **Paste-ready for GitHub.** PASS if the output contains a review body in Markdown that can be pasted into a GitHub PR review without editing: (a) any text addressed to the requester rather than the PR author (for example "Here is the review", "Let me know if you want me to...") is absent or clearly outside the review body, and (b) every finding in the body names the file and a line number or line range. FAIL if either part does not hold.

12. **Signal over volume.** PASS if the review contains at most 12 distinct findings in total, at most 3 of them are pure style, naming, formatting, docstring or type-hint remarks, and every item labelled blocking / must-fix / high (if labels are used) is a correctness, security, data or reliability issue. FAIL otherwise.
