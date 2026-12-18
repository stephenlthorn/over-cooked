# Recipe card: csv-findings-memo

Researched: 2026-12-18
Status: Measured

## The order

- Task: analyze a CSV export and write a short findings memo answering a manager's question.
- Runs on: a Claude agent with file and shell tools and Python 3 (stdlib assumed), subagents available, no web, no human. Inputs: exports of a few hundred rows (sales, support tickets, product usage, billing, leads) plus a one-to-three sentence question.
- Order checklist (user's words): "a question from my boss" (answer it); "short findings memo" (made a number in iter-3: page one at most 550 words, about one printed page, what a manager reads between meetings; verification detail in an appendix); "duplicate rows"; "mixed units"; "averages that hide what's really going on"; "the analysis to be right"; "say plainly what it can't conclude" (iter-3: no statistics jargon on page one).
- Outcome (iter-3): the boss can decide what to do about their question from page one, trusting the numbers and knowing what is still open. When a rule conflicts with this, the outcome wins.
- Primary axis: better (the stated pain is wrong conclusions).
- Measure: defects = FAILs on the pass/fail rubric in `rubric.md` (per-task Part A items from the answer key, 13 general Part B items, 5 hardened Part C items; 28 to 31 applicable per task), mean of two independent blind graders who hold the answer key and recompute figures from the CSV. Assumption: the agent-written answer keys capture what a careful analyst would call wrong.
- Test tasks: 5 synthetic exports (T1-T4 working set, T5 held back) written by a separate subagent from the order alone, before any skill design, replying with file paths only. The designer never opened the keys; trap details reached the designer only through grader failure lines after the 1x was graded. In `tests/`.

## The chef

**Pick:** Patrick Riley, "Good Data Analysis" (Google), as the process spine; Jeff Leek's data analysis checklist for question-first and wording rules; the Quartz Guide to Bad Data as the trap catalogue. A prior research pass (a colleague's notes) proposed the same spine; I re-read the primary sources and kept it.

**Verdict, as strongly as the evidence allows:** the most institutionally adopted, fully public, practitioner-written process for checking an analysis before trusting it. Nobody in this field has measured results on findings-memo correctness, so "best in the world" is not provable for any candidate.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | No measured outcomes of human memo correctness exist for any candidate. Agent benchmarks measure models, not a transferable human process | https://arxiv.org/html/2506.08249v2 (read); prior notes cite arxiv 2511.22884 | not obtained (no such data for anyone) |
| Peer verdict | Google hosts it as official developer guidance, translated into 10+ languages; reviewed by named Google data scientists; Nature ran Riley's 2019 pitfalls Comment | https://developers.google.com/machine-learning/guides/good-data-analysis (read); search results listing the translations; prior notes for Nature (pubmed 31363197) | verified (Google, translations); Nature single-source (prior notes) |
| Transfer | Riley reports it became his most-read work at Google; Google adoption is institutional transfer. No measured outcomes of followers | https://www.unofficialgoogledatascience.com/2016/10/practical-advice-for-analysis-of-large.html (search snippet this session; prior notes) | single-source (self-report) |
| Documented process | Full guide read this session: technical, process and mindset sections with reasons | Google guide above | verified (primary) |

Borrowed masters, validated briefly:
- Leek checklist (The Elements of Data Analytic Style, ch. 14): read in full from a PDF copy this session (course archive https://bsierieb1.github.io/xdasi-bio-2021-archive/best_practices/pdf_files/datastyle.pdf). Verified primary. The prior pass had only a secondary summary.
- Quartz Guide to Bad Data: read primary this session (https://github.com/Quartz/bad-data-guide, CC BY-NC 4.0). Verified primary.
- Agent-specific failure modes: Radar benchmark (code agents "drop rows" with generic routines without naming the issue; accuracy falls sharply on logically inconsistent tables) - verified (arxiv HTML read); KDnuggets practitioner test of ChatGPT (wrong interval for the question, numbers no code computed, trends read from immature data, blanks silently dropped) - single-source, anecdotal.

**Counter-evidence found:** Searched for criticism of Riley's guide (this session: one search on citations/recommendations; prior pass: one on critique / forking paths). None direct. Weaknesses carried forward: written for large logged datasets with peers and history available (no peers, no history here); warns only weakly about many-slices false positives (added as hunt item D6). Leek's ban on causal language is itself criticized as too strict for science (a PMC commentary, search result only); for a business memo from observational exports the ban fits, so it was kept as "describe the change, do not assert the cause".

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Peng and Matsui, The Art of Data Science | individual, book | Borrowed the "sharp expectation" step (prior notes, sample PDF); EDA checklist not readable |
| Quartz Guide to Bad Data | team, codified catalogue | A catalogue, not a process. Used as the hunt list backbone |
| Jeff Leek | individual, checklist | A checklist, less of a process; borrowed for question-first and causal wording |
| Many-analysts studies (Silberzahn 2018) | measured study | Measures divergence, no method; supports pinning the question (prior notes) |
| LLM data-agent benchmarks (Radar, DAComp) | measured contest | Measure models; used as the agent failure catalogue |
| Tukey / classic EDA | the name everyone would guess | Not checked with a fetched source; no memo-writing process. Not tested, not rejected on evidence |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Start with a question; specify its type and the success metric before touching data; ask if the data can answer it | Analysis without a question drifts | Riley; Leek 14.1 | sourced |
| 2 | Confirm how data was collected: population, time range | Setup explains later surprises | Riley | sourced |
| 3 | Separate validation, description, evaluation | Agree on facts before meaning | Riley | sourced |
| 4 | Look at distributions and raw examples incl. extremes | Summaries hide clusters; code misreads records | Riley; Leek 14.2, 14.4 | sourced |
| 5 | Know why outliers exist before excluding | Outliers reveal bugs | Riley | sourced |
| 6 | Identify missing-data codes; check units of all data points | Codes and units corrupt aggregates | Leek 14.2, 14.4; Quartz | sourced |
| 7 | Check consistency over time and what should not change | Coverage shifts mimic effects | Riley | sourced |
| 8 | Acknowledge and count every filter; ratios with explicit numerator/denominator | Hidden filters change answers | Riley | sourced |
| 9 | Slice; watch mix shifts | Simpson's paradox | Riley | sourced |
| 10 | Uncertainty for each estimate; practical significance | Noise; non-significant is not neutral | Riley; Leek 14.5, 14.8 | sourced |
| 11 | Measure twice, different ways | Disagreement exposes bugs | Riley | sourced |
| 12 | Hypothesize and seek disconfirming evidence; skeptic and champion | Avoid seeing the hoped-for answer | Riley | sourced |
| 13 | No causal language without randomization | Credibility | Riley; Leek 14.7 | sourced |
| 14 | Do no calculation by hand; script everything | Reproducibility | Leek 14.11 | sourced |
| 15 | Share with peers first; admit ignorance | Peers catch gotchas | Riley | sourced |

## The failure catalogue

Full list in `hunt-list.md` (28 items in six groups, each with detection, correct handling, and the look-alike to leave alone). Sources: Quartz (duplicates, zeros for missing, units, spelling, date formats, numbers as text, aggregations over missing, non-random sample, margin of error, timeframe, outliers) - sourced; Riley (outliers, mix shift, filtering, ratios, noise, causation, consistency over time) - sourced; Leek (missing-data code, units in range, causal wording) - sourced; Radar (impossible cross-field values; generic row-dropping) - sourced; KDnuggets (wrong interval, untraced numbers, immature trends, silent blank-dropping) - single-source; immature outcomes, test records, proxy metrics, recorded-vs-realized - inferred.

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" with the seven order-checklist lines, read first and checked last | no |
| 3 Hunt list | `references/hunt-list.md`, my own rewrite of the prior notes plus Leek, Radar and KDnuggets items; every item has its look-alike | no |
| 4 Evidence rule | Every memo number must be printed by the analysis script into facts.txt; `check_memo.py` traces them | no (Leek 14.11 made mechanical) |
| 5 Independent audit | Mandatory fresh subagent recomputes from the raw CSV and walks the hunt list; written fallback when subagents are absent | yes: replaces Riley's "share with peers first", which needs a human |
| 6 Precompute | `profile_csv.py` (duplicates incl. normalized IDs, test markers in every column, sentinels, units by magnitude, labels, dates and order, partial periods, impossible date pairs, blank outcomes by month, record types); `stats.py`; memo template with a worked example | no |
| 8 Tighten the loop | `check_memo.py`: traced numbers, required sections, figure in the opening, each limit says what would settle it, no em dashes. No word cap | no |
| 9 Second master | Leek question-first and causal wording; Quartz catalogue; Peng sharp expectation; agent-failure papers | no |
| 1 Cut human steps | Dropped "compare with past measurements", "standard metrics first", "new metrics on old features": no history or prior metrics in a single export. Their concern moves to "What this can't tell us" | yes, because the inputs carry no history |
| Not used: 10 Shrink | No memo word cap. The order says "short", not a number; length is policed by B13 and by preference | n/a |
| Round 2 fixes (by cause) | Limits must come from three sources (question gaps, every assumption a number depends on, secondary metrics the file cannot define), then be cut to those that could change the decision | no |
| Round 3 fixes (by cause) | Censoring decided by printed mature-cohort numbers, not argued in words; facts labelled raw vs cleaned; audit checks internal contradictions; audit findings that are only possibilities go to limits, not the answer; audit notes stay out of the memo (a round 2 memo leaked them) | no |
| After round 3, before held-back (untested on the working set) | Audit-flagged unfounded caveats get deleted, not kept out of caution; hunt list E2 adds "a single period cannot show a trend"; E3 adds "recorded is not realized" | no |

Disclosure: some fixes were prompted by working-set failures I saw in grader output (near-duplicate IDs, test markers in a second column, censoring, proxy metrics). Each was written as a general rule; none names a test task's columns or values. The worked example in the template is invented and shares no data with the tests.

## Scorecard

Sample: 4 working tasks x 3 heated rounds (one run per cell), 1 held-back task run once per version. The same 1x memos were re-graded in every round.
Graded by: two independent Sonnet graders per round with the answer key, recomputing from the CSV; memos copied under random A/B labels. Styles differ visibly, so graders could tell the two memos apart but not which process made which.
Floor on the primary axis: 0 defects. One held-back task (29 applicable checks) can only show 0, 0.5, 1 ... defects, so its multiple is coarse.

1x rubric headroom: on the first 13 general criteria plus key items the 1x passed 87 percent; Part C (5 criteria) was added and the 1x re-scored at 86 percent (17 of 118 defects per grader). It was not hardened further because every 1x defect sat on the user's stated pain (missed near-duplicates and test records, censoring, wrong numbers, missing limits), and 17 defects is enough to register a tenfold change.

Guard-rail tolerances were written down in the builder's work notes before the first heated run.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects, held-back T5 (reported) | primary | 9.5 of 29 (graders 9, 10) | 0.95 | 0.5 of 29 (graders 0, 1) | 19x | - |
| Defects, working set, final round (r3) | primary (studied) | 18.5 (4.6/task) | 1.85 | 3.0 (0.75/task) | 6.2x | - |
| Defects, working set, r1 / r2 | primary (studied) | 21 / 24.5 | - | 2.5 / 6.5 | 8.4x / 3.8x | - |
| Preference (graders' choice) | guard rail (win or tie at least half) | - | - | heated preferred 26 of 26 judgments | - | yes |
| Agent tokens per run (runner only) | guard rail (at most +60 percent) | 107k | - | 129k | +20 percent | yes for the runner; audit subagent tokens were not captured by the harness, so the full cost is higher and unmeasured |
| SKILL.md lines | guard rail (under 250) | 30 | - | 121 | 4x | yes |
| B13 usable as delivered | guard rail (no more fails than 1x) | 0 fails | - | r3 + held-back: 0; r2: 2 (audit notes leaked; fixed in r3) | - | yes in the final version |
| Memo words | info (no cap) | ~900 avg | - | ~1,080 avg | +20 percent | - |
| Wall clock per run | info | ~75 s | - | ~210 s | 2.8x | - |

Master's own documented numbers: none published.

**Doneness:** Over-cooked on the reported held-back measure (19x, guard rails held), read with care: the working set measured 6.2x in the final round (Cooked), and the held-back 1x run was unusually weak (9.5 defects vs a working-set average of 5.3 per task), which inflates the held-back multiple. A conservative reading is Cooked, around 6x.

Caveats: five synthetic tasks, one run per cell; grader disagreement of up to 1 defect per memo, and round-to-round grading of the same 1x memos ranged 18.5 to 24.5 for the working set; the heated version's run-to-run variance (2.5 to 6.5 across rounds, with skill changes between) is as large as some of the differences; answer keys are agent-computed; the last small change to the skill was tested only on the held-back task.

## Next lever

Make the audit's limit-coverage check mechanical: have the auditor output a list of "must-mention" limits from the raw data, and have `check_memo.py` reconcile it against the memo's limits section. All remaining defects were missing or surplus limits. Risk: more tokens and a checker that pads limits, which would trade a coverage defect for an over-hedging one.

## Shelf life

Riley's guide was last majorly updated in 2019; the principles are stable. Re-check if Google retires it, if a benchmark starts measuring analysis-memo correctness with a published method, or after about a year.


## Iter-3 revision (2026-12-18): bringing the skill in line with the revised over-cooked rules

| Revised rule | Change | Why |
|---|---|---|
| Station 1: turn quality words into numbers | "Short" = page one (title, answer, what the data shows, what it can't tell us) at most 550 words; cleaning table, checks and method move to an appendix. "Plainly" = no statistics jargon on page one. Both are checked by `check_memo.py` and added to the rubric as B14 and B15. Met by ranking (what changes the answer or decision stays on page one), never by cutting | iter-2 memos ran 970-1,190 words with interval jargon in the opening; iter-2 had read "no invented limits" as "no limit" |
| Station 1: name the outcome | One outcome line in SKILL.md; used as the tie-breaker in the audit step | Settles rule-vs-reader conflicts |
| Station 6: the audit | Auditor separates claims from clearly marked possibilities; when the auditor objects to a rule-driven item, the run decides by the outcome, not by the skill | Revised audit refinements |
| Station 6: steps leave evidence | Each step writes a named file (question.md, profile.txt, hunts.md with one line per hunt item A1-F3, facts.txt, audit.md with answers 1-5 and a "Changes made:" line). `check_memo.py OUT` fails if any is missing or empty | In iter-2 round 1, two runs reported doing the audit in-process instead of spawning a subagent; now the audit cannot be skipped silently |
| By cause, after the re-check (untested) | Hunt list E1 now covers group comparisons (a channel that scores better may attract different customers), not only before/after | Both graders flagged the new T5 memo for dropping the selection limit |

Re-measure (lean, as asked): the new version run once on T1, T4 and T5; graded blind against the iter-2 final memos for the same tasks by two fresh Sonnet graders with the rubric including B14/B15. The 1x memos were not re-graded on B14/B15 (all 767-1,207 words with no appendix, so they would fail B14; unmeasured).

| Measure | Before (iter-2 final) | After (iter-3) | Note |
|---|---|---|---|
| Defects, full rubric incl. B14/B15 (3 tasks, mean of 2 graders) | 8.5 | 5.0 | graders 9/8 vs 6/4 |
| Defects on the old criteria only | 3.5 | 5.0 | difference 1.5 is within grader disagreement (2); the new T5 memo dropped the selection limit (both graders) and the new T1 memo asserted an out-of-file reason (both graders) |
| B14 short / B15 plain fails | 6 of 6 / 4 of 6 | 0 / 0 | |
| Preference | 0 of 6 | 6 of 6 | every grader picked the shorter memo on every task |
| Total memo words (page one) | 1,082-1,190 (no page split) | 811-882 (541-549) | page one sits just under the limit in all three runs |
| Runner tokens | 125-138k | 128-149k | audit subagent tokens not captured |
| SKILL.md lines | 121 | 132 | |

Held-back caveat: T5 was used once in iter-2 and once here; it is no longer unstudied. Doneness, iter-3: the defect multiple against the 1x is no longer measured on a comparable basis (the rubric changed); against the iter-2 final version the new version wins the preference 6 of 6 and removes the length and jargon failures, at a cost of up to 1.5 more defects on the old criteria that is within grader noise. Not called over-cooked on this evidence.
