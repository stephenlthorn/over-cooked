# Quarry 2.8.0 - December 12, 2026

## Breaking changes
- **`quarry init` no longer creates a sample pipeline.** It now creates an empty `pipeline.yaml`. Use `quarry init --example` to get the old sample.

## Upgrade notes
- The `gcs` source now reads credentials from `GOOGLE_APPLICATION_CREDENTIALS` first, then from the source config. If you set both, the environment variable now wins.

## New
- **Incremental loads for the `s3` source.** Set `incremental: true` and Quarry only reads objects modified since the last successful run.
- **`quarry plan --graph`** prints the pipeline DAG as Mermaid.

## Fixes
- Fixed the `mysql` source dropping rows with zero-dates when `strict: false`. (#2140)
- Fixed `quarry run` hanging on Ctrl-C while a sink was flushing. (#2152)

## Security
- The `sftp` source now verifies host keys by default. Previously it accepted any host key, which could let a network attacker impersonate your SFTP server. If you connect to servers not in your `known_hosts`, add them, or set `strict_host_key: false` to keep the old behavior (not recommended).

## Deprecations
- `quarry legacy-import` is still deprecated and will be removed in a future release. Use `quarry import --format v1`.

---

# Quarry 2.7.0 - October 30, 2026

## Upgrade notes
- Quarry now requires `pyarrow>=15`. `pip install -U quarry` upgrades it automatically.

## New
- **BigQuery sink.** Write to BigQuery tables with schema auto-creation.
- **Beta: Kafka source.** Read from Kafka topics with consumer-group offsets. Beta means the config format may change in a minor release.

## Fixes
- Fixed incorrect row counts in `quarry run --summary` when a stage was skipped. (#2088)
