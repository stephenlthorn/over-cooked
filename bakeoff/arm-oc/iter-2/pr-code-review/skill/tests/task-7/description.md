# POS product sync, coupon redemption limits, and integer prices

## Summary

Work for the in-store POS rollout. Three pieces:

1. **Product sync (`POST /v2/sync/products`)**: POS terminals keep a local copy of the catalog and edit it offline (prices, stock counts). When a terminal reconnects it uploads its queued changes as batches of up to 500 items, each stamped with the terminal's `client_updated_at`. The endpoint upserts on `(org_id, sku)`. Newest write wins: we store the client timestamp in `products.updated_at`, so a later edit always replaces an earlier one. Duplicate SKUs inside one batch are collapsed to the latest first (Postgres refuses to touch the same row twice in one `ON CONFLICT` statement).
2. **Coupons with a redemption cap**: `POST /v2/coupons/redeem` increments `redemption_count` up to `max_redemptions`. The last-redemption race (two checkouts at the same moment) is handled with a per-coupon `asyncio.Lock` held across the read, check and commit, so exactly `max_redemptions` checkouts can ever succeed. Gift card spending is a single conditional `UPDATE ... WHERE balance_cents >= :amount`.
3. **Integer prices**: new `products.price_cents` column, backfilled from the float `price` column in batches of 5000 inside an `autocommit_block` so we never hold a long transaction on the 12M-row products table. A `CONCURRENTLY` index on `(org_id, updated_at)` supports the new `updated_since` filter.

Also: the legacy `/v1/products` endpoint gains `updated_since` (the mobile app uses it for incremental refresh), and `list_products` now accepts an optional org so the ops export CLI can dump everything (`export_all_products`, not exposed over HTTP). `org_id` is still passed by every API caller.

## Deployment notes

- Runs as 4 uvicorn workers per pod, 3 pods. No config changes.
- The mobile app 3.x still talks to `/v1` with the long-lived tokens it was issued before the March auth change. Those tokens do not carry an `org` claim, so the legacy auth dependency resolves the org from the user's default membership where it can (and leaves it unset when the user has none).
- Apply migration `0073` before rolling the pods.

## Testing

- Sync: insert, update, duplicates in one batch, naive timestamp rejected.
- Coupons: countdown to exhaustion, expiry, gift card spend/overspend, other org's coupon is unknown.
- v1: only the caller's org products come back; `updated_since` filter.
- Hammered the redeem endpoint with 50 concurrent requests against a coupon with `max_redemptions=10` on my laptop (single uvicorn process); exactly 10 succeeded.
- Spot-checked about 20 products after the backfill on staging: `price_cents` looked right.
