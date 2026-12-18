**Verdict: Request changes** - one sentence naming what blocks merge (or **Verdict: Approve** / **Verdict: Comment**).

### Blocking

#### 1. Short title of the failure (`app/path/file.py:42`, `app/other.py:17`)

What goes wrong, as a concrete sequence: who does what, in what order, and the bad end state. Point at the lines. If the PR description claims otherwise, say which claim and why the code contradicts it.

**Fix:** the specific change, with a `suggestion` or code block when it is short.

**Test:** the test that would have caught it (for example two concurrent requests via `asyncio.gather` against real Postgres, asserting the final balance).

### Should fix

#### 2. Short title (`app/path/file.py:88`)

Failure path in one or two sentences.

**Fix:** the change.

### Verify before merge

- Question about code not in the diff, the line that depends on it, and what the answer changes (for example "`get_owned_project` is not in this diff; `app/routers/x.py:30` relies on it to scope by org. If it does not filter by org, this route is an IDOR.").

### What I checked

- **Races:** what was checked (writes, locks, shared state) and the result.
- **Auth:** routes and object lookups checked, and the result.
- **Migrations:** operations checked for locks, deploy order and rollback, and the result (or "no migrations in this PR").
- **Async / transactions:** checked, and the result.
