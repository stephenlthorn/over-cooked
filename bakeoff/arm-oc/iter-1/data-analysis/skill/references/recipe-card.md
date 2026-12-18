# Recipe card: csv-findings-memo

Researched: 2026-12-18
Status: Measured

## The order

- Task: analyze a CSV export and write a short findings memo answering a boss's question.
- Runs on: a Claude agent with file and shell tools, Python 3 (stdlib assumed; pandas not assumed), no web, no human; inputs are exports (sales, support tickets, product usage) of a few hundred rows plus a one-to-three-sentence question.
- Order checklist (user's words): "short findings memo"; answers "a question from my boss"; catch "duplicate rows"; catch "mixed units"; catch "averages that hide what's really going on"; "the analysis to be right"; "say plainly what it can't conclude".
- Primary axis: better (the stated pain is wrong conclusions).
- Measure: defects = FAILs on a 19-criterion pass/fail rubric (`rubric.md`), graded blind by a separate agent holding the task's answer key, which recomputes key figures from the CSV. Assumption: the rubric and the answer keys capture what a careful analyst would call wrong; the keys were written by an agent, not a human analyst.
- Test tasks: 5 synthetic exports written by a separate subagent from the order alone, before any skill design: T1 sales orders, T2 support tickets, T3 product usage / onboarding, T4 CRM deals (working set), T5 subscription charges and refunds (held back, run once per version). Each has 2-4 planted traps, 1-2 look-alikes that must not be "fixed", a computed correct answer, and the limits a memo must state. In `../tests/`. Caveat: the builder saw a one-line summary of each task's traps when the writer finished; hunt-list examples were then rewritten to avoid task specifics.

## The chef

**Pick:** Patrick Riley, "Good Data Analysis" (Google), as the process spine. Borrowed techniques: Quartz Guide to Bad Data (trap catalogue), Peng and Matsui's epicycle "sharp expectation", Jeff Leek's causal-language and uncertainty rules, and the many-analysts finding that vague questions drive divergent answers.

**Verdict, as strongly as the evidence allows:** the most widely institutionalized, fully public, practitioner-written process for checking an analysis before trusting it. No candidate has measured results on memo correctness, so "best in the world" is not provable for anyone in this field.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | No field data measures the correctness of human analysts' findings memos for anyone on the list. Agent benchmarks (InsightBench, DDR-Bench, DataGovBench) measure models, not a transferable process | https://arxiv.org/abs/2511.22884 (search result), https://arxiv.org/abs/2607.06482 | not obtained (no such data exists for any candidate) |
| Peer verdict | Google republished the guide as official developer guidance in about ten languages; Nature ran Riley's 2019 Comment on analysis pitfalls; an independent Korean translation and a CAUSEweb (statistics education) listing exist | https://developers.google.com/machine-learning/guides/good-data-analysis, https://research.google/pubs/three-pitfalls-to-avoid-in-machine-learning/, https://www.pubmed.gov/31363197/ | verified (Google + Nature); CAUSEweb and translation single-source (search snippets; CAUSEweb page failed TLS) |
| Transfer | Riley reports it became the most-read thing he wrote at Google and is still open on colleagues' screens years later; Google adopting it as public guidance is institutional transfer. No measured outcomes of followers | https://www.unofficialgoogledatascience.com/2016/10/ | single-source (self-report) |
| Documented process | Full guide read: technical checks, process, mindset, with reasons | https://developers.google.com/machine-learning/guides/good-data-analysis | verified (primary) |

**Counter-evidence found:** searched for direct criticism of the guide (one search, Gelman/forking-paths angle): none found. The nearest critique is general: slicing many ways makes spurious findings likely, and exploratory findings get passed off as confirmatory (Gelman's blog, Liu/Althoff/Heer CHI 2020, via search results only). The guide itself warns about this, but weakly, so it went into the hunt list as D5. The guide is written for large logged datasets with peers available; "share with peers" and "compare with past measurements" have no equivalent for a lone agent (see Heat applied). The many-analysts study (Silberzahn et al. 2018) shows skilled teams diverge on one dataset; a 2023 review attributes much of that to vague questions and missing expertise, which supports pinning the question first. Searches: "Good Data Analysis ... critique limitations exploratory vs confirmatory garden of forking paths".

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Peng and Matsui, The Art of Data Science | individual, book | Strong public process (epicycles verified from the sample PDF), but the EDA checklist detail could not be read (403 / truncated). Borrowed the sharp-expectation step |
| Quartz Guide to Bad Data (Groskopf et al.) | team, codified catalogue | A trap catalogue, not an analysis process. Used as the hunt list backbone |
| Jeff Leek, Elements of Data Analytic Style | individual, checklist | Checklist verified via a KDnuggets summary only (secondary). Borrowed causal wording and uncertainty rules |
| Many-analysts research (Silberzahn 2018; 2023 review) | measured study | Measures divergence, does not supply a method. Borrowed "pin the formal question" |
| LLM data-agent benchmarks | measured contest | Measure models; no winning documented process to adopt |
| Tukey / classic EDA | the name everyone would guess | Not checked with a fetched source this session; no memo-writing process. Recorded as not tested, not as rejected on evidence |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Start with a question, not data or a technique | Analysis without a question drifts | Riley | sourced |
| 2 | Understand how the data was collected; note unusual periods | Setup issues explain later findings | Riley | sourced |
| 3 | Separate validation, description, evaluation | Agree on what the data shows before debating what it means | Riley | sourced |
| 4 | Look at distributions and raw examples, including extremes | Summary stats hide clusters; code may misread records | Riley | sourced |
| 5 | Consider outliers; know why before excluding | Outliers reveal miscounting | Riley | sourced |
| 6 | Check what should not change; consistency over time | Systems break; coverage shifts mimic effects | Riley | sourced |
| 7 | Acknowledge and count every filter | Hidden filters change answers | Riley | sourced |
| 8 | Define ratios precisely | Filters hide in numerators/denominators | Riley | sourced |
| 9 | Slice; watch for mix shifts | Simpson's paradox | Riley | sourced |
| 10 | Consider noise and practical significance | Non-significant is not neutral; significant is not important | Riley | sourced |
| 11 | Measure twice, different ways | Disagreement reveals bugs | Riley | sourced |
| 12 | Form a hypothesis, try to disprove it; skeptic and champion | Avoid seeing the hoped-for answer | Riley | sourced |
| 13 | Correlation is not causation; say what you can and cannot claim | Credibility | Riley; Leek | sourced |
| 14 | Share with peers first; admit limits | Peers catch gotchas; admitting limits builds trust | Riley | sourced |
| 15 | Set a sharp expectation, compare, revise or fix the data | Makes surprises visible | Peng and Matsui (sample PDF) | sourced |

Decision rules and refusals: do not discard an outlier day without a causal reason (Riley); a small non-significant sample does not show "no change" (Riley); surprising data is usually an error until shown otherwise (Riley); avoid causal language without randomization (Leek); never divide an annual figure by 12 and call it monthly (Quartz).

## The failure catalogue

Full list in `hunt-list.md` (26 items, each with detection, handling and the look-alike to leave alone). Main sources: Quartz entries (duplicates, zeros for missing, sentinel values, inconsistent spelling, date formats, unspecified units, numbers stored as text, aggregations over missing values, non-random samples, margins of error, timeframe manipulation, inexplicable outliers) - sourced; Riley (outliers, mix shift, filtering, ratios, noise, causation, spurious slicing) - sourced; test/internal records, immature outcomes, hidden unit groups, over-hedging - inferred; agent-fabricated numbers and double counting - single-source (search-result summaries of agent benchmark papers; full text not obtained).

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" (10 lines) written into SKILL.md and checked at the end of every run | no |
| 3 Hunt list | `references/hunt-list.md`, Quartz + Riley + inferred items, each with what not to flag | no |
| 4 Evidence rule | Every memo number must be printed by the analysis script; `check_memo.py` flags untraced numbers | no |
| 5 Second pass from the input | Fresh subagent (or re-walk of hunt list) lists must-mention issues from the data, compared to the memo | yes: replaces Riley's "share with peers first", which needs a human |
| 6 Precompute | `profile_csv.py` (duplicates, near-dups, ID collisions, look-alikes, test markers, unit clusters, sentinels, label variants incl. "NA", dates, partial periods, record types, skew); `stats.py` (Wilson, Newcombe diff, bootstrap, mix check); memo template | no |
| 8 Tighten the loop | `check_memo.py`: word budget, section order, number in bottom line, traceable numbers, actionable can't-tell bullets, em dashes | no |
| 9 Second master | Peng/Matsui sharp expectation; many-analysts "pin the question"; Gelman forking paths as D5; Leek causal wording | no |
| 10 Shrink | Memo body capped at 350 words; method appendix optional | yes: Riley says nothing on length; the order asks for short |
| 1 Cut human steps | Dropped "compare with past measurements", "validate new metrics on known features", "standard metrics first": no history, no prior metrics, no web in this setting. Their concern moves to "can't conclude" (no external benchmark) | yes, because the inputs carry no history |
| Round 2 fix (by cause) | Immaturity cut must be evidenced and shown with/without (a run cut half a group on an assumption); can't-tell bullets must name what would settle them (two runs missed it), enforced by the checker | no |
| Post-held-back fix (unmeasured) | Bar line 5: headline uses only full, mature periods (held-back run pooled immature months into its headline) | no |

## Scorecard

Sample: 4 working tasks, 1 held-back task, 1 run per version per task.
Graded by: Sonnet subagents with the answer key, recomputing key figures from the CSV; memos copied under random IDs, both versions of a task graded side by side by the same grader. Styles differ visibly (long vs short memos), so the grader could tell the two apart but not which was which version.
Floor on the primary axis: 0 defects. Resolution is the real floor: on the single held-back task the only measurable outcomes for oc are 0, 1 or 2 defects, so the measurable multiples are 2x, 1x or unbounded; 10x cannot be shown on one task.

Baseline on the first rubric (13 criteria): 1x passed 46 of 58 applicable (79 percent), at the headroom limit, so the rubric was hardened to 19 criteria (coverage, measured-twice, actionable limits, over-hedging) before measuring.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects, held-back T5 (reported) | primary | 2 of 19 | 0.2 | 1 of 19 | 2.0x | - |
| Defects, working set, round 2 grading | primary (studied) | 21 of 74 (5.25/task) | 2.1 (0.53/task) | 2 of 74 (0.5/task) | 10.5x | - |
| Defects, working set, round 1 grading | primary (studied) | 19 of 75 | 1.9 | 2 of 75 | 9.5x | - |
| Tokens per run (agent) | guard rail (at most +50 percent) | 102k working / 105k held-back | - | 114k / 117k | +11 percent | yes |
| Memo body words | guard rail (at most 350, the order's "short") | 836 avg working / 766 held-back | - | 324 avg / 348 | 0.4x | yes |
| SKILL.md lines | guard rail (under 150; scripts and references excluded) | 34 | - | 80 | 2.4x | yes |
| Wall clock per run (agent) | info only (not the user's pain) | 57 s avg | - | 78 s avg | +37 percent | - |

Guard-rail tolerances were written down after the round 1 measurement, not before; a reader should discount them accordingly.

Master's own documented numbers: none published.

**Doneness:** Cooked (held-back 2.0x, guard rails held). The working set reached 10.5x, but it was studied; the held-back figure is the one reported.

Caveats: one held-back task and one run per cell; on T5 the plain process did unusually well (2 defects vs 4-8 on harder working tasks). Grader variance on the same 1x memos was 19 vs 21 defects across two gradings. Test data is synthetic and the answer keys were agent-computed.

## Next lever

Second pass as a mandatory, separate subagent with a checklist output that `check_memo.py` reconciles against the memo (lever 5 made mechanical). Both remaining defect types (a pooled immature headline, a comparison without n) are "rule present, run ignored", which a mechanical reconciliation would catch. Risk: more tokens per run and a checker that over-flags.

## Shelf life

Riley's guide was last majorly updated in 2019; the principles are stable. Re-check if Google retires the guide, if a benchmark starts measuring human or agent memo correctness with a published method, or after about a year.
