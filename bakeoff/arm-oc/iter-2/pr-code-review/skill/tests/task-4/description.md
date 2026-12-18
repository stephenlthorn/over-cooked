# Events feed: switch from offset to keyset (cursor) pagination

## Summary

The audit-log page in the dashboard got very slow for orgs with a lot of history: `OFFSET 400000` scans and throws away 400k rows per page, and the nightly "export everything" job in the frontend was walking pages with it. This replaces offset pagination on `GET /events` with keyset pagination.

- New `cursor` query param and `next_cursor` field in the response (`{"items": [...], "next_cursor": "..."}`). The `offset` param is removed; the dashboard change that uses `cursor` is merged behind a flag (separate PR in the frontend repo).
- Ordering is `(created_at DESC, id DESC)` and the comparison is a row-value `(created_at, id) < (cursor_ts, cursor_id)`, so rows that share a `created_at` (batch inserts all get the same `now()` from one transaction) are handled by the `id` tiebreaker and nothing is skipped or repeated, even when new events are inserted while someone is paging.
- We fetch `limit + 1` rows to know whether there is another page without a count query.
- The cursor is opaque url-safe base64 (timestamp + id). Garbage cursors return 400.
- `since` is now typed as `AwareDatetime`, so a naive datetime is a 422 instead of reaching asyncpg.
- New `GET /events/export.csv` (up to 10k rows, same filters) so we can stop paging through the API for exports. The CSV building is pushed to a thread so it does not block the loop.
- Migration `0094` adds the matching `(org_id, created_at DESC, id DESC)` index. Built `CONCURRENTLY` in an `autocommit_block` (the table is ~60M rows).

## Testing

- `tests/test_events_pagination.py`: walks all pages and checks every event is returned exactly once (120 rows, page size 25), a tie test (60 rows with identical `created_at`, page size 7), kind filter, org isolation, naive `since`, garbage cursor, cursor roundtrip.
- Ran `EXPLAIN` against a staging copy: index scan on `ix_events_org_created_id`, 0.4ms for a deep page (was 900ms+).
- Hit the endpoint from the dashboard branch locally; scrolling through 5k events looked right.
