# Recipe card: saas-contract-review

Researched: 2026-12-18
Status: Measured (final version measured on the held-back task only; see Scorecard)

## The order

- Task: review SaaS vendor agreements and order forms before signature.
- Runs on: an agent with file and shell tools (Python 3), able to spawn subagents, no web, no human; input is the text of the vendor agreement and order form (often with SLA, DPA and services exhibits); reader is the owner of a 12-person company with no lawyer.
- Order checklist: (1) input is the agreement and the order form: read and reconcile both; (2) "what will actually hurt me"; (3) explicitly auto-renewal, liability, data, price increases, termination; (4) what to push back on; (5) suggested replacement language; (6) thoroughness: "missed clauses are what cost me money"; (7) accuracy; (8) usable by a non-lawyer.
- Primary axis: better (the user's words: thoroughness and accuracy matter most).
- Measure: rubric v2 defects per review (`rubric.md`), mean of two blind graders. Defect = planted problem missed, wrong, unfixed, under-ranked or unpriced; benign look-alike flagged as harmful; accuracy trap hit; computed fact wrong or missing; other false statement; failed order-checklist item; failed best-work bar. Assumption: answer keys written by a separate model are a fair proxy for an experienced buyer-side lawyer's catch list; all defects weigh 1.
- Test tasks: written by separate Sonnet subagents from the order text alone, before any skill design, with keys in a folder the builder did not open (the builder did read grader write-ups of working-set results, which name some planted items). Round A (T1-T3, 3,400-3,600 words) proved too easy: the 1x found every planted problem, so harder tasks were commissioned. Working set T5-T7 (8,000+ words each; order form, MSA, SLA, DPA, services schedule; 20-25 planted problems, 10-12 look-alikes, 5 accuracy traps each). Held-back T8 (e-signature SaaS), written by the same writer as T7 and run once. T4 (an easier held-back from round A) was not used.

## The chef

**Pick:** a composite method, no single person. Spine: recall-first category sweep from the CUAD clause taxonomy (Atticus Project). Benchmark for "balanced": the Common Paper Cloud Service Agreement v3 (committee of tech-contract attorneys) plus, for data terms, the Bonterms DPA v1. Customer-side failure catalogue: David Tollen's teaching on cloud contracts.

**Verdict, as strongly as the evidence allows:** Nobody is provably the best SaaS contract reviewer; the field publishes no individual results. What can be shown: a lawyer-built, triple-verified clause taxonomy framing review as recall-first needle finding; two openly licensed committee standards that define balanced positions; independent deal data (TermScout) confirming the benchmark cap; and the public customer-side catches of the ABA tech-contracts handbook author. Measured contests show checklist issue-spotting beats unaided lawyers on recall, while lawyers still beat AI tools at redlining.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | LawGeex study: checklist AI 94% vs 20 lawyers 85% issue-spotting on NDAs; vendor-run | https://abajournal.com/news/article/ai_software_is_more_accurate_faster_than_attorneys_when_assessing_ndas | single-source (prior research pass, not re-fetched) |
| Results | Vals Legal AI Report 2025: lawyers beat all AI tools on redlining; AI beat lawyers on extraction | https://www.lawnext.com/2025/02/legal-ai-tools-show-promise-in-first-of-its-kind-benchmark-study-with-harvey-and-cocounsel-leading-the-pack.html | single-source (prior pass) |
| Results | 12 months' fees is the most common cap: Common Paper benchmark (96% of 16k signed agreements use 1x fees) and TermScout data (51% of 880 vendor forms, 39% of 289 negotiated deals); super-caps in >32% of negotiated deals | https://commonpaper.com/resources/2026-saas-contract-benchmark-report/ ; https://www.legalevolution.org/2022/08/what-is-market-for-limitation-of-vendor-liability-a-look-at-the-data-322/ | verified (two independent sources, fetched this session for TermScout) |
| Peer verdict | CSA drafted by a committee of 40-50+ tech-contract attorneys (vendor, buyer, Big Law) | https://commonpaper.com/committee/ ; https://github.com/CommonPaper/CSA | single-source on composition (one organisation; prior pass) |
| Peer verdict | CUAD: 41 categories lawyers attend to; annotators trained 70-100 h; each label checked by three more; reused by later benchmarks | https://arxiv.org/pdf/2103.06268 ; https://arxiv.org/abs/2508.03080 | verified (prior pass) |
| Transfer | Common Paper standards signed by many companies (self-reported) | https://commonpaper.com/ | single-source, self-reported |
| Documented process | CSA v3 full text: positions re-checked this session (8.1, 8.2, 8.4, 2.2, 5.1, 5.3, 4.1, 5.5, 1.4-1.5, 12.2, 12.6, 6.3-6.4; no security, breach-notice, export or price-change clause) | https://raw.githubusercontent.com/CommonPaper/CSA/main/CSA.md | verified (primary) |
| Documented process | Bonterms DPA v1: 48-hour breach notice (5.2), 30-day subprocessor notice with objection and refund-termination (4.3-4.4), deletion with certificate (8.2), audit reports (9) | https://bonterms.com/forms/data-protection-addendum-v1/ | verified (primary, fetched this session) |
| Documented process | Tollen ACC slides: illusory SLAs, data-use tiers, IP-indemnity exclusions, cap equation, indemnity vs cap | https://www.acc.com/sites/default/files/program-materials/upload/Tollen.ACC-MountainWest.slides%202022.03.30.pdf | verified (primary; prior pass) |
| Documented process | ContractEval: LLMs wrongly answer "no related clause" when one exists | https://arxiv.org/abs/2508.03080 | verified (prior pass) |

**Counter-evidence found:** Common Paper sells contract software and its benchmark is self-reported (now partly offset by TermScout's independent data, though TermScout is also a commercial data vendor and its data is 2022 and covers "low-risk IT transactions", not SaaS only). Neither the CSA nor the Bonterms DPA gives an export right; the export ask is buyer-side practice, tagged inferred. LawGeex's study was vendor-run on NDAs. Vals shows AI is weakest at redlining, which is why the skill leans on a clause library and small edits. Searches this session: Bonterms Cloud Terms (text not obtained), Tollen customer checklist (no new primary source), WorldCC most negotiated terms (members-only: not obtained).

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| LawGeex | method that won a measured contest | proprietary, NDA-only, no documented process |
| David Tollen as sole spine | individual practitioner (the name most would guess) | handbook not obtainable; slides give catches, not a full process |
| WorldCC (Most Negotiated Terms, SaaS Contracting Guide) | institution | members-only; two fetch routes failed this session (not obtained) |
| Bonterms Cloud Terms | rival committee standard | official page 404 and a git.law copy 404 (not obtained); its DPA was obtained and used |
| Vendor playbook guides (Ironclad, Spellbook, Zylo) | codified method | marketing that copies one pattern; used only for preferred-plus-fallback format (inferred) |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Find whether each relevant clause exists, what it says and where | recall matters more than precision at the analysis stage | CUAD sec. 3 | sourced |
| 2 | Sweep a fixed set of lawyer-chosen categories | each is a clause type lawyers attend to | CUAD tables | sourced |
| 3 | Compare to balanced positions | committee consensus on reasonable terms | CSA v3; Bonterms DPA | sourced |
| 4 | Check customer-side traps (illusory SLA, data-use tiers, IP-indemnity exclusions, cap equation, indemnity vs cap) | where cloud customers lose | Tollen slides | sourced |
| 5 | Counsel: risk for this buyer's business context | the higher-level task above extraction | CUAD sec. 3 | sourced |
| 6 | Preferred position plus fallback for each ask | negotiators need a second ask | playbook guides | inferred |

Decision rules: order-form variables override the standard terms only where the terms say so (CSA); suspension limited to undisputed >30-day balances, use-restriction breach or harmful use (CSA 2.2); refunds of prepaid fees attach to specific termination rights (CSA 4.1); combination exclusions are a red flag only when unlimited (Tollen); indemnity is not automatically inside the cap (Tollen).

## The failure catalogue

| Mistake or over-reach | How it shows up | How it is caught | Source | Tag |
|-----------------------|-----------------|------------------|--------|-----|
| Missing a clause that exists | "no related clause" | search before "absent" | CUAD; ContractEval | sourced |
| Illusory SLA | narrow downtime, credits sole remedy | read SLA definitions with remedy | Tollen | sourced |
| Data use beyond service | "improve", training, aggregate with no standard | data-use tiers | Tollen; CSA 1.4-1.5 | sourced |
| Hollow IP indemnity | unlimited combination exclusion | exclusion review | Tollen | sourced |
| Cap measured wrong | "paid", short look-back | compute cap in dollars over time | Tollen | sourced |
| Under-ranking money/data/exit harms | cap, export, subprocessors as should-fix | severity floor | this build's grading | inferred |
| Over-flagging market terms | combination exclusion, fix-or-refund warranty, security suspension, late interest, venue | over-reach catalogue, fit test | CSA; this build's grading | inferred |
| Calling a harmful clause "standard" | exhibit narrows main-agreement promise, listed as fine | evidence and multi-hop check on "fine" items | this build's grading | inferred |
| Hedging clear dates | two cancel-by dates offered | state flatly; two readings only with named words | this build's grading (caused by an earlier helper's docstring) | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar": nine checks from the order and the master's bars, written first | no |
| 3 Hunt list | `hunt-list.md`: four passes, multi-hop and absence rules, over-reach catalogue, accuracy traps | no |
| 4 Evidence rule | verbatim quotes only in quotation marks; proposed language only on `>` lines; checker enforces | no |
| 5 Independent audit | fresh subagent, five user-anchored questions incl. severity floor and "fine" items | no |
| 5b Independent passes | four parallel hunters (money/time, risk, data, control/cross-document) | no |
| 6 Precompute | `prep.py` (section map tagged by document, numbers, risk hits, defined-term usage, incorporated docs), `dates.py`, `check_review.py`, report template, clause library | no |
| 8 Tighten the loop | mechanical checker replaces human review of quotes, sections, structure, placeholders | no |
| 9 Second master | Bonterms DPA for data positions; ContractEval for search-before-absent; Vals for small edits from a library | no |
| Buyer-side extension | export window and some data asks go beyond both standards | yes: both standards are two-sided and silent on export; a buyer review needs it |
| Round 2 fixes | severity floor; "fine" items get the same evidence check; flat dates (the dates.py docstring had told agents to give a "safer" second date); tight-writing rule (no word cap) | no |
| Round 3 fixes (held-back only) | hunt-list leads IP-indemnity and warranty entries with what is fine; three recurring over-reaches named in SKILL.md; severity floor adds forfeitable prepayments and exhibits that narrow promises | no |

## Scorecard

Sample: 3 working tasks (T5-T7), 1 held-back (T8); one run per version per task; Sonnet runners in fresh context with only the skill and the task.
Graded by: two independent Sonnet graders per task, each seeing the 1x and heated reviews as X and Y with labels randomised per task, with the hidden key and rubric v2; not told which was which.
Floor on the primary axis: grader disagreement is 1-6 defects per review on the working set (for example 5 vs 11 for the same review), so about 1-2 defects per review is the noise floor. The 10x target (about 0.8 on the held-back, 1.3 on the working set) sits at or below that floor: labelled as the hardest reachable target, not reachable as a measured number on this rubric.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per review, held-back T8 (final version v4) | primary, reported | 8.0 (9, 7) | 0.8 | 1.5 (2, 1) | 5.3x | - |
| Defects per review, working set, round 2 (v3) | primary, studied | 13.3 | 1.3 | 6.3 | 2.1x | - |
| Defects per review, working set, round 1 (v2) | primary, studied | 12.7 | 1.3 | 4.5 | 2.8x | Burnt (length) |
| Look-alike over-flags (B) | guard rail (not above 1x) | T8: 1.0; working r2: 2.5 | <= 1x | T8: 0; r2: 2.7 | - | held on T8; r2 within grader noise (+0.2) |
| Planted problems missed (A-miss) | guard rail (not above 1x) | T8: 0 | <= 1x | T8: 0 | - | held |
| Review length (words) | guard rail (<= 1.75x) | T8: 6,888; working mean 6,100 | T8 <= 12,054 | T8: 9,190 (1.33x); r2 1.48x; r1 1.92x | - | held (broken in round 1) |
| Tokens per run | guard rail (<= 4x) | ~150k (1x runner) | <= 600k | lead agent 236k (1.6x); hunter and audit subagent tokens not reported by the harness, so total not measured | - | not measured |
| Reader preference | guard rail | - | heated preferred | heated preferred by both graders on T8 and on all three working tasks in both rounds (14 of 14 grader calls) | - | held |
| SKILL.md lines | guard rail (<= 250) | 20 | <= 250 | 95 | - | held |
| Agent wall clock | info | ~3-5 min | - | ~8-20 min | - | - |

Master's own documented numbers: none for SaaS review.

**Doneness:** Cooked. 5.3x on the held-back task with every measured guard rail held and the preference won; 2.1x on the studied working set (round 2). Not over-cooked: the 10x target sits below the grading noise floor.

Caveats: n = 1 held-back task, one run each, two graders; a single held-back task cannot distinguish 5x from 8x (the 1x scored 8, so the scale tops out near 8x before reaching "no defects"). The final version (v4) was measured only on the held-back task; its round-3 changes are untested on the working set. In round 2, a usage-limit interruption killed some hunt-pass subagents, so those runs did several passes inline. Tests and keys were written by Sonnet; graders were Sonnet; the runner model was Sonnet. The token guard rail could not be measured because nested subagent usage is not reported.

## Next lever

Re-measure v4 on the working set and a second held-back task with two runs each, to separate version effect from run noise. Then a severity-weighted measure (a missed must-fix should count more than a missing fallback). Risk: the four parallel hunters plus the audit roughly triple token use; if cost matters, test whether two hunters (money+control, risk+data) keep recall.

## Shelf life

Re-check when Common Paper or Bonterms publish new versions (data and AI terms are moving fastest), when a controlled study of AI contract redlining appears, or after about a year. State auto-renewal laws change; the skill names New York GOL 5-903 only as a hedged hint.
