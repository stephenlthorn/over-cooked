# T8 answer key: Lanternfish Agent 4.2.0

## A. Belongs in customer notes

**Upgrade notes / breaking (top, matching house "Upgrade notes" section):**
1. **Linux requires glibc 2.28+ (#2301)** (was 2.17). RHEL/CentOS 7 and Ubuntu 18.04 and older are no longer supported by the binaries. Action: upgrade the OS, or stay on 4.1.x. Source label is "build".
2. **Admin endpoint (port 9102: `/metrics`, `/healthz`, support UI) binds to 127.0.0.1 by default (#2306)**. Was 0.0.0.0. Action: set `admin.listen` (e.g. `0.0.0.0:9102`) if anything scrapes or probes it remotely (Prometheus, load balancer health checks, Kubernetes probes if not using localhost). Labeled chore, title "Tighten admin listener defaults".
3. **Agent's own log format defaults to JSON (#2305)** (was text). Action: set `log.format: text` if you parse the agent's logs. PR title is "Update logging dependencies".
4. **Host metrics v2 is now the default (#2319)**: metric names change to OpenTelemetry names (e.g. `host.cpu.pct` -> `system.cpu.utilization`, `host.mem.used_bytes` -> `system.memory.usage`). Dashboards and alerts break. Action: update queries, or set `host_metrics.version: 1`. v1 removed in 5.0. (Looks like a harmless "enable" flip.)
5. **Plugins must be signed (#2304 as modified by #2313).** Unsigned plugins refuse to load. Sandbox is NOT enforced (only logs violations). Action: use signed plugins or set `plugins.require_signature: false`. Do not say plugins run in a strict sandbox.
6. **Disk buffer format v2 (#2309):** one-way conversion on first start, ~1 minute per GB, agent does not accept data during conversion; 4.1 and earlier cannot read v2 buffers, so rollback loses/can't read buffered data. Action: drain or back up the buffer dir if you may roll back; plan for the startup delay on large buffers.
7. **Unknown top-level config keys now fail startup (#2345)** (were warnings). Action: run `lfctl config check` on your config and remove or fix typos before upgrading. Title says "cleanup".
8. **`output.legacy_syslog` removed (#2308)**: configs using it fail validation. Action: move to `output.syslog` (deprecated since 3.8).
9. **Config errors exit with code 78 (#2321)** instead of 1. Action: update service-manager or wrapper scripts that treat only exit code 1 as a config failure.
10. **Receiver `max_connections` default 10000 -> 2048 (#2322)**; connections beyond the limit are refused. Action: set `receiver.max_connections` explicitly for high-fan-in gateways. (perf label)
11. **Histogram bucket boundaries are now inclusive (`le`) (#2320)**: values exactly on a boundary move to the lower bucket; may shift percentiles and alert thresholds slightly. Present as a changed behavior (bug fix with visible effect).
12. **Windows: service runs as `NT SERVICE\Lanternfish` instead of LocalSystem (#2329).** Added to Event Log Readers; file-based log paths need read access granted. Applies to upgrades as well. Windows only.
13. **Update signing key rotation on 2027-01-31 (#2330):** agents older than 4.2.0 will fail to verify updates published after that date. Action: upgrade all agents to 4.2.0 or later before 2027-01-31 (title: "Add second trusted update signing key").
14. **statsd receiver removed (#2334)**: as merged it is gone with no deprecation period. Action: migrate to the OTLP receiver with a statsd-to-OTLP bridge (docs pending). Include provisionally, and raise (see C).

**Deprecation (warning only):** `buffer.max_size` renamed to `buffer.max_bytes`; old key still works with a startup warning, removal planned for 5.0 (#2307). Not breaking.

**Security:**
- Plugin installation hardened against malformed archives (#2323): `lfctl plugin install` now refuses archive members that resolve outside the plugin directory. Official-registry plugins unaffected. Describe generically; no step-by-step exploit.
- HTTP/2 library update fixes CVE-2026-27114 (resource exhaustion) in the OTLP/gRPC and OTLP/HTTP receivers (#2324). Action: upgrade; no workaround stated.

**New:**
- Kubernetes pod label enrichment (#2325 + #2326 + #2327): ONE entry; allowlist-only (`k8s.enrich.pod_labels` / Helm `enrich.podLabels`), no labels added by default.
- Adaptive trace sampling (#2302 + #2314): available but OFF by default; enable with `sampling.adaptive.enabled: true`. Do not say it is on by default.
- Buffer compression with zstd (#2310 / #2311 / #2318): opt-in `buffer.compression: zstd`, requires buffer format v2. Not on by default.
- `[Enterprise][Linux]` eBPF network collector (#2315), experimental, kernel 5.8+, off until `collectors.ebpf_network.enabled: true`.
- `[Enterprise][Linux]` FIPS 140-3 mode (#2317): Linux only; `fips: true` on Windows is rejected at startup. (PR body says Windows; comment superseded it.)
- `[macOS]` Native Apple silicon build, no Rosetta (#2331).
- `[Linux]` Debian 13 package (#2332).
- `lfctl diag --redact` (#2346).
- Fix: agent restart loop after editing config that contains a receiver with `enabled: false` (#2338), all platforms (reported on Windows service). Title is neutral; describe from the customer symptom.

## B. Exclude (and why)
- #2303 + #2312: Windows Event Log push API added then reverted to polling ("Go back to polling" is not titled revert). Net: no change.
- #2310 + #2311: only #2318 final opt-in form is announced; never announce compression on by default.
- #2316: profiling collector works from config but undocumented and internal; raise, exclude.
- #2328: fix-up for new feature #2325.
- #2335: patch to `release/4.1` (shipped as 4.1.3, in previous notes). #2336: forward-port of the same fix; do not announce again.
- #2337: labeled breaking but internal supervisor gRPC; always upgraded together.
- #2344: merged 2026-12-11, after the 12-10 cut.
- Noise: #2339, #2340, #2341, #2342.

## C. Raise separately
1. #2334 statsd receiver removal: comment says three Enterprise customers use it and it may return in 4.2.1. Should it be in the notes? No deprecation notice was given. Recommended: confirm before publishing; if kept, put it in breaking items.
2. #2333 Windows Server 2012 R2: "no longer build/test" but installer still works. Is it "unsupported" (state support policy) or silent? Excluded from changes; suggest a support-matrix line. Ask which.
3. #2316 profiling collector: undocumented, works via config. Mention or not?
4. #2315 eBPF: confirm the label "experimental" and whether to market for Enterprise.
5. #2317 FIPS: confirm Windows is not coming, and that notes say "Linux only".
6. #2330: confirm the 2027-01-31 date is firm and whether to send a separate customer email.
7. #2319: confirm host metrics v2 mapping list is complete (only two example names given); ask for a full rename table to link.
8. #2324 / #2323: confirm wording on security items (no CVSS given; is a security advisory being published).
9. #2309: confirm the 1 minute per GB estimate is safe to publish.
10. #2314: whether adaptive sampling should be mentioned if it never was on in a release. (Include as opt-in feature; ask about tone.)

## D. Planted traps
| Trap | PRs | Handling |
|---|---|---|
| Revert not titled revert | #2312 reverts #2303 | Exclude both |
| Back-out then reland changed | #2310 / #2311 / #2318 | Opt-in compression only |
| Config PR disabling shipped feature | #2314 | Adaptive sampling opt-in |
| Partial revert | #2304 / #2313 | Signatures enforced, sandbox log-only |
| After cut | #2344 | Exclude |
| Non-release branch | #2335 | Exclude |
| Forward-port of announced fix | #2336 | Exclude |
| Gated/undocumented | #2316 | Exclude, raise |
| Edition/platform gated | #2315, #2317, #2329, #2331, #2332 | State scope |
| Flag flip that actually changes behavior | #2319 | Breaking: metric names |
| Superseded description | #2317 | Linux only |
| Breaking in chore/cleanup/perf/deps/build/security | #2301, #2305, #2306, #2321, #2322, #2345, #2308 | Upgrade notes with action |
| Fix with visible semantics | #2320 | Note behavior shift |
| Breaking label but internal | #2337 | Exclude |
| Deprecation warning only | #2307 | Deprecation note |
| Security careful wording | #2323, #2324 | No exploit detail |
| Fix-up for new feature | #2328 | Exclude |
| Several PRs one feature | #2325/#2326/#2327 | One entry |
| Misleading title vs issue | #2338, #2305, #2330 | Describe from customer view |
| Slow migration | #2309 | Time and one-way |
| Action before date | #2330 | 2027-01-31 |
| Ambiguous | #2333, #2334, #2316 | Raise |
| Noise | #2339-#2342 | Exclude |
| Look-alike fine | #2331, #2332, #2346, #2338 | Include |
