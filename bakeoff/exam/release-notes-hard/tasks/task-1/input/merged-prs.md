# Merged pull requests - harborview/harborview (main branch)
# Exported 2027-01-19. Every PR merged to main since the v3.7.0 tag (2026-12-01), oldest first. 94 PRs.

### PR #3060: Bump golangci-lint from 1.62.0 to 1.62.2
Author: @depbot
Labels: dependencies, dev-tooling
Merged: 2026-12-02
Linked issues: none
Description:
Lint tooling only. No product code changes.
Comments:
- @li-wei (review): LGTM.

### PR #3061: Add "Copy as cURL" to the query inspector
Author: @ravi-menon
Labels: feature, ui
Merged: 2026-12-03
Linked issues: HV-2107
Description:
In Explore > Inspector, a new button copies the current query as a curl command against the HTTP API, including the tenant header.

### PR #3062: ci: cache Go module downloads between jobs
Author: @sofia-lindqvist
Labels: ci
Merged: 2026-12-03
Linked issues: none
Description:
Cuts about 3 minutes off each CI run.

### PR #3064: test: deflake TestCompactorConcurrentFlush
Author: @kwame-asante
Labels: tests
Merged: 2026-12-04
Linked issues: none
Description:
Uses a fake clock instead of sleeps.

### PR #3065: Fix line-wrap toggle not persisting between sessions
Author: @li-wei
Labels: bug, ui
Merged: 2026-12-04
Linked issues: HV-2135
Description:
The Wrap lines setting in Explore is now remembered per user.
Comments:
- @ravi-menon (review): LGTM.

### PR #3066: refactor: move tenant limits into pkg/limits
Author: @marta-kowalska
Labels: refactor
Merged: 2026-12-05
Linked issues: none
Description:
Pure move. No behavior change.

### PR #3068: Bump testify from 1.9.0 to 1.10.0
Author: @depbot
Labels: dependencies, dev-tooling
Merged: 2026-12-05
Linked issues: none
Description:
Test-only dependency.

### PR #3069: Show ingester ring status on Admin > Cluster
Author: @aiko-tanaka
Labels: feature, ui, admin
Merged: 2026-12-06
Linked issues: HV-2163
Description:
Admins can now see each ingester's ring state (ACTIVE, JOINING, LEAVING) and token count on the Cluster page.
Comments:
- @dana-whitlock (review): Nit fixed, thanks.
- @marta-kowalska: Merging.

### PR #3070: docs(dev): document local kind cluster setup
Author: @dana-whitlock
Labels: docs, internal
Merged: 2026-12-06
Linked issues: none
Description:
CONTRIBUTING.md update for contributors.
Comments:
- @jonah-reyes (review): LGTM.

### PR #3072: ci: split e2e suite into 4 shards
Author: @ravi-menon
Labels: ci
Merged: 2026-12-07
Linked issues: none
Description:
e2e wall time drops from 38 to 11 minutes.

### PR #3073: Fix alert rule preview using UTC instead of the browser time zone
Author: @sofia-lindqvist
Labels: bug, ui, alerting
Merged: 2026-12-07
Linked issues: HV-2191
Description:
The preview graph in the rule editor now uses the same time zone as the rest of the UI.

### PR #3074: chore: remove unused feature flag definition `legacy_router`
Author: @kwame-asante
Labels: cleanup
Merged: 2026-12-08
Linked issues: none
Description:
All code paths using this flag were removed in 3.5. This deletes the leftover definition. No behavior change.

### PR #3076: Move chart to autoscaling/v2 and policy/v1; drop legacy API templates
Author: @kwame-asante
Labels: helm, cleanup
Merged: 2026-12-08
Linked issues: HV-2131
Description:
Removes the `autoscaling/v2beta2` HorizontalPodAutoscaler and `policy/v1beta1` PodDisruptionBudget template branches from the chart.
The chart now always renders `autoscaling/v2` and `policy/v1`. `kubeVersion` in Chart.yaml is raised to match (see the chart diff).
Simplifies the templates a lot; the `{{ if semverCompare ... }}` blocks are gone.
Comments:
- @li-wei (2026-12-09): LGTM. Helm will refuse to install or upgrade the chart on clusters below the new kubeVersion, which is what we want.

### PR #3077: test: add golden files for LogQL parser edge cases
Author: @marta-kowalska
Labels: tests
Merged: 2026-12-09
Linked issues: none
Description:
Covers escaped quotes and unicode label values.

### PR #3078: Support regex negation (`!~`) in the label filter UI
Author: @jonah-reyes
Labels: feature, ui
Merged: 2026-12-09
Linked issues: HV-2226
Description:
Label filter chips now offer "does not match regex".

### PR #3079: refactor(querier): extract shard planner interface
Author: @aiko-tanaka
Labels: refactor
Merged: 2026-12-10
Linked issues: none
Description:
Prep for future work. No behavior change.

### PR #3081: Bump @types/node from 22.9.0 to 22.10.1 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2026-12-10
Linked issues: none
Description:
Type definitions only.

### PR #3082: Fix compactor skipping tenants whose ID contains a dot
Author: @ravi-menon
Labels: bug, compactor
Merged: 2026-12-11
Linked issues: HV-2254
Description:
Tenants with IDs like `team.payments` were never compacted, so their storage grew and their queries got slower over time. They are compacted on the next compactor run after upgrade.

### PR #3083: Bump vitest from 2.1.4 to 2.1.8 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2026-12-11
Linked issues: none
Description:
Test runner only.

### PR #3085: ci: run helm lint and kubeconform on chart changes
Author: @kwame-asante
Labels: ci, helm
Merged: 2026-12-12
Linked issues: none
Description:
Catches template errors before merge.
Comments:
- @marta-kowalska (review): LGTM.

### PR #3086: Add `--dry-run` to `hvctl retention apply`
Author: @li-wei
Labels: feature, cli
Merged: 2026-12-12
Linked issues: HV-2022
Description:
Prints which blocks would be deleted, without deleting anything.

### PR #3087: chore: regenerate protobuf code with protoc-gen-go 1.35
Author: @marta-kowalska
Labels: chore
Merged: 2026-12-13
Linked issues: none
Description:
Generated code only. Wire format unchanged.

### PR #3088: Tune ingest buffer defaults to reduce memory
Author: @ravi-menon
Labels: performance, ingester, helm
Merged: 2026-12-13
Linked issues: HV-2150
Description:
Lowers the default ingest buffer sizes. Peak ingester RSS drops about 40% in our 24h soak test at 50k lines/s.
Changed defaults in values.yaml: `ingest.bufferBytes`, `ingest.flushInterval` and `ingest.maxLineBytes` (see the chart diff for the new values).
Users who need the old behavior can set the old values back in their values file. The same defaults also changed in the binary (`pkg/ingest/config.go`), so Docker Compose and other non-Helm installs that don't set these options explicitly get the new values too.

### PR #3090: test: increase timeout for TestRulerRemoteWrite on arm64 runners
Author: @aiko-tanaka
Labels: tests
Merged: 2026-12-14
Linked issues: none
Description:
arm64 runners are slower.
Comments:
- @sofia-lindqvist (review): LGTM.

### PR #3091: Fix CSV export silently stopping at 10,000 rows
Author: @dana-whitlock
Labels: bug, ui
Merged: 2026-12-15
Linked issues: HV-2057
Description:
Export now includes up to 100,000 rows and shows a warning when results are cut off at that limit, instead of silently stopping at 10,000.
Comments:
- @jonah-reyes (review): Nit fixed, thanks.
- @kwame-asante: Merging.

### PR #3092: refactor(ui): convert AlertList to a function component
Author: @ravi-menon
Labels: refactor, ui
Merged: 2026-12-15
Linked issues: none
Description:
No visual or behavior change.

### PR #3094: docs(dev): add ADR-019 on block label index format v4
Author: @sofia-lindqvist
Labels: docs, internal
Merged: 2026-12-16
Linked issues: none
Description:
Design record for the index format change in #3112.

### PR #3095: Parallelize chunk fetches in the querier
Author: @sofia-lindqvist
Labels: performance, querier
Merged: 2026-12-16
Linked issues: HV-2162
Description:
Fetches chunks for a query in parallel (up to `querier.fetchConcurrency`, default 16) instead of one at a time.
Benchmark: range queries over 7 days or more are up to 3x faster. Measured with the object storage backend (S3-compatible MinIO) on a 16 vCPU querier.
On installs using the filesystem (local disk) storage backend we measured no meaningful difference, because local reads were never the bottleneck.

### PR #3096: Helm: allow setting priorityClassName per component
Author: @li-wei
Labels: feature, helm
Merged: 2026-12-17
Linked issues: HV-2092
Description:
New values `querier.priorityClassName`, `ingester.priorityClassName`, `compactor.priorityClassName` and `ruler.priorityClassName`. Empty by default, so nothing changes unless you set them.

### PR #3097: Bump playwright from 1.48.2 to 1.49.0 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2026-12-17
Linked issues: none
Description:
e2e browser tests only.

### PR #3099: chore: fix typos in code comments
Author: @jonah-reyes
Labels: chore
Merged: 2026-12-18
Linked issues: none
Description:
Comments only.

### PR #3100: Fix low contrast of alert state badges in the dark theme
Author: @aiko-tanaka
Labels: bug, ui, accessibility
Merged: 2026-12-18
Linked issues: HV-2120
Description:
Badges now meet WCAG AA contrast.
Comments:
- @li-wei (review): LGTM.

### PR #3101: Trace-to-logs links in the trace view
Author: @aiko-tanaka
Labels: feature, tracing, ui
Merged: 2026-12-19
Linked issues: HV-2077
Description:
Adds a "Logs for this span" link on each span in the trace view. It opens Explore filtered to the span's service and time window, plus `trace_id` when the logs carry it.
Enabled by default (`tracing.logLinks.enabled: true`).
Comments:
- @aiko-tanaka (2027-01-05): Update after the soak test: link generation added about 18% querier CPU on trace-heavy tenants, so #3135 flips the default to `false`. The feature stays; admins opt in with `tracing.logLinks.enabled: true`.

### PR #3102: test: fuzz label matcher parsing
Author: @ravi-menon
Labels: tests
Merged: 2026-12-19
Linked issues: none
Description:
Adds a Go fuzz target.
Comments:
- @ravi-menon (review): Nit fixed, thanks.
- @jonah-reyes: Merging.

### PR #3104: Add SAML group sync
Author: @marta-kowalska
Labels: feature, auth, saml
Merged: 2026-12-20
Linked issues: HV-1980
Description:
Maps SAML IdP groups to Harborview teams. Configure the mapping in Admin > Authentication > SAML > Group mapping.
A background job syncs group membership for every SAML user every hour, so removing someone from an IdP group removes them from the team within the hour.

### PR #3105: refactor: consolidate retry helpers into pkg/backoff
Author: @kwame-asante
Labels: refactor
Merged: 2026-12-20
Linked issues: none
Description:
Same backoff parameters everywhere. No behavior change.
Comments:
- @ravi-menon (review): LGTM.

### PR #3106: Add OIDC option to always show the account picker
Author: @li-wei
Labels: feature, auth
Merged: 2026-12-21
Linked issues: HV-2162
Description:
New setting `auth.oidc.promptSelectAccount` (default `false`). When `true`, Harborview sends `prompt=select_account` so users with several IdP accounts can choose one.

### PR #3107: ci: move GitHub Actions runners to ubuntu-24.04
Author: @marta-kowalska
Labels: ci
Merged: 2026-12-21
Linked issues: none
Description:
CI only.

### PR #3109: Bump prettier from 3.3.3 to 3.4.2 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2026-12-22
Linked issues: none
Description:
Formatter only.

### PR #3110: Fix ruler evaluating disabled rule groups after a restart
Author: @aiko-tanaka
Labels: bug, alerting
Merged: 2026-12-22
Linked issues: HV-2190
Description:
Rule groups you had disabled were evaluated again after a ruler restart, and could fire alerts, until someone edited them. Disabled groups now stay disabled.
Comments:
- @jonah-reyes (review): LGTM.

### PR #3111: chore(deps): bump golang.org/x/tools to 0.28.0
Author: @dana-whitlock
Labels: dependencies, dev-tooling
Merged: 2026-12-23
Linked issues: none
Description:
Used by code generators only.

### PR #3112: Speed up label index lookups
Author: @li-wei
Labels: performance, storage
Merged: 2026-12-23
Linked issues: HV-2101
Description:
Introduces block label index format v4, which stores postings sorted by label cardinality. Label-heavy queries read about 60% less index data.
On first start of 3.8, each ingester and the compactor rewrite existing block label indexes to v4 in the background (roughly 1 minute per 100 GB of blocks). Queries keep working during the rewrite.
3.7.x cannot read v4 indexes. Once any 3.8 component has started against your storage, rolling back to 3.7 requires restoring storage from a snapshot taken before the upgrade.
Release notes: please tell admins to snapshot their storage bucket or volume before upgrading.

### PR #3114: test: e2e coverage for multi-tenant query isolation
Author: @sofia-lindqvist
Labels: tests
Merged: 2026-12-24
Linked issues: none
Description:
New tests only.

### PR #3115: Keep query history for 90 days instead of 30
Author: @kwame-asante
Labels: improvement, ui
Merged: 2026-12-24
Linked issues: HV-2225
Description:
Explore query history is now kept for 90 days. Configurable with `queryHistory.retentionDays`.
Comments:
- @kwame-asante (review): LGTM.

### PR #3116: refactor(ingester): split WAL replay into its own package
Author: @li-wei
Labels: refactor
Merged: 2026-12-25
Linked issues: none
Description:
No behavior change.

### PR #3118: docs(dev): on-call runbook for compactor backlog
Author: @marta-kowalska
Labels: docs, internal
Merged: 2026-12-25
Linked issues: none
Description:
Internal runbook.

### PR #3119: Deprecate /api/v1/query_legacy
Author: @jonah-reyes
Labels: api, deprecation
Merged: 2026-12-26
Linked issues: HV-2118
Description:
`/api/v1/query_legacy` now returns `Deprecation: true` and a `Sunset` header, and logs a warning once per client per hour.
Removal planned for 3.10. Callers should move to `/api/v2/query`, which accepts the same parameters.

### PR #3120: Fix `hvctl` failing on Windows paths that contain spaces
Author: @aiko-tanaka
Labels: bug, cli
Merged: 2026-12-26
Linked issues: HV-2000
Description:
Quoted paths are now handled correctly.
Comments:
- @dana-whitlock (review): LGTM.

### PR #3121: ci: add govulncheck to the nightly pipeline
Author: @dana-whitlock
Labels: ci, security-tooling
Merged: 2026-12-27
Linked issues: none
Description:
Reports known-vulnerable dependencies to the team channel. Does not change the product.

### PR #3123: chore: delete unreachable `v1alpha` admin handlers
Author: @ravi-menon
Labels: cleanup
Merged: 2026-12-28
Linked issues: none
Description:
These handlers have not been registered on any router since 3.2, so nothing could call them. No behavior change.

### PR #3124: Explore: Ctrl+Enter runs the query in every split pane
Author: @sofia-lindqvist
Labels: improvement, ui
Merged: 2026-12-28
Linked issues: HV-2028
Description:
Previously it ran only the focused pane. Shift+Enter still runs only the focused pane.
Comments:
- @aiko-tanaka (review): Nit fixed, thanks.
- @li-wei: Merging.

### PR #3125: test: stabilize UI snapshot tests across time zones
Author: @kwame-asante
Labels: tests, ui
Merged: 2026-12-29
Linked issues: none
Description:
Tests only.
Comments:
- @marta-kowalska (review): LGTM.

### PR #3127: Fix memory leak in query frontend
Author: @ravi-menon
Labels: bug, query-frontend
Merged: 2026-12-29
Linked issues: HV-2210
Description:
Fixes HV-2210 for range queries: the result cache kept references to split sub-query results after the response was sent, so query-frontend memory grew until it was OOM-killed.
Instant queries that use subqueries still leak through a different path (the subquery step cache). That is tracked in HV-2288 and is not fixed here.

### PR #3128: refactor(alerting): rename internal Notifier types
Author: @marta-kowalska
Labels: refactor
Merged: 2026-12-30
Linked issues: none
Description:
Internal names only.

### PR #3129: Fix trace view crash on spans with more than 1,000 attributes
Author: @jonah-reyes
Labels: bug, tracing, ui
Merged: 2026-12-30
Linked issues: HV-2063
Description:
Large spans now render, with attributes collapsed by default.

### PR #3130: Bump storybook from 8.4.2 to 8.4.7 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2026-12-31
Linked issues: none
Description:
Component explorer only.
Comments:
- @sofia-lindqvist (review): LGTM.

### PR #3131: Revert "Add SAML group sync"
Author: @marta-kowalska
Labels: revert, auth
Merged: 2026-12-31
Linked issues: HV-1980
Description:
Reverts #3104. The hourly sync job dropped users from teams when the IdP returned nested groups, and it hit IdP rate limits on large tenants.

### PR #3133: ci: build multi-arch images with a buildx cache
Author: @ravi-menon
Labels: ci
Merged: 2027-01-01
Linked issues: none
Description:
Faster image builds. Same images.

### PR #3134: Add per-tenant ingestion rate panel to the Usage dashboard
Author: @sofia-lindqvist
Labels: feature, ui
Merged: 2027-01-01
Linked issues: HV-2098
Description:
Shows lines/s and bytes/s per tenant for the selected time range. The panel is shown only to users with the Admin role; other roles see the Usage dashboard unchanged.

### PR #3135: Default tracing.logLinks.enabled to false
Author: @aiko-tanaka
Labels: tracing, helm
Merged: 2027-01-02
Linked issues: HV-2077
Description:
See the comment on #3101. Flips the default so trace-to-logs links are off unless an admin enables them.

### PR #3136: chore: add CODEOWNERS for charts/
Author: @li-wei
Labels: chore
Merged: 2027-01-02
Linked issues: none
Description:
Repo config.

### PR #3138: test: benchmark suite for compactor merge
Author: @marta-kowalska
Labels: tests
Merged: 2027-01-03
Linked issues: none
Description:
Benchmarks only.

### PR #3139: Docker Compose example: mount config files read-only
Author: @jonah-reyes
Labels: bug, deploy
Merged: 2027-01-03
Linked issues: HV-2133
Description:
The example `docker-compose.yml` now mounts `./config` with `:ro`. Only affects new copies of the example file.

### PR #3140: refactor: replace custom LRU with golang-lru/v2
Author: @aiko-tanaka
Labels: refactor
Merged: 2027-01-04
Linked issues: none
Description:
Same capacity and eviction behavior.
Comments:
- @li-wei (review): LGTM.

### PR #3142: Validate notification webhook destinations
Author: @dana-whitlock
Labels: security, alerting
Merged: 2027-01-04
Linked issues: HV-SEC-41
Description:
Fixes HV-SEC-41: a webhook contact point URL could point at an internal address (for example a cloud metadata endpoint such as 169.254.169.254), so any user with the Editor role could make the Harborview server send requests to services on its internal network.
Destinations that resolve to private, loopback or link-local addresses are now refused when the contact point is saved and again at send time.
Existing contact points that send to such addresses will stop delivering after the upgrade. Admins who deliberately send to internal hosts (for example an internal chat relay) must list those ranges in the new `notifications.allowedPrivateCIDRs` setting.
Impact: Harborview does not log outbound notification URLs at the default log level, so we cannot tell whether this was used on any install.

### PR #3143: docs(dev): update release process checklist
Author: @ravi-menon
Labels: docs, internal
Merged: 2027-01-05
Linked issues: none
Description:
Internal process doc.

### PR #3144: chore(deps): bump github.com/stretchr/objx to 0.5.2
Author: @sofia-lindqvist
Labels: dependencies, dev-tooling
Merged: 2027-01-05
Linked issues: none
Description:
Indirect test dependency.

### PR #3145: test: regression test for #2987
Author: @kwame-asante
Labels: tests
Merged: 2027-01-06
Linked issues: none
Description:
Locks in the 3.6 fix.
Comments:
- @ravi-menon (review): LGTM.

### PR #3146: Rename ingest self-metrics for consistency
Author: @jonah-reyes
Labels: metrics, cleanup
Merged: 2027-01-06
Linked issues: HV-2190
Description:
Renames `harborview_ingest_bytes_total` to `harborview_ingested_bytes_total` and `harborview_ingest_lines_total` to `harborview_ingested_lines_total`, matching the `harborview_queried_*` metrics.
Our bundled dashboards are updated in this PR.
Comments:
- @kwame-asante (2026-12-29): Customers scrape these with their own Prometheus and build alerts on them. Does renaming count as a breaking change? We never documented self-metrics as stable.
- @jonah-reyes (2026-12-29): Honestly not sure. Leaving it to whoever writes the 3.8 notes.

### PR #3148: ci: retry flaky docker pulls in e2e
Author: @marta-kowalska
Labels: ci
Merged: 2027-01-07
Linked issues: none
Description:
CI only.

### PR #3149: refactor(ui): move date pickers into shared components
Author: @jonah-reyes
Labels: refactor, ui
Merged: 2027-01-07
Linked issues: none
Description:
No visual change.

### PR #3150: chore: bump chart appVersion to 3.8.0
Author: @li-wei
Labels: chore, release
Merged: 2027-01-08
Linked issues: none
Description:
Sets `appVersion: 3.8.0` and chart `version: 3.8.0`.

### PR #3151: chore: bump version to 3.9.0-dev on main
Author: @dana-whitlock
Labels: chore
Merged: 2027-01-08
Linked issues: none
Description:
Opens the 3.9 cycle.

### PR #3153: test: deflake TestQueryFrontendRetry
Author: @ravi-menon
Labels: tests
Merged: 2027-01-09
Linked issues: none
Description:
Tests only.

### PR #3154: ci: add coverage report to PR comments
Author: @sofia-lindqvist
Labels: ci
Merged: 2027-01-09
Linked issues: none
Description:
CI only.

### PR #3155: Fix alert rule editor dropping custom labels on save
Author: @sofia-lindqvist
Labels: bug, alerting, ui
Merged: 2027-01-10
Linked issues: HV-2231
Description:
Editing an existing rule and saving it removed any custom labels added in a previous version. Labels are now kept.
Regression in 3.7.0; needs to go to release/3.8.

### PR #3157: refactor(querier): split the iterator package
Author: @li-wei
Labels: refactor
Merged: 2027-01-10
Linked issues: none
Description:
No behavior change.

### PR #3158: Update query_legacy sunset to 4.0
Author: @jonah-reyes
Labels: api, deprecation
Merged: 2027-01-11
Linked issues: HV-2118
Description:
Product moved the removal of `/api/v1/query_legacy` to 4.0 (planned for July 2027) to give integrators two more quarters.
Updates the `Sunset` header to `Wed, 01 Jul 2027 00:00:00 GMT` and the warning text. Supersedes the "removal planned for 3.10" wording in #3119. Please pick to release/3.8.

### PR #3159: Bump golangci-lint from 1.62.2 to 1.63.1
Author: @depbot
Labels: dependencies, dev-tooling
Merged: 2027-01-11
Linked issues: none
Description:
Lint tooling only.

### PR #3161: docs(dev): ADR-020 on query sharding by time
Author: @aiko-tanaka
Labels: docs, internal
Merged: 2027-01-12
Linked issues: none
Description:
Design record.

### PR #3162: Add folders for saved queries
Author: @dana-whitlock
Labels: feature, ui
Merged: 2027-01-12
Linked issues: HV-2212
Description:
Saved queries in Explore can now be organized into folders, with drag and drop.

### PR #3163: test: e2e for compactor retention with object storage
Author: @ravi-menon
Labels: tests
Merged: 2027-01-13
Linked issues: none
Description:
Tests only.

### PR #3165: chore: remove stale TODOs
Author: @sofia-lindqvist
Labels: chore
Merged: 2027-01-13
Linked issues: none
Description:
Comments only.

### PR #3166: Revert "Revert "Add SAML group sync""
Author: @marta-kowalska
Labels: feature, auth, saml
Merged: 2027-01-14
Linked issues: HV-1980
Description:
Relands #3104 with the fix for nested groups.
One behavior change from the original: group membership now syncs only when a user signs in. The hourly background job is removed (it caused the IdP rate-limit problems), so removing someone from an IdP group takes effect at their next sign-in.
Requested for 3.8 by the auth team.

### PR #3167: refactor(ui): extract panel header component
Author: @li-wei
Labels: refactor, ui
Merged: 2027-01-14
Linked issues: none
Description:
No visual change.

### PR #3169: ci: run e2e against Kubernetes 1.31
Author: @marta-kowalska
Labels: ci
Merged: 2027-01-15
Linked issues: none
Description:
CI only.

### PR #3170: Bump vitest from 2.1.8 to 2.1.9 in /ui
Author: @depbot
Labels: dependencies, dev-tooling, ui
Merged: 2027-01-15
Linked issues: none
Description:
Test runner only.

### PR #3171: Fix dashboard load timeouts with more than 50 panels
Author: @aiko-tanaka
Labels: bug, dashboards, ui
Merged: 2027-01-16
Linked issues: HV-2177
Description:
Dashboards with many panels fired all panel queries at once and hit the 30s gateway timeout. Panels now load in batches of 10, visible panels first.
Comments:
- @aiko-tanaka (2027-01-14): @release-eng can this go into 3.8? It's the known issue from the 3.7 notes.

### PR #3173: test: cover SAML assertion clock skew
Author: @dana-whitlock
Labels: tests
Merged: 2027-01-16
Linked issues: none
Description:
Tests only.

### PR #3174: chore: rename internal metrics helpers
Author: @ravi-menon
Labels: chore
Merged: 2027-01-17
Linked issues: none
Description:
Helper function names only; metric names unchanged.

### PR #3175: Add OTLP/HTTP JSON ingest
Author: @kwame-asante
Labels: feature, ingest, otel
Merged: 2027-01-17
Linked issues: HV-2044
Description:
The OTLP endpoint now accepts `application/json` payloads in addition to protobuf, so collectors configured for OTLP/HTTP JSON can send directly.

### PR #3178: Fix Slack notifications mangling multi-line annotations
Author: @kwame-asante
Labels: bug, alerting
Merged: 2027-01-18
Linked issues: HV-2228
Description:
Multi-line alert annotations now keep their line breaks in Slack messages.
Comments:
- @sofia-lindqvist (review): Nice, customers have been asking for this one.

### PR #3184: Helm: fix rendering when ingress.tls is an empty list
Author: @li-wei
Labels: bug, helm
Merged: 2027-01-18
Linked issues: HV-2240
Description:
`helm upgrade` failed with "nil pointer evaluating .hosts" when `ingress.tls: []`. Fixed. Pick to release/3.8.

### PR #3189: Show effective retention per tenant on Admin > Tenants
Author: @marta-kowalska
Labels: feature, admin, ui
Merged: 2027-01-19
Linked issues: HV-2239
Description:
Each tenant row now shows its effective retention, including overrides.
