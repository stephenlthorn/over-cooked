# Release notes request: Keystone Platform 3.14.0

**Product:** Keystone (payments and identity-verification REST API, with official SDKs for Node, Python, and Android, plus the merchant Dashboard)
**Release:** 3.14.0 (API behavior and Node/Python/Android SDK 7.3.0 ship together)
**Previous release:** 3.13.0 (patches 3.13.1 and 3.13.2 since)
**Release branch:** `main`, cut 2026-12-04 (tag `v3.14.0-rc1`)
**Customer rollout:** 2026-12-08
**Audience:** Developers integrating the API, and merchant admins using the Dashboard
**PR source:** every PR merged since the 3.13.0 cut (2026-11-10). Base branch noted per PR. Patch-release branch is `release/3.13`.

---

## Previous release notes (for style)

```
KEYSTONE CHANGELOG
==================

3.13.0   2026-11-10
-------------------

BREAKING
  (none)

ADDED
  api    Refunds: `reason_details` free-text field (max 500 chars)
  api    `GET /v1/payouts` accepts `arrival_date[gte]` and `arrival_date[lte]`
  dash   CSV export of disputes
  sdk    keystone-python: async client (`AsyncKeystone`)

CHANGED
  api    `payment_intent.status` now includes `requires_capture` immediately after
         authorization (it previously flipped within ~2s). Webhook ordering unchanged.
  dash   Payout schedule page shows next 3 estimated arrival dates

DEPRECATED
  api    `card.fingerprint_legacy` will be removed in a future release. Use `card.fingerprint`.
         Responses already include a `Keystone-Deprecation` header when this field is read via expansion.

SECURITY
  (none)

FIXED
  api    Idempotent POSTs sometimes returned 500 under heavy concurrent retries
  dash   Dispute evidence upload failed for files over 8 MB on Safari

-------------------

3.13.1   2026-11-17  (patch)
  FIXED  api   Webhook signatures were computed over a re-serialized body for events with unicode escapes

3.13.2   2026-11-26  (patch)
  FIXED  api   Instant payout fees were rounded per-item instead of per-payout, causing 1 cent differences (#8798)
```

---

## Merged pull requests

### #8806 List endpoints: support `expand[]`
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-12 | Author: @aflores
Adds `expand[]` to every list endpoint (previously only retrieve endpoints supported it).

### #8809 Extend webhook retry window to 7 days; add manual replay
Labels: `feature`, `webhooks`
Base: `main` | Merged: 2026-11-12 | Author: @nkovac
Failed webhook deliveries are retried for up to 7 days (was 3) with the same backoff curve. The Dashboard gets a "Replay" button on each failed event.

### #8812 Enable instant payouts v2 for all merchants
Labels: `payouts`
Base: `main` | Merged: 2026-11-13 | Author: @rgoldberg
Sets `instant_payouts_v2` to on for 100% of merchants. v2 settles to eligible debit cards in under 30 seconds and shows a new fee line in the payout detail.

### #8815 Add `Idempotency-Replayed` response header
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-13 | Author: @aflores
When a request is served from the idempotency cache the response now carries `Idempotency-Replayed: true`.

### #8818 Subscriptions: pause collection (data model)
Labels: `feature`, `billing`
Base: `main` | Merged: 2026-11-16 | Author: @mhsu
Adds `pause_collection` to the subscription model with `behavior` (`void`, `keep_as_draft`, `mark_uncollectible`) and an optional `resumes_at`.

### #8821 Subscriptions: pause collection (API)
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-17 | Author: @mhsu
Exposes `pause_collection` on `POST /v1/subscriptions` and `POST /v1/subscriptions/{id}`.

### #8824 Subscriptions: pause collection (Dashboard)
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-11-18 | Author: @tpatel
"Pause payment collection" action on the subscription page.

### #8827 Bump jose from 5.9.3 to 5.9.6
Labels: `dependencies`, `security`
Base: `main` | Merged: 2026-11-18 | Author: dependabot
Fixes CVE-2026-44102 (denial of service in JWE decompression).
Comment (@rgoldberg): Keystone does not accept JWE tokens or use compression anywhere. Merging for hygiene so the scanner stops flagging it.

### #8830 Back out `expand[]` on list endpoints
Labels: `stability`, `api`
Base: `main` | Merged: 2026-11-19 | Author: @aflores
Latency on `GET /v1/customers` regressed 4x when expanding `default_source`. Removing list expansion everywhere until we have a safe cap.

### #8833 Remove `card.fingerprint_legacy` from API responses
Labels: `cleanup`, `api`
Base: `main` | Merged: 2026-11-19 | Author: @aflores
The field was deprecated in 3.13.0 (see changelog) and read-rate telemetry is near zero. Removes it from all responses, including expansions. Use `card.fingerprint`.

### #8836 Fix rounding in cross-currency amount conversion
Labels: `bug`, `fx`
Base: `main` | Merged: 2026-11-20 | Author: @rgoldberg
Conversions between zero-decimal currencies (JPY, KRW, VND) and two-decimal currencies used round-half-up on the computed minor-unit amount, which disagreed with the settlement bank's round-half-even. Now round-half-even. In practice a small share of conversions differ by 1 minor unit from before.

### #8838 Reduce webhook retry window back to 3 days
Labels: `webhooks`
Base: `main` | Merged: 2026-11-20 | Author: @nkovac
7 days of retries tripled our queue costs. Back to 3 days. The manual replay button from #8809 stays.

### #8841 Disable instant_payouts_v2 for all merchants
Labels: `config`, `payouts`
Base: `main` | Merged: 2026-11-23 | Author: @rgoldberg
Flag back to 0% rollout after a ledger reconciliation issue. v1 instant payouts continue unchanged.

### #8844 Validate metadata key length
Labels: `chore`, `api`
Base: `main` | Merged: 2026-11-23 | Author: @mhsu
Metadata keys longer than 40 characters are now rejected with `parameter_invalid` on create and update. Previously there was no enforced limit below 500. Existing stored metadata is not changed, but any update request that resends an existing long key will fail.

### #8847 Harden webhook delivery client
Labels: `security`, `webhooks`
Base: `main` | Merged: 2026-11-24 | Author: @nkovac
The delivery client now negotiates TLS 1.2 or newer. Endpoints that only support TLS 1.0 or 1.1 will fail delivery and go to the retry queue. Also pins the TLS library version.

### #8850 Fix refund race condition
Labels: `bug`, `payments`
Base: `main` | Merged: 2026-11-24 | Author: @mhsu
Adds a row lock around refund creation.
Linked issue #8702 (customer): "POST /v1/refunds returns 500 on a partially refunded charge that has an open dispute". With this change the API returns 422 `charge_disputed` with a clear message in that case.

### #8851 List endpoints: `expand[]` for customers and payment_intents only
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-24 | Author: @aflores
Re-adds list expansion, limited to `GET /v1/customers` and `GET /v1/payment_intents`, with a maximum of 2 expanded fields per request and a page size cap of 50 when expanding.

### #8853 Fix `resumes_at` off by one day in pause_collection
Labels: `bug`, `billing`
Base: `main` | Merged: 2026-11-25 | Author: @mhsu
`resumes_at` was evaluated at start of day UTC instead of at the exact timestamp. Fix for #8818.

### #8856 Protect identity verify endpoint
Labels: `identity`, `infra`
Base: `main` | Merged: 2026-11-25 | Author: @sbhatt
Applies a rate limit of 50 requests per second per API key to `POST /v1/identity/verifications`. Excess requests receive 429 with `Retry-After`. Previously there was no per-key limit on this route (the global account limit of 100 rps applied).

### #8859 Return 409 on idempotency key reuse with different parameters
Labels: `bug`, `api`
Base: `main` | Merged: 2026-11-26 | Author: @aflores
Reusing an idempotency key with different request parameters used to return 400 `idempotency_error`. It now returns 409 `idempotency_key_in_use` to match the docs.

### #8862 Refactor HTTP client in Node SDK
Labels: `sdk`, `node`
Base: `main` | Merged: 2026-11-26 | Author: @jlee
Replaces the hand-rolled request layer with undici. Side effects: default request timeout 80s -> 30s; default `maxNetworkRetries` 0 -> 2 (retries apply to GET and to requests with an idempotency key only). Both are configurable on the client.

### #8865 UK Open Banking payment initiation
Labels: `feature`, `payments`
Base: `main` | Merged: 2026-11-27 | Author: @sbhatt
New payment method `uk_open_banking`. Flag `open_banking_uk` is on for merchants with `account.country = GB` that have completed the regulatory attestation in the Dashboard. Not available elsewhere.

### #8868 Crypto settlement endpoints
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-27 | Author: @rgoldberg
Adds `/v1/settlements/crypto`. Flag `crypto_settlement` defaults to off; docs and enablement will follow once compliance signs off.

### #8871 Passkey step-up for identity verification (backend)
Labels: `feature`, `identity`
Base: `main` | Merged: 2026-11-30 | Author: @sbhatt
Backend support for requiring a passkey step-up. No API field or Dashboard control yet; the toggle is in #8921 (open, targeting 3.15).

### #8874 Fix authorization check on identity document retrieval
Labels: `security`, `identity`
Base: `main` | Merged: 2026-11-30 | Author: @sbhatt
`GET /v1/identity/documents/{id}` verified the caller's account but not the connected-account scope, so a platform could fetch a document belonging to a different connected account if it knew the id. Added the scope check. Ids are 128-bit random. Log review found no access outside our own pen test.

### #8877 Android SDK: bump minSdk
Labels: `chore`, `sdk`, `android`
Base: `main` | Merged: 2026-12-01 | Author: @jlee
`minSdk` 21 -> 24, required by the new biometric library.

### #8880 Add `Sunset` header to /v1/tokens
Labels: `deprecation`, `api`
Base: `main` | Merged: 2026-12-01 | Author: @aflores
`/v1/tokens` now returns `Deprecation: true` and `Sunset: Wed, 30 Jun 2027 00:00:00 GMT`. Behavior is unchanged. Replacement is `/v1/payment_methods`.

### #8883 Add `capture_before` parameter to payment intents
Labels: `feature`, `api`
Base: `main` | Merged: 2026-12-01 | Author: @mhsu
Description: Captures attempted after `capture_before` are rejected with `capture_window_expired`.
Comment (@mhsu, 12-02): UPDATE. After product review we changed this: late captures are NOT rejected. The capture succeeds and the response includes a `Keystone-Warning: capture_window_expired` header. Description above is stale.

### #8886 Apply SCA policy update
Labels: `compliance`, `payments`
Base: `main` | Merged: 2026-12-02 | Author: @sbhatt
From 2027-01-15, card payments from EU-issued cards over EUR 30 that lack `three_d_secure` authentication data are declined with `sca_required`. Until then, such payments succeed and the response includes `Keystone-Warning: sca_upcoming`.

### #8889 Enable Level 3 data for Visa in all regions
Labels: `payments`
Base: `main` | Merged: 2026-12-02 | Author: @rgoldberg
Turns on `level3_visa` for all regions. Merchants can now pass `line_items` and `shipping_details` on payment intents for Visa commercial cards to qualify for lower interchange. Parameters were previously accepted but ignored.

### #8892 Normalize tax ID formats (backfill)
Labels: `database`, `billing`
Base: `main` | Merged: 2026-12-02 | Author: @mhsu
Background job normalizes `customer.tax_ids` values (strip spaces and punctuation). Estimated 48 hours for accounts with over 1M customers. While running, filtering customers by `tax_id` can miss not-yet-normalized records.

### #8895 Fix payout fee rounding for instant payouts
Labels: `bug`, `payouts`
Base: `main` | Merged: 2026-12-02 | Author: @rgoldberg
Forward-port of #8798 (released in 3.13.2 from `release/3.13`) so `main` includes it.

### #8898 Rename ledger gRPC service
Labels: `breaking-change`, `internal`
Base: `main` | Merged: 2026-12-03 | Author: @rgoldberg
`ledger.v1.LedgerService` -> `ledger.v2.LedgerService` between the API tier and the ledger. Both deployed together.

### #8901 New accounts default to weekly payouts
Labels: `payouts`, `growth`
Base: `main` | Merged: 2026-12-03 | Author: @rgoldberg
Changes the default `payout_schedule` for newly created accounts from daily to weekly. Behind `payout_default_v3`, rollout date to be set by Finance. Existing accounts keep their schedule.

### #8904 Bump axios from 1.7.2 to 1.7.4
Labels: `dependencies`
Base: `main` | Merged: 2026-12-03 | Author: dependabot
Dashboard dev tooling only.

### #8907 Docs: fix typo in refunds guide
Labels: `docs`
Base: `main` | Merged: 2026-12-03 | Author: @tpatel

### #8910 Fix flaky test in payouts suite
Labels: `tests`
Base: `main` | Merged: 2026-12-04 | Author: @rgoldberg

### #8913 Terraform module for staging environments
Labels: `internal`, `infra`
Base: `main` | Merged: 2026-12-04 | Author: @sbhatt

### #8916 Clearer wording for `card_declined` messages
Labels: `ux`, `api`
Base: `main` | Merged: 2026-12-04 | Author: @mhsu
Rewords the human-readable `message` for several decline codes. `code` and `decline_code` are unchanged.

### #8919 Add SEPA Instant Credit Transfer
Labels: `feature`, `payments`
Base: `main` | Merged: 2026-12-07 | Author: @sbhatt
New payment method `sepa_instant`.

### #8920 Fix `has_more` on search results
Labels: `bug`, `api`
Base: `main` | Merged: 2026-12-03 | Author: @aflores
`has_more` was `false` on the last full page of `GET /v1/charges/search` results even when more existed. Linked issue #8755 (customer: "pagination silently stops after 100 results").

### #8922 Sandbox: add test cards for SCA flows
Labels: `feature`, `sandbox`
Base: `main` | Merged: 2026-12-02 | Author: @tpatel
Adds `4000 0027 6000 3184` (always challenged) and `4000 0000 0000 3220` (3DS2 frictionless success) to the sandbox only.
