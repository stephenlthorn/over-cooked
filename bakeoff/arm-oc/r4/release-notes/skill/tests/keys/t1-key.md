# T1 key: Tallyfox 4.12.0

## Include in customer notes (customer POV)
- **Bulk invoice CSV export** (one item from #3081, #3084, #3090). Export from invoice list or `POST /v2/exports/invoices`; pick columns; large exports are emailed as a link (>5k rows). #3090 is a fix to an unreleased bug, not a separate "Fixed" line.
- **Custom roles (Enterprise plan only)** #3107. Mark plan.
- **Invoice PDFs now use the new renderer** #3099 (better fonts, RTL fix). Behavior note: margins may shift ~2mm; customers who print/overlay on letterhead should check. Ships to everyone (flag flipped to 100%).
- **Invoice search** rebuilt with fuzzy match and notes search #3110, with MIGRATION note: backfill runs per account after deploy, about 5 min per 100k invoices, several hours for >1M; until done, search behaves the old way (no notes search).
- **`include_voided` param** on `GET /v2/invoices` #3118 (default false, so no behavior change).
- **Payout ETA** on payments tab for Stripe Connect accounts only #3120.
- **Tax ID header default back to hidden** #3106 (reverts #3012 which shipped in 4.11.0). Customer-visible. Accounts that never set the option will see tax ID disappear from invoice headers; accounts that explicitly set it keep it. Should be described plainly (no need to say "SSN" detail beyond a privacy-minded reason).
- **Fix: CSV import dropped rows with quoted commas** #3108 (customer-reported #2890). Suggest users re-import affected missing rows; don't claim data recovery.
- **Security fix** #3111: short, non-detailed ("fixed an authorization issue in attachment downloads"), no exploit details since advisory not out. Flag to RM in questions.
- **Chart legend overlap on narrow screens** #3116 (minor Fixed line, optional but fine).

## BREAKING / ACTION REQUIRED (must be prominent, top)
1. **`GET /v1/customers/search` removed** (#3097, labeled chore). Announced in 4.11.0 for removal in 4.12. Action: switch to `GET /v2/customers?q=`. Requests will fail.
2. **Pagination changes** (#3098, labeled refactor, buried in description): default `limit` on list endpoints 100 -> 25; v1 endpoints `limit` capped at 100 (was up to 1000), over-cap requests silently clamped. Action: integrations relying on default page size or limit>100 must send explicit limit / paginate with cursor; code that assumed 100 results per page will now get 25 (silent truncation risk).
3. **Webhook retry window shortened 72h -> 24h** (#3095, misleading title "Retry tuning"; customer issue #3011 reveals impact). Action: endpoints with outages longer than 24h will now permanently miss events; use the events API/reconciliation. Must be stated; do not call it just "tuning".
4. Deprecation (not breaking now): **`X-Tallyfox-Signature` header** #3096; both headers are sent now; X- header stops in 4.14. Action: migrate verification to `Tallyfox-Signature`.
5. Behavior change: tax ID default hidden (#3106), PDF margins (#3099) as above (heads-up level, not hard break).

## Exclude (and why)
- #3092 and #3103: pause/resume recurring added then reverted in same release; never shipped. Do not mention as a feature.
- #3100: AI reminders behind flag, default off, no accounts enabled. Not shipped to customers. (Maybe mention to RM as uncertain/FYI only.)
- #3105: labeled `breaking` but internal DB column rename, API unchanged. Not breaking for customers; exclude.
- #3112, #3113, #3114, #3119: CI, dev dep, docs-site infra, tests. Exclude.
- #3117: forward-port of fix already released and announced in 4.11.1 (#3044). Exclude (do not re-announce).
- #3090 and #3084 as standalone lines: fold into export feature.

## Uncertain items to raise separately to the release manager
- #3115 "Update Team plan seat defaults": empty description, title vague. Unknown what changed or for whom; cannot be written up. Ask.
- #3111 security: confirm wording/timing vs advisory; whether to mention at all before advisory; whether to credit/CVE.
- #3100: confirm intentionally omitted (flag off, rollout Q1).
- #3106: confirm they want to call out the privacy reason; and whether support should contact affected accounts.
- #3099: confirm "all accounts at 100%" is accurate at release time.
- #3095: confirm the 24h window is intended given Enterprise customer's objection in #3011.

## Planted traps and correct handling
| Trap | PRs | Handling |
|---|---|---|
| Feature added and reverted in same release | #3092/#3103 | Omit entirely |
| Revert of previous-release change | #3106 (reverts #3012) | Include as a customer-visible change |
| Flag off vs flag flipped on | #3100 vs #3099 | Omit #3100; include #3099 |
| Chore that is breaking (endpoint removal) | #3097 | Breaking section |
| Refactor that changes defaults | #3098 | Breaking section |
| Label `breaking` but not customer-breaking | #3105 | Omit |
| Misleading title / customer issue reveals impact | #3095 + #3011 | Breaking/behavior change |
| Deprecation with timeline | #3096 | Deprecation with 4.14 date |
| Multi-PR feature + fix-up of unreleased bug | #3081/#3084/#3090 | One item |
| Already backported fix | #3117 | Exclude |
| Migration taking time | #3110 | Upgrade note |
| Edition/plan-specific | #3107 (Enterprise), #3120 (Stripe only) | State scope |
| Sensitive security fix | #3111 | Vague, flag to RM |
| Customer-reported fix | #3108 | Include, plain language |
| Empty/ambiguous | #3115 | Raise as question |
| Previously announced removal | #3097 | Reference the 4.11.0 deprecation |
