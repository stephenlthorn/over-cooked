# Release prep: Weavebridge

- Product: Weavebridge (B2B integration platform: prebuilt connectors, a workflow builder, a partner API, and scheduled syncs; multi-region cloud with US and EU regions; plans: Starter, Business, Enterprise)
- Release being prepared: 2026.12 (December monthly release)
- Previous release: 2026.11
- Rollout starts: 2026-12-09

---

## Previous release notes (2026.11)

# What's new in Weavebridge: November 2026

Welcome to the November update. You asked for faster syncs and clearer errors, and this release has both.

## Action required
- **Shopfront connector: new API version.** Shopfront retires API version 2024-04 on January 31, 2027. We have moved the connector to 2025-01. Reconnect your Shopfront account from the Connections page before then to keep syncing.

## New features
- **Run history search.** Search workflow runs by payload value. *Business and Enterprise.*
- **Ledgerly connector (beta).** Sync invoices and customers from Ledgerly.

## Improvements
- Scheduled syncs now show an estimated next run time.
- Error messages for failed mappings now name the field that failed.

## Fixes
- Fixed duplicate records created when a sync was retried after a timeout.
- Fixed the workflow builder losing unsaved changes when switching tabs.

## Known issues
- Ledgerly beta may rate-limit during large initial syncs.

_Questions? Contact support from the Help menu._

---

## Merged pull requests for 2026.12

### WB-9001 Ledgerly connector: GA
- Labels: connector, ledgerly
- Merged: 2026-11-16
- Author: carmen.v
Removes beta flag in UI. Same code. Rate-limit handling improved in WB-9004.

### WB-9004 Ledgerly: honor Retry-After on 429
- Labels: connector, ledgerly, bug
- Merged: 2026-11-17
- Author: carmen.v
Initial syncs on large accounts no longer fail on rate limits; they slow down and finish.

### WB-9006 Shopfront: migrate to API 2025-01 (phase 2)
- Labels: connector, shopfront
- Merged: 2026-11-18
- Author: ines.d
Phase 1 shipped in November. Phase 2 removes the 2024-04 fallback. Accounts that haven't reconnected since Nov 1 will start failing auth on Jan 31 only (Shopfront side); nothing changes on our side before then. Also: the `order.discount_codes` field is now an array of objects instead of an array of strings in the connector's output schema. Existing mappings that read `order.discount_codes[0]` as string will get an object.

### WB-9008 Workflow builder: undo/redo
- Labels: feature, builder
- Merged: 2026-11-19
- Author: omar.s
Ctrl+Z / Ctrl+Shift+Z in the canvas, 50 steps.

### WB-9009 builder undo: fix redo stack cleared on save
- Labels: bug, builder
- Merged: 2026-11-20
- Author: omar.s
Bug in WB-9008.

### WB-9011 Partner API v2: pagination via cursor
- Labels: api, feature
- Merged: 2026-11-20
- Author: lukas.h
`GET /partner/v2/connections` etc. return `next_cursor`. `page` and `per_page` are still accepted and ignored in v2 (was: honored in v1). v1 unchanged.

### WB-9012 Partner API v1: sunset
- Labels: api, chore
- Merged: 2026-11-21
- Author: lukas.h
Sets `Sunset: Tue, 30 Jun 2027 00:00:00 GMT` and `Deprecation` headers on all v1 responses. No behavior change.

### WB-9013 Scheduled syncs: minimum interval 1 min -> 5 min on Starter
- Labels: scheduler, plans
- Merged: 2026-11-22
- Author: yuki.t
Enforced on save and at runtime. Existing 1-minute schedules on Starter workspaces are bumped to 5 min automatically at next run. Business/Enterprise unchanged.

### WB-9014 Webhook trigger: reject payloads over 5 MB
- Labels: triggers
- Merged: 2026-11-23
- Author: yuki.t
Return 413 instead of accepting and timing out. Previous practical limit ~25MB with failures. Applies to all plans.

### WB-9015 EU region: data residency for run history
- Labels: eu, compliance, feature
- Merged: 2026-11-24
- Author: ines.d
Run history and payload logs for EU workspaces are now stored only in eu-central. Previously replicated to a US analytics store (payload bodies masked). Existing history is migrated over the next 2 weeks; during migration older runs may be temporarily unsearchable.

### WB-9016 Remove legacy `JS Code (v1)` step
- Labels: builder, cleanup
- Merged: 2026-11-24
- Author: omar.s
Existing workflows using it were auto-converted to JS Code (v2) in September by a migration. Zero remaining usages per query on 11/20. Removed from the step picker and runtime.

### WB-9017 Audit log: add actor IP
- Labels: security, feature
- Merged: 2026-11-25
- Author: priya.g
Enterprise only. IP appears in audit log UI and export.

### WB-9018 Fix: SSO login loop with trailing slash in ACS URL
- Labels: security, bug, sso
- Merged: 2026-11-26
- Author: priya.g
Some IdPs configured with trailing slash got redirect loop. Also tightened ACS URL comparison to exact match (was prefix match). Customers who configured an ACS URL with a different path suffix at the IdP side will stop working until fixed.

### WB-9019 Dependency: bump jsonpath-plus 0.x to 10.x
- Labels: dependencies, security
- Merged: 2026-11-26
- Author: dependabot
Fixes remote code execution in JSONPath filter expressions (CVE-2026-5560). Weavebridge evaluates user-supplied JSONPath in mapping expressions. Also, 10.x disallows script filter expressions (the `?(@.x == someFunction(...))` style that calls functions); common comparison filters unaffected. Mitigated by sandbox before so no known exploit.

### WB-9020 Connector: HubSpot contact merge events
- Labels: connector, hubspot, feature
- Merged: 2026-11-27
- Author: carmen.v
New trigger "Contact merged". Behind `hubspot_merge_trigger` flag, flipped on for all workspaces by WB-9030.

### WB-9030 Enable hubspot_merge_trigger for 100%
- Labels: rollout
- Merged: 2026-12-01
- Author: carmen.v

### WB-9021 Workflow templates gallery revamp
- Labels: feature, builder
- Merged: 2026-11-28
- Author: omar.s
New layout, 40 new templates. Search by app.

### WB-9022 Beta: AI mapping suggestions
- Labels: feature, ai, builder
- Merged: 2026-11-29
- Author: ines.d
Suggests field mappings using an LLM. Enabled for workspaces on the `ai_beta` list (about 30 design-partner workspaces). Not available to others.

### WB-9023 Revert "Scheduled syncs: skip run if previous still running"
- Labels: revert
- Merged: 2026-11-30
- Author: yuki.t
Reverts WB-8970 which shipped in 2026.11 (not mentioned in the notes by accident, it was "internal"). It caused schedules to silently stop when a run hung. Behavior returns to: overlapping runs allowed, up to the concurrency limit.

### WB-9024 Fix: duplicate records on retry (backport)
- Labels: bug, backport
- Merged: 2026-12-01
- Author: yuki.t
Forward port of the hotfix for duplicate records after timeouts released as 2026.11.1 hotfix (listed in the November notes under Fixes).

### WB-9025 Perf: run history query 3x faster
- Labels: perf
- Merged: 2026-12-02
- Author: priya.g
Query rewrite and index. No UI change.

### WB-9026 Internal: migrate metrics to OpenTelemetry
- Labels: infra
- Merged: 2026-12-02
- Author: ops-bot

### WB-9027 test: e2e for connection reauth flow
- Labels: test
- Merged: 2026-12-03
- Author: omar.s

### WB-9028 Fix: connection health badge shows "Healthy" for expired OAuth tokens
- Labels: bug, connections
- Merged: 2026-12-03
- Author: ines.d
Badge now correctly shows "Needs reconnect". Linked ticket SUP-5521 (customer report, Orbis Logistics, Business): "Our Zendesk connection said Healthy for 3 weeks but nothing was syncing."

### WB-9029 Enterprise SSO: SCIM group sync
- Labels: feature, enterprise
- Merged: 2026-12-04
- Author: priya.g
Sync IdP groups to workspace roles. Enterprise. US and EU.

### WB-9031 Business plan: raise workflow limit
- Labels: plans
- Merged: 2026-12-04
- Author: yuki.t
