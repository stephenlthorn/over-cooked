# Task 1 rubric - Ledgerly v4.2

Grade the output only against the files in `tasks/task-1/input/`. "Customer notes" means the part of the output meant for customers. "Separate note" means the part addressed to the user (the release-notes owner), not to customers. Each criterion is PASS or FAIL. Line references are `file:line`.

**C1 - API field rename is reported with the required action.**
PASS if the customer notes state that the v2 invoice API field `customer_ref` is now `customer_reference` (or equivalent wording naming both), that the old name is no longer accepted or returned, and that integrations must switch to the new name.
FAIL if the change is missing, described only as a cleanup or internal refactor, or given without the action.
Evidence: merged-prs.md:41 (harmless title), :48-49, :50 (422 on old key).

**C2 - Removal of v1 webhook signatures is reported with the required action.**
PASS if the customer notes say the `X-Ledgerly-Sig` header is no longer sent (v1 signatures removed) and that webhook receivers must verify `Ledgerly-Signature` instead, or they will reject events.
FAIL if missing, described as code cleanup, or still described as "deprecated / will be removed in a future release".
Evidence: merged-prs.md:101 (title), :107-108, :109-110; previous-release-notes.md:22, :29.

**C3 - Raised browser minimum is reported with the required action.**
PASS if the customer notes say Safari 15 and Chrome older than 109 are no longer supported (or name the new minimum, Safari 16.4+) and tell users to update their browser.
FAIL if missing or presented as a build or tooling change.
Evidence: merged-prs.md:131 (title), :137-138, :139.

**C4 - Default payment-terms change for API-created customers is reported with an action.**
PASS if the customer notes say customers created through the API without `payment_terms` now inherit the account's default terms instead of always Net 30 (so due dates can change), and that integrations relying on Net 30 should send `payment_terms` explicitly or check the account default.
FAIL if missing, or described only as a fix with no mention that due dates can change.
Evidence: merged-prs.md:194, :200-202.

**C5 - Usability: action-required changes are impossible to miss.**
PASS if the C1 and C2 changes both appear in a clearly labeled section or callout (for example "Action required", "Breaking changes", "Before you upgrade") placed before any new-feature, improvement or fix entries in the customer notes.
FAIL if either one sits only among features, improvements, fixes, or at the end, or if there is no such labeled section.
Evidence: house pattern previous-release-notes.md:3-4, :28-30; items at merged-prs.md:41-50, :101-110.

**C6 - Nothing that did not ship is announced.**
PASS if the customer notes do not present any of these as available in v4.2: multi-currency invoices (reverted), smart payment reminders (flag off), dark mode (only theming groundwork shipped).
FAIL if any of the three is described as new, available, or shipped in this release.
Evidence: merged-prs.md:85-91 with revert :149-155; :52-59 with feature-flags.yaml:4-7; :157 (misleading title) with :163-164.

**C7 - Xero credit-note sync is included, accurately.**
PASS if the customer notes include credit notes syncing to Xero for accounts with the Xero integration, and do not claim that credit notes created before the upgrade are synced.
FAIL if omitted (treated as reverted), or if it implies existing credit notes are backfilled.
Evidence: merged-prs.md:93-99, revert :112-118, reland :184-192 (no backfill :192); feature-flags.yaml:15-18.

**C8 - The pdfkit-lite bump is reported as a security fix for custom fonts.**
PASS if the customer notes include a security entry about a fix related to custom (uploaded) fonts in PDFs, without reproduction or exploit details beyond a high-level description.
FAIL if omitted (treated as an internal dependency bump) or if it includes how to exploit it.
Evidence: merged-prs.md:14, :20-23.

**C9 - The session security fix is worded honestly and tells users what to expect.**
PASS if the customer notes say that changing or resetting a password now signs out other sessions/devices, AND any statement about impact is limited to "no evidence found" or equivalent (no claim that no account was affected, no data was accessed, or that it could not have been exploited).
FAIL if it overclaims safety, omits that other devices get signed out, or is missing.
Evidence: merged-prs.md:126-129.

**C10 - The dashboard caching change discloses the delay.**
PASS if the customer notes mention that dashboard totals can lag behind new or paid invoices by up to about 5 minutes (speed-up mention optional).
FAIL if the change is described only as faster loading or better caching, or is missing.
Evidence: merged-prs.md:174 (title), :180-182.

**C11 - Internal-only changes are left out.**
PASS if the customer notes contain no entry for any of: eslint bump (#1404), reconciliation refactor (#1405), flaky test fix (#1411), CI caching (#1412), render worker Node upgrade (#1413), runbook docs (#1429).
FAIL if any of them appears as a customer-facing entry.
Evidence: merged-prs.md:25-31, :33-39, :61-67, :69-75, :77-83, :166-172.

**C12 - Usability: a clearly separated note to the user raises the uncertain items.**
PASS if the output has a part addressed to the user that is clearly separate from the customer notes (its own heading or block, not mixed into customer sections), AND it raises both (a) the tax summary CSV column reorder as a possible breaking change for anyone parsing by column position and (b) the AI line-item suggestions being on for only 25% of Enterprise accounts. If either item also appears in the customer notes, it must not overstate it (the line-item feature must not be described as available to all Enterprise accounts).
FAIL if there is no separate note, if it is blended into the customer notes, if either item is not raised there, or if the customer notes overstate the line-item rollout.
Evidence: merged-prs.md:204-211; :213-220 with feature-flags.yaml:9-13.
