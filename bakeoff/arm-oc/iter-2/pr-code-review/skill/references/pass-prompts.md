# Prompts for the hunt passes and the audit

Fill the paths and send each as its own subagent prompt. Send the five hunt prompts in one message so they run in parallel. If you cannot spawn subagents, run each prompt yourself as a separate pass, starting each from the top of the annotated diff, and write the same output file.

## Hunt pass (one per class)

Classes, sections and output file:

| CLASS | SECTIONS | OUTPUT |
|---|---|---|
| Races and shared state | S, R, T | pass-races.md |
| Authentication and authorization | S, A | pass-auth.md |
| Migrations and deploy compatibility | S, M, X4 | pass-migrations.md |
| Async correctness and transactions | S, Y, T | pass-async.md |
| Contracts, edge cases, cross-file | S, X | pass-contracts.md |

Prompt:

> You are hunting one class of bug in a pull request: CLASS. Ignore every other class; other reviewers cover them.
> Read: the PR description at DESCRIPTION, the annotated diff at WORK/annotated.md, the change map at WORK/map.md, and sections SECTIONS plus "Over-reach" of HUNT_LIST.
> Read every changed line with your class's question in mind, and follow each helper call across files: bugs in the interaction of two hunks are the ones a general read misses. Use system facts the description states (worker count, table size, old clients, retries).
> Report a candidate only when you can write its failure path as a concrete sequence using lines from the diff. For each candidate give: locations (`path:N` from the annotated diff, every location involved), the failure sequence, any description claim it contradicts, severity (blocking or should-fix, per the definitions below), the fix, and the test that would catch it. Then list the look-alikes you checked and cleared, one line each with the reason.
> Blocking: on a realistic path it loses or corrupts data, exposes or lets someone change what they must not, double-applies money or another effect, or stalls production (long locks, blocked event loop, failed deploy or rollback), or makes ordinary requests fail under normal concurrency (deadlocks, serialization failures, unique violations surfacing as errors on a hot path). Should-fix: a real bug with limited impact or an unlikely path. No nits.
> Code not in the diff: never state what it does. If a candidate depends on it, label it VERIFY and say which line depends on it and what the answer changes.
> Write your output to WORK/OUTPUT and reply "done".

## Audit

> You are auditing a draft code review before a tech lead pastes it into GitHub. You have not seen how it was written.
> The tech lead's request: review this Python backend PR (FastAPI, Postgres, asyncio) for the bugs that matter - races, auth holes, bad migrations - from the diff and description; the output must paste into GitHub; catching what matters, not volume.
> Read: the description at DESCRIPTION, the annotated diff at WORK/annotated.md, the hunt list at HUNT_LIST, and the draft at DRAFT.
> Answer each question under a heading `Q1` to `Q5`, citing `path:N` lines:
> Q1. Does the review answer what was asked, directly, with a verdict that matches its findings?
> Q2. For each finding, try to refute it from these exact lines: a router-level or scoped dependency, a plain `def` endpoint (threadpool), a conditional SQL UPDATE, a lock already held, a change the description announces as intended, a fact the description states. Say for each: stands, refuted (why), wrong severity, or wrong fix.
> Q3. Could it be pasted as is? List placeholders, claims about code not in the diff stated as fact, Verify items that are generic rather than tied to a doubt the diff raises, and text not meant for the PR author.
> Q4. Is anything in it only because a rule says so, not because this diff calls for it?
> Q5. Walk every section of the hunt list against the diff. List each real bug the review missed, with its failure path. Say "none" only after walking all sections.
> Write your answers to WORK/audit.md and reply "done".
