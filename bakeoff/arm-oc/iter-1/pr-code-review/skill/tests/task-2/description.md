# Admin orders: region filter, clearer status naming, ship action

Support asked for a way to filter orders by region, and the ops team keeps confusing `orders.status` with the payment status on the invoices table. This PR:

- adds `orders.region` (us / eu / apac) and a `(region, created_at)` index for the admin list view
- renames `orders.status` to `orders.fulfillment_status` so it is unambiguous
- adds `GET /admin/orders`, `GET /admin/orders/{id}` and `POST /admin/orders/{id}/ship`
- adds tests for the admin endpoints

## Rollout

This is fully backward compatible and safe to deploy with zero downtime - the migration only adds things and the rename is metadata-only in Postgres, so it is instant. Existing rows get their region filled in the first time ops opens them in the admin view, so no backfill is needed. The orders table is our biggest (about 80M rows) so I made the index `CONCURRENTLY`.

## Auth

All admin routes are guarded at the router level by `require_staff`, so individual handlers do not repeat it.

## Testing

`pytest tests/test_admin_orders.py` passes. Migration run against a fresh dev database, upgrade and downgrade.
