# Release prep: Tallyfox

- Product: Tallyfox (invoicing and payments SaaS, web app + public REST API + webhooks)
- Release being prepared: 4.12.0
- Previous release: 4.11.0 (patch 4.11.1 shipped after it)
- Release cut: 2026-12-10

---

## Previous release notes (4.11.0 and 4.11.1)

# Tallyfox 4.11.0 - November 12, 2026

Hi everyone! This month we focused on getting you paid faster and cleaning up the invoice screen.

## Heads up
> **API users:** `GET /v1/customers/search` is deprecated and will be removed in **4.12**. Please switch to `GET /v2/customers?q=`. Nothing changes for the web app.

## New
- **Tax ID on invoice header.** Your tax ID now shows in the invoice header by default. You can turn it off under Settings > Invoice layout. [#3012]
- **Saved payment links.** Reuse a payment link across several invoices for the same customer. [#2998]
- **Team plan: shared inbox.** Anyone on a Team plan can now see replies to invoice emails. [#3004]

## Improved
- Invoice list loads about 40% faster on accounts with more than 10,000 invoices. [#2987]
- The date picker now respects your week-start preference. [#3001]

## Fixed
- Fixed duplicate reminder emails when an invoice was edited right after sending. [#2990]
- Fixed currency symbol placement for Swiss francs. [#2995]

## Upgrade steps
None required.

---

# Tallyfox 4.11.1 - November 19, 2026

## Fixed
- Fixed due dates showing one day early for accounts in timezones west of UTC-8. [#3044]

---

## Merged pull requests for 4.12.0

### #3081 Bulk invoice export (CSV)
- Labels: feature, invoices
- Merged: 2026-11-16
- Author: priya.n
Adds `POST /v2/exports/invoices` and an "Export" button on the invoice list. Streams CSV, async job, emails link when ready if > 5k rows.

### #3084 export: column picker modal
- Labels: feature, invoices, ui
- Merged: 2026-11-18
- Author: priya.n
Follow up to #3081. Lets user pick columns for the export. Defaults to all.

### #3090 fix export filename double .csv.csv
- Labels: bug, invoices
- Merged: 2026-11-19
- Author: dmitri.o
Filename was coming out `invoices-2026-11-19.csv.csv` for exports from #3081. One-liner.

### #3092 Add pause/resume to recurring invoices
- Labels: feature, recurring
- Merged: 2026-11-19
- Author: sam.k
Customers can pause a recurring schedule without deleting it. New `paused_at` field on schedule.

### #3103 Revert "Add pause/resume to recurring invoices"
- Labels: revert
- Merged: 2026-11-24
- Author: sam.k
Reverts #3092. Pausing doesn't stop the scheduler job in the worker, invoices still go out. Not safe. We'll redo it properly next cycle.

### #3095 Retry tuning for outbound webhooks
- Labels: webhooks, backend
- Merged: 2026-11-20
- Author: lena.v
Tweaks the backoff curve. Also, we now stop retrying after 24h (was 72h) to reduce queue pressure on the delivery workers. Max attempts unchanged at 12 but the schedule is compressed so all 12 fit in 24h.
Linked issue #3011 (customer report, Brightline Plumbing, Enterprise): "We had a 30 hour outage on our endpoint in October and Tallyfox kept retrying for most of it which was great. Please don't change this, we rely on the 72h window to recover."

### #3096 Rename webhook signature header
- Labels: webhooks, api
- Merged: 2026-11-21
- Author: lena.v
Header `X-Tallyfox-Signature` is now also sent as `Tallyfox-Signature` (RFC 6648 says drop X-). Both headers are sent with identical values. We plan to stop sending the X- header in 4.14.

### #3097 chore: remove legacy /v1/customers/search
- Labels: chore, cleanup, api
- Merged: 2026-11-21
- Author: tomas.r
Dead code removal. Deletes the controller and route. Was marked deprecated in 4.11.

### #3098 refactor: cursor pagination helper
- Labels: refactor, backend
- Merged: 2026-11-22
- Author: tomas.r
Moves pagination logic to shared helper. As part of this the default `limit` for list endpoints goes 100 -> 25 so we match the v2 spec, and `limit` is now capped at 100 on v1 endpoints (v1 used to accept up to 1000). Requests over the cap get clamped silently.

### #3099 Switch invoice PDFs to renderer v3
- Labels: pdf, rollout
- Merged: 2026-11-23
- Author: ana.b
Flips `pdf_renderer_v3` from 10% to 100% of accounts. Better font embedding, fixes RTL. Page margins can differ by ~2mm from v2.

### #3100 AI-drafted payment reminders (behind flag)
- Labels: feature, ai
- Merged: 2026-11-23
- Author: jun.h
Adds reminder draft generation using the LLM service. Gated by `ai_reminders` flag, default OFF, no accounts enabled. UI entry hidden unless flag on. Rollout planned Q1.

### #3105 breaking: rename invoice_meta_v2 columns
- Labels: breaking, db, backend
- Merged: 2026-11-25
- Author: tomas.r
Internal Postgres column rename `invoice_meta_v2.cust_ref` -> `customer_reference`. API field names unchanged. Migration is online.

### #3106 Revert "Show tax ID on invoice header by default"
- Labels: revert
- Merged: 2026-11-25
- Author: ana.b
Reverts #3012. Several accounts complained their tax ID (their SSN as sole proprietors) was printing on invoices. Default is back to off. Setting still exists. Existing accounts that explicitly set it keep their choice; accounts that never touched it go back to hidden.

### #3107 Custom roles for Enterprise
- Labels: feature, enterprise, permissions
- Merged: 2026-11-26
- Author: grace.l
Admins can define roles with a subset of permissions, assign them to users. Enterprise plan only. Docs at /help/custom-roles.

### #3108 Fix CSV import dropping rows with quoted commas
- Labels: bug, import
- Merged: 2026-11-27
- Author: dmitri.o
Parser was splitting on commas inside quotes. Swapped to the streaming parser.
Linked issue #2890 (customer report, Harbor & Pine Co.): "Imported 400 customers, only 311 showed up. Found out any row with a company name like 'Smith, Jones & Co' silently vanished. No error."

### #3110 Rebuild invoice search index (backfill)
- Labels: search, migration
- Merged: 2026-11-30
- Author: priya.n
New search index with fuzzy matching on customer names and invoice notes. Backfill job runs after deploy per account. Takes roughly 5 min per 100k invoices; large accounts (>1M) can take several hours. Until backfill completes the account falls back to old index which does not have notes search.

### #3111 Fix IDOR on attachment download
- Labels: security, bug, api
- Merged: 2026-12-01
- Author: security-team
`GET /v2/invoices/{id}/attachments/{aid}` didn't check that the attachment belongs to the invoice's account when the id was guessable. Added tenancy check. No evidence of exploitation in logs. Do not publish details until advisory is out.

### #3112 ci: parallelize playwright shards
- Labels: ci
- Merged: 2026-12-01
- Author: ops-bot

### #3113 chore(deps-dev): bump eslint 8.57 -> 9.4
- Labels: dependencies, dev
- Merged: 2026-12-02
- Author: dependabot

### #3114 docs-site: migrate help center to Docusaurus 3
- Labels: docs, infra
- Merged: 2026-12-02
- Author: ana.b
Build tooling only. Help center content and URLs are unchanged.

### #3115 Update Team plan seat defaults
- Labels: billing
- Merged: 2026-12-03
- Author: grace.l

### #3116 fix: dashboard chart legend overlaps on narrow screens
- Labels: bug, ui
- Merged: 2026-12-03
- Author: ana.b
Legend was overlapping the donut chart below 900px width. CSS.

### #3117 fix: due date off by one day in west timezones
- Labels: bug, backport
- Merged: 2026-12-04
- Author: sam.k
Forward-port of the fix already released in 4.11.1 (#3044) so main has it. Cherry-pick.

### #3118 Add `include_voided` param to GET /v2/invoices
- Labels: feature, api
- Merged: 2026-12-04
- Author: tomas.r
Default false. When true voided invoices are included in list results. Requested by a few integrators. Previously voided invoices were always excluded.

### #3119 test: add contract tests for webhook payloads
- Labels: test
- Merged: 2026-12-05
- Author: lena.v

### #3120 Stripe Connect payouts: show payout ETA
- Labels: feature, payments
- Merged: 2026-12-07
- Author: jun.h
Shows estimated payout arrival date next to each payout in the payments tab. Uses Stripe's `arrival_date`. Only for accounts connected via Stripe; no change for other processors.
