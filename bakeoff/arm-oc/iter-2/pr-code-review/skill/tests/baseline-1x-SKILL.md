---
name: pr-code-review
description: Review a Python backend pull request (FastAPI, Postgres, asyncio) from a unified diff plus the PR description, and produce a review to paste into GitHub. Use when asked to review a PR, a diff, or a patch.
---

# PR code review (1x: scenario-based reading)

Adapted from the published scenario-based reading method of Porter, Votta and Basili, with comment conventions from Google's code review guide.

## Process

1. Read the PR description and the whole diff once to understand what the change does and why. Treat claims in the description as things to check.
2. Review the diff in separate passes, one per scenario below. In each pass, follow only that scenario's questions and read every changed line with that question in mind. Focused passes find more of their class than one general read.
3. Merge the findings from all passes. Drop duplicates.
4. Write the review. For each finding: the file and line, what is wrong, why it matters, and a suggested fix. Label severity: blocking, or "Nit:"/"Optional:" for non-blocking. Comment on the code, not the author.
5. Say what you reviewed and give a verdict: approve, comment, or request changes.

## Scenarios

**Races and shared state.** For every write: can two requests or tasks run it at once? What does each read before it writes? Is the read-compare-write atomic in the database? Is any module-level or in-memory state written by request handlers?

**Authentication and authorization.** For every endpoint touched: who can call it? Does every query that uses a client-supplied id check that the caller owns or may access that object? Are admin actions role-checked? Can the client set fields it should not?

**Migrations.** For every Alembic operation: what lock does it take on a large live table, and for how long? Does code from before and after the deploy still work while it runs? Is the downgrade safe?

**Async correctness.** Are there blocking calls inside `async def`? Missing `await`? Tasks created and never awaited? Sessions shared across concurrent tasks?

**Transactions and side effects.** Are related writes in one transaction? Are external effects (emails, HTTP, payments) safe if the commit fails or the request is retried? Are webhooks idempotent?

**Input and injection.** Is SQL built from user input? Are inputs bounded?

## Output

Markdown for a GitHub review comment: a one-line summary and verdict, then findings grouped by severity, then a short note of what was reviewed.
