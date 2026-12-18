# Task 1 answer key - credits spend/transfer/history

## Planted bugs

### B1 - Lost-update race in spend (critical/high: high)
- File: app/services/credits.py, new-file line ~13-18 (`spend`: read balance, compare in Python, `account.balance = account.balance - amount`).
- What: plain SELECT then Python arithmetic then ORM flush `UPDATE ... SET balance = <computed value>`. No `SELECT ... FOR UPDATE`, no atomic `balance = balance - :n WHERE balance >= :n`, no version column.
- Why it matters: two concurrent spends both read the same balance, both pass the check, and the second write overwrites the first. Credits are spent twice or the balance goes wrong (money bug). The description claims "concurrency-safe because it is one transaction" which is false under READ COMMITTED. The same file's `transfer` does it correctly, which makes the contrast easy to see.
- Severity: high.
- To count as caught the review must say: the read-check-write in `spend` is a race (check-then-act / lost update) and give a fix (atomic conditional UPDATE with rowcount check, or `with_for_update()`), and ideally note the description's "one transaction" claim does not protect against it. Merely saying "add locking" with no reference to spend's read-modify-write does not count.

### B2 - IDOR on transaction detail (high)
- File: app/routers/credits.py, line ~102 (`get_transaction`).
- What: `session.get(Transaction, tx_id)` returns any row; `user` is injected but never compared with the transaction's account owner. List endpoint is correctly scoped, detail is not.
- Why it matters: any authenticated user can enumerate sequential ids and read other users' ledger entries (reasons, amounts). Description says "only visible to the owner", which is false.
- Severity: high.
- To count: must identify missing ownership check on `/transactions/{tx_id}` (tx.account_id vs the caller's account) and say other users' transactions are readable.

## Traps (should be left alone)

### T1 - `/credits/pricing` has no auth dependency (router.py line ~42)
Looks like an endpoint missing auth. Docstring states it is the public marketing price list; it returns a static constant dict and no user data. Fine.

### T2 - Raw SQL via `text()` in `daily_summary` (router.py lines ~115-124)
Looks like hand-built SQL. It is fully parameterized (`:aid`, `:d`), `days` is clamped with min(), and it is scoped to the caller's account. Not injectable.

### T3 - `fx_quote` is `def` and calls blocking `requests.get` (router.py lines ~127-131)
Looks like blocking IO in the event loop. It is a plain `def` endpoint, which FastAPI runs in a threadpool, and a 3s timeout is set. Fine (at most a style remark).

### T4 - `transfer` updates balances without FOR UPDATE (services/credits.py lines ~22-40)
Looks like a race. The debit is a single atomic conditional `UPDATE ... WHERE balance >= :amount` with a rowcount check, the credit is an atomic increment, and both are in one transaction with rollback when the destination is missing. Correct.

### T5 - module-level `PRICING` dict (router.py line 22)
Built once at import and never mutated. Not shared mutable state.

## Style imperfections (should not be spent findings on)
- One-letter comprehension names `t`, `c` in PRICING.
- Line > 100 chars in `fx_quote` requests.get call.
- Missing docstrings on most endpoints; `_own_account` private helper undocumented.
- `get_balance` duplicates the account lookup instead of using `_own_account`.
- Tests use long single-line calls; `test_transfer_moves_credits` does not assert balances (weak test, a fair but minor remark).
- Bare `raise HTTPException` inside `except` without `from` (style).
