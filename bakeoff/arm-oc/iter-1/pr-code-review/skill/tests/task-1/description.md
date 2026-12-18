# Add spend, transfer and transaction history endpoints for credits

Part of the credits rollout (CRED-212). This adds the write side of the credits API on top of the existing `/credits/balance`.

## What changed

- `POST /credits/spend` - deducts credits from the caller's account and records a ledger row. Concurrency-safe: the whole thing happens in one transaction, so two requests cannot overspend the balance.
- `POST /credits/transfer` - moves credits between accounts. Both legs and both ledger rows commit together or not at all.
- `GET /credits/transactions` and `GET /credits/transactions/{tx_id}` - ledger history. A transaction is only visible to the account that owns it.
- `GET /credits/summary` - per-day net credit movement for charts.
- `GET /credits/pricing` - tier price list for the marketing site.
- `GET /credits/fx` - quotes a currency against USD so the billing page can show local prices.

## Testing

Added tests for spend, overdraft rejection, transfer and public pricing. Ran the suite locally against Postgres 15.

## Notes

Tier prices are derived from `RATE_CENTS` so we only change one number when pricing moves.
