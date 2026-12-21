# Release notes request: Tidewell 5.8.0

**Product:** Tidewell (managed data pipeline / ETL service, plus Tidewell Private Cloud for self-hosted customers and the `tw` CLI)
**Release:** 5.8.0
**Previous release:** 5.7.0 (patch releases 5.7.1 and 5.7.2 went out since; notes below)
**Release branch:** `release/5.8`, cut from `main` on 2026-11-12
**SaaS rollout:** 2026-11-17. Private Cloud tarballs available the same day.
**Audience:** Pipeline owners and workspace admins (SaaS), platform admins (Private Cloud)
**Source of PR list:** all PRs merged since the 5.7.0 cut (2026-10-08), exported from GitHub, newest PRs last. Base branch shown per PR.

---

## Previous release notes (for style)

# Tidewell 5.7: what's new

The short version: Tidewell now merges incrementally without rewriting your whole table, run history is easier to search, and you can send alerts to Slack.

### Read this first

- **Python custom transforms**: the runtime moved from 3.8 to 3.9. Transforms that relied on 3.8-only behavior of `dict` ordering in `json.dumps(sort_keys=...)` helpers should be re-tested. Nothing else is required.

### New

- **Incremental Merge v2**: merges now touch only changed partitions. Enable it per pipeline under *Destination > Merge mode*. Pipelines on large tables typically finish 2 to 6 times faster.
- **Slack alerts**: connect a workspace under *Settings > Integrations* and pick a channel for pipeline alerts.
- **Run history search**: search by run ID, pipeline name, or error text.
- **Google Sheets source**: read tabs as tables, with header detection.

### Better

- **Dashboard**: the pipelines list loads in about half the time for workspaces with more than 500 pipelines.
- **CLI**: `tw login` now supports device codes, so you can sign in from remote shells.

### Fixed

- **MySQL source**: fixed a crash when a table had a `GENERATED ALWAYS` column of type `JSON`.
- **Scheduler**: fixed a rare double-trigger when a pipeline was edited at the exact minute it was due.

*Upgrading Private Cloud? Run `twctl upgrade --check` first. Full upgrade guide: docs.tidewell.example/upgrade.*

---

### Tidewell 5.7.1 (2026-10-21, patch)

- **Fixed**: Run history search returned no results for run IDs containing uppercase letters.

### Tidewell 5.7.2 (2026-11-03, patch)

- **Fixed**: Duplicate rows could be written when a load was retried after a partial failure (#4398).
- **Fixed**: Slack alert test button showed success when the Slack token was revoked.

---

## Merged pull requests

### #4401 Retry 429 responses with exponential backoff and jitter
Labels: `feature`, `connectors`
Base: `main` | Merged: 2026-10-09 | Author: @mkessler
REST and webhook-poll sources now retry HTTP 429 using exponential backoff with full jitter (base 2s, cap 120s) and honor `Retry-After`. Previously we waited a flat 30 seconds, up to 5 times.

### #4404 Per-pipeline Slack channel for alerts and run summaries
Labels: `feature`, `notifications`
Base: `main` | Merged: 2026-10-10 | Author: @ojimenez
Adds a "Slack channel" override on each pipeline. When set, both failure alerts and the optional daily run summary go to that channel instead of the workspace default.

### #4407 Bulk actions on the pipelines list (pause, resume, delete)
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-10-10 | Author: @tbrandt
Select multiple pipelines with the new checkboxes and pause, resume, or delete them in one action. Delete asks for confirmation and takes the pipelines to Trash for 14 days.

### #4412 Snowflake destination: support key-pair authentication
Labels: `feature`, `connectors`
Base: `main` | Merged: 2026-10-12 | Author: @priya-n
You can now authenticate to Snowflake with an RSA key pair (optionally with a passphrase) instead of a password. Existing password-based destinations are untouched.
Linked issue #3720 (customer request: "our security team has banned password auth for service users").

### #4418 Scheduler: evaluate cron schedules in the pipeline's timezone
Labels: `bug`, `scheduler`
Base: `main` | Merged: 2026-10-13 | Author: @dwilcox
Each pipeline has had a `timezone` setting since 5.2, but cron schedules were always evaluated in UTC, so the setting only affected display. This PR makes the scheduler honor it. DST transitions follow standard cron semantics (a 02:30 job on spring-forward day runs at 03:00).
Linked issue #3611: "Pipeline set to America/Chicago runs at the wrong hour".

### #4419 Temporarily remove per-pipeline Slack channel override
Labels: `hotfix`, `notifications`
Base: `main` | Merged: 2026-10-14 | Author: @ojimenez
Run summaries were being posted to channels the bot had not been invited to, causing noisy errors. Pulling the override UI and the routing code until this is reworked.

### #4421 Tune REST source defaults
Labels: `chore`, `connectors`
Base: `main` | Merged: 2026-10-14 | Author: @mkessler
Raises the default `page_size` for the generic REST source from 100 to 500 and default `batch_size` from 1000 to 5000 to cut request count. Existing pipelines that have not set these explicitly pick up the new values. Both can still be set per pipeline.
Comment (@mkessler): memory per worker goes up about 4x for wide rows; fine for our default worker size.

### #4424 Schema drift alerts
Labels: `feature`, `monitoring`
Base: `main` | Merged: 2026-10-15 | Author: @dwilcox
Detects when a source adds, drops, or retypes columns and raises an alert. Controlled by workspace flag `schema_drift_alerts` (default: off). Planned to turn on for everyone in 5.9 once the thresholds are tuned.

### #4427 Set incremental_merge_v2 default to off
Labels: `config`
Base: `main` | Merged: 2026-10-16 | Author: @priya-n
Flips the `incremental_merge_v2` workspace default to `false` and migrates pipelines currently opted into v2 back to the classic merge at their next run. Tracking #4388 (rows duplicated when a partition key is updated).
Comment (@priya-n, 10-16): re-enabling is planned for 5.9 after the fix lands, but not committed.

### #4430 Postgres source: add `ssl_mode` setting
Labels: `feature`, `connectors`, `security`
Base: `main` | Merged: 2026-10-17 | Author: @sgupta
Adds an `ssl_mode` field (`disable`, `require`, `verify-ca`, `verify-full`) to the Postgres source so you can enforce certificate verification. The default is `require`; previously the driver used libpq's `prefer`, which silently fell back to plaintext.

### #4433 Fix flaky test_retry_backoff
Labels: `tests`
Base: `main` | Merged: 2026-10-17 | Author: @mkessler
Seeds the jitter RNG in the test.

### #4436 Run history: filter by status
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-10-19 | Author: @tbrandt
Adds a status filter (Succeeded, Failed, Running, Cancelled) to the run history page.

### #4439 Fix run history status filter dropdown not closing
Labels: `bug`, `dashboard`
Base: `main` | Merged: 2026-10-20 | Author: @tbrandt
The dropdown from #4436 stayed open after selecting an option.

### #4441 Upgrade requests to 2.32.4
Labels: `dependencies`, `security`
Base: `main` | Merged: 2026-10-20 | Author: @sgupta
Fixes CVE-2026-31877. In the vulnerable versions, when an HTTP redirect crossed to a different host, an `Authorization` header could be forwarded along. This affects our generic REST source and custom HTTP connectors, which follow redirects by default.

### #4444 Remove legacy_cursor option from REST source
Labels: `cleanup`, `connectors`
Base: `main` | Merged: 2026-10-21 | Author: @mkessler
Deletes the `legacy_cursor` config option and its code path. It was deprecated in 5.5 (the UI showed a warning banner and the docs said "removal in a future release"). Pipelines that still have `legacy_cursor: true` will now fail validation on save and at run time with `CONFIG_UNKNOWN_OPTION`. The replacement is `cursor.mode: offset`.

### #4447 Python 3.9: deprecation warning for custom transforms
Labels: `deprecation`
Base: `main` | Merged: 2026-10-22 | Author: @dwilcox
Python 3.9 reaches end of life. Custom transforms still run on 3.9, but the editor and run logs now show a warning. Support for 3.9 is planned for removal in 5.10. 3.11 is available now as a runtime choice (added in 5.6).

### #4450 Rename RunContext API v1 to v2
Labels: `breaking-change`, `internal`
Base: `main` | Merged: 2026-10-22 | Author: @tbrandt
Renames the gRPC service between the scheduler and the worker fleet. Both are deployed together; no external callers.

### #4453 Faster CSV parser
Labels: `perf`
Base: `main` | Merged: 2026-10-23 | Author: @priya-n
Replaces the pure-Python CSV reader with a Rust-based one. About 3x faster on large files. One difference noted in the PR: rows containing NUL bytes (`\x00`) used to have them silently stripped; the new parser rejects the row and, with the default `on_bad_row: fail`, fails the run.

### #4459 Iceberg destination (initial)
Labels: `feature`, `connectors`
Base: `feature/iceberg-sink` | Merged: 2026-10-24 | Author: @sgupta
Initial Iceberg writer on the long-running feature branch. Not yet merged to `main`.

### #4465 Fix duplicate rows on retry after partial load
Labels: `bug`
Base: `main` | Merged: 2026-10-27 | Author: @priya-n
Forward-port of the fix shipped in 5.7.2 (#4398) so `main` has it too. Same change, no new behavior.

### #4468 Fix pipeline failure on column names containing a dot
Labels: `bug`, `connectors`
Base: `main` | Merged: 2026-10-27 | Author: @dwilcox
Columns like `user.id` were being interpreted as nested paths in the BigQuery and Snowflake destinations. They are now quoted correctly.
Linked issue #3987 (customer: "load fails with 'column user not found'").

### #4471 Improve load error messages
Labels: `ux`
Base: `main` | Merged: 2026-10-28 | Author: @tbrandt
Error messages in run history now say what went wrong and what to try. To support this the machine-readable code in alert webhooks and the `error.code` field of `GET /v2/runs/{id}` is split: `LOAD_FAILED` becomes `LOAD_ERR_PARTIAL`, `LOAD_ERR_SCHEMA`, or `LOAD_ERR_TARGET` depending on cause. `LOAD_FAILED` is no longer emitted.

### #4474 Add `workspace:audit` permission to the Admin role
Labels: `feature`, `rbac`
Base: `main` | Merged: 2026-10-29 | Author: @ojimenez
Admins can view the workspace audit log under *Settings > Audit*. Audit logging is part of the Enterprise plan; the page is hidden on other plans.

### #4477 Run history: add `run_source` column
Labels: `database`
Base: `main` | Merged: 2026-10-30 | Author: @sgupta
Adds `run_source` (scheduled / manual / api) to `run_history`. The SaaS migration runs online with no impact. On Private Cloud, `twctl upgrade` runs the migration inline; measured at about 1 minute per 10 million rows with writes blocked on that table. Tables over ~200M rows should be migrated in a maintenance window.

### #4480 Webhook sources: HMAC signature verification
Labels: `feature`, `security`
Base: `main` | Merged: 2026-10-30 | Author: @sgupta
Description: Webhook sources now verify an HMAC-SHA256 signature on every request and reject unsigned ones.
Comment (@sgupta, 11-04): UPDATE. We changed the approach after review. Verification is now opt-in per source (set a signing secret to turn it on); sources with no secret behave exactly as before. The PR description above is out of date.

### #4483 Enable Run Timeline for all workspaces
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-11-02 | Author: @tbrandt
Flips `run_timeline_v2` to default-on. Each run page now shows a step-by-step timeline with per-step durations and row counts. Users can switch back to the classic view with a toggle.

### #4486 API: lower default token rate limit
Labels: `chore`, `api`
Base: `main` | Merged: 2026-11-02 | Author: @dwilcox
Default per-token limit goes from 1200 to 600 requests per minute to protect shared infrastructure. Workspaces on Enterprise can request a higher limit. 429 responses already include `Retry-After`.

### #4489 Bump pytest from 8.3.3 to 8.3.4
Labels: `dependencies`
Base: `main` | Merged: 2026-11-03 | Author: dependabot

### #4492 Fix SSO login loop for Okta users whose email contains `+`
Labels: `bug`, `auth`
Base: `main` | Merged: 2026-11-03 | Author: @ojimenez
The `+` was being decoded as a space in the callback, so the session never matched. Linked issue #4102 (customer, 3 reports).

### #4495 API: `region` filter on `GET /v2/pipelines`
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-04 | Author: @mkessler
Adds an optional `region` query parameter.

### #4498 Restore previous retry behavior for 429 responses
Labels: `connectors`
Base: `main` | Merged: 2026-11-04 | Author: @mkessler
Backoff with jitter (#4401) caused a few APIs with strict per-minute quotas to be hit harder. Going back to the flat 30 second wait, up to 5 attempts, and ignoring `Retry-After` as before.

### #4501 Per-pipeline Slack channels: alerts only
Labels: `feature`, `notifications`
Base: `main` | Merged: 2026-11-05 | Author: @ojimenez
Re-lands #4404 in a narrower form. The per-pipeline channel override applies to failure alerts only. Daily run summaries always go to the workspace default channel. The UI now warns if the bot is not a member of the chosen channel.

### #4504 Pipelines list: remove bulk delete
Labels: `dashboard`
Base: `main` | Merged: 2026-11-05 | Author: @tbrandt
Support saw two accidental mass deletions. Removes the Delete option from the bulk action bar. Bulk pause and resume (#4407) stay as they were.

### #4507 Azure Blob Storage source
Labels: `feature`, `connectors`
Base: `main` | Merged: 2026-11-06 | Author: @priya-n
Reads CSV, JSON Lines, and Parquet from Azure Blob containers using a connection string or SAS token. Azure Government regions are not supported yet.

### #4513 Update ingress TLS policy
Labels: `infra`
Base: `main` | Merged: 2026-11-07 | Author: @sgupta
Sets the minimum TLS version on `ingest.tidewell.example` (the HTTPS ingest endpoint used by webhook senders and the `tw push` command) to 1.2. Rolled out by config, not tied to the deploy: takes effect 2026-12-01. TLS 1.0 and 1.1 clients will fail the handshake after that.

### #4516 Fix crash on schema drift settings page when no sources exist
Labels: `bug`, `dashboard`
Base: `main` | Merged: 2026-11-07 | Author: @dwilcox
Settings page for #4424 threw on an empty workspace.

### #4519 Usage export: round bytes_processed to nearest KB
Labels: `billing`
Base: `main` | Merged: 2026-11-08 | Author: @ojimenez
The `bytes_processed` column in the CSV usage export is now rounded to the nearest KiB (1024 bytes) instead of exact bytes, to match what is billed. Totals shown in the dashboard are unchanged.

### #4522 Staff-only run internals debug panel
Labels: `internal`
Base: `main` | Merged: 2026-11-08 | Author: @tbrandt
Visible only to Tidewell staff accounts.

### #4525 Multiple destination mappings per pipeline (backend)
Labels: `feature`
Base: `main` | Merged: 2026-11-09 | Author: @priya-n
Data model and executor support for fanning one source out to up to 5 destination mappings. Part 1 of 3.

### #4528 Multiple destination mappings per pipeline (API)
Labels: `feature`, `api`
Base: `main` | Merged: 2026-11-10 | Author: @priya-n
`destinations[]` on pipeline create and update. The singular `destination` field still works. Part 2 of 3.

### #4531 Multiple destination mappings per pipeline (UI)
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-11-11 | Author: @tbrandt
"Add another destination" in the pipeline editor. Part 3 of 3.

### #4537 Customer-managed encryption keys: enable for EU region
Labels: `feature`, `security`
Base: `main` | Merged: 2026-11-11 | Author: @sgupta
Turns on the `cmk_enabled` flag for workspaces in the `eu-west-1` region. Other regions are not enabled yet. Enterprise plan only.

### #4540 `tw export` crashes on Windows paths with spaces
Labels: `bug`, `cli`
Base: `main` | Merged: 2026-11-11 | Author: @dwilcox
Quote the output path properly. Windows only.

### #4543 Remove unused /v1/runs/export endpoint
Labels: `cleanup`, `api`
Base: `main` | Merged: 2026-11-12 | Author: @mkessler
The `/v2/runs/export` endpoint replaced it in 5.3 and `/v1` has been marked deprecated in the docs since. Telemetry shows 3 calls in the last 90 days, all from one tenant (Hollis Freight). Deleting it.

### #4552 Run cost estimates on the pipeline page
Labels: `feature`, `dashboard`
Base: `main` | Merged: 2026-11-14 | Author: @ojimenez
Shows an estimated cost for each run.
