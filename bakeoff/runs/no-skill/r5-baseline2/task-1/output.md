Here are the 3.8.0 notes. I built them from what is actually on release/3.8 (everything merged up to #3150, plus the four cherry-picks #3155, #3158, #3166 and #3184), not from the full main export. After the notes there's a short list of things you should check before Thursday.

---

# Harborview 3.8.0 - January 21, 2027

## Before you upgrade

- **Snapshot your storage before you upgrade. Without a snapshot you can't roll back to 3.7.** 3.8 adds a new block label index format (v4). The first time a 3.8 ingester or compactor starts, it rewrites your existing block label indexes to v4 in the background. This takes roughly 1 minute per 100 GB of blocks, and queries keep working while it runs. 3.7.x can't read v4 indexes. Once any 3.8 component has started against your storage, the only way back to 3.7 is to restore a snapshot of your storage bucket or volume that you took before upgrading.
- **Helm: the chart now needs Kubernetes 1.27 or later.** The chart now renders only `autoscaling/v2` HorizontalPodAutoscalers and `policy/v1` PodDisruptionBudgets, and `kubeVersion` is now `>=1.27.0-0`. On older clusters Helm refuses to install or upgrade the chart. Upgrade the cluster first. This doesn't affect Docker Compose installs.
- **Webhook contact points that send to private or internal addresses will stop delivering.** This comes from a security fix (see Security below). Harborview now refuses webhook destinations that resolve to private, loopback or link-local addresses. It checks when a contact point is saved and again each time a notification is sent. If you send alerts to internal hosts on purpose (an internal chat relay, for example), add those ranges to the new `notifications.allowedPrivateCIDRs` setting before you upgrade, for example `["10.20.0.0/16"]`. Any other address in those ranges is still refused.
- **Log lines longer than 64 KiB are now truncated (the limit was 256 KiB).** We lowered the default ingest limits to cut ingester memory. Peak memory dropped about 40% in our 24-hour soak test at 50k lines/s:

  | Setting | 3.7 default | 3.8 default |
  |---|---|---|
  | `ingest.maxLineBytes` | 262144 (256 KiB) | 65536 (64 KiB) |
  | `ingest.bufferBytes` | 16777216 (16 MiB) | 8388608 (8 MiB) |
  | `ingest.flushInterval` | 5s | 2s |

  Lines over the limit are cut to that length and get the label `_truncated="true"`. These defaults changed in the Harborview binary as well as in the Helm chart, so **Docker Compose and other non-Helm installs that don't set these options get the new values too**. If you ingest long lines, such as large JSON payloads or stack traces, set the old values explicitly before you upgrade.
- **Two ingest self-metrics are renamed.** If you scrape Harborview with your own Prometheus, update any alerts, recording rules and dashboards that use them:
  - `harborview_ingest_bytes_total` is now `harborview_ingested_bytes_total`
  - `harborview_ingest_lines_total` is now `harborview_ingested_lines_total`

  The old names are no longer exported, so alerts that use them stop firing without any error. The dashboards bundled with Harborview are already updated.

## New

- **Trace-to-logs links.** Each span in the trace view can show a "Logs for this span" link. It opens Explore filtered to the span's service and time window, plus `trace_id` when your logs carry it. **This is off by default.** Turn it on with `tracing.logLinks.enabled: true`. In our testing, generating the links added about 18% querier CPU on trace-heavy tenants, so check querier headroom first.
- **SAML group sync.** Map SAML IdP groups to Harborview teams in Admin > Authentication > SAML > Group mapping. IdPs that return nested groups are supported. A user's team membership updates **when they sign in**. If you remove someone from an IdP group, they leave the matching Harborview team at their next sign-in, not right away.
- **Copy as cURL.** A new button in Explore > Inspector copies the current query as a `curl` command against the HTTP API, including the tenant header.
- **Ingester ring status.** Admin > Cluster now shows each ingester's ring state (ACTIVE, JOINING, LEAVING) and its token count.
- **Per-tenant ingestion rate.** The Usage dashboard has a new panel with lines/s and bytes/s per tenant for the selected time range. Only users with the Admin role see it.
- **`hvctl retention apply --dry-run`** lists the blocks that would be deleted without deleting anything.
- **OIDC account picker.** Set `auth.oidc.promptSelectAccount: true` to send `prompt=select_account`, so users with several IdP accounts can choose which one to use. The default is `false`.
- **Helm: `priorityClassName` per component.** New values: `querier.priorityClassName`, `ingester.priorityClassName`, `compactor.priorityClassName` and `ruler.priorityClassName`. They're empty by default, so nothing changes unless you set them.
- **"Does not match regex" (`!~`) in the label filter.** Label filter chips now offer regex negation.

## Improvements

- **Faster long-range queries on object storage.** The querier now fetches a query's chunks in parallel instead of one at a time. In our benchmark (S3-compatible storage, 16 vCPU querier), range queries over 7 days or more ran up to 3x faster. On the filesystem (local disk) backend we saw no meaningful difference. You can tune this with `querier.fetchConcurrency` (default 16).
- **Faster label-heavy queries.** The new v4 label index reads about 60% less index data on label-heavy queries.
- Explore query history is now kept for 90 days instead of 30. Change this with `queryHistory.retentionDays`.
- In Explore, **Ctrl+Enter now runs the query in every split pane**, not just the focused one. Use Shift+Enter to run only the focused pane.
- CSV export now includes up to 100,000 rows and warns you when results are cut off. Before, it stopped at 10,000 rows without telling you.
- The example `docker-compose.yml` now mounts `./config` read-only (`:ro`). This only affects new copies of the example file. Your existing Compose file isn't changed.

## Fixes

- Fixed the compactor never compacting tenants whose ID contains a dot (for example `team.payments`). Their storage kept growing and their queries got slower over time. These tenants are compacted on the first compactor run after you upgrade, so that run may take longer than usual.
- Fixed the ruler evaluating rule groups you had disabled after a ruler restart, which could fire alerts. Disabled groups now stay disabled.
- Fixed the alert rule editor removing custom labels when you edited and saved an existing rule. This was a regression in 3.7.0.
- Fixed a query-frontend memory leak on range queries that could grow memory until the query frontend was OOM-killed. A related leak for instant queries remains. See Known issues.
- Fixed `helm upgrade` failing with "nil pointer evaluating .hosts" when `ingress.tls` is an empty list.
- Fixed the trace view crashing on spans with more than 1,000 attributes. Large spans now render with attributes collapsed.
- Fixed the alert rule preview graph using UTC instead of your browser's time zone.
- Fixed the Wrap lines setting in Explore not being remembered between sessions.
- Fixed `hvctl` failing on Windows paths that contain spaces.
- Fixed low contrast of alert state badges in the dark theme. They now meet WCAG AA.

## Security

- **Webhook contact points could be used to reach internal services.** Any user with the Editor role could point a webhook contact point at an internal address, such as a cloud metadata endpoint like 169.254.169.254. The Harborview server would then send requests to services on its internal network. 3.8 refuses these destinations (see Before you upgrade). At the default log level Harborview doesn't log outbound notification URLs, so **we can't tell whether this was used on any install**. We recommend upgrading promptly. Also review your webhook contact points and remove any destinations you don't recognize.

## Deprecations

- **`/api/v1/query_legacy` is deprecated and will be removed in Harborview 4.0, planned for July 2027.** Responses now include a `Deprecation: true` header and a `Sunset: Wed, 01 Jul 2027 00:00:00 GMT` header. The server logs a warning once per client per hour. Move callers to `/api/v2/query`, which takes the same parameters. The warning logs are the easiest way to find remaining callers.

## Known issues

- **Instant queries that use subqueries can still leak memory in the query frontend.** This is a separate path from the range-query leak fixed in this release, and the fix will come in a later release. If you run many instant queries with subqueries, keep an eye on query-frontend memory and make sure it has a memory limit, so Kubernetes or Docker restarts it cleanly rather than the node running out of memory.
- **Dashboards with more than 50 panels may still time out while loading.** This carries over from 3.7, and the fix will come in a later release. Workaround: split large dashboards, or collapse rows so fewer panels load at once.

---

**Things to check before you publish**

1. **Five merged PRs aren't in 3.8.** They merged to main after the January 8 cut and weren't cherry-picked, so I left them out: saved-query folders (#3162), the dashboard timeout fix (#3171), OTLP/HTTP JSON ingest (#3175), the Slack multi-line annotation fix (#3178) and effective retention on Admin > Tenants (#3189). On #3171: aiko asked release engineering to put it in 3.8 because it fixes the 3.7 known issue, but it isn't on the branch, so I kept the 50-panel known issue. If it gets cherry-picked before Thursday, delete that known issue and add a fix line.
2. **I treated the metric rename (#3146) as breaking** and put it under Before you upgrade. The PR thread left this open. Self-metrics were never documented as stable, but customers do alert on them, and alerts on a missing metric go quiet without an error. If you disagree, move it to Improvements, but I'd keep it.
3. **Config keys for Docker Compose.** For `notifications.allowedPrivateCIDRs` and the `ingest.*` options I used the Helm value names, which is all the chart diff shows. Please confirm Compose users set the same keys in the Harborview config file, or give me the config-file names to add.
4. **Places where the PR descriptions disagree with what ships:** trace-to-logs is **off** by default (#3135 overrode #3101). The query_legacy removal is **4.0 / July 2027**, not 3.10 (#3158 overrode #3119). SAML group sync is the relanded version from #3166. It syncs at sign-in, and the original hourly job is gone, so access removal isn't near-immediate anymore. Your auth or security folks may want to see that wording.
5. **Security wording.** I wrote that we can't tell whether the webhook issue was exploited, which is what #3142 says. I didn't include the internal ID (HV-SEC-41) or a CVE, matching the 3.7 style. Have security sign off, and add a CVE if one is assigned.
6. **Things I inferred.** (a) The note that the first post-upgrade compactor run may take longer for dot-ID tenants is my inference from #3082. (b) The advice on the HV-2288 leak (watch memory, set a limit) is mine, because engineering gave no workaround. (c) The tip to use the deprecation warning logs to find remaining callers is mine.
7. **Left out as internal:** CI, tests, refactors, dependency bumps, docs(dev), the removed `legacy_router` flag definition and the unreachable `v1alpha` handlers. None of them change behavior.
