# Payouts: reserve funds, background worker, provider calls with timeouts and retries

## Summary

First cut of merchant payouts. A merchant admin requests a payout from a payout account; a background worker sends it to the payment provider (RailPay) and debits the account when the provider confirms.

### Request path (`POST /payouts`)
- Checks that the account belongs to the caller's org and that `balance - (sum of reserved/processing payouts)` covers the amount, then inserts a `reserved` payout. Nothing is debited yet; the reservation is the payout row itself, so cancel and failure are free (the row just stops counting).
- To keep concurrent requests from over-reserving, the account row is locked before the available balance is computed, so requests for the same account line up behind each other.
- `POST /payouts/{id}/cancel` flips `reserved` to `canceled` with a conditional UPDATE.

### Worker (`app/worker/payout_worker.py`)
- Four consumers in an `asyncio.TaskGroup`, started from the lifespan. Each claims one payout at a time with `FOR UPDATE SKIP LOCKED`, marks it `processing`, and calls the provider.
- **Crash recovery**: if a worker dies mid-payout (deploy, OOM), the row would be stuck in `processing`, so a claim is considered stale after `payout_lease_seconds` (60) and the row can be picked up again by any worker. Max 3 claims per payout.
- **Provider calls**: 30 second timeout per call (`asyncio.timeout`), up to 3 attempts for 5xx/transport errors with 10s then 20s backoff. A 4xx is a definitive rejection and fails the payout.
- **Timeouts are treated as failures**: if the provider does not answer within 30 seconds we mark the payout `failed`, which releases the reservation immediately so the merchant can retry from the UI. This is safe to do because every provider call carries an `Idempotency-Key`, so a late success on RailPay's side cannot turn into a duplicate payment.
- On success the payout is marked `paid` (conditional on it still being `processing`) and the account balance is debited in the same transaction.

### Misc
- Migration `0102` creates the two tables, a status CHECK, and a partial index for the active rows.
- `provider.py` maps 4xx to `ProviderRejected` and 5xx/transport errors to `ProviderUnavailable`.

## Testing

- Request/reserve arithmetic, cancel semantics, happy-path worker run, provider rejection leaves the balance alone, foreign org account returns 404.
- Ran the worker against RailPay's sandbox: 20 payouts, all paid, balances correct.
- Killed the worker process mid-run with `kill -9` and restarted: the stuck payout was picked up again after about a minute and completed.
