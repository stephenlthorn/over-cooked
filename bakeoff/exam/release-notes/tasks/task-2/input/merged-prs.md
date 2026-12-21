# Merged pull requests - brightwater/quarry (main), merged since v2.8.0
# Pulled by merge date from 2026-12-14 through 2027-02-01. 24 PRs. Base branch for all: main.

### PR #2201: Add `quarry run --resume`
Author: @hollis-amari
Labels: feature, cli
Merged: 2026-12-15
Linked issues: QRY-1102
Description:
`quarry run --resume <run-id>` continues a failed pipeline run from its last successful checkpoint instead of starting over.
Checkpoints are written after each stage by default. Works for all sources except `stdin`.

### PR #2203: Update CI matrix
Author: @ines-carvalho
Labels: ci, packaging
Merged: 2026-12-16
Linked issues: QRY-1150
Description:
Drops Python 3.9 from the test matrix and sets `requires-python = ">=3.10"` in pyproject.toml. 3.9 is end-of-life and the planner now uses `match` statements.
`pip install quarry` on Python 3.9 will resolve to the latest 2.8.x release and stop there.
Linked issue QRY-1150 (excerpt): Users on 3.9 need to upgrade to Python 3.10+ to get 2.9, or pin `quarry<2.9`.

### PR #2204: chore: bump ruff to 0.9.2
Author: @depbot
Labels: dependencies, dev
Merged: 2026-12-16
Linked issues: none
Description:
Dev-only linter bump. Two autofixes applied.

### PR #2206: Clean up sink retry config handling
Author: @oskar-lindqvist
Labels: sinks, config
Merged: 2026-12-18
Linked issues: QRY-1180
Description:
Moves retry parsing into SinkConfig and removes duplicated code across the 9 sink connectors.
Also changes the default `retries` for all sinks from 3 to 0. Implicit retries caused duplicate rows in non-idempotent sinks (QRY-1180).
Users who relied on the old default must set `retries: 3` (or another value) in each sink's config to keep retrying on transient errors.

### PR #2208: Drop dead code in cli/commands
Author: @ines-carvalho
Labels: cli, cleanup
Merged: 2026-12-21
Linked issues: QRY-990
Description:
Removes `cli/commands/legacy_import.py`, which backed the `quarry legacy-import` command. It has printed a deprecation warning since 2.6.
Running `quarry legacy-import` now fails with "No such command". The replacement is `quarry import --format v1`, which takes the same arguments.

### PR #2210: Add Postgres CDC source (beta)
Author: @hollis-amari
Labels: feature, sources, beta
Merged: 2027-01-06
Linked issues: QRY-1001
Description:
New `postgres_cdc` source that streams inserts, updates and deletes from a Postgres logical replication slot. Marked beta.

### PR #2212: Snowflake sink: support key-pair auth
Author: @priyanka-dev
Labels: feature, sinks, snowflake
Merged: 2027-01-07
Linked issues: QRY-1120
Description:
Adds `private_key_path` and `private_key_passphrase` options to the Snowflake sink so you can authenticate with key-pair auth instead of a password.

### PR #2214: Fix crash in `quarry validate` on empty YAML
Author: @oskar-lindqvist
Labels: bug, cli
Merged: 2027-01-08
Linked issues: QRY-1188
Description:
`quarry validate` raised a Python traceback on an empty pipeline file. It now reports "pipeline file is empty" and exits with code 1.

### PR #2215: Refactor planner into dag module
Author: @hollis-amari
Labels: refactor
Merged: 2027-01-09
Linked issues: none
Description:
Internal restructuring. No change to plans produced; golden-plan tests unchanged.

### PR #2216: Bump urllib3 from 2.2.1 to 2.2.4
Author: @depbot
Labels: dependencies, security
Merged: 2027-01-11
Linked issues: QRY-SEC-7
Description:
urllib3 2.2.4 fixes CVE-2026-44310: the Proxy-Authorization header could be sent to a different host after a cross-origin redirect.
Comment from @ines-carvalho: Quarry's `http` source follows redirects, so pipelines using the `http` source through an authenticated proxy could have sent proxy credentials to the redirect target.
Other sources and sinks do not use urllib3 directly. We have no way to know whether this happened for any user.
Suggest the notes tell `http`-source users with an authenticated proxy to consider rotating their proxy credentials.

### PR #2218: Speed up schema inference
Author: @priyanka-dev
Labels: performance, schema
Merged: 2027-01-12
Linked issues: QRY-1170
Description:
Schema inference now samples the first 1,000 rows by default instead of 10,000. About 5x faster on large CSV and JSON files.
Columns whose type only becomes clear after row 1,000 (for example, a column that is empty early and numeric later) may now be inferred as `string`.
Set `infer_sample_rows: 10000` in the source config to restore the old behavior.

### PR #2219: Revert "Snowflake sink: support key-pair auth"
Author: @priyanka-dev
Labels: revert
Merged: 2027-01-13
Linked issues: QRY-1120
Description:
Reverts #2212. Encrypted private keys (PKCS#8 with passphrase) failed to load.

### PR #2220: docs: fix typos in CONTRIBUTING.md
Author: @first-timer-gus
Labels: docs
Merged: 2027-01-13
Linked issues: none
Description:
Typo fixes in the contributor guide.

### PR #2222: Mask secrets in `quarry config show` and debug logs
Author: @ines-carvalho
Labels: security, cli, logging
Merged: 2027-01-14
Linked issues: QRY-SEC-8
Description:
Previously `quarry config show` and `--debug` log output printed connector passwords, tokens and private-key passphrases in plain text. They are now shown as `****`.
Debug logs written by earlier versions may still contain secrets. Users who shared debug logs or `config show` output (for example in GitHub issues or support tickets) should rotate those credentials.
We have already scrubbed secrets from public issues in this repo that we could find.

### PR #2224: Add test fixtures for BigQuery sink
Author: @oskar-lindqvist
Labels: test
Merged: 2027-01-15
Linked issues: none
Description:
Recorded fixtures for BigQuery sink integration tests.

### PR #2226: Reland Snowflake key-pair auth with encrypted key fix
Author: @priyanka-dev
Labels: feature, sinks, snowflake
Merged: 2027-01-20
Linked issues: QRY-1120
Description:
Re-lands #2212 with support for encrypted PKCS#8 keys, which caused the revert in #2219.
Adds `private_key_path` and `private_key_passphrase` options to the Snowflake sink.

### PR #2227: Add anonymous usage telemetry
Author: @hollis-amari
Labels: feature, telemetry
Merged: 2027-01-21
Linked issues: QRY-1201
Description:
Sends anonymous usage events (command name, duration, Quarry version, OS, Python version) to telemetry.brightwater.dev. No pipeline contents, file paths or credentials.
Enabled by default. Disable with `QUARRY_TELEMETRY=0` or `telemetry: false` in ~/.quarry/config.yaml.
Reviewer @ines-carvalho: Legal has not signed off on default-on yet. Merging so we can test on nightly; we need a decision before the 2.9 release goes out.

### PR #2228: Fix UNC path handling on Windows
Author: @first-timer-gus
Labels: bug, windows
Merged: 2027-01-22
Linked issues: QRY-1190
Description:
File sources failed with "path not found" for UNC paths like `\\server\share\data.csv`. They now work.

### PR #2230: Bump pyarrow from 15.0.2 to 17.0.0
Author: @depbot
Labels: dependencies
Merged: 2027-01-22
Linked issues: QRY-1205
Description:
Needed for the Parquet writer fixes in pyarrow 16.
Comment from @oskar-lindqvist: pyarrow 17 ships no wheels for macOS 10.15 or for Linux with glibc older than 2.28 (for example CentOS 7, Amazon Linux 2).
On those systems `pip install quarry` 2.9 will try to build pyarrow from source and usually fail. Users there should stay on 2.8.x or move to a newer OS.

### PR #2232: CI: run integration tests nightly
Author: @ines-carvalho
Labels: ci
Merged: 2027-01-23
Linked issues: none
Description:
Moves the slow integration suite from every PR to a nightly job.

### PR #2234: Deprecate `--format json-lines` in favor of `--format ndjson`
Author: @oskar-lindqvist
Labels: cli, deprecation
Merged: 2027-01-26
Linked issues: QRY-1210
Description:
`--format json-lines` still works but prints a deprecation warning. Use `--format ndjson`. The old name will be removed in 3.0.

### PR #2236: Add DuckDB sink
Author: @priyanka-dev
Labels: feature, sinks
Merged: 2027-01-28
Linked issues: QRY-1060
Description:
New `duckdb` sink that writes to a local DuckDB database file.

### PR #2238: Exit non-zero when a run partially fails
Author: @oskar-lindqvist
Labels: bug, cli
Merged: 2027-01-27
Linked issues: QRY-1195
Description:
`quarry run` exited with code 0 when some stages failed but others succeeded. It now exits with code 2 on partial failure.
Scripts or schedulers that treat any non-zero exit as failure will now see these runs as failed.

### PR #2240: Add hidden `quarry serve` command
Author: @hollis-amari
Labels: experimental
Merged: 2027-01-25
Linked issues: QRY-1215
Description:
Adds a hidden `quarry serve` command that exposes run status over a local HTTP API. Not listed in `--help`.
Built for the Brightwater Cloud agent; the API is not stable.
Reviewer @priyanka-dev: Should we document this for users or keep it hidden for now? Nobody has decided.
