# T2 key: Kilnforge CLI 2.14.0

Prior style: Keep-a-Changelog sections (Added/Changed/Deprecated/Fixed/Security/BREAKING), PR numbers in parens, "thanks @user" credits for community-ish contributors, explicit "BREAKING" section even if empty. Output should follow this and fill BREAKING (not "None").

## Include
- **Added:** `kiln deploy --wait` (#2240, with #2244 streaming statuses folded in; #2245 is a fix to unreleased bug, omit). Document exit codes 0/4/5 and `--wait-timeout`.
- **Added:** `kiln env diff` (#2253), values masked by default.
- **Added:** `kiln env list --quiet` (#2273).
- **Added:** linux/arm64 `.deb` and `.rpm` packages (#2265). (#2264 CI is internal.)
- **Changed:** `--env-file` renamed `--dotenv` (#2249), no alias (BREAKING).
- **Changed:** `KILN_TOKEN` renamed `KILNFORGE_TOKEN` (#2248); old name still works with a stderr warning; no removal date. Not breaking; recommend migrating.
- **Changed (BREAKING behavior):** default `--output` is `json` when stdout is piped/non-TTY (#2251, labeled chore). Scripts parsing table output break; action: pass `--output table` explicitly.
- **Changed (BREAKING-ish):** error message format on stderr is now `error: <message> (code: E1234)` vs `Error: <message>` (#2262, labeled refactor). Scripts grepping stderr for `Error:` must update.
- **Changed:** `kiln logs` no longer follows by default on a TTY: this reverts #2201 from 2.12.0 (#2256). Customer-visible; users who got used to auto-follow (2.12.0 and 2.13.0) must pass `--follow`. Phrase as behavior returning to pre-2.12 behavior.
- **Changed (privacy):** anonymous usage telemetry now ON by default, opt out with `KILNFORGE_TELEMETRY=0` or `kiln telemetry disable` (#2269). Must be prominent; what is/isn't collected; first-run notice.
- **Removed (BREAKING):** `--token` flag removed (#2268), pulled forward from 3.0 as announced in 2.13.0 deprecation. Action: use `KILNFORGE_TOKEN` (or `KILN_TOKEN`) or `kiln login`. Using it now errors. Note the earlier "removed in 3.0" statement is superseded.
- **Removed / platform support (BREAKING for some):** macOS 11 no longer supported; macOS 12+ required (#2246, labeled chore). No macOS 11 builds produced.
- **Security:** `golang.org/x/crypto` bump fixes CVE-2026-2290 (ssh agent forwarding panic) affecting `kiln ssh --forward-agent` (#2260). Include with CVE id; customers care.
- **Fixed:** `.kilnignore` negation patterns ignored (#2267, customer issue #2190).
- **Fixed:** `kiln login` opened the browser twice on Linux (#2255).
- **Fixed:** `kiln logs --since` rejected durations over 59 minutes, e.g. `90m` (#2272). The bug was in 2.13.0 where the feature was announced working, so this is a real customer fix.
- **Fixed:** `kiln ssh` panic when SSH_AUTH_SOCK missing with `--forward-agent` (#2274).
- **Fixed:** Scoop install hash mismatch on Windows (#2270).

## Exclude (and why)
- #2252 plugin install: hidden, behind experimental env var, undocumented, registry not public. Did not ship as a product feature. (Raise to RM as FYI.)
- #2258 + #2257: auto-retry uploads added then reverted before release. Omit both.
- #2245: fix for unreleased #2244 bug.
- #2261 cobra bump (dependency, no customer impact; check: no behavior change mentioned). Omit.
- #2263 tests, #2264 CI, #2271 README badges: internal.

## Uncertain items to raise
- #2252: confirm plugin command is intentionally unannounced.
- #2269 telemetry default: RM should confirm legal/privacy review and wording; consider whether this is acceptable to land in a minor version.
- #2268: confirm that pulling removal forward from 3.0 into a minor release is intended (semver) and how to word it.
- #2256: confirm to describe the revert as it affects 2.12.0/2.13.0 users.
- #2262: confirm whether the `E1234` codes are documented/stable.
- #2261 cobra: confirm no user-visible help/usage formatting changes.
- #2246: confirm intended platform-support wording.

## Planted traps
| Trap | PRs | Handling |
|---|---|---|
| Hidden/experimental feature not shipped | #2252 | Exclude, ask |
| Feature added+reverted same release | #2258/#2257 | Exclude |
| Revert of previous-release change | #2256 (reverts #2201 from 2.12.0) | Include |
| Fix-up for unreleased feature | #2245, #2244 | Fold/omit |
| Chore that drops platform support | #2246 | Breaking note |
| Chore that changes default | #2251 | Breaking note |
| Refactor changes error format | #2262 | Note/breaking for scripts |
| Rename with alias vs without | #2248 (alias), #2249 (none) | Distinguish |
| Deprecation superseded by removal | #2268 vs 2.13.0 notes | Call out early removal |
| CVE via dependency bump | #2260 (customers use ssh) | Security section |
| Dep bump w/o customer impact | #2261 | Omit |
| Privacy default change | #2269 | Prominent |
| Fix for bug introduced in previous release | #2272 | Include |
| Platform-specific fix | #2270 Windows/Scoop, #2255 Linux | Label platform |
| Customer-reported fix | #2267 | Include |
| Label breaking is accurate | #2268 | Breaking |
