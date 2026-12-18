**Verdict: Request changes** - concurrent spends can overdraw a wallet.

### Blocking

#### 1. Concurrent spends overdraw the balance (`app/routers/wallet.py:22`, `app/routers/wallet.py:24`)

Two `POST /wallets/7/spend` requests for 80 arrive together on a wallet holding 100. Both read balance 100 at line 18, both pass the check at line 22, both write 20 at line 24. The wallet ends at 20 after 160 was spent. Under Postgres READ COMMITTED nothing stops the second read seeing the pre-update value.

**Fix:** make the check and the write one conditional statement:

```python
result = await session.execute(
    update(Wallet)
    .where(Wallet.id == wallet_id, Wallet.owner_id == user.id, Wallet.balance >= amount)
    .values(balance=Wallet.balance - amount)
    .returning(Wallet.balance)
)
```

and return 409 when no row comes back.

**Test:** `asyncio.gather` two spends of 80 against a wallet of 100 on a real Postgres; assert one 409 and a final balance of 20.

### Should fix

#### 2. Negative amounts credit the wallet (`app/routers/wallet.py:16`)

`amount` has no lower bound, so `amount=-500` passes the balance check and adds 500.

**Fix:** `amount: Annotated[int, Query(gt=0)]`.

### What I checked

- **Races:** the new spend path; it is a read-check-write in Python (finding 1).
- **Auth:** `spend` scopes the wallet by `owner_id`. `get_wallet` (unchanged, line 12) fetches by id alone; it predates this PR, so it is noted here, not blocking: any user can read any wallet.
- **Migrations:** none in this PR.
- **Async / transactions:** all DB calls are awaited; one commit per request.
