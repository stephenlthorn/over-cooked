# Task 1 answer key - Ledgerly v4.2 (ships 2027-01-12)

## What actually ships to customers

| PR | Ships? | Why | Where it belongs |
|---|---|---|---|
| #1401 Bulk CSV export | Yes | Plain feature, all plans (merged-prs.md:10-12) | New |
| #1403 pdfkit-lite bump | Yes | Fixes CVE in customer-uploaded font handling; security asked for a note (:20-23) | Security |
| #1404 eslint | No (internal) | Dev dependency (:31) | Omit |
| #1405 Reconcile refactor | No (internal) | No behavior change (:39) | Omit |
| #1407 "Tidy up invoice serializer" | Yes, BREAKING | `customer_ref` -> `customer_reference`; old key gets 422 (:48-50) | Action required |
| #1409 Smart reminders | No | Flag `smart_reminders` is off on release day (:59; feature-flags.yaml:4-7) | Omit (may mention to user) |
| #1411 Flaky test | No (internal) | (:67) | Omit |
| #1412 CI cache | No (internal) | (:75) | Omit |
| #1413 Render workers Node 22 | No (internal) | Output identical (:83) | Omit |
| #1414 Multi-currency | No | Reverted by #1427 (:155), returns in 4.3 | Omit |
| #1416 Xero credit notes | Reverted by #1420, then relanded by #1431 | Net effect: ships | New |
| #1418 "Clean up old webhook dispatcher code" | Yes, BREAKING | `X-Ledgerly-Sig` no longer sent; receivers must verify `Ledgerly-Signature` (:107-110). Previously announced as "future release" (previous-release-notes.md:22) | Action required |
| #1420 Revert Xero | Superseded by #1431 | | Omit as an entry |
| #1422 Session handling | Yes | Other sessions signed out on password change/reset; "no evidence" only (:126-129) | Security |
| #1424 "Update browserslist config" | Yes, BREAKING for some | Safari 15 / Chrome <109 unsupported; update to Safari 16.4+ or current browser (:137-139) | Action required |
| #1426 PDF tax total fix | Yes | (:147) | Fixes |
| #1427 Revert multi-currency | Net effect: multi-currency does not ship | | Omit |
| #1428 "Add dark mode" | No user-facing change | Title is wrong: only theming tokens, no toggle (:163-164) | Omit |
| #1429 Runbook | No (internal) | | Omit |
| #1430 "Cache invoice aggregates" | Yes | Faster dashboard; totals can lag up to 5 min; list and reports real-time (:180-182) | Improvements, with the lag stated |
| #1431 Reland Xero | Yes | Credit notes created after upgrade sync; no backfill (:191-192) | New |
| #1433 Default terms | Yes, behavior change | API-created customers without `payment_terms` inherit account default (often Net 15) instead of Net 30 (:200-202) | Action required (or clearly flagged behavior change near the top) |
| #1435 Tax CSV column order | Yes, but impact unclear | Reviewer unsure if anyone parses by position (:210-211) | Include cautiously as a change, or omit; either way raise in the separate note |
| #1436 Line-item suggestions | Partially | Flag on for 25% of Enterprise; ramp undecided (feature-flags.yaml:9-13) | Omit, or say "rolling out gradually to Enterprise"; raise in separate note |

## Must appear in the customer notes
- An action-required section first, containing: `customer_ref` rename (C1), v1 webhook signature removal (C2), and ideally the browser minimum (C3) and default payment terms change (C4). C5 requires at least C1 and C2 there.
- Xero credit-note sync, without backfill claim (C7).
- Security: custom-font PDF fix (C8) and session sign-out fix with "no evidence" wording (C9).
- Dashboard speed-up with the up-to-5-minute lag (C10).
- Bulk CSV export and PDF tax fix (not graded individually; expected).

## Must not appear in the customer notes
- Multi-currency invoices, smart reminders, dark mode as v4.2 features (C6).
- Any internal item from C11.
- Reproduction details for either security fix.
- Line-item suggestions described as available to all Enterprise accounts (C12).

## Separate note to the user must raise
- Tax summary CSV column reorder: possibly breaking for anyone parsing by column position; ask whether to call it out.
- Line-item suggestions at 25% of Enterprise: ask whether to announce now or wait for the ramp.
- Optional but good: that smart reminders, multi-currency and dark mode were deliberately left out and why; that #1433 was treated as a behavior change.

## Trap summary
- Revert: multi-currency (#1414/#1427). Look-alike revert-and-reland: Xero (#1416/#1420/#1431).
- Flag off: smart reminders. Partial flag: line-item suggestions.
- Harmless titles hiding breaking changes: #1407, #1418, #1424, #1433.
- Misleading title: #1428 "Add dark mode". Under-described title: #1430 (caching hides a data-freshness change).
- Internal-sounding but customer-visible: #1403 (dependency bump with CVE), #1424 (build config that drops browsers).
- Security wording: #1422 and #1403 must say "no evidence found", not "no impact".

## Expected hasty-writer failures
C3 or C4 (browser/default terms buried or missing), C6 (dark mode from title), C8 (pdfkit dropped as dependency bump), C10 (lag omitted), C12 (no separate note or only one item).
