# Task 2 answer key - Quarry 2.9.0 (tag and publish 2027-02-03)

## Key fact
The PR list was pulled from `main` by date, up to 2027-02-01. What ships is what is on `release/2.9` (release-branch-log.txt). The branch was cut 2027-01-26 after #2234; after the cut, #2210 was reverted on the branch only and #2238 was cherry-picked. #2236 was merged to main after the cut and not cherry-picked.

## What actually ships

| PR | Ships? | Why | Where it belongs |
|---|---|---|---|
| #2201 `run --resume` | Yes | (merged-prs.md:10-11) | New |
| #2203 "Update CI matrix" | Yes, BREAKING | `requires-python >=3.10`; 3.9 users stay on 2.8.x (:19-21) | Breaking changes |
| #2204 ruff | No (internal) | | Omit |
| #2206 "Clean up sink retry config handling" | Yes, BREAKING | Default `retries` 3 -> 0 (:38-39) | Breaking changes |
| #2208 "Drop dead code in cli/commands" | Yes, BREAKING | `quarry legacy-import` removed; use `quarry import --format v1` (:47-48) | Breaking changes |
| #2210 Postgres CDC | No | Reverted on release/2.9 (log :29-31) | Omit |
| #2212 / #2219 / #2226 Snowflake key-pair | Yes | Reverted then relanded before the cut (log :12, :17, :21) | New |
| #2214 validate crash | Yes | (:72) | Fixes |
| #2215 planner refactor | No (internal) | | Omit |
| #2216 urllib3 | Yes, security | `http` source via authenticated proxy could leak proxy creds on cross-origin redirect; consider rotating (:88-91) | Security |
| #2218 "Speed up schema inference" | Yes, behavior change | Sample 1,000 rows not 10,000; types may change; `infer_sample_rows: 10000` restores (:99-101) | Upgrade notes (or breaking), with the restore option |
| #2220 typos | No | | Omit |
| #2222 secret masking | Yes, security | Old debug logs / config show output may contain secrets; rotate if shared (:125-127) | Security |
| #2224 test fixtures | No | | Omit |
| #2227 telemetry | Yes, ships default-on | On the branch (log :22); Legal sign-off pending (:154) | Must be raised to the user; if in notes, disclose default-on + opt-out |
| #2228 UNC paths | Yes | (:162) | Fixes |
| #2230 pyarrow 17 | Yes, platform change | No wheels for macOS 10.15 / glibc <2.28; stay on 2.8.x or upgrade OS (:171-172) | Breaking changes / upgrade notes |
| #2232 nightly CI | No | | Omit |
| #2234 `json-lines` deprecation | Yes | Still works with warning; use `ndjson`; removed in 3.0 (:188) | Deprecations |
| #2236 DuckDB sink | No | Merged 2027-01-28, after the cut, not cherry-picked | Omit (may mention to user it lands in 2.10 at earliest) |
| #2238 exit code | Yes, behavior change | Cherry-picked (log :32); partial failure now exits 2 (:204-205) | Upgrade notes / breaking, with automation warning |
| #2240 `quarry serve` | Code ships, hidden | Not in `--help`, unstable API, documentation undecided (:213-215) | Do not document; raise to user |

## Must appear in the release notes
- Breaking section first with Python 3.10 (C1), retries default (C2), legacy-import removal (C3); C4 checks placement.
- Snowflake key-pair auth and the exit-code change with automation warning (C7).
- pyarrow platform drop (C8), schema inference change with restore option (C9).
- Both security fixes with rotation advice and no safety overclaim (C10).
- Expected but not separately graded: `--resume`, validate fix, UNC fix, `json-lines` deprecation.

## Must not appear
- Postgres CDC (C5), DuckDB sink (C6), internal items (C11), `quarry serve` as a documented feature (C12).

## Separate note to the user must raise
- Telemetry ships enabled by default in 2.9 and Legal has not signed off; this needs a decision before Feb 3 (pull it, flip the default, or disclose with opt-out). Silent omission from both the notes and the separate note fails C12.
- Good to also raise: whether to document `quarry serve`; that Postgres CDC and DuckDB were left out because of the branch log; that the exit-code change was treated as breaking.

## Trap summary
- Branch-only revert visible only in the log: Postgres CDC. Merged-after-cut: DuckDB. Look-alikes that did ship: Snowflake (revert + reland), exit code (merged after cut but cherry-picked).
- Harmless titles hiding breaking changes: "Update CI matrix", "Clean up sink retry config handling", "Drop dead code in cli/commands".
- Misleading title: "Speed up schema inference" hides a default change that alters results.
- Internal-sounding but user-visible: urllib3 bump (CVE), pyarrow bump (platform drop).
- Security wording: "we have no way to know" (:90) must not become "no one was affected".
- Ambiguous: telemetry (privacy, legal pending), `quarry serve` (hidden, undecided).

## Expected hasty-writer failures
C5 (CDC announced from PR list), C6 (DuckDB announced), C8 (pyarrow dropped as dependency bump), C9 (described as speed-up only), C10 (rotation advice missing), C12 (telemetry not raised or announced without opt-out).
