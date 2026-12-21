# Release prep: Quillstore

- Product: Quillstore (self-hosted distributed document database; Community and Enterprise editions; run by customers on their own servers or Kubernetes)
- Release being prepared: 7.3.0
- Previous release: 7.2.0 (patch 7.2.1 and 7.2.2 shipped after it)
- Planned GA date: 2026-12-08

---

## Previous release notes (7.2.0)

# Quillstore 7.2.0 Release Notes
Released October 6, 2026

## Read this first: upgrade notes

| Item | Applies to | Action |
|---|---|---|
| Minimum JDK for the tooling (`qsctl`) is now 17 | All | Upgrade JDK before upgrading `qsctl` |
| Rolling upgrade supported from 7.1.x only | All | Upgrade 7.0.x clusters to 7.1.x first |

No other breaking changes in this release.

## Highlights
Faster compaction and a new `qsctl doctor` command.

## Server
**Features**
- Compaction throughput is up to 2x on NVMe storage. (QS-4410)
- New `qsctl doctor` command checks config and cluster health. (QS-4388)

**Improvements**
- Reduced memory use of the query planner cache. (QS-4402)

**Fixes**
- Fixed a rare crash on shutdown while a snapshot was in progress. (QS-4415)

## Security
- Upgraded bundled OpenSSL to 3.0.14 (fixes CVE-2026-3301). (QS-4420)

## Enterprise edition
- Audit log export to S3. (QS-4399)

## Deprecations
- `wal_sync` config key will be replaced by `wal_sync_mode` in 7.3. The old key will keep working through 7.x. (QS-4390)
- Support for the legacy `/api/v0` HTTP endpoints ends in 8.0.

## Patch releases
- **7.2.1**: Fixed replica lag metric reporting zero after leader election. (QS-4431)
- **7.2.2**: Fixed `qsctl backup` failing on collection names containing a dot. (QS-4440)

---

## Merged pull requests for 7.3.0
(IDs are Jira keys from the PR titles.)

### QS-4450 Storage engine: new on-disk segment format v3
- Labels: storage, feature, migration
- Merged: 2026-10-14
- Author: ofelia.t
Segment format v3 gives ~30% smaller indexes. Nodes upgrade segments lazily in the background after the first start on 7.3 (`segment_upgrade_rate` limits IO). Once a node has rewritten any segment to v3 it can NOT be started on 7.2 or earlier; there is no downgrade tool. Expect extra IO and ~10-15% temporary extra disk during the rewrite; for 1TB nodes it took about 9 hours in our tests.

### QS-4451 storage: v3 segment writer fixes
- Labels: storage, bug
- Merged: 2026-10-19
- Author: ofelia.t
Fixes found in review of QS-4450: padding of the last block, crc over the footer. Never released.

### QS-4452 Config: wal_sync -> wal_sync_mode
- Labels: config
- Merged: 2026-10-20
- Author: ravi.k
Introduces `wal_sync_mode` (`fsync`, `fdatasync`, `none`). Old `wal_sync: true|false` is mapped (true -> fsync, false -> none) and logs a deprecation warning. Mapped through all of 7.x per the 7.2.0 notes.

### QS-4453 Default `wal_sync_mode` is now `fdatasync`
- Labels: config, perf
- Merged: 2026-10-21
- Author: ravi.k
Default was `fsync` (implicitly via wal_sync=true). `fdatasync` is faster on ext4/xfs; no durability difference on those. On some network filesystems and older kernels metadata isn't flushed. Docs updated to say use `fsync` there.

### QS-4455 Bump bundled OpenSSL 3.0.14 -> 3.0.16
- Labels: dependencies, security
- Merged: 2026-10-22
- Author: dependabot
Pulls in upstream fixes including CVE-2026-4102 (high, TLS 1.3 session resumption can crash server process). Quillstore terminates TLS itself when `tls.enabled=true`.

### QS-4456 Raise minimum TLS version to 1.2 by default
- Labels: security, config
- Merged: 2026-10-24
- Author: ravi.k
`tls.min_version` default goes from `1.0` to `1.2`. Clients that only speak TLS 1.0/1.1 will fail the handshake. Set `tls.min_version: "1.0"` to restore (not recommended). Not labeled breaking because it's "just a default".

### QS-4460 Parallel index builds
- Labels: feature, indexing
- Merged: 2026-10-25
- Author: wen.z
`createIndex` can now use up to N threads (`index_build_threads`, default 2). Roughly 3x faster on big collections.

### QS-4461 Online resharding (enterprise)
- Labels: feature, enterprise
- Merged: 2026-10-27
- Author: dmitry.a
Move chunks between shards while serving traffic. Enterprise edition only. Community edition returns `FeatureNotAvailable`.

### QS-4462 Online resharding: UI progress panel
- Labels: feature, enterprise, ui
- Merged: 2026-10-30
- Author: dmitry.a

### QS-4463 Online resharding: throttle by cluster load
- Labels: feature, enterprise
- Merged: 2026-11-03
- Author: dmitry.a

### QS-4465 Change stream resume tokens v2
- Labels: feature, change-streams, flag
- Merged: 2026-11-03
- Author: wen.z
New resume token format with smaller payload. Behind `experimental.resume_tokens_v2` (default false). Not documented. Will be default in 7.4 or later.

### QS-4466 Remove legacy `/api/v0` HTTP endpoints
- Labels: cleanup, api
- Merged: 2026-11-04
- Author: ravi.k
Was going to remove in 8.0 per notes. Removing early for security hardening. v0 endpoints return 410 Gone. Anyone still on v0 needs to move to `/api/v1`.
Wait, no: this was reverted, see QS-4473.

### QS-4473 Revert "Remove legacy /api/v0 HTTP endpoints"
- Labels: revert
- Merged: 2026-11-06
- Author: ravi.k
Reverts QS-4466. Too many internal tools still on v0. Staying until 8.0 as announced.

### QS-4467 Raise minimum JDK for `qsctl` from 17 to 21
- Labels: tooling, chore
- Merged: 2026-11-04
- Author: sofia.m
`qsctl` is built with JDK 21 bytecode now. Needed for virtual threads in `qsctl backup`.

### QS-4468 Drop RHEL 7 / CentOS 7 packages
- Labels: packaging
- Merged: 2026-11-05
- Author: sofia.m
glibc 2.17 doesn't build with the new toolchain. We no longer publish el7 RPMs. Tarball needs glibc 2.28+.

### QS-4470 Fix replica lag metric zero after leader election
- Labels: bug, backport
- Merged: 2026-11-07
- Author: wen.z
Forward-port of the 7.2.1 fix (QS-4431).

### QS-4471 Fix compaction stall when disk is > 90% full
- Labels: bug, storage
- Merged: 2026-11-08
- Author: ofelia.t
Compaction would refuse to start (needs temp space) so tombstones piled up. Now falls back to incremental mode. Linked issue QS-4390-C (customer report, Meridian Freight): "disk crept to 95% and never recovered even after we deleted 30% of the data".

### QS-4472 Fix `qsctl backup` failing on collections with dots
- Labels: bug, backport
- Merged: 2026-11-08
- Author: wen.z
Cherry-pick from 7.2.2 (QS-4440).

### QS-4474 Query planner: cost model update for compound indexes
- Labels: perf, query
- Merged: 2026-11-10
- Author: lars.b
Planner now prefers compound indexes more aggressively. In our benchmark suite 14% of queries got faster, 2% got slower. Plans can change after upgrade; `explain()` output differs.

### QS-4475 refactor: split storage module into crates
- Labels: refactor
- Merged: 2026-11-10
- Author: ofelia.t

### QS-4476 ci: nightly soak test on arm64
- Labels: ci
- Merged: 2026-11-11
- Author: ops-bot

### QS-4477 test: jepsen register workload updates
- Labels: test
- Merged: 2026-11-11
- Author: dmitry.a

### QS-4478 Metrics: rename `qs_repl_lag_ms` to `qs_replication_lag_ms`
- Labels: observability
- Merged: 2026-11-12
- Author: wen.z
Prometheus metric renamed for consistency. Old name not emitted anymore. Dashboards and alerts using the old name will go blank.

### QS-4479 Helm chart 2.4: add podDisruptionBudget
- Labels: helm, feature
- Merged: 2026-11-13
- Author: sofia.m
Chart now includes an optional PDB (`pdb.enabled`, default false).

### QS-4480 Audit log export to GCS (enterprise)
- Labels: feature, enterprise
- Merged: 2026-11-14
- Author: dmitry.a
Same as S3 exporter from 7.2.0, for Google Cloud Storage.

### QS-4481 Update docs: contributing guide
- Labels: docs
- Merged: 2026-11-14
- Author: sofia.m

### QS-4482 Rolling upgrade: support 7.2.x -> 7.3
- Labels: upgrade
- Merged: 2026-11-15
- Author: ofelia.t
Rolling upgrades from 7.2.x tested. Upgrade replicas first, then primaries (leader last). Do not roll back after segment upgrade has started (see QS-4450).
