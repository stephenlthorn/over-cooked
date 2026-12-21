# Merged pull requests - ledgerly/web-app, milestone v4.2
# Exported from GitHub on 2027-01-08 (24 PRs, merged 2026-12-02 to 2027-01-06)

### PR #1401: Add bulk invoice export to CSV
Author: @mara-okafor
Labels: feature, invoices
Merged: 2026-12-02
Linked issues: LED-882
Description:
Adds an "Export to CSV" action to the Invoices list. Select invoices (or "select all matching filter") and choose Export.
Exports up to 5,000 invoices per file; larger selections are emailed as a zip when ready.
Available on all plans.

### PR #1403: Bump pdfkit-lite from 3.1.0 to 3.1.4
Author: @depbot
Labels: dependencies, security
Merged: 2026-12-03
Linked issues: LED-SEC-29
Description:
Bumps pdfkit-lite from 3.1.0 to 3.1.4. Upstream 3.1.3 fixes CVE-2026-41120 (path traversal in custom font loading).
Comment from @priya-raman: We pass customer-uploaded fonts (Brand Kit > Custom fonts, Growth and Enterprise plans) straight to pdfkit-lite, so we were affected.
A crafted font file could make the PDF render worker read files on that worker. We reviewed render-worker logs back to 2026-06-01 and found no evidence of exploitation.
Security team: please list this in the release notes as a security fix for custom fonts. Do not include reproduction details.

### PR #1404: Bump eslint from 9.12.0 to 9.14.0
Author: @depbot
Labels: dependencies, dev-tooling
Merged: 2026-12-03
Linked issues: none
Description:
Dev dependency only. Lint rules unchanged.

### PR #1405: Refactor payment reconciliation into ReconcileService
Author: @tomas-ferreira
Labels: refactor, payments
Merged: 2026-12-04
Linked issues: LED-860
Description:
Moves reconciliation logic out of PaymentsController into ReconcileService. No behavior change; covered by existing reconciliation specs.

### PR #1407: Tidy up invoice serializer
Author: @jun-takahashi
Labels: api, cleanup
Merged: 2026-12-07
Linked issues: LED-915
Description:
Consolidates the three v2 invoice serializers into one.
As part of this, `customer_ref` is renamed to `customer_reference` in GET /v2/invoices, GET /v2/invoices/{id} and POST /v2/invoices, in both responses and request bodies.
The old key is no longer returned or accepted.
Linked issue LED-915 (excerpt): Every other v2 resource uses `_reference`. Integrators who read or send `customer_ref` must switch to `customer_reference`. Requests that still send `customer_ref` will get a 422 Unprocessable Entity.

### PR #1409: Smart payment reminders
Author: @mara-okafor
Labels: feature, reminders, feature-flag
Merged: 2026-12-08
Linked issues: LED-890
Description:
Picks reminder send times based on each customer's past payment behavior instead of fixed schedules.
Behind the `smart_reminders` flag. Not enabling in production until the reminder copy review is done (see feature-flags.yaml).

### PR #1411: Fix flaky test in TaxCalculator spec
Author: @tomas-ferreira
Labels: test
Merged: 2026-12-08
Linked issues: none
Description:
Freezes time in the rounding spec so it stops failing on the 1st of the month.

### PR #1412: CI: cache node_modules between jobs
Author: @devops-lena
Labels: ci
Merged: 2026-12-09
Linked issues: none
Description:
Cuts average CI time from 14 to 9 minutes.

### PR #1413: Upgrade PDF render workers to Node 22
Author: @devops-lena
Labels: infra
Merged: 2026-12-09
Linked issues: LED-871
Description:
Runtime upgrade for the internal render worker fleet. Output PDFs byte-identical in the comparison suite.

### PR #1414: Multi-currency invoices
Author: @jun-takahashi
Labels: feature, invoices, currency
Merged: 2026-12-10
Linked issues: LED-801
Description:
Lets you issue an invoice in a currency other than your account's base currency (EUR, GBP, CAD, AUD, JPY, KRW at launch). Exchange rate is locked at invoice creation.

### PR #1416: Sync credit notes to Xero
Author: @aisha-bello
Labels: feature, integrations, xero
Merged: 2026-12-11
Linked issues: LED-842
Description:
Credit notes created in Ledgerly now sync to Xero for accounts with the Xero integration connected.

### PR #1418: Clean up old webhook dispatcher code
Author: @jun-takahashi
Labels: cleanup, webhooks
Merged: 2026-12-14
Linked issues: LED-870
Description:
Deletes the v1 dispatcher. Webhooks are now sent only with v2 signing: the `Ledgerly-Signature` header (HMAC-SHA256).
The legacy `X-Ledgerly-Sig` header (HMAC-SHA1) is no longer sent.
Linked issue LED-870 (excerpt): Remove v1 webhook signatures, deprecated since the v4.0 notes. About 140 accounts were still verifying only `X-Ledgerly-Sig` as of last week.
Receivers that check only `X-Ledgerly-Sig` will reject every event after this ships. Customers must update their webhook receivers to verify `Ledgerly-Signature` (see docs: Webhooks > Verifying signatures).

### PR #1420: Revert "Sync credit notes to Xero"
Author: @aisha-bello
Labels: revert, integrations
Merged: 2026-12-15
Linked issues: LED-842
Description:
Reverts #1416. Editing an invoice after its credit note synced created a duplicate credit note in Xero.

### PR #1422: Harden session handling
Author: @priya-raman
Labels: security, auth
Merged: 2026-12-16
Linked issues: LED-SEC-31
Description:
Fixes LED-SEC-31: when a user changed or reset their password, their other existing sessions (other browsers and devices) stayed signed in until they expired, up to 14 days later.
Now all other sessions are signed out when the password is changed or reset.
Reported by an external researcher through our disclosure program. We reviewed 90 days of auth logs and found no evidence this was used against any account.
Note for release notes: after changing their password, users will be signed out on their other devices. This is expected.

### PR #1424: Update browserslist config
Author: @nina-volkov
Labels: build, frontend
Merged: 2026-12-17
Linked issues: LED-930
Description:
Drops Safari 15 and Chrome versions below 109 from our browserslist targets so we can use CSS :has() and container queries without polyfills.
On those browsers the web app now shows an "unsupported browser" banner and some screens (invoice editor, reports) may not render correctly.
Linked issue LED-930 (excerpt): Support says about 2% of sessions are on Safari 15, mostly older iPads. Customers need notice to update their browser (Safari 16.4 or later, or a current Chrome, Edge or Firefox).

### PR #1426: Fix wrong tax total on PDF when line discount applied
Author: @tomas-ferreira
Labels: bug, invoices, pdf
Merged: 2026-12-18
Linked issues: LED-921
Description:
When a line item had a percentage discount, the PDF showed tax calculated on the pre-discount amount. The in-app total was correct; only the PDF was wrong. PDFs now match the in-app total.

### PR #1427: Revert "Multi-currency invoices"
Author: @jun-takahashi
Labels: revert, currency
Merged: 2026-12-29
Linked issues: LED-801
Description:
Reverts #1414. Staging found rounding errors in JPY and KRW totals. Will re-land in 4.3 after the rounding rework.

### PR #1428: Add dark mode
Author: @nina-volkov
Labels: frontend, design-system
Merged: 2026-12-30
Linked issues: LED-944
Description:
Introduces color tokens and CSS variables for theming across the app.
There is no user-facing toggle yet and the dark palette is not wired up. Dark mode itself is tracked in LED-944 (planned for 4.3).

### PR #1429: Docs: update on-call runbook
Author: @devops-lena
Labels: docs, internal
Merged: 2026-12-30
Linked issues: none
Description:
Adds render-worker restart steps to the internal runbook.

### PR #1430: Cache invoice aggregates on dashboard
Author: @aisha-bello
Labels: performance, dashboard
Merged: 2027-01-04
Linked issues: LED-905
Description:
Dashboard totals (outstanding, overdue, paid this month) now come from a cached aggregate refreshed every 5 minutes instead of a live query.
For accounts with more than 10,000 invoices, dashboard load drops from about 6 seconds to about 1 second.
Side effect: dashboard totals can lag up to 5 minutes behind newly created or newly paid invoices. The Invoices list and Reports remain real-time.

### PR #1431: Reland: Sync credit notes to Xero (with edit fix)
Author: @aisha-bello
Labels: feature, integrations, xero
Merged: 2027-01-04
Linked issues: LED-842
Description:
Re-lands #1416 with a fix for the duplicate-on-edit bug that caused the revert in #1420.
Credit notes created in Ledgerly after the upgrade sync to Xero for accounts with the Xero integration connected.
Credit notes created before the upgrade are not backfilled.

### PR #1433: Default terms: use account setting
Author: @jun-takahashi
Labels: api, customers
Merged: 2027-01-05
Linked issues: LED-912
Description:
Previously, customers created through POST /v2/customers without a `payment_terms` value always got Net 30, ignoring the account's default payment terms.
Now they inherit the account default from Settings > Invoicing. For accounts created after March 2025 that default is Net 15.
Invoices for those customers will get due dates based on the inherited terms. Integrations that relied on the implicit Net 30 should send `payment_terms` explicitly.

### PR #1435: Tax summary export: reorder columns
Author: @tomas-ferreira
Labels: reports
Merged: 2027-01-05
Linked issues: LED-938
Description:
Moves the `tax_jurisdiction` column before `tax_amount` in the Reports > Tax summary CSV to match the new accountant template.
Reviewer @priya-raman: I don't know whether any customers parse this CSV by column position. Not sure if this counts as breaking.

### PR #1436: Enable AI line-item suggestions for Enterprise
Author: @mara-okafor
Labels: feature, ai, feature-flag
Merged: 2027-01-06
Linked issues: LED-947
Description:
Turns on the `line_item_suggestions` flag for Enterprise accounts. Suggests line items from past invoices to the same customer.
Rollout is percentage-based; see feature-flags.yaml for the release-day setting. Product will decide on the ramp after release.
