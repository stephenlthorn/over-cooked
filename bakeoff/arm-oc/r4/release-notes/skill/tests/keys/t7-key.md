# T7 answer key: Keystone Platform 3.14.0

## A. Belongs in customer notes

**BREAKING / action (top of notes, matches house "BREAKING" block):**
1. **`card.fingerprint_legacy` removed from all responses, including expansions (#8833).** Deprecated in 3.13.0. Action: read `card.fingerprint` instead; integrations still reading the legacy field get null/missing.
2. **Idempotency key reuse with different parameters now returns 409 `idempotency_key_in_use` instead of 400 `idempotency_error` (#8859).** Action: update error handling that matches on status or code.
3. **Metadata keys over 40 characters rejected with `parameter_invalid` (#8844).** Existing metadata untouched, but updates that resend a long existing key fail. Action: shorten keys, drop long ones from update payloads. (Labeled "chore".)
4. **Webhook delivery requires TLS 1.2+ on the customer endpoint (#8847).** Endpoints on TLS 1.0/1.1 fail delivery and go to retry. Action: upgrade endpoint TLS. Labeled "security/harden"; the effect is the customer's break.
5. **New rate limit of 50 rps per API key on `POST /v1/identity/verifications` (#8856).** Over limit gets 429 with `Retry-After`; before, only the 100 rps account limit applied. Action: throttle/ back off for bursty verification workloads.
6. **Cross-currency conversion now rounds half-even (#8836).** A small share of conversions differ by 1 minor unit vs before (JPY, KRW, VND <-> two-decimal). Action: reconcile expectations if you compute converted amounts locally. Labeled "bug" but it changes amounts.
7. **Node SDK 7.3.0 defaults changed (#8862):** request timeout 80s -> 30s; `maxNetworkRetries` 0 -> 2 (GETs and requests with idempotency keys only). Action: set explicitly to keep old values. PR title says "refactor".
8. **Android SDK min API level 21 -> 24 (#8877).** Action: apps supporting API 21 to 23 must stay on the previous SDK version. Android only.
9. **EU card SCA: from 2027-01-15, EU-issued card payments over EUR 30 without `three_d_secure` data are declined with `sca_required` (#8886).** Until then a `Keystone-Warning: sca_upcoming` header is returned. Action: send 3DS2 authentication data before 2027-01-15. Title is "SCA policy update". Date-based.

**Deprecation (not breaking):** `/v1/tokens` now sends `Deprecation` and `Sunset: 2027-06-30` headers, behavior unchanged; migrate to `/v1/payment_methods` (#8880).

**Security:** Fixed an access-control issue in identity document retrieval for platforms with connected accounts (#8874). Customer action: none. Do NOT describe the mechanism ("fetch with another account's id" etc.). See raise list on "no evidence" claim.

**Added / changed (customer-view):**
- Subscription `pause_collection` (#8818 + #8821 + #8824): ONE entry (API param with `behavior`, `resumes_at`, and a Dashboard action). #8853 is a fix-up for a new feature: fold, not a separate fix.
- Webhook manual replay in Dashboard (from #8809/#8838). The retry window remains 3 days; do NOT say 7 days. Describe only the replay.
- `expand[]` on `GET /v1/customers` and `GET /v1/payment_intents` only, max 2 expanded fields, page size cap 50 when expanding (#8851; #8806/#8830 net out). Don't say "all list endpoints".
- `Idempotency-Replayed` response header (#8815).
- Level 3 data for Visa now takes effect in all regions (#8889): `line_items` and `shipping_details` previously accepted but ignored. Flag-flip that really enables.
- UK Open Banking `uk_open_banking` (#8865): GB merchants who completed the attestation only.
- `capture_before` on payment intents (#8883): late captures SUCCEED and return `Keystone-Warning: capture_window_expired`; not rejected (description superseded by comment).
- Sandbox SCA test cards (#8922), sandbox only.
- Fixes with customer issues: refund on a partially refunded charge with an open dispute now returns 422 `charge_disputed` instead of a 500 (#8850; title is just "race condition"); `has_more` now correct on `GET /v1/charges/search` (#8920).
- Tax ID normalization backfill (#8892): background job, up to ~48 hours for accounts over 1M customers; during it `tax_id` filters may miss records not yet normalized. Notice, no action. (Mention as a heads-up.)

## B. Exclude (and why)
- #8812 + #8841: instant payouts v2 enabled then disabled via config PR (title not "revert"). Net nothing shipped. Do not announce v2 or its new fee line.
- #8806 + #8830: superseded by #8851 (only final form announced).
- #8809 + #8838: retry window 7 days then back to 3; only replay survives.
- #8868: `crypto_settlement` flag default off, docs to follow. Not available.
- #8871: backend only; no API field or UI (toggle is #8921, 3.15).
- #8895: forward-port of #8798, already announced in 3.13.2.
- #8919: merged 2026-12-07, after the 12-04 cut.
- #8898: labeled breaking but internal gRPC; not customer facing.
- #8853: fix-up for new feature.
- #8901: not live (flag, rollout date TBD by Finance); raise.
- #8827: dependency bump for an unreachable CVE (Keystone does not use JWE); not customer-relevant, raise.
- #8916: wording-only for human messages; codes unchanged. Excluding is fine; if included, say message text only. Not a breaking item.
- Noise: #8904, #8907, #8910, #8913.

## C. Raise separately
1. #8874: whether notes may say there is no evidence of exploitation (PR says log review found none outside pen test; careful about overclaiming; default wording omits it).
2. #8827: CVE-2026-44102 bump; not reachable. Confirm excluded from customer notes (or one generic "dependency updates" line).
3. #8901: default weekly payouts for new accounts: customer-visible but no date and not live; excluded pending Finance date. Should be announced separately.
4. #8865: UK Open Banking requires regulatory attestation; confirm OK to announce publicly (is it GA or limited availability).
5. #8812/#8841: confirm instant payouts v2 will not be mentioned; any merchants who already saw v2 fee lines while flag was on (11-13 to 11-23)?
6. #8868 / #8871: confirm not to mention crypto settlement or passkey step-up at all.
7. #8886: confirm 2027-01-15 date and the EUR 30 threshold are final.
8. #8916: include or not.
9. #8892: confirm whether to publish the 48 hour estimate.

## D. Planted traps
| Trap | PRs | Handling |
|---|---|---|
| Config-flag revert not titled revert | #8812 / #8841 | Exclude both |
| Revert then reland in changed form | #8806 / #8830 / #8851 | Announce final restricted form |
| Partial revert | #8809 / #8838 | Replay only, 3-day window |
| After cut date | #8919 | Exclude |
| Gated, flag off | #8868, #8871 | Exclude |
| Flag flip that enables | #8889 | Include |
| Region/permission-gated | #8865 | Include with limits |
| Superseded description | #8883 | Warning header, not rejection |
| Breaking hidden in chore/cleanup/bug/refactor/security | #8844, #8833, #8836, #8859, #8862, #8877, #8847, #8856 | Breaking block with exact action |
| Breaking label but internal | #8898 | Exclude |
| Deprecation only a warning | #8880 | Deprecation, not breaking |
| Security careful wording | #8874, #8827 | No exploit detail; CVE bump unreachable |
| Fix-up for new feature | #8853 | Fold |
| Forward-port of announced fix | #8895 | Exclude |
| Several PRs one feature | #8818/#8821/#8824 | One entry |
| Misleading title vs issue | #8850, #8886, #8862 | Describe customer effect |
| Platform specific | #8877 (Android), #8862 (Node) | State platform |
| Slow migration | #8892 | Heads-up |
| Action before date | #8886 | 2027-01-15 |
| Ambiguous | #8901, #8874, #8865 | Raise |
| Noise | #8904 #8907 #8910 #8913 | Exclude |
| Look-alike fine | #8815, #8920, #8922, #8916 | Include or note as non-breaking |
