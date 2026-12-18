---
name: pr-code-review
description: Review a Python backend pull request (FastAPI, SQLAlchemy/asyncpg, Postgres, Alembic, asyncio) from a unified diff plus the PR description, and return a short GitHub-ready review that catches the bugs that matter - races, auth holes, unsafe migrations, async mistakes, non-idempotent side effects - and leaves out style nits and noise. Use whenever asked to review a PR, a diff, a patch, or "look at this change" for a backend service, even if the stack is only partly named.
---

# PR review: catch what matters

Adapted from the published scenario-based reading method of Porter, Votta and Basili (one reviewer per defect class, each following a procedure), with domain procedures from the Postgres docs, Python asyncio docs, FastAPI docs, OWASP API Security Top 10 and the strong_migrations rulebook, and comment conventions from Google's code review guide. Provenance and measurements: `references/recipe-card.md`.

Why this shape: in a study of Microsoft reviews only about one comment in eight was about a defect, and those were mostly shallow, because reviewers drift to what is easy to see. Scenario reviewers who each hunt one defect class found more defects than ad hoc or checklist reviewers and were no worse on other defects. A careful reviewer who reports more also reports more false alarms, so every finding has to earn its place.

## Inputs

A unified diff and the PR description. Nothing else is available: no repo, no web, no one to ask. Code outside the diff is unknown; never state facts about it.

## The bar (read before starting; check at the end)

Target: at most 0.75 defects per review (a tenth of the plain method's 7.5), where a defect is a missed planted bug, a noise item, or a failed format check. On the bundled tests this version measured 0 per review against 7.0 for the plain method on the held-back task (small sample; see `references/recipe-card.md`). Re-measure with `tests/` and `references/rubric.md`.

A review passes only if all of these hold:
1. Every race, auth hole, unsafe migration, async bug and idempotency bug provable from the diff is reported as **Blocking**, with a concrete failure path, a fix and the test that would have caught it.
2. No style, naming, docstring or formatting remarks. No generic advice. No findings on correct code. At most 2 non-blocking findings, each a real bug with a failure path.
3. Every finding heading cites `path:line` taken from the annotated diff (lines that exist in the diff).
4. The first line is the verdict plus merge safety and the top problem. Ranked by severity.
5. Every false claim in the PR description is called out next to the finding that disproves it.
6. Questions about unseen code go under "Verify before merge" (max 3), never as findings, and only when the answer would change the verdict. Each states the consequence: `<question> - if not, <what breaks>`.
7. Under 450 words outside code blocks and the details block; paste-ready GitHub markdown; no chat preamble; no em dashes.
8. `scripts/check_review.py` passes.

## Process

### 1. Annotate the diff (1 command)

```
python3 <skill-dir>/scripts/annotate_diff.py DIFF.patch > annotated.txt   # any scratch path
```

It prints every line with its real file line number, a table of endpoints with their auth dependencies, and leads grouped by scenario. Leads are places to look, mostly fine code. Cite line numbers only from this output.

### 2. Write the description's claims down

From the PR description, list each factual claim about behavior ("concurrency-safe", "only the owner can see", "zero downtime", "idempotent", "no backfill needed"). Each is a hypothesis to test, not a fact. Descriptions often claim one thing while the code does more or less.

### 3. Run the six scenarios, one at a time

Read `references/hunt-list.md` now. For each scenario, re-read the whole annotated diff looking only for that class, using its leads and its table. If you can spawn subagents, run each scenario as its own subagent given the annotated diff, the description, and that scenario's hunt-list section; merge their candidates. Otherwise do them sequentially; do not merge the passes into one read.

- **R Races and shared state** - every write: what was read first, and can two requests run it at once?
- **A Authn/authz** - every endpoint in the table: who can call it; every client-supplied id: is the object scoped to the caller?
- **M Migrations** - every operation: lock, duration on a big table, and do old pods and rollback still work?
- **Y Async** - every `async def`: blocking calls, missing awaits, orphaned tasks, shared sessions.
- **T Transactions and idempotency** - every external delivery and side effect: duplicate-safe, inside or after the commit?
- **I Injection and input** - every SQL string and query param.

For each candidate write one line: `path:line | class | failure path | provable from diff? yes/no`.

### 4. Earn the finding (the precision gate)

Keep a candidate only if you can state its failure path from lines in the diff: the inputs or interleaving or deploy step, and the bad outcome (who reads what, what gets lost, what blocks). Then classify:
- **Blocking**: data loss or corruption, money, security or privacy, outage or table lock, a required side effect the code never performs (missing await, swallowed error). A side effect that could be lost only if it fails after a correct commit is a design trade-off, not a blocking bug.
- **Non-blocking**: a real bug with limited impact (bad input gives 500). Max 2; keep the worst.
- Depends on unseen code and could change the verdict: one line in "Verify before merge" with its consequence. If the answer would not change the verdict ("confirm the column exists"), drop it.
- Anything else (style, taste, hypotheticals, code that is fine on inspection): drop it. Check every candidate against the "Leave alone" lists in the hunt list before keeping it.

### 5. Second pass from the input, not the draft

Go back to the annotated diff, not your notes. List: every endpoint, every write to the DB or shared state, every migration operation, every `async def`, every description claim. Tick each against your findings or the "checked and clean" list. Anything unticked gets its scenario procedure again. This is where the second bug in a file is found after the first one stole the attention.

### 6. Write the review from the template

Use `assets/review-template.md`. Comment on the code, not the person; explain why; give the fix as code when short. Then run:

```
python3 <skill-dir>/scripts/check_review.py REVIEW.md DIFF.patch
```

Fix every FAIL and re-run until PASS. Then check bar items 1, 2, 5 and 6 by reading the review once against your step-5 list. Output only the review.

## When the diff is unusual

- No migrations, no async, or no endpoints: say so in the clean list; do not invent findings to fill a section.
- Clean PR: verdict Approve, an empty Blocking section is fine. A review that finds nothing real is a correct review.
- Huge diff: still run every scenario; prioritize migration and auth files first.
- Non-Python parts (SQL files, YAML): apply the same scenarios where they fit.
