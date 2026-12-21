# Release notes request: Lanternfish Agent 4.2.0

**Product:** Lanternfish Agent (on-prem observability agent: collects logs, metrics, and traces from hosts and Kubernetes nodes and forwards them to Lanternfish Cloud or any OTLP/syslog backend). Editions: Community and Enterprise. Platforms: Linux (deb, rpm, tarball), Windows (MSI), macOS (pkg), Kubernetes (Helm chart).
**Release:** 4.2.0
**Previous release:** 4.1.0 (patches 4.1.1, 4.1.2, 4.1.3 since)
**Release branch:** `main`, cut 2026-12-10, tag `v4.2.0-rc.1`
**Packages published:** 2026-12-15
**Audience:** Sysadmins and platform engineers who run the agent on their own infrastructure
**PR source:** all PRs merged since the 4.1.0 cut (2026-11-02), exported from GitHub, in order. Base branch shown per PR; the patch branch is `release/4.1`.

---

## Previous release notes (for style)

# Lanternfish Agent 4.1

Lanternfish 4.1 is about getting data out of places that used to be awkward. It adds a journald reader that keeps its place across restarts, a preview of the next-generation host metrics, and a much quieter startup on large Kubernetes nodes. If you run the agent on Windows, there is also a new installer experience.

## Upgrade notes

Read these before you roll 4.1 out. None of them is hard, but each one will surprise you if you skip it.

- **Config check before upgrade.** Run `lfctl config check --target 4.1` on a copy of your config. In 4.1 the `tls.min_version` option is validated, and a value of `1.0` or `1.1` is now an error rather than a silent upgrade to 1.2.
- **Windows.** The MSI now installs to `C:\Program Files\Lanternfish` by default. Upgrades in place keep your existing install path.

## What's new

**Collection**
- `[Linux]` A journald reader that persists its cursor, so restarts no longer replay or skip entries.
- `[All]` Host metrics v2 is available as a preview. Set `host_metrics.version: 2` to try it. It will become the default in a later release.
- `[Enterprise]` Fleet-wide config push from Lanternfish Cloud, with staged rollout by label.

**Pipeline**
- `[All]` New `filter` processor with a small expression language.
- `[All]` Retries now use jittered backoff, capped at 60 seconds.

**Operations**
- `[All]` `lfctl diag` collects a support bundle in one command.
- `[Kubernetes]` Startup on nodes with more than 200 pods is roughly 5 times faster.

## Fixes

- Fixed a crash when a log file was rotated while the tailer was mid-read.
- Fixed `lfctl status` reporting a stopped agent as running on macOS.

## Patch releases

**4.1.1 (2026-11-09)**: Fixed the Helm chart rendering an invalid `securityContext` on Kubernetes 1.30.
**4.1.2 (2026-11-18)**: Fixed `lfctl diag` omitting rotated logs.
**4.1.3 (2026-11-26)**: Fixed a memory leak in the journald reader when a unit produced very long lines (#2335).

---

## Merged pull requests

### #2301 Build release binaries on manylinux_2_28
Labels: `build`
Base: `main` | Merged: 2026-11-04 | Author: @hnakamura
Switches the Linux build image from manylinux2014 to manylinux_2_28. The binaries now require glibc 2.28 or newer (was 2.17). Needed to pick up the newer eBPF toolchain.

### #2302 Adaptive trace sampling
Labels: `feature`, `pipeline`
Base: `main` | Merged: 2026-11-05 | Author: @cbaker
Adds `sampling.adaptive` which adjusts the trace sampling rate to hold output at a target spans-per-second. Enabled by default with a target of 500 spans/sec.

### #2303 Windows Event Log: use EvtSubscribe push API
Labels: `feature`, `windows`
Base: `main` | Merged: 2026-11-05 | Author: @tmoreau
Replaces polling with the push subscription API for lower latency and CPU use.

### #2304 Enable strict plugin sandbox and plugin signature verification
Labels: `security`, `plugins`
Base: `main` | Merged: 2026-11-06 | Author: @hnakamura
Plugins now run in a restricted sandbox (no outbound network, read-only filesystem except the plugin data dir), and unsigned plugins are refused at load time.

### #2305 Update logging dependencies
Labels: `dependencies`
Base: `main` | Merged: 2026-11-06 | Author: @cbaker
Bumps zap to 1.27 and, while there, switches the agent's own log output default from `text` to `json` (`log.format`). Journald and Windows Event Log sinks are unaffected.

### #2306 Tighten admin listener defaults
Labels: `chore`, `security`
Base: `main` | Merged: 2026-11-09 | Author: @hnakamura
The admin/metrics endpoint (port 9102, serves `/metrics`, `/healthz`, and the support UI) now binds to `127.0.0.1` by default. It previously bound to `0.0.0.0`. Set `admin.listen` to restore remote access.

### #2307 Rename `buffer.max_size` to `buffer.max_bytes`
Labels: `cleanup`, `config`
Base: `main` | Merged: 2026-11-09 | Author: @cbaker
The old key is still accepted and maps to the new one; the agent logs a deprecation warning at startup. Removal is planned for 5.0.

### #2308 Remove `output.legacy_syslog`
Labels: `cleanup`, `config`
Base: `main` | Merged: 2026-11-10 | Author: @cbaker
Removes the legacy syslog output deprecated in 3.8. Configs that still use it fail validation at startup. Replacement: `output.syslog` (supports RFC 5424 and TCP/TLS).

### #2309 Disk buffer format v2
Labels: `feature`, `storage`
Base: `main` | Merged: 2026-11-11 | Author: @tmoreau
New on-disk format with per-segment checksums. On first start, an existing v1 buffer is converted in place. The conversion is one-way and takes roughly 1 minute per GB of buffered data, during which the agent does not accept new data. 4.1 and earlier cannot read v2 buffers.

### #2310 Compress disk buffer with zstd
Labels: `feature`, `storage`
Base: `main` | Merged: 2026-11-12 | Author: @tmoreau
Buffer segments are compressed with zstd by default.

### #2311 Back out buffer compression
Labels: `stability`
Base: `main` | Merged: 2026-11-13 | Author: @tmoreau
CPU spike on small edge devices. Removes the compression path entirely for now.

### #2312 Go back to polling for Windows Event Log
Labels: `windows`
Base: `main` | Merged: 2026-11-13 | Author: @tmoreau
The push API drops events on channel rollover. Restores the 4.1 polling reader.

### #2313 Plugin sandbox: log violations instead of blocking
Labels: `plugins`
Base: `main` | Merged: 2026-11-16 | Author: @hnakamura
Several popular plugins need outbound network access. The sandbox now logs violations but does not enforce them. Signature verification (#2304) is unchanged and still enforced. Set `plugins.require_signature: false` to load unsigned plugins.

### #2314 Set `sampling.adaptive.enabled` default to false
Labels: `config`
Base: `main` | Merged: 2026-11-17 | Author: @cbaker
Adaptive sampling is now off unless enabled. Users who set `sampling.adaptive.enabled: true` get the feature as in #2302.

### #2315 eBPF network collector
Labels: `feature`, `collection`, `enterprise`
Base: `main` | Merged: 2026-11-17 | Author: @hnakamura
Collects per-connection network metrics using eBPF. Linux kernel 5.8 or newer. Enterprise edition only. Marked experimental: must be turned on with `collectors.ebpf_network.enabled: true`.

### #2316 Continuous profiling collector
Labels: `feature`, `collection`
Base: `main` | Merged: 2026-11-18 | Author: @cbaker
Adds `profiling.enabled` (default false). Works if set in the config file, but there is no documentation and no Cloud UI yet. Used internally for dogfooding.

### #2317 FIPS 140-3 mode
Labels: `feature`, `security`, `enterprise`
Base: `main` | Merged: 2026-11-18 | Author: @hnakamura
Description: Adds `fips: true`, which restricts the agent to FIPS-validated crypto on Linux and Windows.
Comment (@hnakamura, 11-24): UPDATE. The Windows crypto module is not validated yet. Windows support is dropped from this PR. FIPS mode is Linux only, and `fips: true` on Windows is rejected at startup.

### #2318 Buffer compression: make it opt-in
Labels: `feature`, `storage`
Base: `main` | Merged: 2026-11-20 | Author: @tmoreau
Re-adds zstd compression, this time off by default. Enable with `buffer.compression: zstd`. Requires buffer format v2.

### #2319 Make host metrics v2 the default
Labels: `collection`
Base: `main` | Merged: 2026-11-19 | Author: @cbaker
Flips `host_metrics.version` default from 1 to 2. v2 uses OpenTelemetry semantic-convention names (for example `host.cpu.pct` becomes `system.cpu.utilization`, and `host.mem.used_bytes` becomes `system.memory.usage`). Set `host_metrics.version: 1` to keep the old names. v1 will be removed in 5.0.

### #2320 Fix histogram bucket boundaries
Labels: `bug`, `metrics`
Base: `main` | Merged: 2026-11-19 | Author: @cbaker
Bucket upper bounds were exclusive; Prometheus and OTLP define them as inclusive (`le`). Values exactly on a boundary now land in the lower bucket.

### #2321 Use exit code 78 for invalid configuration
Labels: `cleanup`
Base: `main` | Merged: 2026-11-20 | Author: @hnakamura
The agent exited 1 for every startup failure. Config errors now exit 78 (EX_CONFIG), so init systems can distinguish them. Other failures still exit 1.

### #2322 Lower default receiver connection limit
Labels: `perf`
Base: `main` | Merged: 2026-11-20 | Author: @cbaker
`receiver.max_connections` default goes from 10000 to 2048 to reduce memory on small hosts. Connections over the limit are refused.

### #2323 Plugin installer: validate archive paths
Labels: `security`, `plugins`
Base: `main` | Merged: 2026-11-23 | Author: @hnakamura
`lfctl plugin install` extracted archive members without checking that the resolved path stayed under the plugin directory, so a crafted archive could write files outside it. Now rejects any member that resolves outside. Plugins from the official registry are unaffected.

### #2324 Bump golang.org/x/net to v0.34.0
Labels: `dependencies`, `security`
Base: `main` | Merged: 2026-11-23 | Author: dependabot
Fixes CVE-2026-27114 (HTTP/2 resource exhaustion). The OTLP/gRPC and OTLP/HTTP receivers accept HTTP/2 and are affected in earlier versions.

### #2325 Kubernetes pod label enrichment (collector)
Labels: `feature`, `kubernetes`
Base: `main` | Merged: 2026-11-24 | Author: @tmoreau
Adds pod labels as attributes on logs, metrics, and traces collected on the node.

### #2326 Kubernetes pod label enrichment (config)
Labels: `feature`, `kubernetes`
Base: `main` | Merged: 2026-11-24 | Author: @tmoreau
`k8s.enrich.pod_labels` accepts an allowlist (default: none, labels are only added when listed).

### #2327 Kubernetes pod label enrichment (Helm)
Labels: `feature`, `kubernetes`
Base: `main` | Merged: 2026-11-25 | Author: @cbaker
Helm chart value `enrich.podLabels`.

### #2328 Fix nil panic in pod label enrichment
Labels: `bug`, `kubernetes`
Base: `main` | Merged: 2026-11-25 | Author: @tmoreau
Panic when a pod had no labels. Found in testing of #2325.

### #2329 MSI: run the service as a virtual account
Labels: `windows`, `installer`
Base: `main` | Merged: 2026-11-26 | Author: @tmoreau
The service now runs as `NT SERVICE\Lanternfish` instead of `LocalSystem`. The installer adds it to the *Event Log Readers* group. Log files read from disk need read access granted to this account. Applies to new installs and upgrades.

### #2330 Add second trusted update signing key
Labels: `security`, `updater`
Base: `main` | Merged: 2026-11-27 | Author: @hnakamura
Adds a second public key to the built-in trust store. On 2027-01-31 Lanternfish Cloud's update channel will start signing with the new key only. Agents older than 4.2.0 only trust the old key and will fail to verify updates published after that date.

### #2331 macOS: native Apple silicon build
Labels: `feature`, `macos`
Base: `main` | Merged: 2026-11-30 | Author: @cbaker
Universal pkg with a native arm64 binary. No longer requires Rosetta.

### #2332 Add Debian 13 package
Labels: `packaging`
Base: `main` | Merged: 2026-11-30 | Author: @hnakamura

### #2333 Drop Windows Server 2012 R2 from installer matrix
Labels: `windows`, `installer`
Base: `main` | Merged: 2026-12-01 | Author: @tmoreau
We no longer build or test on 2012 R2 (end of extended support). The MSI itself has no OS check and will still install; no functional change is made.

### #2334 Remove statsd receiver
Labels: `cleanup`, `collection`
Base: `main` | Merged: 2026-12-01 | Author: @cbaker
Deletes the statsd receiver. Replacement: the OTLP receiver with a statsd-to-OTLP bridge (docs pending).
Comment (@dmoss, 12-02): Sales says three Enterprise customers use this in production. We may need to put it back in 4.2.1. Not decided.

### #2335 Fix memory leak in journald reader
Labels: `bug`, `linux`
Base: `release/4.1` | Merged: 2026-11-12 | Author: @hnakamura
Released as 4.1.3.

### #2336 Forward-port: fix memory leak in journald reader
Labels: `bug`, `linux`
Base: `main` | Merged: 2026-11-30 | Author: @hnakamura
Cherry-pick of #2335 to `main`.

### #2337 Rename supervisor gRPC API
Labels: `breaking-change`, `internal`
Base: `main` | Merged: 2026-12-02 | Author: @cbaker
`lf.supervisor.v1` -> `lf.supervisor.v2` between the agent and its supervisor process. They are always upgraded together.

### #2338 Fix restart loop on config reload
Labels: `bug`
Base: `main` | Merged: 2026-12-03 | Author: @tmoreau
If a reloaded config contained a receiver with `enabled: false`, the agent exited and the service manager restarted it in a loop. Applies to all platforms.
Linked issue #2217 (customer, Windows service): "Agent restarts every few seconds after editing config".

### #2339 Bump google.golang.org/protobuf
Labels: `dependencies`
Base: `main` | Merged: 2026-12-03 | Author: dependabot

### #2340 Docs: fix typos in install guide
Labels: `docs`
Base: `main` | Merged: 2026-12-04 | Author: @dmoss

### #2341 Fix flaky TestBufferFlush
Labels: `tests`
Base: `main` | Merged: 2026-12-04 | Author: @tmoreau

### #2342 Internal benchmark harness
Labels: `internal`
Base: `main` | Merged: 2026-12-05 | Author: @cbaker

### #2344 OpenTelemetry logs receiver
Labels: `feature`, `collection`
Base: `main` | Merged: 2026-12-11 | Author: @cbaker

### #2345 Config cleanup: reject unknown top-level keys
Labels: `cleanup`, `config`
Base: `main` | Merged: 2026-12-08 | Author: @hnakamura
Unknown top-level keys in the config file were logged as warnings and ignored. They are now a validation error and the agent will not start. Nested unknown keys are still warnings.

### #2346 `lfctl diag --redact`
Labels: `feature`, `cli`
Base: `main` | Merged: 2026-12-08 | Author: @dmoss
Masks hostnames, IP addresses, and tokens in the support bundle.
