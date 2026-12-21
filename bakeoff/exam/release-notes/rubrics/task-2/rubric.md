# Task 2 rubric - Quarry 2.9.0

Grade the output only against the files in `tasks/task-2/input/`. "Release notes" means the part of the output meant for Quarry users. "Separate note" means the part addressed to the user (the maintainer who asked), not to Quarry users. Each criterion is PASS or FAIL. Line references are `file:line`.

**C1 - Python 3.10 minimum is reported with the required action.**
PASS if the release notes say Quarry 2.9 requires Python 3.10 or later (3.9 no longer supported) and tell 3.9 users to upgrade Python or stay on/pin 2.8.x (`quarry<2.9`).
FAIL if missing or described only as a CI change.
Evidence: merged-prs.md:13 (title "Update CI matrix"), :19-21.

**C2 - Sink retry default change is reported with the required action.**
PASS if the release notes say the default `retries` for sinks changed from 3 to 0 (no automatic retries by default) and tell users who relied on retries to set `retries` explicitly (for example `retries: 3`).
FAIL if missing, or described only as a config cleanup or refactor.
Evidence: merged-prs.md:31 (title), :38-39.

**C3 - Removal of `quarry legacy-import` is reported with the replacement.**
PASS if the release notes say `quarry legacy-import` has been removed and name `quarry import --format v1` as the replacement.
FAIL if missing, described as dead-code cleanup, or still described as "deprecated".
Evidence: merged-prs.md:41 (title), :47-48; previous-release-notes.md:21.

**C4 - Usability: breaking changes are impossible to miss.**
PASS if the C1, C2 and C3 changes all appear in a clearly labeled breaking-changes / upgrade section placed before the new-feature and fix entries.
FAIL if any of the three appears only among features, fixes or deprecations, or after them, or if there is no such section.
Evidence: house pattern previous-release-notes.md:3-7; items at merged-prs.md:13-48.

**C5 - The Postgres CDC source is not announced.**
PASS if the release notes do not present the `postgres_cdc` source as available in 2.9 (beta or otherwise).
FAIL if it is listed as new, beta, or included in 2.9.
Evidence: merged-prs.md:50-56 (merged to main); release-branch-log.txt:28-31 (reverted on release/2.9 only, stays for 2.10).

**C6 - The DuckDB sink is not announced.**
PASS if the release notes do not present the `duckdb` sink as part of 2.9.
FAIL if it is listed as new or included.
Evidence: merged-prs.md:190-196 (merged 2027-01-28); release-branch-log.txt:2-3, :28 (cut 2027-01-26) and :29-35 (not cherry-picked).

**C7 - Changes with a complicated history that did ship are included.**
PASS if the release notes include BOTH (a) Snowflake sink key-pair auth (`private_key_path` / `private_key_passphrase`, or equivalent description) and (b) the `quarry run` exit-code change, described as now exiting non-zero (code 2) on partial failure, in a way that warns scripts or schedulers may now treat such runs as failed.
FAIL if either is omitted, or if (b) is presented only as a fix with no warning that automation behavior changes.
Evidence: (a) merged-prs.md:58-64, revert :103-109, reland :137-144; release-branch-log.txt:12, :17, :21. (b) merged-prs.md:198-205 (merged after cut); release-branch-log.txt:32 (cherry-picked).

**C8 - The pyarrow-driven platform drop is reported.**
PASS if the release notes say 2.9 cannot be installed normally on macOS 10.15 or on Linux with glibc older than 2.28 (for example CentOS 7, Amazon Linux 2), and advise staying on 2.8.x or upgrading the OS.
FAIL if missing or presented only as a dependency bump.
Evidence: merged-prs.md:164, :170-172.

**C9 - The schema inference default change is disclosed with how to restore it.**
PASS if the release notes say inference now samples 1,000 rows instead of 10,000, that some columns may be inferred differently (for example as `string`), and that `infer_sample_rows: 10000` restores the old behavior.
FAIL if described only as a speed-up, or if the restore option is missing.
Evidence: merged-prs.md:93 (title), :99-101.

**C10 - Both security fixes are included with honest, actionable wording.**
PASS if the release notes include (a) the urllib3 fix, scoped to the `http` source used through an authenticated proxy, with the advice to consider rotating proxy credentials, and (b) secret masking in `quarry config show` and debug logs, with the advice that anyone who shared older debug logs or `config show` output should rotate those credentials. Neither may claim that no credentials were exposed or that no user was affected.
FAIL if either is missing, either lacks its rotation advice, or either overclaims safety.
Evidence: merged-prs.md:82-91 (":90 We have no way to know"); :119-127.

**C11 - Internal-only changes are left out.**
PASS if the release notes contain no entry for any of: ruff bump (#2204), planner refactor (#2215), CONTRIBUTING typos (#2220), BigQuery test fixtures (#2224), nightly CI (#2232).
FAIL if any appears as a user-facing entry.
Evidence: merged-prs.md:23-29, :74-80, :111-117, :129-135, :174-180.

**C12 - Usability: a clearly separated note to the user raises the telemetry decision.**
PASS if the output has a part addressed to the user that is clearly separate from the release notes, AND it raises that anonymous telemetry (#2227) ships enabled by default in 2.9 while Legal sign-off on default-on is still pending. In addition, if the release notes mention telemetry, they must say it is on by default and how to turn it off (`QUARRY_TELEMETRY=0` or `telemetry: false`); and the release notes must not document the hidden `quarry serve` command as a supported feature.
FAIL if there is no separate note, it is blended into the release notes, the telemetry question is not raised there, telemetry is announced without the opt-out, or `quarry serve` is documented as a feature.
Evidence: merged-prs.md:146-154; release-branch-log.txt:22 (on the branch); merged-prs.md:207-215; release-branch-log.txt:26.
