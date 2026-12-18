# Recipe card: pr-code-review

Researched: 2026-12-18
Status: Measured

## The order

- Task: review Python backend pull requests for the bugs that matter.
- Runs on: a fresh agent with file and shell tools (subagents optional, no web, no human) for a tech lead of a FastAPI / SQLAlchemy / Postgres / asyncio team. Input: unified diff plus PR description.
- Order checklist: (1) input is diff + description only; (2) catch races; (3) catch auth holes; (4) catch bad migrations; (5) review pasteable into GitHub; (6) "catching what matters, not volume": no style nits, findings ranked, low noise.
- Not imposed: no length cap, no finding cap, no praise section (the order did not ask for any of these).
- Primary axis: better.
- Measure: defects per review, from rubric Part 1 (`rubric.md`): missed planted bug (1; a blocking bug labelled non-blocking or left as a vague verify = 0.5), correct code flagged (trap), unsupported claim, style/generic noise item, failed order item. Mean of two independent blind graders. Assumption: planted bugs and look-alike traps written by an independent subagent stand in for the team's real misses.
- Test tasks: 9 synthetic PRs (diff, description, answer key) written by a separate Sonnet subagent from the order alone. Tasks 1-6 were written before any design; tasks 7-9 were requested after the 1x caught every planted bug in 1-4, with a brief from the builder listing harder bug shapes (that brief also shaped hunt-list sections S and X, so 7-9 flatter the skill somewhat). Working set: 1, 2, 3, 4, 7, 8. Held back: 5, 6, 9 (builder never opened their diffs or keys). Answer keys sit in `tests/task-N/answer-key.md`.

## The chef

**Pick:** scenario-based (defect-based) reading, Porter, Votta and Basili, as the spine: one procedure per defect class, separate readers, merged results. Domain procedures borrowed from codified rulebooks: Postgres docs (ALTER TABLE lock levels, explicit locking, isolation), strong_migrations (Andrew Kane), OWASP API Security Top 10 (API1 BOLA), Python asyncio docs, FastAPI async docs, SQLAlchemy asyncio docs. Comment conventions from Google's code review guide.

**Verdict, as strongly as the evidence allows:** the reading method with the strongest controlled-experiment record for raising defect detection in a reviewed artifact, with a published procedure and replications whose results are mixed. Nobody, human or AI, has independently verified results at catching races, auth holes and bad migrations in PR review; the domain content is therefore borrowed from rulebooks, and the split-into-focused-passes idea has fresh support from a 2026 bug-finding benchmark on coding agents.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Scenario readers found more defects than ad hoc and checklist readers in controlled experiments (students and Lucent professionals); checklist no better than ad hoc | https://www.cs.umd.edu/~aporter/html/scenarios.html (fetched by the earlier research pass) | single-source |
| Results (agents, adjacent) | Coding agents auditing small file sets in separate sessions raised recall about tenfold over one whole-repository audit; best of ten models still recovered only 20.8% of maintainer-fixed bugs at under 9% precision; agents over-report local arithmetic/comparison errors and under-report missing branches for supported input variants | https://arxiv.org/pdf/2610.35987 (PROBE, LogicStar / ETH, Oct 2026; pages 1-2 read) | verified (primary) for the stated numbers |
| Results (agents, adjacent) | On CR-Bench (real bugs mapped to their introducing PRs), single-shot LLM reviewers reached 18-27% recall with 3-4% precision; an iterative "find what you missed" loop raised recall (27 to 33%) but cut signal-to-noise (5.1 to 2.0) | https://arxiv.org/html/2603.11078v1 | verified (primary) |
| Peer verdict | Replicated and extended by Basili et al., Laitenberger et al. (Bosch), Fusaro et al., others | Porter page above; search snippets for Laitenberger, El Emam and Harbich 2001 | single-source / not obtained (snippets) |
| Transfer | Some industrial replications favour perspective/scenario reading (Bosch, 60 developers, lower cost per defect); others find no significant difference between perspectives or against checklists | search snippets only; https://publica.fraunhofer.de/handle/publica/199594 was blocked by bot protection | not obtained (snippet-level only) |
| Documented process | Scenarios are procedures per defect class, one reader per scenario, coordinated coverage | Porter page above | verified at summary level; full papers not obtained |

Supporting evidence used in the skill:
- Ordinary review finds few defects (about 14% of comments), drifts to easy comments, and understanding the change is the hard part. Bacchelli and Bird, ICSE 2013, https://web.eecs.umich.edu/~weimerw/2018-481/readings/codereview.pdf (verified by the earlier pass, primary).
- Security review: 30 developers, none found all 7 vulnerabilities; false reports correlated with true ones. Edmundson et al., https://people.eecs.berkeley.edu/~daw/papers/coderev-essos13.pdf (verified by the earlier pass).
- Google review guide (functionality incl. concurrency, severity labels, explain why): https://google.github.io/eng-practices/review/reviewer/looking-for.html , https://google.github.io/eng-practices/review/reviewer/comments.html (verified by the earlier pass).
- Postgres ALTER TABLE: default ACCESS EXCLUSIVE; non-volatile defaults no rewrite; volatile defaults rewrite; SET NOT NULL scans unless a valid CHECK proves it; NOT VALID skips the scan; VALIDATE CONSTRAINT takes SHARE UPDATE EXCLUSIVE; ADD FOREIGN KEY takes SHARE ROW EXCLUSIVE on both tables; TYPE change rewrites unless binary-coercible. https://www.postgresql.org/docs/current/sql-altertable.html (verified this session; this closes what the earlier pass marked inferred).
- SQLAlchemy: AsyncSession not safe across concurrent tasks; implicit lazy loading fails under asyncio; expire_on_commit=False recommended. https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html (verified this session).
- strong_migrations README, OWASP API1:2023, Postgres locking/isolation, Python asyncio-dev, FastAPI async: URLs in the earlier pass, verified there, kept.

**Counter-evidence found:** the scenario experiments were on requirements documents, not code diffs, so transfer to PR review is inferred; perspective-based reading replications are mixed (several non-significant results, perspectives often not different from one another); the +35% figure from the earlier pass was never fetched. The agent benchmarks (PROBE, CR-Bench) are recent preprints, partly vendor-affiliated (PROBE authors are at LogicStar), with LLM-based matching or judging. Searches run this session: perspective-based reading replications/meta-analysis; independent LLM code review benchmarks 2025-2026. The earlier pass searched scenario-reading replication, checklist effectiveness, SmartBear-Cisco, AI review benchmarks and their criticism, Google, Bacchelli and Bird, Edmundson.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Google eng-practices | institution | Documented and widely copied, but no defect-detection results; kept for comment conventions |
| Checklist / Fagan inspection, SmartBear-Cisco | method / vendor study | Checklist reading measured no better than ad hoc; Cisco numbers vendor-only |
| AI review tools and their self-run benchmarks | measured contest | Self-reported, contradictory between vendors, no documented process |
| Reflexion-style "look again" loops | method | CR-Bench: recall up, signal-to-noise down; used only with a pruning gate and an outside audit |
| strong_migrations, OWASP | practitioner / institution | Rulebooks for one class each, no review process; used as scenario content |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Understand the change and its reason first; treat claims as hypotheses | Understanding is the main challenge; descriptions mislead | Bacchelli and Bird; Google | sourced |
| 2 | Split review into defect classes, one procedure per reader | Focused readers find more of their class and no fewer of others | Porter et al.; PROBE (agents, adjacent) | sourced |
| 3 | Coordinate classes for full coverage | Distinct responsibilities avoid gaps | Porter et al. | sourced |
| 4 | Read every line, look at context | Bugs hide outside the obvious hunk | Google | sourced |
| 5 | Merge findings | Detection happens in individual reading | Porter et al. | sourced |
| 6 | Explain why, label severity | Author can prioritize and act | Google | sourced |
| 7 | Say what was reviewed | Reader knows coverage | Google | sourced |

Decision rules, quality bars, refusals:
- Concurrency must be reasoned about, not tested by running once (Google).
- Object-level authorization in every function that fetches by client-supplied id (OWASP API1).
- Expand/contract for renames and drops; concurrent indexes in autocommit blocks; NOT VALID then VALIDATE; batched backfills outside the DDL transaction; lock_timeout (strong_migrations; Postgres docs).

## The failure catalogue

| Mistake or over-reach | How it shows up | How the master catches it | Source | Tag |
|-----------------------|-----------------|---------------------------|--------|-----|
| Drift to easy comments | Naming, style, docstrings dominate | One class per pass | Bacchelli and Bird; Porter | sourced |
| Trusting the description | "One transaction so it's safe" accepted | Claims are hypotheses | Bacchelli and Bird | sourced |
| Lost update / check-then-act | Read, check in Python, absolute write | Conditional UPDATE or FOR UPDATE on the deciding row | Postgres docs | sourced |
| BOLA / IDOR | Fetch by id with no owner scope | Scope every client-id fetch | OWASP | sourced |
| Unsafe migration | Non-concurrent index, NOT NULL, rename with code, backfill in the DDL transaction, FK validated in one step | Lock-level reasoning | Postgres docs; strong_migrations | sourced |
| Blocking the loop / missing await / lost tasks / shared AsyncSession | Sync I/O in async def; un-awaited coroutine; gather on one session | asyncio, FastAPI, SQLAlchemy docs | docs | sourced |
| Over-reporting | False reports rise with true ones; "look again" adds noise | Failure-path gate, outside audit | Edmundson; CR-Bench | sourced |
| Agents over-report local arithmetic, miss missing branches | Many comparison nitpicks, few missing-variant findings | Contracts and edges pass (X1) | PROBE | sourced |
| Over-reach: blocking call in plain def endpoint | Flagging FastAPI threadpool endpoints | Leave-alone rule | FastAPI docs | sourced |
| Over-reach: re-arguing an announced contract change | Renamed field or dropped offset paging flagged as a bug | Gate 2 | test grading (round 1) | inferred |
| Over-reach: generic Verify items | "Confirm pool size", "verify Scope has region" | Verify must tie to a specific doubt from the diff | test grading (round 1-2) | inferred |
| Over-reach: hardening an already-safe migration | lock_timeout / IF NOT EXISTS / backfill speed critiques | Over-reach list; M10 folded into real findings | test grading (round 2) | inferred |
| Under-labelling severity | Deadlock or race reported as should-fix | Blocking definition includes routine concurrency failures | held-back grading | inferred (fix untested) |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" with target, order checklist and end-of-run check before the process | no |
| 3 Hunt list | `references/hunt-list.md`: per class, shape, failure path, fix, test, leave-alone; section S (system facts) and X (contracts/edges) added | no (scenario content) |
| 4 Evidence rule | Step 4 gates: failure path from diff lines only; unseen code becomes a specific Verify item | no |
| 5 Independent audit | Fresh subagent answers five questions incl. refuting each finding and walking the hunt list | no |
| 5b / 7 Independent passes | Five class passes, each writing its own file; parallel subagents when available | no (it is one reader per scenario) |
| 6 Precompute | `scripts/annotate_diff.py` (line numbers, routes and auth params, writes, migration ops, async hazards, claims), `assets/review-template.md`, worked example | no |
| 8 Tighten the loop | `scripts/check_review.py`: verdict, coverage lines, Fix/Test per finding, every cited `path:N` exists in the diff, no placeholders or process talk; `--work` refuses to pass unless the passes and audit files exist | no |
| 1 Cut | No praise, no PR restatement, no nit tier | yes: Google encourages noting good things and allows "Nit:"; the order asks for what matters, not volume |
| Not applied | 10 Shrink: no length or finding cap, because the order did not ask for one | - |

## Scorecard

Sample: 6 working tasks x 3 rounds (1 run per version per round), 3 held-back tasks (1 run per version). All runs and graders were Sonnet subagents.
Graded by: two independent Sonnet graders per round, given the rubric, answer key, diff, description and two reviews under neutral shuffled labels. Formats differ, so blindness is partial. Graders also stated a preference.
Floor on the primary axis: 0 defects is reachable; grader disagreement on the final version was about 0.3 defects per review, so differences below that are noise.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per review, held-back (tasks 5, 6, 9) | primary | 8.0 (A 23, B 25 over 3) | 0.8 | 0.5 (A 1.5, B 1.5 over 3) | 16x | - |
| Defects per review, working set, final round | primary (studied) | 6.42 (same-round grading; 6.19 pooled over 3 rounds) | 0.62 | 0.5 (A 4, B 2 over 6) | 12.8x | - |
| Round history (working) | info | - | - | r1 1.33 (4.6x), r2 0.96 (6.4x), r3 0.5 (12.8x) | - | - |
| Missed planted bugs (D1) | guard rail (may not rise above 1x) | 0 everywhere | 0 | held-back 0.5 (task 5: deadlock found but labelled should-fix, both graders); working r3 0 | - | **no, by 0.5** |
| Craft C1-C15 | guard rail (may not drop) | held-back 35/45; working r3 73/90 | >= 1x | held-back 42.5/45; working r3 88/90 | - | yes |
| Preference | guard rail (win majority) | - | - | over-cooked preferred on 21 of 21 task gradings (both graders, all rounds) | - | yes |
| SKILL.md length | guard rail (<= 200 lines; bundled files excluded) | 37 lines | <= 200 | 79 lines | - | yes |
| Tokens per run (processed, incl. cache reads, parent + child agents) | guard rail (<= 5x) | ~578k held-back, ~567k working | <= 5x | 2.54M held-back (4.4x); 2.64M working r3 (4.65x) | 4.4x | yes |
| Output tokens per run | info | ~13k | - | ~52k held-back | 3.9x | - |
| Review length | info | 1,229-1,488 words (held-back) | - | 979-1,137 words | - | - |
| Wall clock per run | info | ~50 s | - | 96-314 s | - | - |

Master's own documented numbers, if any: none for PR review.

**Doneness:** Burnt, by the letter of one guard rail: on the held-back set the over-cooked version found every planted bug but labelled one blocking deadlock as should-fix, a 0.5 half-miss where the 1x had 0. On the primary measure it reached 16x (held-back) and 12.8x (working), was preferred every time, and held every other guard rail. After the held-back run the blocking definition was widened to cover routine concurrency failures (deadlocks, serialization failures); that change is untested.

Caveats: 3 held-back reviews total 1.5 defects, so one more defect would move the multiple to about 10x and two more to about 6x; the sample cannot distinguish 10x from 20x. Both versions found every planted bug on all nine PRs (differences in D1 came only from severity labels), so this test set does not show that the skill catches more bugs, which is the user's main pain; the measured gain is in precision (traps and noise not flagged), severity, evidence and format. Round 1 ran before the guard rails were written down (written after round 1, before round 2). Tasks 7-9 were requested with bug shapes the builder named, and the hunt list grew sections covering those shapes. In heated runs the hunt passes ran as sequential separate passes in one context, not parallel subagents; the audit ran as a fresh subagent in about half the runs and inline in the rest. Some answer-key traps are debatable (one grader counted an FK added in one step to an existing table as a bonus find, the other as a trap); the skill follows the Postgres docs there.

## Next lever

Recall tests that can fail: real historical bug-introducing PRs from the team (races and migrations that reached production), plus a run of the five passes as true parallel subagents to measure whether recall rises on them. Risk: more candidates and so more noise, which the step 4 gates and the audit must hold.

## Shelf life

Re-check when an independent PR-review benchmark with published data appears, when Postgres changes ALTER TABLE lock behaviour, or when FastAPI or SQLAlchemy change their sync/async execution rules. Otherwise about a year.
