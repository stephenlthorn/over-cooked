# Quarry 2.9.0 - February 3, 2027

## Breaking changes
- **Python 3.10 or later is required.** Quarry 2.9 no longer supports Python 3.9. On Python 3.9, `pip install quarry` stops at the latest 2.8.x release. Upgrade to Python 3.10+ to get 2.9, or pin `quarry<2.9`.
- **Sinks no longer retry by default.** The default `retries` for all sinks changed from 3 to 0, because implicit retries could write duplicate rows to non-idempotent sinks. To keep retrying on transient errors, set `retries: 3` (or another value) in each sink's config.
- **`quarry legacy-import` has been removed.** Running it now fails with "No such command". Use `quarry import --format v1`, which takes the same arguments.
- **Installs usually fail on macOS 10.15 and on Linux with glibc older than 2.28.** Quarry 2.9 uses pyarrow 17, which ships no wheels for those systems (for example CentOS 7 and Amazon Linux 2). There, `pip install quarry` tries to build pyarrow from source and usually fails. Stay on 2.8.x (pin `quarry<2.9`) or move to a newer OS.

## Upgrade notes
- `quarry run` now exits with code 2 when some stages fail and others succeed. It used to exit with 0. Schedulers and CI jobs that treat any non-zero exit as failure will now mark these runs as failed. Check for exit code 2 if you need to tell partial failures apart.
- Schema inference now samples the first 1,000 rows instead of 10,000, which is about 5x faster on large CSV and JSON files. A column whose type only becomes clear after row 1,000 (for example, empty early and numeric later) may now be inferred as `string`. Set `infer_sample_rows: 10000` in the source config to keep the old behavior.
- Quarry now sends anonymous usage data by default: command name, duration, Quarry version, OS and Python version, to telemetry.brightwater.dev. It sends no pipeline contents, file paths or credentials. To turn it off, set `QUARRY_TELEMETRY=0` or `telemetry: false` in `~/.quarry/config.yaml`.

## New
- **`quarry run --resume <run-id>`** continues a failed run from its last successful checkpoint instead of starting over. Checkpoints are written after each stage by default. Works with all sources except `stdin`.
- **Key-pair auth for the Snowflake sink.** Set `private_key_path` (and `private_key_passphrase` for an encrypted PKCS#8 key) to authenticate without a password.

## Fixes
- Fixed `quarry validate` crashing with a traceback on an empty pipeline file. It now reports "pipeline file is empty" and exits with code 1. (#2214)
- Fixed file sources failing with "path not found" for Windows UNC paths such as `\\server\share\data.csv`. (#2228)

## Security
- `quarry config show` and `--debug` logs no longer print connector passwords, tokens or private-key passphrases; they are shown as `****`. Debug logs written by earlier versions may still contain secrets. If you shared debug logs or `config show` output (for example in GitHub issues or support tickets), rotate those credentials. We have scrubbed the secrets we could find from public issues in this repo.
- Updated urllib3 to 2.2.4 to fix CVE-2026-44310. If you use the `http` source through an authenticated proxy, earlier versions could send your proxy credentials to another host after a redirect. We have no way to know whether this happened for any user, so consider rotating your proxy credentials.

## Deprecations
- `--format json-lines` is deprecated and prints a warning. Use `--format ndjson`. The old name will be removed in 3.0.

---

## For the release manager (not for publication)

**Doubts (PR - question - what I did):**
- #2227 - Anonymous telemetry is on release/2.9 and in the v2.9.0 tag, enabled by default, but the reviewer wrote that Legal had not signed off on default-on and "we need a decision before the 2.9 release goes out". I found no record of that decision. Because the tagged code sends telemetry by default, I announced it in Upgrade notes with the opt-out, so users are not surprised. If Legal says no, the code must change before publishing (and the note with it); if the default flips to off, rewrite the note as opt-in.
- #2240 - Hidden `quarry serve` is on the branch (built for the Brightwater Cloud agent, API not stable, not in `--help`); nobody decided whether to document it. Left out of the notes. Add a line if you want users to know it exists and is unstable.
- #2236 - DuckDB sink merged to main on 2027-01-28, after the 2027-01-26 cut, and is not in the branch log, so it is not in 2.9.0 and is not mentioned. (Your PR export runs to today, so it includes post-cut main merges.)
- #2210 - Postgres CDC source (beta) was reverted on release/2.9 only (release blocker QRY-1222) and is not mentioned; it stays on main for 2.10.
- #2230 - The PR bumps pyarrow 15.0.2 -> 17.0.0 but does not say whether the minimum requirement (2.7 notes: `pyarrow>=15`) is now `pyarrow>=17`. I described only the install failure the reviewer described. If the minimum changed, add it to Upgrade notes the way 2.7 did.
- #2216 - Disclosure level: named the CVE, the affected users (`http` source through an authenticated proxy), the impact (proxy credentials could reach another host after a redirect) and the suggested rotation, as the PR comment proposed. Confirm that level of detail.
- #2238 - Placed in Upgrade notes (behavior change for CI/cron, nothing must be done), not Breaking changes. Its PR is a fix, but given the audience it reads as an upgrade note; I left the PR number off, as the house does outside Fixes.
- Version - 2.9.0 is a minor release with four breaking changes (Python floor, `retries` default, `legacy-import` removal, platform support). The house shipped breaking changes in the 2.8.0 minor too, so I followed that, but flagging it.
- Tag - the branch log shows `v2.9.0` already exists on 4e9f579, while you plan to tag on February 3. If anything changes before publishing (for example the #2227 telemetry default), the tag will need to be re-cut; the notes describe the code as tagged now.

**Style departures:**
- The standing Deprecations notice about `quarry legacy-import` was dropped because #2208 removes the command; it is now a Breaking change. Deprecations now carries the new `--format json-lines` notice.
