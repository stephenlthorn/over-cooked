# Recipe card: spec-to-python

Researched: 2026-12-18
Status: Measured (one post-measurement change is untested; see Heat applied, round 2)

## The order

- Task: implement a Python function or small module from a written spec, returning working code plus tests.
- Runs on: a fresh agent with file and shell tools (Python 3.11, subagents, no web, no human), given a spec of about a page, sometimes a stub file or example calls.
- Order checklist:
  1. "working code plus tests"
  2. handles "the edge cases the spec actually spelled out: empty input, boundaries, bad data, ordering, time zones, rounding"
  3. "Standard library only unless the spec says otherwise"
  4. "Python 3.11"
  5. "code that does exactly what the spec says"
  6. "be told where the spec is ambiguous instead of having it silently guessed"
- Primary axis: better (the user's pain is broken spelled-out edge cases and silent guesses).
- Measure: rubric defects per task (`rubric.md`): hidden-suite failures + missed ambiguities + ambiguity entries without a chosen behavior + settled points reported as ambiguities + notes that misdescribe the code + order-checklist violations + spelled-out edge rules with no delivered test. Two blind graders, averaged. Assumption: each defect costs the user roughly the same time to find and fix; a hidden-suite failure is probably worth more than an over-flag, so the raw count understates the value of fixing behavior bugs.
- Test tasks: written by a separate subagent from the order alone, before any design, answer keys in a folder the designer never opened. First set (tasks 1-4) proved too easy: the 1x passed all 179 hidden tests, so a harder set was ordered (tasks 6-9 working, task 10 held back; 58-60 hidden tests each, references pass 100%). Tasks 1-5 were retired and are not bundled.

## The chef

**Pick:** the AlphaCodium flow (Ridnik, Kredo, Friedman, CodiumAI, 2024), with borrowed techniques from the category-partition method, AgentCoder and decision pins.

**Verdict, as strongly as the evidence allows:** the strongest test-first flow for LLM code generation whose process is fully public, whose gain over a single prompt was measured on a held-out benchmark, and whose result was independently replicated with other models. Not "the best way to implement a spec": its evidence is from competitive programming, not business-rule specs, and nobody has measured any method on exactly this job.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | pass@5 on CodeContests: GPT-4 19% to 44% (validation), 12% to 29% (test); GPT-3.5 and DeepSeek-33B also roughly doubled | https://ar5iv.labs.arxiv.org/html/2401.08500 ; replication: https://benevol2025.github.io/pre/paper20.pdf | verified (paper plus independent replication) |
| Peer verdict | Karpathy described it as a move from prompt-answer to an iterative "flow"; Santiago Valdarrama called it the best code-generation approach he had seen | https://venturebeat.com/business/new-open-source-ai-coding-tool-surpasses-its-inspiration-google-deepminds-alphacode | single-source (secondhand report of social posts) |
| Transfer | Rosa and Gonzalez-Barahona re-ran it with DeepSeek-Coder-33B, GPT-3.5 and CodeLlama-34B: flow beat zero-shot for every model on the full test sets (e.g. GPT-3.5 test 10% to 21%). Related test-first flows by other teams also gain: TGen (Mathews and Nagappan) +9 to +13 points with tests in the prompt; AgentCoder | https://benevol2025.github.io/pre/paper20.pdf ; https://arxiv.org/html/2402.13521v2 ; https://arxiv.org/html/2312.13010v3 | verified |
| Documented process | Stage-by-stage flow, design principles, rejected ideas, and open-source code | https://ar5iv.labs.arxiv.org/html/2401.08500 | verified (primary) |

**Counter-evidence found:**
- Replication, scored on private tests only, shows the gain shrinking or vanishing: DeepSeek test 22% to 23%, CodeLlama test 10% to 5% (worse). Weight: high; it says the flow helps most where examples are visible and less on unseen checks, which is exactly the user's pain. This is why heat went into spec-derived tests and independent tests rather than iteration alone.
- Cost: about 15 to 20 LLM calls per solution, and the replication notes nobody compared at an equal token budget. Weight: medium.
- No per-stage ablation in the paper (also noted by a course review). Weight: medium; we cannot tell which stages matter.
- The headline numbers are company-reported and the praise is social media relayed by a trade outlet. Weight: low, given the replication.
- Domain mismatch: competitive programming problems with input/output tests, not prose specs with business rules. Weight: high; handled by borrowing a spec-analysis method (category-partition).
- Searches run for the case against: "AlphaCodium replication criticism results do not generalize stronger models flow engineering ablation"; TDD evidence search (see Passed over).

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Kent Beck's TDD (the name everyone would guess) | individual / method | Human TDD experiments give mixed and sometimes contradictory results on external quality (search snippets of a 2024 mapping study and Fucci et al.; pages not read, so `not obtained`). Its red-green loop survives here as the anchored run-and-fix step |
| Aniche, specification-based testing (Effective Software Testing, ch. 2) | individual / codified method | Step titles obtained (understand requirements, explore, identify partitions, analyse boundaries, devise cases, automate, augment); the body text was locked on Manning and 403 on O'Reilly, and the course slides 404'd. Process `not obtained`, so its older primary source (category-partition) was used instead |
| Category-partition method (Ostrand and Balcer, CACM 1988) | institution method | No measured results obtained. Primary source read: borrowed as the spec-analysis technique (lever 9) |
| ClarifyGPT (Mu et al., FSE 2024) | method that won a measured comparison | Requires a human to answer clarifying questions (GPT-4 MBPP-sanitized 70.96 to 80.80 pass@1 with human answers); no human is available here. Its idea (ambiguity is where readings disagree) is borrowed |
| AgentCoder (Huang et al.) | measured method | Strong evidence for one technique (independent test designer) rather than a full spec process; borrowed |
| Top competitive programmers | individual | Results are real but no documented process to distil |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Problem reflection: bullet points for goal, inputs, outputs, rules, constraints | Easiest task first; later stages reuse it; models otherwise normalise a long spec into a familiar problem | AlphaCodium paper | sourced |
| 2 | Reason about each public example | Grounds the model on known-correct cases | AlphaCodium paper | sourced |
| 3 | Generate 2-3 candidate solutions, rank by correctness, simplicity, robustness | Avoid irreversible early commitment | AlphaCodium paper | sourced |
| 4 | Generate 6-8 extra tests (edge cases, large inputs) | Writing tests is easier than writing correct code | AlphaCodium paper | sourced |
| 5 | Initial code, modular, run and retry | Modular code has fewer bugs and fixes better | AlphaCodium paper | sourced |
| 6 | Iterate on public tests, then AI tests, with test anchors | A fix must not break passed tests; guards against fitting a wrong test | AlphaCodium paper | sourced |

Decision rules, quality bars, refusals:
- Prefer regenerating and correcting over yes/no questions such as "is this test correct?" (double validation) (AlphaCodium paper).
- Rejected: feeding execution traces, previous failed code or diffs back in; single-stage complex prompts (AlphaCodium paper, Appendix C).
- Category-partition: derive categories by marking spec phrases per parameter; the analysis itself surfaces ambiguous, contradictory or missing descriptions; an independent decomposition gives a fresh view and finds more; [error] and [single] choices are tested once, not combined (Ostrand and Balcer 1988, read from the fetched PDF).

## The failure catalogue

| Mistake or over-reach | How it shows up | How it is caught | Source | Tag |
|-----------------------|-----------------|------------------|--------|-----|
| Ignoring fine details of a long spec | Code solves the familiar version | Structured reflection; here, a rule ledger with a test per rule | AlphaCodium | sourced |
| Fitting code to a wrong generated test | Correct code changed to pass a bad test | Test anchors; re-derive expected value from spec | AlphaCodium | sourced |
| Passing visible tests, failing hidden ones | Gains shrink on private tests | More diverse, spec-derived tests | AlphaCodium; replication; TGen | sourced |
| Tests share the coder's misreading | Same-conversation tests are less accurate (61% vs 88%) and cover less | Independent test designer | AgentCoder | sourced |
| Too many tests confuse the fixer | Previously correct code made wrong | Anchors; fix only with a cited spec sentence | TGen | sourced |
| Silent decision on an underspecified point | 42.7% of generated suites never exercise the decision | Name each point, find a separating input, pin it with a test | Mitsui 2026, https://arxiv.org/pdf/2610.03237 | sourced (single-source) |
| Over-flagging ambiguities | Requirement reviews list about 7 points, under a fifth relevant | Two-readings-one-input test for every candidate | Mitsui 2026 | sourced (single-source) |
| Restating settled spec as "assumptions" in notes | User reads noise; graders counted 11-14 such items across the 1x working set | Notes carry only real ambiguities | this build's grading | inferred |
| Extra validation (e.g. rejecting NaN) | Raises where the spec is silent or returns a value | Over-reach list; audit question 4 | this build's grading | inferred |
| Python traps (bool is int, Decimal half-even default, aware-datetime arithmetic is wall-clock, datetime is a date) | Code looks right, is wrong on one input | Hunt list, verified by running Python 3.11 | this build | inferred (checked by execution) |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" plus a rule ledger (every normative sentence, quoted, with an id) written before code | yes: replaces free-form reflection with a ledger, because the order's pain is dropped details |
| 3 Hunt list | `references/hunt-list.md`: reading, values, ordering, time, state traps, plus over-reach to avoid | no |
| 4 Evidence rule | Every rule id needs a test; every code fix must cite spec words | no (extends anchors) |
| 5b / 9 Independent passes, second master | Test designer subagent sees only spec + ledger (AgentCoder); category-partition walk for edge cases and ambiguities | yes: AlphaCodium generates tests in the same flow; changed because of AgentCoder's ablation |
| 9 Decision pins | Each ambiguity recorded with readings, separating input, choice, switch location, and a pinning test | addition |
| 5 Independent audit | Fresh agent checks spec paragraph by paragraph, recomputes expected values, probes inputs, checks over-reach and ambiguity list | addition |
| 6 / 8 Precompute, tight loop | `scripts/check_delivery.py` gate (ids tested, stdlib-only, no stub import, suite passes on the running interpreter, NOTES lists ambiguities); tested against its own ledger formats | addition |
| 1 Cut | Dropped "generate 2-3 candidate solutions and rank" | yes: these are single-function specs where the risk is reading, not algorithm choice; not measured separately |
| Round 2 (after held-back run, UNTESTED) | Step 2 now ends with a parameter-by-dimension walk table and names four commonly missed ambiguity classes (look-alike subclass types, precision beyond the unit, variant spellings, state after items drop out); removed the instruction that had told runs to skip "inputs of types the signature excludes", which caused most missed ambiguities | addition; not measured |

## Scorecard

Sample: 4 working tasks, 1 held-back task, 1 run per version per task (Sonnet runners).
Graded by: two Sonnet graders per pass, blind to version (neutral P/Q labels, random assignment); hidden-suite failures computed by script.
Floor on the primary axis: 0 defects (reference implementations exist). The target of 10x clears it.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Rubric defects, held-back task 10 | primary (reported) | 8.5 (graders 8, 9) | 0.85 | 3.0 (graders 3, 3) | 2.8x | - |
| Rubric defects, working set tasks 6-9 | primary (studied set) | 32.0 (29, 35); separate earlier pass 38.5 | 3.2 | 11.0 (11, 11) | 2.9x | - |
| Hidden-suite failures | guard rail (no more than 1x) | working 1/235, held-back 1/60 | - | working 1/235, held-back 0/60 | - | yes |
| Grader preference | guard rail (not lost) | - | - | heated preferred 7 of 8 working judgments, 2 of 2 held-back | - | yes |
| NOTES.md words (user reading) | guard rail (+50% max) | 292 mean working, 278 held-back | <= 438 | 248 working, 202 held-back (LEDGER.md added as optional reading) | - | yes |
| SKILL.md lines | guard rail (< 250) | 34 | - | 113 | - | yes |
| Tokens per run | guard rail (<= 4x) | ~108k | <= ~432k | ~390k (runner ~124k + test designer and auditor ~265k) | 3.6x cost | yes |
| Wall clock per run | not a guard rail | 45-105 s | - | 8-21 min | slower | n/a |

Master's own documented numbers: none for this task type.

**Doneness:** Cooked (2.8x on the held-back task, guard rails held).

Caveats: one held-back task and four working tasks, one run each: the held-back number cannot distinguish 2x from 4x, and a 10x result (under 1 defect) could not have been confirmed by one task either. Grader counts drift between passes (the same 1x working outputs scored 38.5 in one pass and 32 in another), so compare only within a pass. The 1x already passed almost every hidden test, so most measured gain is in tests delivered, over-flagging and ambiguity reporting, not in behavior. Remaining heated defects are mostly missed ambiguities (9 of 11 on the working set, 3 of 3 held-back). The round-2 fix aimed at them is untested.

## Next lever

Measure the round-2 change (parameter-by-dimension walk) on fresh held-back tasks. If missed ambiguities persist, add a disagreement probe in the ClarifyGPT / decision-pin style: two subagents implement the module independently from the spec, a script runs both on generated inputs, and every disagreement becomes an ambiguity candidate. Risk: roughly doubles token cost and may add over-flags that need the two-readings test to prune.

## Shelf life

Re-check when a newer benchmark of spec-to-code with underspecified requirements appears (ClarifyCodeBench and ClarifySDK were seen in search results but not read), when stronger models make the same-conversation test bias disappear, or after about a year.
