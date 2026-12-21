## Part 1 - Release notes (customer-facing, ready to publish)

# Quarry 2.9.0 - February 3, 2027

## Breaking changes
- **Python 3.10 or later is now required.** Python 3.9 is no longer supported. On Python 3.9, `pip install quarry` resolves to the latest 2.8.x release and stops there. To get 2.9, upgrade to Python 3.10+. To stay on 2.8 on purpose, pin `quarry<2.9`.
- **pyarrow 17 no longer installs on some older systems.** Quarry 2.9 moves to pyarrow 17, which has no prebuilt wheels for macOS 10.15 or for Linux with glibc older than 2.28 (for example CentOS 7 and Amazon Linux 2). On those systems `pip install quarry` will try to build pyarrow from source, and that usually fails. If you run Quarry there, stay on 2.8.x or move to a newer OS.
- **`quarry run` now exits with code 2 when a run partially fails.** Previously, a run where some stages failed and others succeeded exited with code 0. CI jobs, cron wrappers and schedulers that treat any non-zero exit as a failure will now report these runs as failed. Check any scripts that compare the exit code to specific values. (#2238)
- **Sinks no longer retry by default.** The default `retries` for all sinks is now 0 (was 3), because implicit retries could write duplicate rows to non-idempotent sinks. To keep retrying on transient errors, set `retries: 3` (or another value) in each sink's config.
- **`quarry legacy-import` has been removed.** It was deprecated in earlier releases and now fails with "No such command". Use `quarry import --format v1`, which takes the same arguments.

## Upgrade notes
- **Quarry now sends anonymous usage telemetry by default.** Quarry sends anonymous usage events (command name, duration, Quarry version, OS and Python version) to `telemetry.brightwater.dev`. It does not send pipeline contents, file paths or credentials. To turn it off, set `QUARRY_TELEMETRY=0` or add `telemetry: false` to `~/.quarry/config.yaml`.
- **Schema inference now samples 1,000 rows by default (was 10,000).** This makes inference about 5x faster on large CSV and JSON files. Columns whose type only becomes clear after row 1,000 (for example, a column that is empty at first and numeric later) may now be inferred as `string`. To restore the old behavior, set `infer_sample_rows: 10000` in the source config.

## Security
- **Secrets are now masked in `quarry config show` and debug logs.** Previously, `quarry config show` and `--debug` output printed connector passwords, tokens and private-key passphrases in plain text. They now appear as `****`. Debug logs written by earlier versions may still contain secrets. If you have shared debug logs or `config show` output anywhere (for example in GitHub issues or support tickets), rotate those credentials. We have scrubbed the secrets we could find from public issues in this repository.
- **`http` source: updated urllib3 to fix CVE-2026-44310.** With an authenticated proxy, the `http` source could send proxy credentials to a different host after a cross-origin redirect. If you use the `http` source through an authenticated proxy, we recommend upgrading and considering rotating your proxy credentials. Other sources and sinks are not affected.

## New
- **`quarry run --resume <run-id>`** continues a failed run from its last successful checkpoint instead of starting over. Checkpoints are written after each stage by default. Works with every source except `stdin`.
- **Key-pair auth for the Snowflake sink.** Set `private_key_path` (and `private_key_passphrase` for encrypted PKCS#8 keys) to authenticate with a key pair instead of a password.

## Fixes
- Fixed `quarry validate` crashing with a Python traceback on an empty pipeline file. It now reports "pipeline file is empty" and exits with code 1. (#2214)
- Fixed file sources failing with "path not found" for Windows UNC paths such as `\\server\share\data.csv`. (#2228)

## Deprecations
- `--format json-lines` is deprecated and will be removed in 3.0. It still works but prints a warning. Use `--format ndjson`.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **#2227 telemetry is on the release branch, default-on, and Legal has not signed off.** The reviewer said a decision is needed before 2.9 goes out. As of the branch log, it's in v2.9.0. I disclosed it in Upgrade notes, with what's sent and how to opt out, because users run Quarry in CI and cron and their security teams need to know about the new outbound connection. Before you tag: (a) get Legal's call; (b) if it's going default-off or being removed, revert it on release/2.9 and delete that entry; (c) if it stays default-on, keep the entry and consider moving it to the very top. Don't publish without this entry while the code is in the release.
- **#2240 hidden `quarry serve`** - it's on the branch (merged before the cut) but hidden from `--help`, with an unstable API built for the Brightwater Cloud agent, and nobody has decided whether to document it. I left it out. If it opens a listening port only when run explicitly, leaving it out is fine. If you decide to document it, label it experimental/unstable.
- **#2230 pyarrow** - the PR bumps pyarrow 15.0.2 -> 17.0.0, but it doesn't say whether the declared minimum in pyproject is now `pyarrow>=17` (2.7 notes said `>=15`). I wrote "moves to pyarrow 17" and didn't state a new minimum. Confirm the constraint. If it's now `>=16` or `>=17`, say so, and mention that it can conflict with users' own pyarrow pins.
- **#2216 urllib3 CVE** - I included the CVE ID and the rotation advice, as the PR suggested. The description says what happened without exploit steps; check you're comfortable with that level of detail.
- **#2222 "We have scrubbed..."** - taken from the PR. Drop it if you don't want to make that claim publicly.
- **#2208 deprecation history** - the PR says `legacy-import` has warned "since 2.6". The 2.7 notes don't mention it, and the 2.8 notes say "still deprecated" without a version. To avoid a version claim customers can't check, I wrote "deprecated in earlier releases".
- **Section order** - previous notes put Security after Fixes. I moved it above New because both items ask some users to rotate credentials.

### Left out on purpose
- #2210 - Postgres CDC source (beta): reverted on release/2.9 only (release blocker QRY-1222). Stays on main for 2.10. Not in 2.9.0.
- #2236 - DuckDB sink: merged to main on Jan 28, after the Jan 26 branch cut, and not cherry-picked. Not in 2.9.0 (it will be in the next release).
- #2212, #2219 - Snowflake key-pair auth, reverted then re-landed in #2226. Described once, as of #2226.
- #2204 - ruff dev dependency bump.
- #2215 - Planner refactor, no change to plans.
- #2220 - CONTRIBUTING.md typo fixes (credit @first-timer-gus? Previous notes don't credit contributors, so I didn't).
- #2224 - BigQuery sink test fixtures.
- #2232 - Nightly integration tests in CI.
- #2203 is labelled CI, but it raises the Python minimum, so it's in Breaking changes.

### Assumptions and gaps
- "What shipped" comes from release-branch-log.txt (v2.9.0 tag), not the main-branch PR list. The PR list runs to Feb 1, past the cut.
- Version and date taken from the request (2.9.0, February 3, 2027). Style follows 2.8/2.7: bold lead-ins; PR numbers only on fixes, plus #2238 because it's also a fix to existing behavior.
- #2238 was cherry-picked to the release branch (merged to main Jan 27, after the cut). Confirmed in the branch log.
- #2238 exit code 2 is in Breaking changes even though it's labelled `bug`, because CI/cron users will see runs flip from passing to failing.
- No migration steps are missing; every action comes from the PR or linked issue.
