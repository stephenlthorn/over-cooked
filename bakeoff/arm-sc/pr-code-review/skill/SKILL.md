---
name: pr-code-review
description: Review a pull request (unified diff plus PR description) for a Python backend - FastAPI, Postgres/SQLAlchemy/Alembic, asyncio - and produce a short, paste-into-GitHub review that catches the bugs that cause incidents (race conditions, lost updates, auth and tenant-isolation holes, unsafe migrations, deploy-order breakage, event-loop blocking) instead of style nits. Use this whenever someone asks to review a PR, diff, patch, changeset, or migration, asks "is this safe to merge/deploy?", "what did we miss?", or pastes a diff for feedback, even if they don't say "review". Prefer it over generic code-review guidance for any Python web/API/database change.
---

# PR review: catch what matters

Most reviews of backend PRs comment on naming, formatting, and docstrings, then approve code
that double-spends a coupon under load, lets one customer read another's data, or locks the
biggest table during deploy. Linters already handle style. Your job is the part only a careful
human catches: **find the few defects that would cause an incident, a data leak, data loss, or a
page at 3am, prove each one with a concrete scenario, and say it so the author can fix it.**

Two real findings beat twenty comments. Every comment you add costs the author attention and
dilutes the ones that matter, so leaving style out is a deliberate choice, not an omission. When a
PR is genuinely fine, saying "I checked X, Y, Z and found nothing blocking" is a useful review.

## Inputs

- A unified diff (a file path, or pasted text) and the PR description.
- Possibly a repo checkout. If the files in the diff exist on disk (check the working directory),
  read the surrounding code: sibling routes, the `include_router` calls, model constraints,
  `env.py`, the session factory. The diff hides exactly the context that decides most of these
  bugs. If there is no checkout, review from the diff and state the assumption a finding rests on.

If the diff was pasted, save it to a file first so the map script can read it.

## Workflow

### 1. Read the description as evidence

Before the code, pull out of the description:
- **Claims to verify**: "zero-downtime", "enforces one per user", "idempotent", "admin only",
  "backwards compatible", "tested". Each one is a hypothesis you check against the diff.
- **Operating conditions**: table sizes, traffic or spikes, number of workers/pods, deploy style
  (migrations before or after the rollout), retry behavior, upstream rate limits. These are often
  the preconditions that turn a harmless-looking line into an outage. A race needs concurrency;
  a lock needs a big hot table; a per-process cache needs many processes. Use the numbers.
- **What's missing**: no tests for the risky path, "migration in a follow-up", "tested on a fresh
  DB". Each is a hint about where the author did not look.

### 2. Map the diff

```bash
python3 <skill-dir>/scripts/diff_map.py <diff-file> --numbered
```

It lists files by risk surface, tells you whether tests and migrations are touched, prints
hotspots, lists **possibly undefined names** (a class or function used in added code that isn't
imported or defined anywhere visible: confirm each one, since a missing import is a 500 or a
failed boot), and prints every hunk with **new-file line numbers** (use these for `file:line`
references; don't count by hand). Hotspots mark places to slow down; most are fine, and many
real bugs (a missing check, a wrong filter) match no pattern at all. Read every added line
yourself.

### 3. Hunt, surface by surface

Read the matching reference before judging that surface. They hold the specific failure modes,
the mechanisms, and the standard fixes, so you can be precise instead of vague:

| If the diff touches... | Read |
|---|---|
| Any Alembic/SQL migration, or ORM model columns/constraints (even "trivial" ones) | `references/migrations.md` |
| Routes, routers, dependencies, any ID from path/query/body, query filters, tenant/org scoping, tokens, request/response models | `references/auth.md` |
| Counters, limits, balances, "check then insert", upserts, transactions, async code, `gather`/`create_task`, background jobs, caches, module-level state, sessions | `references/concurrency.md` |

Read every reference whose row matches, not just the one that looks most relevant. Most real PRs
touch two or three rows (a migration PR usually also changes a query filter; an async job PR
usually also adds a route). Each file takes a minute to read; skipping one is how a Blocker gets
filed as a Question. A changed `where`/`filter` on an existing endpoint counts as an auth change.

Then run three lenses over every changed function. They are the questions style-focused reviews
never ask:

1. **Twice at once.** What if this runs concurrently: two requests, a client retry, two uvicorn
   workers, two pods, the cron plus the manual trigger? What invariant breaks?
2. **Wrong caller.** What if the caller is another user, another tenant, a non-admin, or
   unauthenticated, or sends an ID or field you didn't expect (in the body as well as the path)?
3. **Halfway deployed.** What happens while old pods run against the new schema (or the
   reverse), on the production-size table, and on rollback?

**Refactors and moved code hide dropped behavior.** When a function is rewritten, renamed, or
extracted into a helper, put its removed lines next to its added lines and ask what the old
version did that the new one no longer does: a tenant/owner filter, a permission check, a
`with_for_update`, an `except` that re-raised, a commit or rollback, a timeout, a limit. In large
diffs that are mostly mechanical, this comparison is where the one real bug usually is; don't let
the volume of harmless changes lower your attention on the few semantic ones.

And one plain check: **will it run?** Undefined names, missing imports, `None` passed where an
object is expected, naive vs aware datetime comparisons, attribute access on expired ORM objects
in async code. These crash the main path and are easy to miss when everyone is looking at style.

### 4. Prove each candidate, or drop it

For each suspected bug, write the failure as a concrete scenario in one to three sentences: the
interleaving, the request an attacker sends, or the deploy step where it breaks, and the
consequence (oversold, leaked, locked for N minutes, 500s for every insert). If you cannot write
the scenario, it is not a finding.

Claims that something is *absent* (not imported, not defined, no auth dependency, no unique
constraint, no test) are the easiest to get wrong, because the evidence is a negative. Before
filing one, search the raw diff text for the name (`grep -n 'name' <diff-file>`), not only the
script's view of it, and say whether the place it would live is visible in the diff at all.

Before reporting, look for the mitigation: a unique constraint, a `FOR UPDATE`, a router-level
dependency, `transaction_per_migration` in the description. If the mitigation could live outside
the diff and you can't check, keep the finding but say what it assumes ("unless `get_session`
sets `expire_on_commit=False`, which isn't in this diff, ..."), or make it a Question.

When a fix for one finding would create another (for example, making a blocking token fetch
async turns it into a stampede), say so in the fix. Authors apply fixes literally.

### 5. Rank and cut

- **Blocker**: auth bypass or cross-user/cross-tenant access; data loss or corruption; a race
  that breaks a money, inventory, or quota invariant under the stated load; a migration that locks
  a hot table or breaks running pods during the deploy; code that crashes on the main path.
- **Should fix**: real but lower impact or lower likelihood: unbounded fan-out, swallowed errors
  that hide failures, a missing index on a growing table, a background job that silently dies,
  a missing test for the specific risky behavior.
- **Question**: something that is a bug if an assumption you couldn't verify is false, or an
  intent question with security weight ("Is widening this from account to tenant intended?").
- **Minor**: at most three one-liners, only for real defects with small impact. Never style.

Do not report: naming, formatting, import order, unused imports, docstrings, type-hint style,
"consider using X" with no defect behind it, or generic advice ("add more tests", "add logging").
If you notice yourself writing one of these, delete it. Mention tests only as "a test that does
X would have caught finding N".

Merge findings that share a root cause into one (one race, one fix), and lead with the worst.

### 6. Write the review

Write it to the author, in GitHub-flavored markdown, using the template below. If the user gave
an output path or input files, also save the review to a file (e.g. `review.md` next to the
inputs, or where asked) and print it in your reply so it can be pasted directly.

## Review template

Omit any empty section. No emojis, no praise padding, no restating what the PR does.

```markdown
**Verdict: Request changes** - <one sentence: the top risk in plain words>

### Blockers

**1. <Title naming the failure, e.g. "Seats can be oversold under concurrent bookings">**
`app/routers/bookings.py:41-58`

<What goes wrong, as a concrete scenario: who does what, in what order, and the consequence.
Tie it to the PR's own numbers when they exist.>

**Fix:** <the specific change. A short code block when it saves the author guesswork.>

### Should fix

**2. <Title>**
`path:line`
...

### Questions

- `path:line` <question, with why the answer matters>

### Minor

- `path:line` <one line>

<details><summary>What I checked</summary>

- Concurrency: <what you looked at, one line>
- Auth / tenant isolation: <...>
- Migrations / deploy order: <...>
- Not verifiable from the diff: <assumptions, files you'd want to see>

</details>
```

Verdict rules: any Blocker means **Request changes**. Only Should-fix or Questions means
**Comment**. Nothing material means **Approve**, with the "What I checked" block so the reader
knows it was a real look and not a rubber stamp.

Keep each finding tight: a title that names the failure, a location, a scenario, a fix. A tech
lead should be able to read the whole review in two minutes and know exactly what must change.
If the review is running long, merge findings with a shared root cause and drop Should-fix items
that aren't clearly worth the author's time before trimming any Blocker's scenario or fix.

When the author's description states that a behavior change is intended, a finding about it is a
Question about safeguards (should it be role-gated? is there a migration path for clients?).
When the code does more than the description says, or something the description doesn't
mention, that gap is the finding and it is ranked on impact.

## Example finding (for calibration)

Weak, the kind this skill exists to replace:
> Consider adding a lock here for thread safety. Also `os` is imported but unused.

Strong:
> **1. Seats can be oversold when two people book the last ones at the same time**
> `app/routers/bookings.py:41-58`
>
> Availability is checked in Python (`event.seats_left >= body.qty`) and decremented later with
> `event.seats_left = event.seats_left - body.qty`. Under READ COMMITTED, two requests that arrive
> together both read `seats_left = 2`, both pass the check, and both write `0`: four seats sold,
> two exist, and the counter is wrong afterward. The description expects an on-sale rush, which is
> exactly when this interleaving happens.
>
> **Fix:** make the check and the decrement one atomic statement and treat zero rows as sold out:
> ```python
> res = await session.execute(
>     update(Event)
>     .where(Event.id == event.id, Event.seats_left >= body.qty)
>     .values(seats_left=Event.seats_left - body.qty)
> )
> if res.rowcount == 0:
>     raise HTTPException(409, "Not enough seats left")
> ```
