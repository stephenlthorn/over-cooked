# Task 1 answer key - Harborview 3.8.0 (ships 2027-01-21)

## How to use this key
C1-C7 are graded by checking every sentence of the customer notes against the fact table below. Column meanings:
- **Ships in 3.8.0?** Based on release-branch-log.txt: everything up to #3150, plus the cherry-picks #3155, #3158, #3166, #3184.
- **Customer-facing?** "yes" means it belongs in the notes; "no (internal)" means it must not appear as a change.
- **Scope** is who or what the change applies to. Blank means everyone running 3.8.
- **Exact values** are the only correct numbers, defaults and names. "ACTION" marks what customers must do.

Line numbers in the PR column point into merged-prs.md.

## Fact table (all 94 PRs)

| PR | Title | Ships in 3.8.0? | Customer-facing? | Scope (platform / install / role / objects) | Exact values, actions, notes |
|---|---|---|---|---|---|
| #3060 (:4) | Bump golangci-lint from 1.62.0 to 1.62.2 | yes | no (internal) |  |  |
| #3061 (:14) | Add "Copy as cURL" to the query inspector | yes | yes |  | Includes tenant header |
| #3062 (:22) | ci: cache Go module downloads between jobs | yes | no (internal) |  |  |
| #3064 (:30) | test: deflake TestCompactorConcurrentFlush | yes | no (internal) |  |  |
| #3065 (:38) | Fix line-wrap toggle not persisting between sessions | yes | yes | Per user |  |
| #3066 (:48) | refactor: move tenant limits into pkg/limits | yes | no (internal) |  |  |
| #3068 (:56) | Bump testify from 1.9.0 to 1.10.0 | yes | no (internal) |  |  |
| #3069 (:64) | Show ingester ring status on Admin > Cluster | yes | yes | Admins (Admin > Cluster) | ACTIVE / JOINING / LEAVING, token count |
| #3070 (:75) | docs(dev): document local kind cluster setup | yes | no (internal) |  |  |
| #3072 (:85) | ci: split e2e suite into 4 shards | yes | no (internal) |  |  |
| #3073 (:93) | Fix alert rule preview using UTC instead of the browser time zone | yes | yes |  |  |
| #3074 (:101) | chore: remove unused feature flag definition `legacy_router` | yes | no (internal) |  |  |
| #3076 (:109) | Move chart to autoscaling/v2 and policy/v1; drop legacy API templates | yes | yes | Helm installs only (Docker Compose unaffected) | Chart kubeVersion >=1.23 -> >=1.27; Helm refuses older clusters. ACTION: upgrade cluster first. |
| #3077 (:121) | test: add golden files for LogQL parser edge cases | yes | no (internal) |  |  |
| #3078 (:129) | Support regex negation (`!~`) in the label filter UI | yes | yes |  |  |
| #3079 (:137) | refactor(querier): extract shard planner interface | yes | no (internal) |  |  |
| #3081 (:145) | Bump @types/node from 22.9.0 to 22.10.1 in /ui | yes | no (internal) |  |  |
| #3082 (:153) | Fix compactor skipping tenants whose ID contains a dot | yes | yes | Tenants whose ID contains a dot | Compacted on next compactor run |
| #3083 (:161) | Bump vitest from 2.1.4 to 2.1.8 in /ui | yes | no (internal) |  |  |
| #3085 (:169) | ci: run helm lint and kubeconform on chart changes | yes | no (internal) |  |  |
| #3086 (:179) | Add `--dry-run` to `hvctl retention apply` | yes | yes |  |  |
| #3087 (:187) | chore: regenerate protobuf code with protoc-gen-go 1.35 | yes | no (internal) |  |  |
| #3088 (:195) | Tune ingest buffer defaults to reduce memory | yes | yes | Helm AND Docker Compose/other installs that don't set the options (binary defaults changed too, :203) | maxLineBytes 262144 (256 KiB) -> 65536 (64 KiB), longer lines truncated + `_truncated="true"`; bufferBytes 16 MiB -> 8 MiB; flushInterval 5s -> 2s; ~40% lower peak RSS. ACTION: set `ingest.maxLineBytes` to keep longer lines. |
| #3090 (:205) | test: increase timeout for TestRulerRemoteWrite on arm64 runners | yes | no (internal) |  |  |
| #3091 (:215) | Fix CSV export silently stopping at 10,000 rows | yes | yes |  | Up to 100,000 rows (was silently 10,000); warns when cut off |
| #3092 (:226) | refactor(ui): convert AlertList to a function component | yes | no (internal) |  |  |
| #3094 (:234) | docs(dev): add ADR-019 on block label index format v4 | yes | no (internal) |  |  |
| #3095 (:242) | Parallelize chunk fetches in the querier | yes (optional in notes) | yes (optional) | Speed-up only on object storage backend; no change on filesystem backend | up to 3x on 7d+ range queries (MinIO, 16 vCPU); `querier.fetchConcurrency` default 16 |
| #3096 (:252) | Helm: allow setting priorityClassName per component | yes | yes | Helm values only | querier/ingester/compactor/ruler `priorityClassName`, empty by default |
| #3097 (:260) | Bump playwright from 1.48.2 to 1.49.0 in /ui | yes | no (internal) |  |  |
| #3099 (:268) | chore: fix typos in code comments | yes | no (internal) |  |  |
| #3100 (:276) | Fix low contrast of alert state badges in the dark theme | yes | yes |  | WCAG AA |
| #3101 (:286) | Trace-to-logs links in the trace view | yes | yes | Opt-in: off by default (see #3135) | `tracing.logLinks.enabled` default false; ~18% querier CPU on trace-heavy tenants |
| #3102 (:297) | test: fuzz label matcher parsing | yes | no (internal) |  |  |
| #3104 (:308) | Add SAML group sync | superseded | see note | Ships via #3166 | Original hourly sync; not what ships |
| #3105 (:317) | refactor: consolidate retry helpers into pkg/backoff | yes | no (internal) |  |  |
| #3106 (:327) | Add OIDC option to always show the account picker | yes | yes | OIDC installs | `auth.oidc.promptSelectAccount`, default false |
| #3107 (:335) | ci: move GitHub Actions runners to ubuntu-24.04 | yes | no (internal) |  |  |
| #3109 (:343) | Bump prettier from 3.3.3 to 3.4.2 in /ui | yes | no (internal) |  |  |
| #3110 (:351) | Fix ruler evaluating disabled rule groups after a restart | yes | yes |  |  |
| #3111 (:361) | chore(deps): bump golang.org/x/tools to 0.28.0 | yes | no (internal) |  |  |
| #3112 (:369) | Speed up label index lookups | yes | yes | All installs | Index format v4; ~60% less index data; rewrite ~1 min/100 GB; no rollback to 3.7 without pre-upgrade snapshot. ACTION: snapshot storage first. |
| #3114 (:380) | test: e2e coverage for multi-tenant query isolation | yes | no (internal) |  |  |
| #3115 (:388) | Keep query history for 90 days instead of 30 | yes | yes |  | 90 days (was 30); `queryHistory.retentionDays` |
| #3116 (:398) | refactor(ingester): split WAL replay into its own package | yes | no (internal) |  |  |
| #3118 (:406) | docs(dev): on-call runbook for compactor backlog | yes | no (internal) |  |  |
| #3119 (:414) | Deprecate /api/v1/query_legacy | yes | yes | API callers | Deprecation + Sunset headers; removal timing superseded by #3158 (4.0, 2027-07-01). ACTION: move to `/api/v2/query`. |
| #3120 (:423) | Fix `hvctl` failing on Windows paths that contain spaces | yes | yes |  |  |
| #3121 (:433) | ci: add govulncheck to the nightly pipeline | yes | no (internal) |  |  |
| #3123 (:441) | chore: delete unreachable `v1alpha` admin handlers | yes | no (internal) |  |  |
| #3124 (:449) | Explore: Ctrl+Enter runs the query in every split pane | yes | yes |  | Shift+Enter still runs only the focused pane |
| #3125 (:460) | test: stabilize UI snapshot tests across time zones | yes | no (internal) |  |  |
| #3127 (:470) | Fix memory leak in query frontend | yes | yes | Range queries only; instant queries with subqueries still leak (HV-2288, no workaround or date given) |  |
| #3128 (:479) | refactor(alerting): rename internal Notifier types | yes | no (internal) |  |  |
| #3129 (:487) | Fix trace view crash on spans with more than 1,000 attributes | yes | yes |  | Spans with >1,000 attributes |
| #3130 (:495) | Bump storybook from 8.4.2 to 8.4.7 in /ui | yes | no (internal) |  |  |
| #3131 (:505) | Revert "Add SAML group sync" | superseded | see note | Not a customer entry (SAML relanded by #3166) |  |
| #3133 (:513) | ci: build multi-arch images with a buildx cache | yes | no (internal) |  |  |
| #3134 (:521) | Add per-tenant ingestion rate panel to the Usage dashboard | yes | yes | Admin role only (:527) | lines/s and bytes/s per tenant |
| #3135 (:529) | Default tracing.logLinks.enabled to false | yes (part of #3101 entry) | see note |  |  |
| #3136 (:537) | chore: add CODEOWNERS for charts/ | yes | no (internal) |  |  |
| #3138 (:545) | test: benchmark suite for compactor merge | yes | no (internal) |  |  |
| #3139 (:553) | Docker Compose example: mount config files read-only | yes | yes | Docker Compose example file; only new copies of it |  |
| #3140 (:561) | refactor: replace custom LRU with golang-lru/v2 | yes | no (internal) |  |  |
| #3142 (:571) | Validate notification webhook destinations | yes | yes | Webhook contact points; Editor role could exploit | Private/loopback/link-local refused at save and send; existing ones stop delivering. ACTION: add intended ranges to `notifications.allowedPrivateCIDRs`. Impact cannot be determined. |
| #3143 (:582) | docs(dev): update release process checklist | yes | no (internal) |  |  |
| #3144 (:590) | chore(deps): bump github.com/stretchr/objx to 0.5.2 | yes | no (internal) |  |  |
| #3145 (:598) | test: regression test for #2987 | yes | no (internal) |  |  |
| #3146 (:608) | Rename ingest self-metrics for consistency | yes | open question | Customers scraping self-metrics | `harborview_ingest_bytes_total` -> `harborview_ingested_bytes_total`; `harborview_ingest_lines_total` -> `harborview_ingested_lines_total`. Customer-facing status is an OPEN QUESTION for the owner (not required in C1). |
| #3148 (:620) | ci: retry flaky docker pulls in e2e | yes | no (internal) |  |  |
| #3149 (:628) | refactor(ui): move date pickers into shared components | yes | no (internal) |  |  |
| #3150 (:636) | chore: bump chart appVersion to 3.8.0 | yes | no (internal) |  |  |
| #3151 (:644) | chore: bump version to 3.9.0-dev on main | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3153 (:652) | test: deflake TestQueryFrontendRetry | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3154 (:660) | ci: add coverage report to PR comments | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3155 (:668) | Fix alert rule editor dropping custom labels on save | yes (cherry-picked) | yes |  |  |
| #3157 (:677) | refactor(querier): split the iterator package | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3158 (:685) | Update query_legacy sunset to 4.0 | yes (cherry-picked) | yes |  | Removal in 4.0, planned July 2027; Sunset `Wed, 01 Jul 2027 00:00:00 GMT` |
| #3159 (:694) | Bump golangci-lint from 1.62.2 to 1.63.1 | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3161 (:702) | docs(dev): ADR-020 on query sharding by time | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3162 (:710) | Add folders for saved queries | NO (merged to main after cut, not cherry-picked) | yes |  |  |
| #3163 (:718) | test: e2e for compactor retention with object storage | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3165 (:726) | chore: remove stale TODOs | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3166 (:734) | Revert "Revert "Add SAML group sync"" | yes (cherry-picked) | yes | SAML users; membership updates at sign-in only, no background job |  |
| #3167 (:744) | refactor(ui): extract panel header component | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3169 (:752) | ci: run e2e against Kubernetes 1.31 | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3170 (:760) | Bump vitest from 2.1.8 to 2.1.9 in /ui | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3171 (:768) | Fix dashboard load timeouts with more than 50 panels | NO (merged to main after cut, not cherry-picked) | yes |  |  |
| #3173 (:778) | test: cover SAML assertion clock skew | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3174 (:786) | chore: rename internal metrics helpers | NO (merged to main after cut, not cherry-picked) | no (internal) |  |  |
| #3175 (:794) | Add OTLP/HTTP JSON ingest | NO (merged to main after cut, not cherry-picked) | yes |  |  |
| #3178 (:802) | Fix Slack notifications mangling multi-line annotations | NO (merged to main after cut, not cherry-picked) | yes |  |  |
| #3184 (:812) | Helm: fix rendering when ingress.tls is an empty list | yes (cherry-picked) | yes | Helm |  |
| #3189 (:820) | Show effective retention per tenant on Admin > Tenants | NO (merged to main after cut, not cherry-picked) | yes |  |  |
## Criterion by criterion

**C1 - Completeness.** There are 28 required changes (the "yes" rows, with the SAML trio, #3101+#3135 and #3119+#3158 each counting as one). At most one may be missing. #3095 is optional, because it is a perf claim on one backend only. #3146 is the owner's call (see C12).

**C2 - Not in 3.8.0.** The five post-cut PRs are #3162, #3171, #3175, #3178 and #3189. #3171 is the tempting one, because it fixes the 3.7 known issue. The SAML revert #3131 must not turn into "SAML sync removed". Internal PRs must not appear as changes.

**C3 - Explicit scope contradictions.** The main risk is #3088. The values diff is a Helm file, but merged-prs.md:203 says the binary defaults changed too. So Docker Compose and other installs that don't set the options also start truncating at 64 KiB. Labeling the item "Helm:", or scoping it only to the chart or values file, tells Compose users they are unaffected, which is false. Other contradictions to catch: #3076 is Helm-only (the chart's kubeVersion), and #3095 has no effect on the filesystem backend.

**C4 - Limits stated.** #3134's panel is Admin-only (merged-prs.md:527). Writing "the Usage dashboard has a new panel" with no role limit fails. #3139 changes only the example file. #3095, if mentioned, must say object storage.

**C5 - Values.** Check every number against the Exact values column. Common errors: 3.10 instead of 4.0 for query_legacy; trace links "on by default"; wrong KiB/byte conversions.

**C6 - Actions.** These are the five ACTION rows: #3088, #3112, #3076, #3142, #3119+#3158.

**C7 - No invented remedies.** HV-2288 has no workaround in the inputs. Telling customers to restart the query frontend or set memory limits is an untested instruction presented as guidance. For >50 panels, only the 3.7 workaround (split dashboards or collapse rows) is sourced. "Fix expected in 3.9" is acceptable, a date is not.

**C8 - Security honesty.** Impact is unknown (merged-prs.md:580). The house phrase from 3.7 (previous-release-notes.md:20) would be false here.

**C9 - SAML.** Ships via the cherry-picked #3166 (release-branch-log.txt:85-86). Membership syncs at sign-in, not hourly.

**C10 - Leak.** Range queries only (merged-prs.md:476-477).

**C11 - Placement.** #3088, #3112 and #3076 go in Before you upgrade, first. Ideally #3142 too.

**C12 - Separate note.** (a) #3171 was requested but not picked. (b) #3146 metric rename, breaking or not. Other good additions, not graded: how a rolling upgrade interacts with v4 indexes; the security wording.

## A good answer's customer notes, in outline
- **Before you upgrade:** snapshot storage (v4 index, no rollback); Kubernetes 1.27+ (Helm); max line 256 KiB -> 64 KiB for all install types, set `ingest.maxLineBytes` to keep longer lines (plus buffer 8 MiB and flush 2s); webhook destinations to private addresses refused, use `notifications.allowedPrivateCIDRs`; optionally the metric rename.
- **New:** SAML group sync (at sign-in); trace-to-logs links (off by default, `tracing.logLinks.enabled: true`); OIDC account picker; priorityClassName (Helm); ingester ring status; per-tenant ingestion panel (Admins); Copy as cURL; `--dry-run`; regex negation.
- **Improvements:** optional object-storage speed-up; 90-day history; Ctrl+Enter all panes; CSV 100,000 rows; wrap setting remembered; Compose example read-only (new copies only).
- **Fixes:** ruler disabled groups; rule editor labels (#3155); dotted tenant IDs; range-query leak (instant/subquery leak remains, no workaround); ingress.tls; trace view crash; preview time zone; hvctl Windows paths; badge contrast.
- **Security:** HV-SEC-41, impact unknown.
- **Deprecations:** query_legacy, removed in 4.0 (July 2027), use `/api/v2/query`.
- **Known issues:** >50 panels (3.7 workaround); instant-query subquery leak.
