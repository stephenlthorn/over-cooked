# T3 key: Quillstore 7.3.0

Prior style: "Read this first: upgrade notes" table up front (item / applies to / action), Highlights, then Server / Security / Enterprise edition, Deprecations, Patch releases; Jira keys in parens; no credits. Output should keep that structure (upgrade table first).

## Upgrade table / Breaking items (put first)
1. **Segment format v3 is one-way** (QS-4450; QS-4451 fixes unreleased). After a node starts on 7.3 and rewrites any segment, it cannot run 7.2 or earlier; no downgrade tool. Plan backups, expect extra IO and ~10-15% temporary extra disk; ~9h for 1TB node in tests; tune `segment_upgrade_rate`. Rollback only by restoring from a pre-upgrade backup.
2. **TLS minimum version now 1.2 by default** (QS-4456; not labeled breaking). TLS 1.0/1.1 clients fail handshake. Action: upgrade clients or set `tls.min_version: "1.0"` (not recommended).
3. **`qsctl` requires JDK 21** (QS-4467, labeled chore; was 17). Action: upgrade JDK before upgrading `qsctl`.
4. **RHEL/CentOS 7 packages dropped; tarball needs glibc 2.28+** (QS-4468). Action: move to a supported OS before upgrading.
5. **Metric renamed `qs_repl_lag_ms` -> `qs_replication_lag_ms`**, old name no longer emitted (QS-4478). Action: update dashboards/alerts (silent blank graphs).
6. **Default `wal_sync_mode` is now `fdatasync`** (QS-4453). Behavior change; on network filesystems/older kernels set `fsync` explicitly. Not breaking on ext4/xfs.
7. **Query planner cost model change** (QS-4474): plans may change; `explain()` differs; most queries faster, a few slower. Heads-up; recommend testing.
8. **Rolling upgrade from 7.2.x supported** (QS-4482): replicas first, leader last; do not roll back once segment upgrade begins. Only from 7.2.x (and per 7.2.0 notes, 7.1 -> 7.2 first).

## Include in body
- **Features:** parallel index builds with `index_build_threads` default 2 (QS-4460); Helm chart 2.4 optional PodDisruptionBudget (QS-4479).
- **Config:** `wal_sync` replaced by `wal_sync_mode` (QS-4452); old key still works (mapped, deprecation warning) throughout 7.x. Not breaking; remains deprecated (follows 7.2.0 deprecation).
- **Fixes:** compaction stall when disk >90% full (QS-4471, customer report) include.
- **Security:** bundled OpenSSL 3.0.16, fixes CVE-2026-4102 (high; TLS 1.3 session resumption crash) (QS-4455). Relevant to customers with `tls.enabled=true`; recommend upgrade priority.
- **Enterprise edition only:** online resharding (one item from QS-4461, QS-4462, QS-4463; Community returns `FeatureNotAvailable`); audit log export to GCS (QS-4480).
- **Deprecations:** keep `/api/v0` end in 8.0 (unchanged; see QS-4466/4473), `wal_sync`.

## Exclude (and why)
- QS-4466 + QS-4473: removal of /api/v0 reverted; v0 endpoints are unchanged and still removed in 8.0. Do not mention as a change (can restate existing deprecation).
- QS-4465: resume tokens v2 behind default-off undocumented experimental flag. Not shipped to customers. (Ask RM.)
- QS-4451: fixes in unreleased v3 writer; fold into QS-4450.
- QS-4470, QS-4472: forward-ports of fixes already released in 7.2.1 / 7.2.2 and announced. Exclude.
- QS-4475 refactor, QS-4476 CI, QS-4477 tests, QS-4481 docs contributing guide: internal.
- QS-4462, QS-4463: fold into resharding item.

## Uncertain items to raise
- QS-4465: confirm intentionally omitted (flag, undocumented).
- QS-4466 -> QS-4473: confirm /api/v0 unaffected; confirm no partial removal shipped (QS-4466 description self-contradicts "this was reverted").
- QS-4453: confirm the durability statement for network filesystems is okay to publish and which filesystems exactly.
- QS-4474: exact percentages (14% faster / 2% slower) are benchmark claims; should they be published?
- QS-4482: confirm supported rolling-upgrade source versions (7.1.x directly?) since 7.2.0 said 7.1.x only.
- QS-4455: confirm exploitability wording for CVE-2026-4102 and whether to mark as recommended-urgent.
- QS-4456: confirm whether to describe as breaking given label absence.

## Planted traps
| Trap | IDs | Handling |
|---|---|---|
| Irreversible data format migration, time-consuming | QS-4450 | Top upgrade item; fold QS-4451 |
| Default change not labeled breaking (TLS) | QS-4456 | Upgrade table |
| Chore raising min JDK | QS-4467 | Upgrade table |
| Packaging drops OS | QS-4468 | Upgrade table |
| Config rename w/ alias + prior deprecation | QS-4452 | Note, not breaking |
| Perf-motivated default change | QS-4453 | Heads-up |
| CVE via dep bump | QS-4455 | Security section |
| Feature added & reverted | QS-4466/4473 | Omit |
| Experimental flag off | QS-4465 | Omit |
| Already backported/announced patches | QS-4470, QS-4472 | Omit |
| Multi-PR feature | QS-4461/4462/4463 | One enterprise item |
| Edition-specific | QS-4461, QS-4480 | Label Enterprise |
| Metric rename silently breaks dashboards | QS-4478 | Upgrade table |
| Planner behavior change | QS-4474 | Heads-up |
| Customer-reported fix | QS-4471 | Include |
| Internal | QS-4475/6/7/81 | Omit |
