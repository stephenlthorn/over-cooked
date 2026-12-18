---
name: pr-code-review
description: Review a Python backend pull request (FastAPI, SQLAlchemy, Postgres, Alembic, asyncio) from a unified diff plus the PR description, and produce a paste-ready GitHub review that catches the bugs that matter (races, auth holes, unsafe migrations, async and transaction bugs) without style noise. Use whenever asked to review a PR, a diff, a patch or a migration for a Python service, or to check a change for concurrency, authorization or migration safety, even if the request does not say "review".
---

# PR code review: find what matters

Adapted from the published scenario-based (defect-based) reading method of Porter, Votta and Basili: reviewers who each follow one procedure for one defect class find more defects of that class than general readers, and no fewer of the rest. The class procedures come from the field's codified rulebooks (Postgres docs, strong_migrations, OWASP API Security, Python asyncio and SQLAlchemy docs). Comment conventions follow Google's code review guide. Provenance and evidence: `references/recipe-card.md`.

Why this shape: ordinary reviews, human and AI, drift toward what is easy to see. In a Microsoft study about one comment in seven was about a defect; LLM reviewers on real-bug benchmarks miss most real bugs and pad with noise; and asking a model to "look again" raises recall only by adding noise unless something prunes it. So this skill hunts one class at a time, then makes every finding prove a failure path, then has an outsider audit the result.

## The bar

Target: under 0.6 defects per review, a tenth of the plain scenario-reading version's 6.2. A defect is a missed real bug (or a blocking bug labelled non-blocking), a correct piece of code flagged as wrong, a claim the diff does not support, a style or generic remark, or a failed item below. Measured: 0.5 on the working set and 0.5 on held-back PRs, against 6.4 and 8.0 for the plain version; the one held-back defect was a blocking deadlock labelled should-fix, which is why step 4 now counts routine concurrency failures as blocking (`references/recipe-card.md`).

Order checklist (from the user's request, all must pass):
1. Input is the diff and the description only. Nothing outside the diff is stated as fact.
2. Races, auth holes and bad migrations are each hunted, and the review says what was checked for each.
3. Output pastes into GitHub as is: markdown, no placeholders, no talk about this process.
4. What matters, not volume: every finding has a concrete failure path; no style nits, no generic advice; the most serious issue comes first.

Guard rails: never drop a real finding to look tidy, and never impose a length limit; the review is as long as its real findings need and no longer.

End-of-run check: `python3 scripts/check_review.py REVIEW DIFF --work WORK` prints PASS (form, locations, and that the five passes and the audit were actually run), and every point the audit raised is either fixed or rejected with a reason you could defend to the author. If either fails, fix and re-run before delivering.

## Process

Work in a scratch directory WORK (for example `./.review-work/`). The process leaves seven working files there: `map.md`, five `pass-*.md` files and `audit.md`. `scripts/check_review.py REVIEW DIFF --work WORK` refuses to pass until they all exist, because the passes and the audit are where this skill's gain comes from: in testing, every run that collapsed them into one read produced a tidier version of the ordinary review, with the same flagged-but-correct code. Do them even when the diff looks small.

Steps 3 and 6 use subagents (prompts ready in `references/pass-prompts.md`). When you cannot spawn subagents, run each prompt yourself as a separate pass that walks the annotated diff again from the top with only that pass's question, and write the same file. The annotated diff is already in your context by then; walk it there instead of reading the file again.

### 1. Annotate

Run `python3 scripts/annotate_diff.py DIFF DESCRIPTION > .review-work/annotated.md`. It prints a file table, leads (routes and their auth-like parameters, router-level dependencies, DB writes and locks, migration operations, async hazards, module-level state, possibly un-awaited calls, description statements worth checking) and the diff grouped by file, with a line number N before every line (cite it as `path:N`; removed lines as `path:-N`). Leads are places to look, never findings. Cite only these locations.

### 2. Understand the change

Read the description and the whole annotated diff once. Write a short change map in `.review-work/map.md`:
- what the PR says it does, and each claim it makes about safety (claims are hypotheses);
- system facts it states (worker count, table sizes, old clients, retrying callers, deploy style): these change what is a bug (hunt list section S);
- every endpoint added or changed with its guard, every write, every migration operation, every new async path, every place two hunks depend on each other.

### 3. Hunt, one class per pass

Send the five hunt prompts from `references/pass-prompts.md` in one message, so they run in parallel and none sees another's findings. Each writes `WORK/pass-<class>.md`. Splitting the hunt is the method itself: focused readers find more of their class (Porter et al.), and agents asked to audit small scopes in separate sessions found about ten times more bugs than one whole-repository read (PROBE benchmark).

| Pass | Hunt-list sections | Its question |
|---|---|---|
| Races and shared state | S, R, T | Can two requests, tasks or workers run this at once, and what does each read before it writes? |
| Auth | S, A | For every route and every object fetched by a client-supplied id: who can reach it, and is it scoped to them on every path? |
| Migrations and deploy | S, M, X4 | What lock, for how long on a big table, and does old code, new code and a rollback each still work? |
| Async and transactions | S, Y, T | What runs on the event loop, what is awaited, what survives cancellation, and what is committed together? |
| Contracts and edges | S, X | Which input variants, boundaries and cross-hunk contracts does the change get wrong? |

Each pass reads every changed line and follows helper calls across files: bugs that live in the interaction of two hunks are the ones general reads miss.

### 4. Merge and prune (the evidence rule)

Merge candidates; collapse duplicates into one finding that cites every location. Then put each through these gates, in order:
1. Can you write the failure path using only diff lines and facts stated in the description? If not, drop it, or, when it depends on code not in the diff and the answer would change the verdict, make it a "Verify before merge" item that names the dependency and what the answer changes.
2. Is it on the hunt list's leave-alone lists or the over-reach list? Drop it. Also drop: a contract or behaviour change the description announces as intended (re-arguing a decision the author made on purpose is not a bug report; keep it only if the description itself names a client it breaks), and a Verify item that is generic (pool sizes, "confirm X handles Y") rather than tied to a specific doubt the diff raises.
3. Severity. **Blocking**: on a realistic path it loses or corrupts data, lets someone read or change what they must not, double-applies money or another effect, or stalls production (long locks, blocked event loop, failed deploy or rollback), or makes ordinary requests fail under normal concurrency (deadlocks, serialization failures or unique violations surfacing as errors on a hot path). **Should fix**: a real bug with limited impact or an unlikely path. There is no nit tier. When a real bug can lose money or data, or expose another user's data, it is blocking even if the path needs two concurrent requests or a retry: those happen in production every day.
4. Is the fix correct? Re-check it against the failure path: a lock in the wrong transaction or on the wrong row, or an ON CONFLICT without a rowcount check, is not a fix.

### 5. Write the review

Fill `assets/review-template.md`: verdict first, then Blocking (most severe first), Should fix, Verify before merge, What I checked. Each finding: title with locations, the failure sequence, any description claim it contradicts, **Fix:**, and for blocking ones **Test:**. Address the author's code, not the author. Omit empty sections except "What I checked". No praise, no restatement of the PR. `assets/example/` holds a small diff and a review that passes the checker, to show the shape.

Run `python3 scripts/check_review.py REVIEW.md DIFF` and fix every FAIL (the `--work` check comes after the audit).

### 6. Audit (not optional)

A review that skipped this step is unfinished: self-review approves the mistakes its own rules cause, and the checker sees form, not truth. Spawn a fresh subagent that has not seen steps 2 to 5, with the audit prompt in `references/pass-prompts.md`. It gets the user's request, the description, the annotated diff, the hunt list and the draft, and writes `WORK/audit.md` answering five questions: does the review answer the request; does each finding survive an attempt to refute it from the exact lines; could it be pasted as is; is anything there only because a rule said so; and what real bug did it miss, walking every hunt-list section.

Apply what holds up: add missed bugs that pass the step 4 gates, cut refuted findings, fix severities and fixes. Then run `python3 scripts/check_review.py REVIEW DIFF --work WORK` until PASS.

### 7. Deliver

Output only the review markdown. Keep scratch files out of it.
