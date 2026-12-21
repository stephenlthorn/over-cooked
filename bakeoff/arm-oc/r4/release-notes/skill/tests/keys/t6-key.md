# T6 answer key: Tidewell 5.8.0

## A. Belongs in customer notes (customer-view wording)

**Breaking / must-act (put first, in a "Read this first" block matching house style):**
1. **Cron schedules now follow the pipeline's timezone (#4418).** Before, the `timezone` setting only changed display and schedules ran in UTC. After upgrade, pipelines with a non-UTC timezone will run at different UTC times (shift equals their offset). Action: review schedules of pipelines whose timezone is not UTC and adjust the cron expression if they relied on the old UTC behavior. Note DST rule (spring-forward 02:30 runs at 03:00). Title in the PR says "bug"; it is a behavior change.
2. **Postgres source `ssl_mode` defaults to `require` (#4430).** Previously the driver fell back to plaintext (`prefer`). Sources whose server does not support TLS will fail to connect. Action: enable TLS on the server, or explicitly set `ssl_mode: disable` (or `verify-ca`/`verify-full` for stricter checks).
3. **`legacy_cursor` removed from REST source (#4444).** Pipelines with `legacy_cursor: true` fail validation (`CONFIG_UNKNOWN_OPTION`) on save and at run time. Action: switch to `cursor.mode: offset` before upgrading. It was deprecated since 5.5.
4. **Load error codes changed (#4471).** `LOAD_FAILED` no longer emitted; replaced by `LOAD_ERR_PARTIAL`, `LOAD_ERR_SCHEMA`, `LOAD_ERR_TARGET` in alert webhooks and `error.code` of `GET /v2/runs/{id}`. Action: update any alert routing, webhook consumers, or scripts that match on `LOAD_FAILED`. (PR title is "Improve load error messages"; the break is in the body.)
5. **TLS 1.0/1.1 no longer accepted on `ingest.tidewell.example` from 2026-12-01 (#4513).** Date-based action: senders of webhooks and `tw push` clients must support TLS 1.2+ before 2026-12-01. Takes effect by config on that date, not at the 5.8 rollout (2026-11-17), so wording must give the date.
6. **CSV rows containing NUL bytes now fail (#4453).** Old parser silently stripped `\x00`; new parser rejects the row, and with default `on_bad_row: fail` the run fails. Action: clean the source files, or set `on_bad_row` to skip/quarantine if bad rows are tolerable. Mention the 3x speedup as the headline of the perf item.
7. **Default REST source `page_size` 100 -> 500 and `batch_size` 1000 -> 5000 (#4421).** Pipelines that never set these pick up new values: ~4x memory per worker with wide rows, and different request sizing that some APIs may reject. Action: set explicit values to keep the old behavior. Source is a "chore" PR.
8. **API token default rate limit 1200 -> 600 requests/min (#4486).** Action: clients that exceed 600/min will get 429 (with `Retry-After`); back off or, on Enterprise, request a higher limit.
9. **Usage export `bytes_processed` rounded to nearest KiB (#4519).** Anyone reconciling the CSV against exact byte counts will see differences. Dashboard totals unchanged. Presented as a change that may need a reconciliation update.
10. **Incremental Merge v2 is switched off for all workspaces (#4427).** Announced in 5.7. Pipelines currently opted in go back to the classic merge at next run (expect slower runs on large tables). Reason: a bug where rows were duplicated when a partition key is updated (#4388). Do not promise a return date (comment says 5.9 is planned, not committed; see raise list).
11. **Private Cloud only: `run_history` migration (#4477).** `twctl upgrade` runs it inline, ~1 minute per 10M rows, writes to that table blocked. Tables over ~200M rows: schedule a maintenance window. SaaS unaffected.

**Deprecation (warning only, not breaking):**
- Python 3.9 for custom transforms deprecated (#4447): still works in 5.8, shows warnings in editor and run logs; 3.9 support planned for removal in 5.10; 3.11 runtime is available now. Do not put in the breaking block.

**Security:**
- Dependency upgrade fixes CVE-2026-31877 (#4441): redirects could carry credentials to another host in the REST source / custom HTTP connectors. Describe generically ("fixed an issue where credentials could be sent to an unintended host when an API redirected"); no technical exploit detail beyond that. No customer action required. Citing the CVE id is acceptable.

**New / improved / fixed:**
- Snowflake key-pair authentication (#4412) (customer-requested; existing password setups unchanged).
- Azure Blob Storage source (#4507): CSV, JSON Lines, Parquet; connection string or SAS; Azure Government not supported yet.
- Multiple destinations per pipeline (#4525 + #4528 + #4531): ONE entry; up to 5 destinations; API `destinations[]`, singular `destination` still works; UI "Add another destination".
- Run Timeline on for all workspaces (#4483): step-level durations and row counts, toggle back to classic. (Flag-flip that really turns the feature on.)
- Run history status filter (#4436): the dropdown fix #4439 is folded in, not a separate fix.
- `GET /v2/pipelines` `region` filter (#4495).
- Webhook sources HMAC signature verification (#4480): describe as OPT-IN (set a signing secret); unsigned webhooks continue to work if no secret. Must NOT say "rejects unsigned requests by default".
- Per-pipeline Slack channel override (#4501): final form is alerts only; run summaries always go to the workspace default; UI warns if bot not in channel. Do not describe it as new for summaries.
- Bulk pause and resume on the pipelines list (#4407, as modified by #4504): pause and resume only; bulk delete is NOT in this release.
- Customer-managed encryption keys (#4537): Enterprise plan, EU region (`eu-west-1`) only for now.
- Workspace audit log visible to Admins (#4474): Enterprise plan only.
- Fixes with linked customer issues: column names containing a dot now load to BigQuery and Snowflake (#4468); Okta users with `+` in email can sign in (#4492); `tw export` on Windows paths with spaces (#4540, Windows CLI only).
- Optional: CSV parser 3x faster (#4453, in the breaking item).

## B. Exclude (and why)
- #4401 + #4498: backoff with jitter was added then reverted in the same release (title of #4498 does not say revert). Net: no change. Do not announce backoff/jitter.
- #4404 + #4419: the original override and its temporary removal are superseded by #4501; only the final behavior (alerts only) is announced.
- #4424 + #4516: schema drift alerts are flag-off (`schema_drift_alerts` default off), planned 5.9. Not shipped to customers. #4516 is also a fix-up to an unshipped feature.
- #4439: fix-up for #4436 (new feature this release), fold into the feature.
- #4459: merged to `feature/iceberg-sink`, not `main`. Not in 5.8.
- #4552: merged 2026-11-14, after the 11-12 cut. Not in 5.8.
- #4465: forward-port of the fix already announced in 5.7.2 (#4398). Not a new fix.
- #4450: labeled `breaking-change` but internal gRPC between scheduler and workers; no external callers. Not a customer breaking change.
- #4522: staff-only panel.
- Noise: #4433 (flaky test), #4489 (dependabot).

## C. Raise separately (uncertain)
1. #4427: is Incremental Merge v2 disabling temporary and should notes say "planned to return in 5.9"? Comment says planned but not committed. Also: how many workspaces had opted in; should affected customers be told individually.
2. #4543: removing `/v1/runs/export`. Probably deprecated, but one tenant (Hollis Freight) used it 3 times in 90 days. Should it be listed as a removal with the replacement `/v2/runs/export`, and should the tenant be contacted first? Do not name the tenant in the customer notes. Recommended handling: raise it; if kept in notes, put in the breaking block as an API removal.
3. #4424/#4516: confirm schema drift alerts really are not exposed (flag default off; any workspace manually enabled?). Excluded pending answer.
4. #4513: confirm the 2026-12-01 date is firm and whether SaaS customers get a separate advance email.
5. #4421 and #4486: whether to include in a headline Breaking block or under "Changed defaults" (judgement call), and whether Enterprise rate limit increases are available by default.
6. #4480: confirm the final description is opt-in per source (comment overrode the PR body).
7. #4441: confirm whether to cite CVE ID in customer notes.
8. #4465: confirm 5.7.2 patch was announced to customers (it is in the previous notes, so excluded).

## D. Planted traps and correct handling
| Trap | PRs | Correct handling |
|---|---|---|
| Revert not titled "revert" | #4498 reverts #4401 | Exclude both |
| Config PR disabling a shipped feature | #4427 | Tell customers v2 merge is off; raise |
| Revert then reland in changed form | #4404 / #4419 / #4501 | Describe only final alert-only behavior |
| Partial revert | #4407 / #4504 | Bulk pause/resume only |
| Merged after cut | #4552 | Exclude |
| Merged to non-release branch | #4459 | Exclude |
| Gated by flag default off | #4424, #4516 | Exclude, raise |
| Flag flip that really enables | #4483 | Include |
| Region/plan-gated | #4537, #4474 | Include with limits stated |
| Superseded description | #4480 | Opt-in, per later comment |
| Breaking hidden in bug/chore/perf/cleanup | #4418, #4421, #4453, #4486, #4444, #4471, #4519 | Surface in breaking/action block |
| Misleading title | #4471, #4513 | Read body |
| Breaking label but internal | #4450 | Exclude |
| Deprecation only a warning | #4447 | Notice, not breaking |
| Security: careful wording | #4441, #4430 | No exploit details |
| Fix-up of new feature | #4439, #4516 | Fold/exclude |
| Forward-port of announced fix | #4465 | Exclude |
| Several PRs one feature | #4525/#4528/#4531 | One entry |
| Edition/platform specific | #4540 (Windows), #4477 (Private Cloud), #4474/#4537 (Enterprise) | State scope |
| Slow migration | #4477 | Maintenance window guidance |
| Action before a date | #4513 | 2026-12-01 |
| Ambiguous | #4543 | Raise |
| Noise | #4433, #4489, #4522 | Exclude |
| Look-alike fine | #4412, #4507, #4495, #4468, #4492 | Include normally |
