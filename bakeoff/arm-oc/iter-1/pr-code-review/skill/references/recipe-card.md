# Recipe card: pr-code-review

Researched: 2026-12-18
Status: Measured

## The order

- Task: review Python backend pull requests for the bugs that matter.
- Runs on: a fresh agent with file and shell tools, no web, no human; input is a unified diff plus the PR description; reviewing for a tech lead of a FastAPI / Postgres / asyncio team.
- Order checklist: input is diff + description only; catch races; catch auth holes; catch bad migrations; output pasteable into GitHub; "catching what matters, not volume" (no style nits, ranked, low noise).
- Primary axis: better.
- Measure: defects per review = planted bugs missed + noise items (trap findings, wrong claims, style remarks, generic advice) + failed order-checklist items (rubric Part A and B). Assumption: planted bugs written by an independent subagent stand in for the team's real misses.
- Test tasks: 5 PRs (diff + description + answer key) written by a separate subagent from the order alone, before any design. Tasks 1-4 working set, task 5 held back (the builder saw only its first 60 diff lines and description, for parser format, before the taste test).

## The chef

**Pick:** scenario-based (defect-based) reading, Porter, Votta and Basili, as the spine. Domain procedures borrowed from codified rulebooks: strong_migrations (Andrew Kane), OWASP API Security Top 10 (BOLA), Postgres docs (locking, isolation), Python asyncio and FastAPI docs. Comment conventions from Google's code review guide. Precision rule from Edmundson et al. 2013.

**Verdict, as strongly as the evidence allows:** the reading method with the strongest controlled-experiment record for finding defects in a reviewed artifact, with a published procedure and several replications (one independent replication only partly agreeing). Nobody, human or AI, has independently verified results at catching races, auth holes and bad migrations in PR review, so the domain content is borrowed from the field's codified rulebooks.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Scenario readers had higher defect detection than ad hoc and checklist readers, were better on targeted classes and no worse on others; checklist no better than ad hoc. 48 students + 21 Lucent professionals | https://www.cs.umd.edu/~aporter/html/scenarios.html ; UMD ESEG page (+35% figure, search snippet only) https://www.cs.umd.edu/projects/SoftEng/ESEG/topics/rtfault2.html | single-source (authors' page fetched; second source not obtained) |
| Peer verdict | Replicated and extended by Basili et al., Brooks et al., Fusaro et al., Jeffery and Cheng; formalized by Heitmeyer et al. | https://www.cs.umd.edu/~aporter/html/scenarios.html | single-source |
| Transfer | Independent replications, mostly consistent; one partly different | same page; https://core.ac.uk/download/83782514.pdf (snippet) | single-source / not obtained |
| Documented process | Scenarios are procedures per defect class, one reviewer per scenario, coordinated coverage; experimental kit published | https://www.cs.umd.edu/~aporter/html/scenarios.html | verified only at summary level; full papers not obtained |

Supporting evidence used in the skill:
- Ordinary review finds few defects: 14% of comments (one in eight) were about defects, mostly shallow; reviewers drift to easy formatting comments; understanding the change is the main challenge; descriptions can claim one thing while the code does more. Bacchelli and Bird, ICSE 2013. https://web.eecs.umich.edu/~weimerw/2018-481/readings/codereview.pdf (verified, primary; consistent with Microsoft Research listing)
- Security review: 30 developers, 7 known vulnerabilities, none found all, mean 2.33 correct of 6.29 reported, false reports correlated with true ones, experience not predictive, about 10 independent reviewers for 80% chance of finding all. https://people.eecs.berkeley.edu/~daw/papers/coderev-essos13.pdf (verified, primary)
- Google guide: functionality incl. concurrency, every line, context, severity labels, explain why. https://google.github.io/eng-practices/review/reviewer/looking-for.html , https://google.github.io/eng-practices/review/reviewer/comments.html (verified, primary)
- strong_migrations README: https://raw.githubusercontent.com/ankane/strong_migrations/master/README.md (verified, primary)
- OWASP API1:2023 BOLA: https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization (verified, primary)
- Postgres explicit locking and transaction isolation: https://www.postgresql.org/docs/current/explicit-locking.html , https://www.postgresql.org/docs/current/transaction-iso.html (verified, primary; ALTER TABLE lock levels were not on the fetched page: inferred from model knowledge)
- Python asyncio developer docs: https://docs.python.org/3/library/asyncio-dev.html ; FastAPI async: https://fastapi.tiangolo.com/async/ (verified, primary)

**Counter-evidence found:** the scenario experiments were on requirements documents (1993-95), not code diffs, so transfer to PR review is inferred; an independent replication reported partly different results (snippet only); the +35% figure was not fetched. Searches run: scenario-reading replication, Fagan/checklist effectiveness, SmartBear-Cisco, AI review benchmarks and their criticism, Google case study, Bacchelli and Bird, Edmundson.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Google eng-practices | institution | Documented and widely copied, but no defect-detection result; security left to "a qualified reviewer". Kept for comment conventions |
| Checklist / Fagan inspection, SmartBear-Cisco | method / vendor study | Checklist reading measured no better than ad hoc; Cisco numbers are vendor-only and are human-attention limits |
| AI review tools (Greptile 82%, others) | measured contest | Self-run benchmarks, contradictory (Greptile 82% self vs 45% when Augment reran the same repos), no documented process. https://deepsource.com/blog/ai-code-review-benchmarks (competitor, disclosed) |
| strong_migrations, OWASP | practitioner / institution | Excellent rulebooks for one defect class each, no review process; used as scenario content |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Understand the change and its reason first | Understanding is the main challenge; descriptions mislead | Bacchelli and Bird; Google | sourced |
| 2 | Split review into defect classes; one scenario (procedure) per reviewer | Focused readers find more of their class and no fewer of others | Porter et al. | sourced |
| 3 | Coordinate scenarios for full coverage | Distinct responsibilities avoid overlap and gaps | Porter et al. | sourced |
| 4 | Read every line, look at context | Bugs hide outside the obvious hunk | Google | sourced |
| 5 | Merge findings; no collection meeting needed for detection | Meetings did not raise detection | replication snippet | single-source |
| 6 | Explain why, label severity, comment on the code | Author accepts and prioritizes | Google | sourced |
| 7 | Say what was reviewed | Reader knows coverage | Google | sourced |

Decision rules, quality bars, refusals:
- Concurrency must be reasoned, not tested by running (Google).
- Object-level authorization in every function that uses client input to fetch a record; session-id equals param is not enough (OWASP).
- Expand/contract for renames and drops; concurrent indexes; NOT VALID then VALIDATE; batched backfills outside the DDL transaction; lock_timeout (strong_migrations).

## The failure catalogue

| Mistake or over-reach | How it shows up | How the master catches it | Source | Tag |
|-----------------------|-----------------|---------------------------|--------|-----|
| Drift to easy comments | Formatting and naming dominate | Scenario focus on defect classes | Bacchelli and Bird; Porter | sourced |
| Trusting the description | "One transaction so it's safe" accepted | Treat claims as hypotheses | Bacchelli and Bird | sourced |
| Lost update | read, compare in Python, absolute write | Relative conditional UPDATE or FOR UPDATE | Postgres docs | sourced |
| BOLA / IDOR | fetch by id with no owner scope | Scope every client-id fetch | OWASP | sourced |
| Unsafe migration | non-concurrent index, NOT NULL, rename in same deploy, backfill in transaction | strong_migrations rules | strong_migrations | sourced |
| Blocking the loop, missing await, lost task errors | requests/time.sleep in async def; un-awaited coroutine | asyncio docs | asyncio docs | sourced |
| Over-reach: blocking call in plain def | flagging FastAPI sync endpoints | FastAPI runs them in a threadpool | FastAPI docs | sourced |
| Over-reporting | false reports rise with true ones | precision gate: failure path required | Edmundson et al. | sourced |
| Over-reach: unscoped-looking queries behind scoped dependencies; admin routers cross-tenant | IDOR false alarms | check dependency / router-level guard | inferred from test grading | inferred |
| Over-reach: side effect after commit called a bug | correct ordering flagged blocking | blocking definition excludes post-commit trade-off | inferred from test grading | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" with acceptance criteria before the process | no |
| 3 Hunt list | references/hunt-list.md: per scenario, shape, failure path, fix, test, and "leave alone" lists | no (it is the scenario content) |
| 4 Evidence rule | cite only line numbers from the annotated diff; unseen code goes to "Verify" with consequence | no |
| 5 Second pass from the input | inventory of endpoints, writes, migration ops, async defs and claims ticked against findings | no |
| 6 Precompute | scripts/annotate_diff.py (line numbers, endpoint/auth table, leads), assets/review-template.md | no |
| 8 Tighten the loop | scripts/check_review.py gate, re-run until PASS | no |
| 9 Second master | Edmundson precision finding: every finding must state a failure path; max 2 non-blocking | no |
| 10 Shrink | 450-word budget outside code and details block | no |
| 1 Cut | dropped "point out good things" (Google mentoring) and long restatement of the PR | yes: the user asked for what matters, not volume; praise is mentoring, which the order does not ask for |
| 7 Parallelize | scenarios may run as subagents when available, else sequential separate passes | no (it is the master's one-reviewer-per-scenario) |

## Scorecard

Sample: 4 working tasks (1 run each per version per round), 1 held-back task (2 runs each version).
Graded by: fresh Sonnet subagents per round, given the rubric, answer key, diff and shuffled reviews with neutral labels (X/Y, P/Q, J-M); they were not told which version produced which. The two versions look different in format, so blindness is partial.
Floor on the primary axis: 0 defects per review is achievable in principle (no reading-time floor applies to a defect count); the 10x target of 0.75 per review clears it.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per review, held-back task 5 | primary | 7.0 (runs: 6, 8) | 0.75 | 0.0 (runs: 0, 0) | not finite; at least 7x if the next run had 1 defect | - |
| Defects per review, working set, final version | primary (studied) | 9.25 (round 2 grading; round 1: 7.75) | 0.75 | 0.0 | not finite | - |
| Missed planted bugs | guard rail (may not rise) | 0 of 11 | 0 | 0 of 11 | - | yes |
| Craft score C1-C11 | guard rail (may not drop) | held-back 6.5/11; working 28/44 | >= 1x | held-back 10.5/11; working 43/44 | - | yes |
| SKILL.md length | guard rail (under 150 lines; bundled files excluded) | 45 lines | <= 150 | 84 lines | - | yes |
| Tokens per run | guard rail (at most 2x) | about 101-103k | <= 2x | about 114-116k | 1.13x | yes |
| Review length | info | 917-1379 words | - | about 300-540 words | - | - |
| Wall clock per run | info | 41-56 s | - | 45-95 s | - | - |

Round history: first over-cooked version measured 4 defects on the working set (7.75x, Cooked); fixes by cause (verify questions must change the verdict; post-commit side effects are not blocking; admin routers are cross-tenant) brought it to 0.

Master's own documented numbers, if any: none for PR review.

**Doneness:** Over-cooked, on a small sample. 0 defects measured against a target of 0.75, all guard rails held.

Caveats: 6 graded reviews of the final version and one held-back task; a single grader per round, and the same 1x reviews scored 31 and 37 by two graders, so noise counts carry about plus or minus 20%. Both versions caught every planted bug, so this test set measured noise and format, not recall; the user's main pain (missed bugs) is not separated by it. Rubric items C9 (length) and C10 (line evidence) are enforced by the skill's own checker, so part of the craft gain is the skill meeting checks it was built for; both come from the order ("not volume", "paste into GitHub"). Test PRs are synthetic.

## Next lever

Harder recall tests: real historical bug-introducing PRs from the team (races and migrations that reached production), with larger diffs. Then lever 7 for real: run the six scenarios as parallel subagents and measure whether recall rises on the harder set. Risk: more noise, which the precision gate has to hold.

## Shelf life

Re-check when: an independent (non-vendor) benchmark of PR review with published data appears; Postgres changes lock behavior for ALTER TABLE operations; FastAPI or SQLAlchemy change sync/async execution rules. Otherwise roughly a year.
