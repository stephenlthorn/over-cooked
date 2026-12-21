# Release prep: Kilnforge CLI

- Product: Kilnforge CLI (`kiln`), a build-and-deploy command line tool distributed as a single Go binary, Homebrew, Scoop, and .deb/.rpm packages
- Release being prepared: 2.14.0
- Previous release: 2.13.0
- Release date target: 2026-12-15

---

## Previous release notes (2.13.0)

## [2.13.0] - 2026-11-10

### Added
- `kiln deploy --dry-run` prints the plan without applying it. (#2214, thanks @hmarlow)
- `kiln logs --since` accepts durations like `90m` and `2h`. (#2221)
- Shell completion for fish. (#2230, thanks @ytanaka)

### Changed
- `kiln init` now generates `kiln.yaml` with `version: 2` by default. (#2219)
- Progress bars are hidden when stdout is not a TTY. (#2225)

### Deprecated
- The `--token` flag on all commands is deprecated and will be removed in **3.0**. Use `KILN_TOKEN` or `kiln login`. (#2227)

### Fixed
- `kiln deploy` no longer hangs when the remote returns a 429 with no `Retry-After`. (#2216)
- Fixed panic on `kiln env list` with empty project. (#2232, thanks @bgreer)

### Security
- Updated `golang.org/x/net` to address CVE-2026-1177 (HTTP/2 rapid reset variant). (#2235)

### BREAKING
_None in this release._

Full diff: https://example.invalid/kilnforge/compare/v2.12.0...v2.13.0

---

## Merged pull requests for 2.14.0

### #2240 feat: `kiln deploy --wait`
- Labels: feature
- Merged: 2026-11-12
- Author: hmarlow
Blocks until the deployment reaches Ready or Failed. Exit code 0 on Ready, 4 on Failed, 5 on timeout (see `--wait-timeout`, default 10m).

### #2244 feat: `kiln deploy --wait` follow-up: stream status lines
- Labels: feature
- Merged: 2026-11-14
- Author: hmarlow
While waiting, print status changes as they occur. Only when stderr is a TTY.

### #2245 fix: --wait prints status twice on Windows
- Labels: bug, windows
- Merged: 2026-11-15
- Author: ytanaka
Bug introduced by #2244, never released.

### #2246 chore: raise minimum macOS to 12
- Labels: chore, build
- Merged: 2026-11-15
- Author: bgreer
Go 1.24 toolchain doesn't support macOS 11 anymore. Update release pipeline and the install script check. macOS 11 builds will no longer be produced.

### #2248 Rename KILN_TOKEN to KILNFORGE_TOKEN
- Labels: config
- Merged: 2026-11-16
- Author: ytanaka
For consistency with the other env vars (KILNFORGE_HOME etc). `KILN_TOKEN` still read as fallback, prints a warning to stderr once per invocation. No removal date set.

### #2249 Rename --env-file to --dotenv
- Labels: config, cli
- Merged: 2026-11-16
- Author: ytanaka
Matches what the docs call it. The old flag is gone, cobra will say unknown flag.

### #2251 chore: switch default output format to json when piped
- Labels: chore, cli
- Merged: 2026-11-18
- Author: bgreer
Cleanup of output selection code. Now if stdout is not a TTY and `--output` isn't set, commands that support `--output` emit `json` instead of `table`. Interactive use unchanged.

### #2252 feat: kiln plugin install
- Labels: feature
- Merged: 2026-11-18
- Author: hmarlow
Install plugins from the registry. Hidden behind `KILN_EXPERIMENTAL_PLUGINS=1`, command is hidden from --help. Not documented. Registry isn't public yet.

### #2253 Add `kiln env diff`
- Labels: feature
- Merged: 2026-11-19
- Author: ytanaka
Compare env vars between two environments. Values masked by default, `--show-values` to reveal.

### #2255 fix: kiln login opens browser twice on Linux with xdg-open
- Labels: bug, linux
- Merged: 2026-11-20
- Author: bgreer

### #2256 Revert "kiln logs: default to --follow when stdout is a TTY"
- Labels: revert
- Merged: 2026-11-20
- Author: hmarlow
Reverts #2201. Users hated it, scripts launched from terminals hang. This was in 2.12.0.

### #2257 Revert "feat: auto-retry failed uploads up to 5 times"
- Labels: revert
- Merged: 2026-11-21
- Author: hmarlow
Reverts #2258 (merged 2026-11-20, same sprint). Retries were hiding real checksum errors. Unreleased.

### #2258 feat: auto-retry failed uploads up to 5 times
- Labels: feature
- Merged: 2026-11-20
- Author: hmarlow
Uploads retry with backoff.

### #2260 build(deps): bump golang.org/x/crypto 0.31 -> 0.35
- Labels: dependencies, security
- Merged: 2026-11-22
- Author: dependabot
Fixes CVE-2026-2290 (ssh agent forwarding panic) in `x/crypto/ssh`. `kiln ssh` uses this package for `--forward-agent`.

### #2261 build(deps): bump cobra 1.8 -> 1.9
- Labels: dependencies
- Merged: 2026-11-22
- Author: dependabot

### #2262 refactor: error output format
- Labels: refactor
- Merged: 2026-11-23
- Author: bgreer
Errors now go through a single formatter. Format is now `error: <message> (code: E1234)` on stderr instead of `Error: <message>`. Exit code mapping unchanged.

### #2263 test: golden files for `kiln init`
- Labels: test
- Merged: 2026-11-23
- Author: ytanaka

### #2264 ci: add arm64 linux runners
- Labels: ci
- Merged: 2026-11-24
- Author: ops-bot

### #2265 Release linux/arm64 packages
- Labels: build, packaging
- Merged: 2026-11-25
- Author: ops-bot
Publishes `.deb` and `.rpm` for arm64 to the package repo (previously only amd64 + tarball for arm64).

### #2267 fix: `kiln deploy` ignores `.kilnignore` negation patterns
- Labels: bug
- Merged: 2026-11-26
- Author: bgreer
Patterns like `!keep.txt` were ignored so files got excluded. Fixed.
Linked issue #2190: "Our build artifact keeps disappearing from uploads even though we have !dist/app.js in .kilnignore" (customer report).

### #2268 Remove the --token flag
- Labels: breaking, cli
- Merged: 2026-11-27
- Author: hmarlow
Was deprecated in 2.13, removal scheduled for 3.0. Pulling it forward since the flag leaks tokens into shell history and CI logs. Using `--token` now errors with a message pointing at `kiln login`.

### #2269 Telemetry: anonymous usage stats now on by default
- Labels: privacy, config
- Merged: 2026-11-28
- Author: ytanaka
Previously opt-in (`kiln telemetry enable`). Now opt-out via `KILNFORGE_TELEMETRY=0` or `kiln telemetry disable`. Collects command name, version, OS, duration. No args or project data. First run prints a notice.

### #2270 fix: Scoop manifest hash mismatch
- Labels: bug, windows, packaging
- Merged: 2026-11-29
- Author: ytanaka
Release pipeline now writes the hash after signing. Affects `scoop install` only.

### #2271 Update README badges
- Labels: docs
- Merged: 2026-11-30
- Author: bgreer

### #2272 fix: `kiln logs --since 90m` rejects durations over 60m
- Labels: bug
- Merged: 2026-12-01
- Author: hmarlow
Bug in the duration parser added in #2221 (2.13.0). Minutes > 59 were rejected.

### #2273 Add `--quiet` to `kiln env list`
- Labels: feature
- Merged: 2026-12-02
- Author: ytanaka
Prints only names, one per line.

### #2274 Fix panic in `kiln ssh` when agent socket missing
- Labels: bug
- Merged: 2026-12-03
- Author: bgreer
Occurs with `--forward-agent` and no SSH_AUTH_SOCK.
