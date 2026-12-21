## Part 1 - Release notes (customer-facing, ready to publish)

# Harborview 3.8.0 - January 21, 2027

## Before you upgrade
- **Snapshot your storage before upgrading. You cannot roll back to 3.7 without it.** 3.8 introduces a new block label index format (v4). On first start, each ingester and the compactor rewrite existing block label indexes to v4 in the background (roughly 1 minute per 100 GB of blocks); queries keep working during the rewrite. 3.7.x cannot read v4 indexes, so once any 3.8 component has started against your storage, rolling back to 3.7 requires restoring storage from a snapshot taken before the upgrade. Take a snapshot of your storage bucket or volume before you upgrade.
- **Helm: the chart now requires Kubernetes 1.27 or later.** The chart always renders `autoscaling/v2` HorizontalPodAutoscalers and `policy/v1` PodDisruptionBudgets; the `autoscaling/v2beta2` and `policy/v1beta1` templates are removed. Helm will refuse to install or upgrade the chart on clusters older than 1.27. Upgrade Kubernetes before upgrading Harborview.
- **Security: webhook contact points can no longer send to private or internal addresses.** We fixed an issue where a user with the Editor role could use a webhook contact point to make the Harborview server send requests to services on its internal network. Webhook destinations that resolve to private, loopback or link-local addresses are now refused when the contact point is saved and again at send time. Existing contact points that send to such addresses will stop delivering after the upgrade. If you deliberately send notifications to internal hosts (for example an internal chat relay), list those ranges in the new `notifications.allowedPrivateCIDRs` setting (for example `["10.20.0.0/16"]`) before upgrading. Harborview does not log outbound notification URLs at the default log level, so we cannot tell whether this issue was used on any install. We recommend upgrading.
- **Ingest defaults changed, including a lower maximum log line size.** Lines longer than 64 KiB (previously 256 KiB) are now truncated to 64 KiB and get the label `_truncated="true"`. The per-tenant ingest buffer is now 8 MiB (was 16 MiB) and a partially filled buffer flushes after 2s (was 5s). This lowers peak ingester memory by about 40% in our 24-hour soak test at 50k lines/s. The new defaults apply to Helm and to Docker Compose and other installs that don't set these options explicitly. To keep the old behavior, set `ingest.maxLineBytes: 262144`, `ingest.bufferBytes: 16777216` and `ingest.flushInterval: 5s`.
- **Ingest self-metrics renamed.** `harborview_ingest_bytes_total` is now `harborview_ingested_bytes_total` and `harborview_ingest_lines_total` is now `harborview_ingested_lines_total`, matching the `harborview_queried_*` metrics. If you scrape these with your own Prometheus, update any alerts, recording rules and dashboards that use the old names. The bundled dashboards are already updated.
- **Explore query history is now kept for 90 days (was 30).** To keep the previous retention, set `queryHistory.retentionDays: 30`.

## New
- **SAML group sync.** Map SAML IdP groups to Harborview teams in Admin > Authentication > SAML > Group mapping. Team membership is updated when a user signs in, so removing someone from an IdP group takes effect at their next sign-in.
- **Trace-to-logs links (opt-in).** Each span in the trace view can show a "Logs for this span" link that opens Explore filtered to the span's service and time window, plus `trace_id` when your logs carry it. Off by default because generating links adds querier CPU on trace-heavy tenants; enable it with `tracing.logLinks.enabled: true`.
- **Copy as cURL.** Explore > Inspector has a new button that copies the current query as a curl command against the HTTP API, including the tenant header.
- **Ingester ring status.** Admin > Cluster now shows each ingester's ring state (ACTIVE, JOINING, LEAVING) and token count.
- **Per-tenant ingestion rate panel.** Admins see lines/s and bytes/s per tenant for the selected time range on the Usage dashboard. Other roles see the Usage dashboard unchanged.
- **Regex negation in label filters.** Label filter chips now offer "does not match regex" (`!~`).
- **`hvctl retention apply --dry-run`** prints which blocks would be deleted, without deleting anything.
- **OIDC account picker.** New setting `auth.oidc.promptSelectAccount` (default `false`). When `true`, Harborview sends `prompt=select_account` so users with several IdP accounts can choose one.
- **Helm: `priorityClassName` per component.** New values `querier.priorityClassName`, `ingester.priorityClassName`, `compactor.priorityClassName` and `ruler.priorityClassName`. Empty by default, so nothing changes unless you set them.

## Improvements
- Range queries over 7 days or more are up to 3x faster with object storage backends, because the querier now fetches chunks in parallel (up to `querier.fetchConcurrency`, default 16). Installs using the filesystem storage backend will see no meaningful difference.
- Label-heavy queries read about 60% less index data, thanks to the new index format described in Before you upgrade.
- In Explore, Ctrl+Enter now runs the query in every split pane. Shift+Enter still runs only the focused pane.
- CSV export now includes up to 100,000 rows (was 10,000) and shows a warning when results are cut off at that limit.
- The example `docker-compose.yml` now mounts `./config` read-only. This only affects new copies of the example file.

## Fixes
- Fixed disabled alert rule groups being evaluated again after a ruler restart, which could fire alerts until someone edited the group. Disabled groups now stay disabled.
- Fixed the compactor never compacting tenants whose ID contains a dot (for example `team.payments`), which made their storage grow and their queries slower over time. These tenants are compacted on the next compactor run after you upgrade.
- Fixed query-frontend memory growing until it was OOM-killed when serving range queries. Instant queries that use subqueries can still cause memory growth; see Known issues.
- Fixed the alert rule editor removing custom labels when you edited and saved an existing rule (a regression in 3.7.0).
- Fixed `helm upgrade` failing with "nil pointer evaluating .hosts" when `ingress.tls: []`.
- Fixed the trace view crashing on spans with more than 1,000 attributes. Large spans now render with attributes collapsed.
- Fixed the alert rule preview graph using UTC instead of the time zone used by the rest of the UI.
- Fixed the Wrap lines setting in Explore not being remembered between sessions.
- Fixed `hvctl` failing on Windows paths that contain spaces.
- Fixed low contrast of alert state badges in the dark theme. Badges now meet WCAG AA contrast.

## Deprecations
- **`/api/v1/query_legacy` is deprecated and will be removed in Harborview 4.0 (planned for July 2027).** Move to `/api/v2/query`, which accepts the same parameters. Responses from the old endpoint now include a `Deprecation: true` header and a `Sunset` header, and Harborview logs a warning once per client per hour.

## Known issues
- Dashboards with more than 50 panels may still time out while loading. Workaround: split large dashboards, or collapse rows so fewer panels load at once.
- Instant queries that use subqueries can cause query-frontend memory to grow over time.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **Security wording for the webhook fix (#3142)** - Draft says what an Editor could do (send requests to the internal network) but leaves out the metadata-endpoint example, internal ticket ID HV-SEC-41, and the save/send-time mechanics beyond what admins need. It is honest that we can't tell whether it was used (3.7 notes said "no evidence it was used"; here we genuinely don't know). "We recommend upgrading" is my addition, consistent with a security fix - confirm with security, and confirm there is no embargo or CVE to cite.
- **Metric rename (#3146) treated as breaking** - Author and reviewer were unsure; customers alert on these metrics and the PR gives no alias for the old names. I put it in Before you upgrade. If the old names are still emitted, soften it.
- **#3171 (dashboard >50 panels timeout) is NOT in 3.8** - merged to main on 2027-01-16 after the cut and never cherry-picked, even though the author asked for it and it is the 3.7 known issue. Draft carries the known issue forward. If release eng picks it before Thursday, replace the known issue with a fix line.
- **Other customer-visible PRs merged after the cut and not picked:** #3162 (saved-query folders), #3175 (OTLP/HTTP JSON ingest), #3178 (Slack multi-line annotations; reviewer says customers asked for it), #3189 (effective retention on Admin > Tenants). Left out. Confirm none were meant to be picked.
- **Max line size 256 KiB -> 64 KiB (#3088)** - this silently truncates long lines that used to be kept. The PR frames it as a memory tuning change; I put it first within the ingest entry. Worth confirming product is happy shipping that default.
- **Rollback / snapshot (#3112)** - I state only what the PR says. I did not say whether data ingested after the upgrade is lost when restoring a pre-upgrade snapshot; consider adding guidance if you have it.
- **Query history 90 days (#3115)** - put in Before you upgrade as a changed retention default (query text may carry sensitive data for some customers). Move to Improvements if you see it as purely a benefit. The setting name is from the Helm values; I don't know the Docker Compose equivalent.
- **Trace-to-logs links (#3101 + #3135)** - shipped as opt-in only. #3101's description still says "enabled by default"; the chart diff confirms `false`. I left out the 18% CPU figure from the PR comment and kept a qualitative warning. Compose/non-Helm way to enable is not stated.
- **Ctrl+Enter change (#3124)** - changes a habit, so arguably breaking; I kept it in Improvements with the Shift+Enter fallback. Move up if you prefer.
- **Query-frontend leak (#3127)** - only partially fixed (range queries). Draft says so and adds a known issue for instant queries with subqueries (HV-2288 not named).

### Left out on purpose
- #3104, #3131, #3166 - SAML group sync added, reverted, re-landed; described once in its final state (sign-in sync, no hourly job). Never shipped in an earlier release, so not described as a change from the hourly behavior.
- #3119 + #3158 - one deprecation entry using the 4.0 / July 2027 date from #3158 (picked); the "3.10" wording in #3119 is superseded.
- #3135 - folded into the trace-to-logs entry.
- #3150 - chart/app version bump.
- #3074, #3123 - removal of dead code / unused flag definition; no behavior change.
- #3121 - govulncheck in CI; does not change the product.
- #3060, #3068, #3081, #3083, #3097, #3109, #3111, #3130, #3144 - dev/test dependency bumps.
- #3062, #3072, #3085, #3107, #3133, #3148 - CI.
- #3064, #3077, #3090, #3102, #3114, #3125, #3138, #3145 - tests.
- #3066, #3079, #3092, #3105, #3116, #3128, #3140, #3149 - refactors, no behavior change.
- #3070, #3094, #3118, #3143 - internal docs; #3087, #3099, #3136 - chores.
- Merged to main after the 2027-01-08 cut and not on release/3.8 (internal anyway): #3151, #3153, #3154, #3157, #3159, #3161, #3163, #3165, #3167, #3169, #3170, #3173, #3174.

### Assumptions and gaps
- Shipped scope taken from release-branch-log.txt (everything up to #3150 plus picks #3155, #3158, #3166, #3184), not from the main-branch export. Chart diff matches this.
- Date set to January 21, 2027 from your message.
- Moved Security ahead of New/Improvements (house style had it after Fixes) and, since the only security fix also needs admin action, it lives as one entry in Before you upgrade rather than a separate Security section.
- Kept a Known issues section (as in 3.7) for the two remaining issues.
- No PR numbers, ticket IDs or people named, matching previous notes.
- #3184 (ingress.tls fix) and #3110/#3082 assumed present in 3.7; none are flagged as regressions from this cycle.
