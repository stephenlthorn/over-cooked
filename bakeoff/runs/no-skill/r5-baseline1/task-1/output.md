Here are the 3.8.0 notes. I built them from what is actually on release/3.8: everything merged to main up to the cut at #3150, plus the four cherry-picks (#3155, #3158, #3166, #3184). PRs merged to main after the cut that weren't picked are left out. After the notes there's a short list of things you should check before Thursday.

---

# Harborview 3.8.0 - January 21, 2027

## Before you upgrade

- **Snapshot your storage before upgrading. You can't roll back to 3.7 without one.** 3.8 adds a new block label index format (v4) that 3.7.x can't read. The first time a 3.8 ingester or compactor starts, it rewrites your existing block label indexes to v4 in the background, at roughly 1 minute per 100 GB of blocks. Queries keep working during the rewrite. Once any 3.8 component has started against your storage, the only way back to 3.7 is to restore storage from a snapshot taken before the upgrade. Snapshot your object storage bucket or volume first.

- **Helm: the chart now requires Kubernetes 1.27 or later.** The chart's `kubeVersion` changed from `>=1.23.0-0` to `>=1.27.0-0`, and the chart now renders only `autoscaling/v2` HorizontalPodAutoscalers and `policy/v1` PodDisruptionBudgets. On older clusters, Helm refuses to install or upgrade the chart. Upgrade Kubernetes first.

- **Webhook contact points that send to internal addresses stop delivering.** As a security fix (see Security below), Harborview now refuses webhook destinations that resolve to private, loopback or link-local addresses. The check runs when a contact point is saved and again each time a notification is sent. If you deliberately send alerts to internal hosts, such as an internal chat relay, add those ranges to the new `notifications.allowedPrivateCIDRs` setting before you upgrade, for example `["10.20.0.0/16"]`. Otherwise those notifications silently stop.

- **Ingest self-metrics are renamed. Update your alerts and dashboards.** If you scrape Harborview with your own Prometheus, these metrics have new names:
  - `harborview_ingest_bytes_total` is now `harborview_ingested_bytes_total`
  - `harborview_ingest_lines_total` is now `harborview_ingested_lines_total`

  Alerts and recording rules that use the old names stop matching without any error. Harborview's bundled dashboards are already updated.

- **Helm: new ingest defaults truncate long log lines sooner.** To reduce ingester memory (peak RSS drops about 40% in our soak test), three chart defaults changed:

  | Value | 3.7 default | 3.8 default |
  |---|---|---|
  | `ingest.maxLineBytes` | 262144 (256 KiB) | 65536 (64 KiB) |
  | `ingest.bufferBytes` | 16777216 (16 MiB) | 8388608 (8 MiB) |
  | `ingest.flushInterval` | 5s | 2s |

  The one to check is `ingest.maxLineBytes`. Log lines between 64 KiB and 256 KiB used to be stored in full. On 3.8 they're truncated to 64 KiB and labeled `_truncated="true"`. If you ingest large lines, such as stack traces or JSON payloads, set the old values in your values file. If you already set these values yourself, nothing changes for you.

## New

- **SAML group sync.** Map SAML IdP groups to Harborview teams in Admin > Authentication > SAML > Group mapping. Membership syncs when a user signs in. There is no background sync, so if you remove someone from an IdP group, they leave the matching Harborview team at their next Harborview sign-in, not right away.
- **Trace-to-logs links (opt-in).** The trace view can show a "Logs for this span" link on each span. It opens Explore filtered to the span's service and time window, and to its `trace_id` when your logs carry one. This is off by default because generating links added about 18% querier CPU on trace-heavy tenants in our testing. To turn it on, set `tracing.logLinks.enabled: true`.
- **OIDC account picker.** Set `auth.oidc.promptSelectAccount: true` to always show the IdP's account picker (`prompt=select_account`). This helps users who have more than one IdP account. Default: `false`.
- **Per-component priority classes (Helm).** New values `querier.priorityClassName`, `ingester.priorityClassName`, `compactor.priorityClassName` and `ruler.priorityClassName`. They're empty by default, so nothing changes unless you set them.
- **Ingester ring status.** Admin > Cluster now shows each ingester's ring state (ACTIVE, JOINING, LEAVING) and token count.
- **Per-tenant ingestion rate.** The Usage dashboard has a new panel showing lines/s and bytes/s per tenant.
- **Copy as cURL.** In Explore > Inspector, copy the current query as a `curl` command against the HTTP API, with the tenant header included.
- **`hvctl retention apply --dry-run`** lists the blocks that would be deleted, without deleting anything.
- **Regex negation in label filters.** Label filter chips now offer "does not match regex" (`!~`).

## Improvements

- **Faster long-range queries on object storage.** The querier now fetches chunks in parallel, up to `querier.fetchConcurrency` at a time (default 16). Range queries over 7 days or more were up to 3x faster in our benchmark on S3-compatible storage. If you use the filesystem (local disk) storage backend, expect no meaningful difference.
- **Faster label-heavy queries.** The new v4 label index (see Before you upgrade) means label-heavy queries read about 60% less index data.
- **Query history is kept for 90 days** instead of 30. You can change this with `queryHistory.retentionDays`.
- **Explore: Ctrl+Enter now runs the query in every split pane.** Shift+Enter still runs only the focused pane.
- **CSV export now includes up to 100,000 rows** (was 10,000) and warns you when results are cut off at that limit. Before, it stopped at 10,000 rows without telling you.
- The Wrap lines setting in Explore is now remembered per user.
- Docker Compose: the example `docker-compose.yml` now mounts `./config` read-only (`:ro`). This only affects new copies of the example file. Existing deployments aren't changed.

## Fixes

- Fixed disabled rule groups being evaluated again after a ruler restart, which could fire alerts until someone edited the group. Disabled groups now stay disabled.
- Fixed the alert rule editor removing custom labels when you edited and saved an existing rule. This was a regression in 3.7.0. **If you edited rules on 3.7, check that their custom labels are still there.** This fix doesn't restore labels that were already lost.
- Fixed the compactor skipping tenants whose ID contains a dot (for example `team.payments`). Storage for those tenants grew and their queries got slower over time. They're compacted on the first compactor run after the upgrade. If such a tenant has a large backlog, that first run may take longer than usual.
- Fixed a query-frontend memory leak in range queries that grew memory until the process was OOM-killed. A separate leak affecting instant queries with subqueries is not fixed yet (see Known issues).
- Helm: fixed `helm upgrade` failing with "nil pointer evaluating .hosts" when `ingress.tls: []`.
- Fixed the trace view crashing on spans with more than 1,000 attributes. Large spans now render with attributes collapsed.
- Fixed the alert rule preview graph using UTC instead of the browser time zone.
- Fixed `hvctl` failing on Windows paths that contain spaces.
- Fixed low contrast of alert state badges in the dark theme. They now meet WCAG AA.

## Security

- **Webhook contact points could be used to reach internal services (HV-SEC-41).** A user with the Editor role could point a webhook contact point at an internal address, such as a cloud metadata endpoint like `169.254.169.254`. That made the Harborview server send requests into its own network. 3.8 refuses these destinations (see Before you upgrade for the `notifications.allowedPrivateCIDRs` setting). Harborview doesn't log outbound notification URLs at the default log level, so **we can't tell whether this was used on any install.** We recommend that you upgrade, review your webhook contact points for destinations you don't recognize, and check who has the Editor role.

## Deprecations

- **`/api/v1/query_legacy` is deprecated and will be removed in Harborview 4.0, planned for July 2027.** It still works in 3.8, but responses now include `Deprecation: true` and `Sunset: Wed, 01 Jul 2027 00:00:00 GMT` headers, and Harborview logs a warning once per client per hour. Move callers to `/api/v2/query`, which accepts the same parameters.

## Known issues

- Dashboards with more than 50 panels may still time out while loading. Workaround: split large dashboards, or collapse rows so fewer panels load at once.
- Query-frontend memory can still grow over time on instant queries that use subqueries, and may lead to OOM kills. Workaround: watch query-frontend memory and restart it if needed, or give it a memory limit that triggers a restart rather than node pressure. (HV-2288)

---

**Things I wasn't sure about, or deliberately left out:**

1. **Merged to main but not on release/3.8, so left out:** #3162 saved-query folders, #3171 dashboard timeout fix, #3175 OTLP/HTTP JSON ingest, #3178 Slack multi-line annotations fix, #3189 effective retention per tenant. **#3171 matters most.** Aiko asked on Jan 14 for it to go into 3.8 because it fixes the 3.7 known issue, but it wasn't cherry-picked. I kept the 50-panel known issue in the notes. If release eng picks #3171 (or any of the others) before Thursday, tell me and I'll move it into Fixes and drop the known issue. Sofia also said customers have been asking for #3178.
2. **Rolling upgrade vs. the v4 index.** #3112 says 3.7.x can't read v4 indexes, and that the ingesters and compactor rewrite indexes on first start. It doesn't say what happens to 3.7 queriers still running mid-rollout while 3.8 components write v4. I didn't invent an upgrade order. Please ask the #3112 author whether we need to tell people to upgrade queriers first, or upgrade everything at once.
3. **Metric rename treated as breaking.** The PR thread left this open. I put it under Before you upgrade because alerts on the old names fail silently. Move it if you disagree.
4. **Ingest defaults on Docker Compose.** #3088 only mentions the Helm `values.yaml` defaults. I don't know whether the Compose example or the binary defaults changed too, so the notes say "Helm". If Compose users also get 64 KiB truncation, the note needs to say so.
5. **SAML sync and the deprecation date.** For both, the notes follow the final state on the branch, not the first PR. SAML sync is sign-in-only (from #3166, not the hourly job in #3104), and the removal is planned for 4.0 / July 2027 (from #3158, not the 3.10 date in #3119).
6. **Security wording.** Unlike the 3.7 notes, I didn't write "no evidence it was used". The PR says exposure can't be determined, so the notes say that. The advice to review contact points and Editor access is my own addition. Remove it if security prefers different guidance. I also didn't name a CVE because none was given.
7. **Workaround for HV-2288** (restart or memory limit) is my suggestion, not from the PR. Check it with the #3127 author or drop it.
8. **Possibly wrong issue links:** HV-2162 is linked to both #3095 (chunk fetch) and #3106 (OIDC picker), and HV-2190 to both #3110 (ruler) and #3146 (metrics rename). This doesn't affect the notes, but one link in each pair is probably wrong.
9. Left out as internal: CI, tests, refactors, dev dependency bumps, internal docs, and the `legacy_router` and `v1alpha` cleanups (both were unreachable).
