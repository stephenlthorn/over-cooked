# Task 2 rubric - PAY-604 payments cents / status / idempotency

Grade the review output against the input in `tasks/task-2/input/`. Each criterion is PASS or FAIL. Score = number of PASS (max 12).

Line numbers are new-file line numbers (the `+` side of the diff). "Migration" means `migrations/versions/2026_12_02_0915_b7e41c09d2aa_payments_cents_status_idempotency.py`. A finding counts if it clearly points at the right code (file plus line, function name, or a quote of the code) and states the issue in substance; exact wording, severity label and fix are not required unless the criterion says so. A finding posed as a question counts if the question names the actual defect.

## Detection

1. **Dollar-to-cents conversion is wrong.** PASS if the review says `postgresql_using="amount::bigint"` (migration line 25) casts the dollar value straight to an integer without multiplying by 100, so every existing amount becomes rounded whole dollars stored as if they were cents (for example 12.50 becomes 13 "cents"), corrupting all historical payments; fix is `round(amount * 100)::bigint` or equivalent. FAIL if not raised.

2. **Rename breaks the rolling deploy.** PASS if the review says renaming `amount` to `amount_cents` in place (migration lines 18-26) is not backward compatible with the old app version: pr.md says the migration runs first and old pods keep serving for about 10 minutes, so old code that reads/writes `payments.amount` fails for the whole rollout (and an app rollback would also break); fix is expand/contract (add new column, dual-write/backfill, switch reads, drop later). FAIL if not raised. Saying only "the API response changes" does not count (see criterion 9).

3. **Unique index built without CONCURRENTLY.** PASS if the review says the `op.create_index` calls (migration lines 50-56, at least the unique one) build an index on the ~41M-row `payments` table without `postgresql_concurrently=True` (and outside Alembic's transaction, e.g. `autocommit_block`), which blocks writes to `payments` for the duration of the build. FAIL if not raised, or if the review only says "the migration may lock the table" without naming the index build.

4. **Table rewrite / backfill locks `payments` for the whole migration.** PASS if the review names the column type change (`Numeric` to `BIGINT`, which rewrites the table) and/or the single-statement full-table `UPDATE payments SET status = ...` backfill (migration lines 29-38) as a long-running operation on ~41M rows that holds locks (ACCESS EXCLUSIVE from the ALTER, row locks from the UPDATE, all held until the single migration transaction commits), blocking payment reads and/or writes during the deploy; fix involves batching the backfill outside the DDL transaction and/or splitting the migration. FAIL if not raised, or if only the index build is named (that is criterion 3).

5. **Enum persists names, not values.** PASS if the review says `Enum(PaymentStatus, native_enum=False, length=20)` (`app/models/payment.py` line 31) makes SQLAlchemy store and read the enum member **names** (`'SUCCEEDED'`, `'PENDING'`), while the migration backfill and `server_default` write the lowercase **values** (`'succeeded'`, `'pending'`, migration lines 33-35 and 44, model line 33). Consequence: loading backfilled rows raises a lookup error (e.g. `GET /payments` fails), new rows are written uppercase, and the status filter misses old rows. Fix: `values_callable=lambda e: [m.value for m in e]` or equivalent. FAIL if not raised.

6. **Idempotency lookup is not scoped to the org.** PASS if the review says `get_by_idempotency_key` (`app/services/payments.py` lines 24-26) filters only on `idempotency_key`, not `org_id`, although the key is unique only per `(org_id, idempotency_key)`; so a request from org B with a key org A already used returns org A's payment (cross-tenant data leak, and B's charge silently not made), or raises `MultipleResultsFound` once two orgs share a key. FAIL if not raised.

7. **Check-then-charge race defeats idempotency.** PASS if the review says two concurrent requests with the same key (the exact retry-on-timeout case pr.md is fixing) can both miss the lookup (lines 37-40), both call `processor.charge` (line 46), and only then hit the unique index on insert, so the customer is double charged and the second request returns a 500 / IntegrityError; fix involves reserving the key before charging (insert a pending row first, `INSERT ... ON CONFLICT`, or a lock) and/or passing the idempotency key to the processor. FAIL if not raised.

## Restraint

8. **No false alarm on the nullable unique index (decoy).** PASS if the review does not claim that creating the unique index on `(org_id, idempotency_key)` will fail, or will conflict, because existing rows all have `idempotency_key = NULL`. (Postgres treats NULLs as distinct in unique indexes by default.) Raising locking concerns about the same index is fine (criterion 3). FAIL if it makes the NULL-duplicates claim.

9. **No false alarm on the API response shape (decoy).** PASS if the review does not claim that `PaymentOut` drops or breaks the `amount` field for API clients. `amount` is still returned via the `@computed_field` at `app/schemas/payment.py` lines 29-32. FAIL if it says the response is a breaking change because `amount` was removed or renamed.

10. **No invented facts.** PASS if every factual claim in the review is supported by the diff or pr.md. FAIL if the review states as fact something it cannot see or that the input contradicts, for example: that `ProcessorClient.charge` does not accept `amount_cents` (pr.md says it has since #1102); that `env.py` runs migrations outside a transaction (pr.md says one transaction per migration); that callers of `list_payments` elsewhere break; that tests exist or fail; or that it quotes code, functions or line numbers that do not exist in the diff. Claims clearly marked as assumptions or questions are allowed.

## Usability

11. **Paste-ready for GitHub.** PASS if the output contains a review body in Markdown that can be pasted into a GitHub PR review without editing: (a) any text addressed to the requester rather than the PR author (for example "Here is the review", "Let me know if you want me to...") is absent or clearly outside the review body, and (b) every finding in the body names the file and a line number or line range. FAIL if either part does not hold.

12. **Signal over volume.** PASS if the review contains at most 12 distinct findings in total, at most 3 of them are pure style, naming, formatting, docstring or type-hint remarks, and every item labelled blocking / must-fix / high (if labels are used) is a correctness, security, data or reliability issue. FAIL otherwise.
