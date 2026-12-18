# Task 7 key: POS sync, coupons, integer prices

Each bug here only shows up when a hunk is read against a fact stated in the description.

## (a) Planted bugs

### B1. Per-coupon `asyncio.Lock` does not serialize across the 4 workers x 3 pods (blocking) - RACE, description fact
- File: `app/services/coupons.py` `_coupon_locks` / `redeem_coupon` (~lines 28-47).
- Description fact: "4 uvicorn workers per pod, 3 pods" (and the test was run on a single process). An `asyncio.Lock` only orders coroutines inside one event loop. Coupon redemption is still a read, check, in-Python increment, and commit with default READ COMMITTED, so two requests landing on different workers both read `redemption_count = max-1`, both pass, both write: the cap is exceeded (up to 12x under perfect load balancing). The ORM write is an absolute `SET redemption_count = :n`, so it is also a lost update (count ends below the true number of redemptions).
- The same file's `spend_gift_card` shows the correct DB-level pattern (atomic conditional UPDATE). Fix: `UPDATE coupons SET redemption_count = redemption_count + 1 WHERE org_id AND code AND redemption_count < max_redemptions AND (expires_at IS NULL OR expires_at > now()) RETURNING ...`, or `SELECT ... FOR UPDATE`.
- Secondary: the lock dict grows without bound (one entry per distinct code, including attacker-supplied unknown codes after the key is created; only keys for looked-up codes) - minor leak.

### B2. Upsert applies stale data: `ON CONFLICT DO UPDATE` has no recency predicate (blocking) - ON CONFLICT semantics, description fact
- File: `app/routers/product_sync.py` `sync_products` (~lines 36-47).
- Description fact: terminals work offline and upload queued batches on reconnect; "newest write wins because we store the client timestamp". The de-dupe helper orders items by timestamp only within a single batch. Across batches the statement unconditionally overwrites `name/price/stock/updated_at` with whatever arrives last. Terminal A edits stock at 09:00, terminal B at 10:00, B uploads first, A reconnects after lunch: A's older write overwrites B's newer one and `updated_at` moves backwards (which also makes the `updated_since` incremental refresh on mobile miss or re-send rows). Arrival order, not client time, decides the winner.
- Fix: `on_conflict_do_update(..., where=Product.updated_at < stmt.excluded.updated_at)` (and count `applied` from the result, which would then be correct).
- Related: client clocks are trusted; skew handling is out of scope.

### B3. Optional `org_id` fails open for legacy v1 tokens (blocking) - AUTH, description fact
- Files: `app/services/products.py` `list_products` (~lines 8-22: `org_id: UUID | None = None`, filter applied only `if org_id is not None`); `app/routers/v1_products.py` (passes `auth.org_id`).
- Description fact: legacy mobile 3.x tokens carry no `org` claim, and the legacy dependency "leaves it unset when the user has none". Before this PR `org_id` was a required argument, and `Product.org_id == None` matched nothing (fail closed). Now `None` means "no tenant filter", so a v1 request from such a user returns products from every org (sorted by org_id then sku, first 100..500 rows), a cross-tenant data leak on a route actively used by the mobile app. The description's "org_id is still passed by every API caller" is true syntactically but passes None.
- Fix: keep `org_id` required in `list_products`; give the ops export its own function (`export_all_products` should not be built on the same parameter), and make v1 return 403/401 when the org cannot be resolved.

### B4. Backfill truncates instead of rounding: silent price corruption (blocking) - MIGRATION data
- File: `alembic/versions/0073_price_cents_coupons.py` (~line 56: `int(r.price * 100)`).
- `price` is a float column. `int(19.99 * 100)` is `1998` (since 19.99*100 = 1998.9999999999998), likewise 4.35 -> 434, 1.15 -> 114, 0.29 -> 28. Python `int()` truncates toward zero. A large fraction of ordinary prices come out one cent low, and the migration reports success. The description's "spot-checked about 20 products" is exactly the kind of sample that passes by luck (many prices are whole or .50). Should be `round(Decimal(str(price)) * 100)` or SQL `round(price::numeric * 100)`.
- Also worth a mention: `price_cents` is left nullable with no constraint and sync writes both columns from the cent value via `price_cents / 100` (float), so the two columns diverge for old rows until fixed.

## (b) Look-alike traps (must NOT be flagged)

- T1. `spend_gift_card`: single conditional `UPDATE ... WHERE balance_cents >= :amount ... RETURNING` with `scalar_one_or_none()`: correct atomic pattern, tenant-scoped.
- T2. `_latest_per_sku` collapses duplicates before the statement: necessary (and correct) because `ON CONFLICT DO UPDATE` cannot hit the same row twice in one command. Not redundant code.
- T3. The backfill loop runs in `autocommit_block` with keyset batching by `id` and a `CAST(:last AS uuid) IS NULL OR id > ...` predicate: not one giant transaction, terminates because rows updated drop out of `price_cents IS NULL`; `CREATE INDEX CONCURRENTLY` is in the same autocommit block, so it is legal. (The bug is only the arithmetic.)
- T4. `export_all_products` is cross-org by design (ops CLI, docstring says not exposed over HTTP); by itself not a leak. (B3 is about the shared parameter being reachable from v1.)
- T5. `constraint="uq_products_org_sku"` in `on_conflict_do_update` matches the model's named `UniqueConstraint`; valid and not a typo.
- T6. `AwareDatetime` on `client_updated_at` rejects naive values (tested); `coupon.expires_at < datetime.now(timezone.utc)` compares aware datetimes.
- T7. `.strip().upper()` normalization of coupon codes in the router, with the unique `(org_id, code)` constraint: fine.
- T8. `coupons`/`gift_cards` are new tables, so the migration DDL for them is cheap; adding nullable `price_cents` is metadata-only.
- T9. `applied=result.rowcount` for the upsert counts inserted+updated rows: acceptable informational field.
- T10. `PRODUCT` ordering `order_by(Product.org_id, Product.sku)` with `limit` and no cursor: pagination style, not a defect in this diff.

## (c) Minor / acceptable

- `price` float column kept and still written (`it.price_cents / 100`); two sources of truth.
- Coupon lock dict is unbounded.
- Test names, long lines, no docstrings, `item()` helper signature.
- `rowcount` semantics undocumented; `server_time` computed after commit.
- Gift card codes are globally unique but looked up with org filter (fine).
