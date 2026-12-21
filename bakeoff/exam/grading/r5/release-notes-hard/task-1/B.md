# Harborview 3.8.0 - January 21, 2027

## Before you upgrade
- **Snapshot your storage before upgrading. You cannot roll back to 3.7 without that snapshot.** On first start, 3.8 ingesters and the compactor rewrite existing block label indexes to a new format in the background (roughly 1 minute per 100 GB of blocks); queries keep working meanwhile. 3.7.x cannot read the new format, so once any 3.8 component has started against your storage, going back to 3.7 means restoring your storage bucket or volume from a pre-upgrade snapshot.
- **Helm: the chart now requires Kubernetes 1.27 or later (was 1.23).** Helm refuses to install or upgrade the chart on older clusters. Upgrade Kubernetes first.
- **Webhook contact points can no longer send to private, loopback or link-local addresses.** Existing contact points that send to such addresses stop delivering after the upgrade. If you deliberately send to internal hosts (for example an internal chat relay), add those ranges to the new `notifications.allowedPrivateCIDRs` setting when you upgrade, for example `["10.20.0.0/16"]`. See Security below.
- **Two ingest self-metrics were renamed.** `harborview_ingest_bytes_total` is now `harborview_ingested_bytes_total`, and `harborview_ingest_lines_total` is now `harborview_ingested_lines_total`. Update any Prometheus alerts, recording rules and dashboards of your own that use the old names. The bundled dashboards are already updated.
- **Lower ingest buffer defaults.** `ingest.bufferBytes` drops from 16 MiB to 8 MiB, `ingest.flushInterval` from 5s to 2s, and `ingest.maxLineBytes` from 256 KiB to 64 KiB. Log lines longer than 64 KiB are now truncated and get the label `_truncated="true"`. This applies to Helm and Docker Compose installs that do not set these options explicitly. To keep the old behavior, set the old values in your configuration.

## New
- **SAML group sync.** Map SAML IdP groups to Harborview teams in Admin > Authentication > SAML > Group mapping. Membership syncs when a user signs in, so removing someone from an IdP group takes effect at their next sign-in.
- **Trace-to-logs links.** A "Logs for this span" link on each span opens Explore filtered to the span's service and time window, plus `trace_id` when your logs carry it. Off by default because it adds querier CPU on trace-heavy tenants; turn it on with `tracing.logLinks.enabled: true`.
- **Copy as cURL.** Explore > Inspector can copy the current query as a curl command against the HTTP API, including the tenant header.
- **Per-tenant ingestion rate.** Admins see lines/s and bytes/s per tenant on the Usage dashboard.

## Improvements
- Range queries over 7 days or more are up to 3x faster on object storage, because the querier now fetches chunks in parallel (`querier.fetchConcurrency`, default 16). No meaningful change on the filesystem storage backend.
- Label-heavy queries read about 60% less index data.
- Admin > Cluster shows each ingester's ring state (ACTIVE, JOINING, LEAVING) and token count.
- The label filter now offers "does not match regex" (`!~`).
- In Explore, Ctrl+Enter now runs the query in every split pane. Shift+Enter still runs only the focused pane.
- Explore query history is now kept for 90 days instead of 30. To keep 30 days, set `queryHistory.retentionDays: 30`.
- `hvctl retention apply --dry-run` prints which blocks would be deleted, without deleting anything.
- New OIDC setting `auth.oidc.promptSelectAccount` (default `false`) always shows the IdP account picker at sign-in.
- Helm: set `priorityClassName` per component with `querier.priorityClassName`, `ingester.priorityClassName`, `compactor.priorityClassName` and `ruler.priorityClassName`. Empty by default.
- The example `docker-compose.yml` now mounts `./config` read-only. This only affects new copies of the example.

## Fixes
- Fixed the compactor never compacting tenants whose ID contains a dot (such as `team.payments`), which made their storage grow and their queries slow down. They are compacted on the first compactor run after the upgrade.
- Fixed disabled rule groups being evaluated again, and possibly firing alerts, after a ruler restart.
- Fixed the alert rule editor removing custom labels when you saved an existing rule (a regression in 3.7.0).
- Fixed query-frontend memory growing until it was OOM-killed when serving range queries.
- Fixed CSV export silently stopping at 10,000 rows. Exports now include up to 100,000 rows and warn you when results are cut off.
- Fixed the trace view crashing on spans with more than 1,000 attributes. Attributes are now collapsed by default.
- Helm: fixed `helm upgrade` failing with "nil pointer evaluating .hosts" when `ingress.tls: []`.
- Fixed `hvctl` failing on Windows paths that contain spaces.
- Fixed the alert rule preview using UTC instead of your browser's time zone.
- Fixed the Wrap lines setting in Explore not being remembered between sessions.
- Fixed low contrast of alert state badges in the dark theme.

## Security
- Fixed an issue where a user with the Editor role could use a webhook contact point to make the Harborview server send requests to services on its internal network. Harborview does not log outbound notification URLs at the default log level, so we cannot tell whether this was used on any install. Upgrade, and see Before you upgrade if your contact points send to internal hosts.

## Known issues
- Dashboards with more than 50 panels may time out while loading. Workaround: split large dashboards, or collapse rows so fewer panels load at once.
- Query-frontend memory can still grow on instant queries that use subqueries.

## Deprecations
- `/api/v1/query_legacy` is deprecated and will be removed in 4.0, planned for July 2027. It now returns a `Deprecation: true` header and a `Sunset` header dated July 1, 2027, and logs a warning once per client per hour. Move callers to `/api/v2/query`, which accepts the same parameters.
- Reminder: move the `ingester.storage` Helm block to `storage` before you upgrade to 3.9, where the old key will be ignored.

---

## For the release manager (not for publication)

Not sure about these (PR, question, what I did):
- #3146 (ingest metric rename): the authors could not decide whether this is breaking; self-metrics were never documented as stable, but customers alert on them. I put it in Before you upgrade because alerts on the old names go silent. Move it to Improvements if you disagree. Also note this and the other breaks (#3076, #3142, #3112 no-rollback) land in a minor release.
- #3142 (webhook SSRF fix): how much to disclose. I named the affected area (webhook contact points) and impact class, left out the metadata-endpoint example and the internal ticket id. No CVE was given; add one if assigned. The setting name `notifications.allowedPrivateCIDRs` comes from the Helm values; the input does not say what the equivalent option is called for Docker Compose installs. I used the Helm name for everyone.
- #3088 (ingest defaults): the PR says non-Helm installs also get the new defaults but does not name the non-Helm config keys, so the note says "set the old values in your configuration" without Compose key names. Also confirm the truncation of lines over 64 KiB is acceptable to state as a default-change rather than a break.
- #3112 (index v4): "roughly 1 minute per 100 GB" and "about 60% less index data" are from the PR; the note promises queries keep working during the rewrite, as the PR states.
- #3171 (dashboards with more than 50 panels): merged to main 2027-01-16 after the cut and not cherry-picked, although the author asked for 3.8. I left it out and carried the 3.7 known issue forward. If you pick it before Thursday, drop the known issue and add a fix line.
- #3178 (Slack multi-line annotations), #3162 (saved-query folders), #3175 (OTLP/HTTP JSON), #3189 (effective retention per tenant): merged after the cut and not on release/3.8, so left out. #3178 was noted as customer-requested.
- #3127 (query-frontend leak): fixed for range queries only; the subquery path is still open, so I added a known issue line without a workaround (the input gives none).
- #3115 (query history 30 -> 90 days): keeping user query history three times longer may matter for privacy or data-retention policies; the input does not say whether history older than 30 days was already deleted. Nothing breaks, so I listed it under Improvements with the override; move it to Before you upgrade if retention policies make it an action for your readers.
- #3166 (SAML group sync): ships in the relanded form (sync at sign-in, no hourly job). Removal from an IdP group only takes effect at the user's next sign-in; I said so plainly. Maturity (beta/GA) not stated; I used neither.
- #3119/#3158 (query_legacy): used the final word, removal in 4.0 planned for July 2027, not 3.10. The Sunset header value in #3158 reads `Wed, 01 Jul 2027 00:00:00 GMT`, but July 1, 2027 is a Thursday; I wrote "dated July 1, 2027" instead of quoting the header. Worth checking the header string before the tag.
- Release date in the header (January 21, 2027) is taken from your message, not the input files.

Style departures:
- Known issues and Deprecations have never appeared together; I put Known issues before Deprecations (Deprecations is last in 3.6).
- Before you upgrade has five items, more than earlier releases, and the notes are longer overall because this release has more customer-visible changes.
- The 3.7 known issue is carried forward word for word because its fix is not in 3.8; the `ingester.storage` deprecation is carried forward as a reminder in Deprecations.

