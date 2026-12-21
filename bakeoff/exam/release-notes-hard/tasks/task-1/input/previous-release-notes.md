# Harborview 3.7.0 - December 1, 2026

## Before you upgrade
- **Helm: the `ingester.storage` block moved to `storage`.** The old key still works in 3.7 but logs a warning. Move it before 3.9, where the old key will be ignored.
- **Docker Compose users: the `hv-gateway` service is now called `gateway`.** Update any overrides that reference the old name.

## New
- **Alert silences from the alert list.** Silence a firing alert for 1h, 4h or 24h straight from Alerting > Alerts.
- **Tenant usage export.** Admins can download monthly ingest and query volume per tenant as CSV from Admin > Usage.

## Improvements
- Explore now remembers the last-used time range per data type.
- `hvctl` prints a clear error when it cannot reach the API, instead of a stack trace.

## Fixes
- Fixed ingesters failing to rejoin the ring after a node restart when `ingester.persistence.enabled: false`.
- Fixed log context view showing lines from the wrong stream when two streams shared a timestamp.

## Security
- Fixed an issue where a user with the Viewer role could read alert rule definitions of tenants they did not belong to through the rules API. We found no evidence it was used. No action is needed.

## Known issues
- Dashboards with more than 50 panels may time out while loading. Workaround: split large dashboards, or collapse rows so fewer panels load at once.

---

# Harborview 3.6.0 - October 27, 2026

## Before you upgrade
- **Harborview now requires PostgreSQL 14 or later for its metadata database.** Upgrade PostgreSQL before upgrading Harborview. 3.6 refuses to start on PostgreSQL 12 or 13.

## New
- **Trace search by duration.** Find traces slower than a threshold from the Traces tab.
- **Recording rules in the UI.** Create and edit recording rules from Alerting > Rules.

## Improvements
- Compactor uses about 30% less memory on tenants with many small blocks.

## Fixes
- Fixed `hvctl backup` skipping tenants created in the last hour.

## Deprecations
- The `ingester.storage` Helm block is deprecated in favor of `storage`. See the 3.7 notes when they ship.
