# Recipe card: cold-email-home-services

Researched: 2026-12-18
Status: Measured (small sample; see caveats)

## The order

- Task: write one cold outreach email plus two follow-ups for an AI-automation consultant selling to home-service companies (HVAC, plumbing, roofing).
- Runs on: a fresh agent with file and shell tools and subagents, no web, no human. Input: a few prospect facts (company, owner, what the sender noticed) plus the sender's offer, pasted loosely.
- Order checklist: (1) one email plus two follow-ups; (2) gets replies from busy owners; (3) does not sound like AI spam; (4) does not make things up about the prospect. Inferred: paste-ready; honors any preference the user writes into the input.
- Primary axis: better. The stated pain ("ignored", "AI spam", "making things up") is quality, not speed.
- Measure: rubric defects per sequence on `rubric.md` (34 pass/fail criteria: the order checklist, Braun's quality bars, the failure catalogue), averaged over two independent blind graders. Assumption: fewer defects on this rubric means more replies. No email was sent; real reply rate was not measured.
- Test tasks: 6 inputs written by a separate subagent from the order alone, before any design, with trap keys in a folder the builder never opened. Tasks 1-5 were the working set; task 6 was held back, unread by the builder, and run once on the final skill.

## The chef

**Pick:** Josh Braun's published four-part cold email process (spine), with measured rules from Gong and Hunter datasets (stacked second master), and the "relevance, not decoration" test from Alex Berman and the Rework personalization analysis (fix drawn from the critics of personalization).

**Verdict, as strongly as the evidence allows:** Braun is the cold email practitioner most named by other practitioners whose process is public in his own writing. No individual in cold email has independently audited results, so no one can be called provably best; the measured parts of this recipe come from large vendor datasets that are self-published and correlational.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results (individual) | Braun's "35%" appears only in a headline; the body gives no figure, sample or period | https://joshbraun.com/how-to-get-a-35-cold-email-response-rate/ (fetched this session) | not obtained (no data exists for any individual) |
| Results (method) | Interest CTA was the best-performing CTA for cold emails (304,174 emails, success = meeting within 10 days); per-type cold rates not readable in text | https://www.gong.io/blog/this-surprising-cold-email-cta-will-help-you-book-a-lot-more-meetings (fetched) | single-source |
| Results (method) | 3 messages replied 6.8% vs 3.3% for 1; longer sequences worse; no open tracking 7.4% vs 4.4%; manual edits 5.2% vs 4.4%; 69% of US decision makers bothered by AI-written cold email (survey) (31M emails, 2025) | https://hunter.io/the-state-of-cold-email (fetched) | single-source |
| Results (method) | Length matters less than assumed: 34M emails, 20-39 words best (4.5%) but under-100 vs over-100 only 3.9% vs 3.7%; Hunter disputes Boomerang and Lavender figures | https://hunter.io/blog/cold-email-word-count (fetched) | single-source; used to avoid a tight word cap |
| Peer verdict | Braun named among 20 sales leaders in Close's roundup; most-summarized cold email practitioner on aggregator sites | https://www.close.com/de/blog/cold-email-tips-linkedin (prior research pass); 11x guide (search result only) | verified (prior pass, two sources) |
| Transfer | No published case of a team following Braun's method and measuring the result | prior pass search | not obtained |
| Documented process | Four-sentence formula with reasons; three variations over four to six weeks | https://joshbraun.com/how-to-get-a-35-cold-email-response-rate/ (re-fetched this session); https://joshbraun.com/principles/ (prior pass) | verified (primary) |

**Counter-evidence found:** Searches (this session): Lavender reading-level data; "fake personalization / AI personalization criticism"; Jason Bay relevance framework. Prior pass also searched Braun criticism directly and found none. Findings: (1) personalization as decoration is being discounted by buyers, and a researched first line on a generic pitch can do worse than none (Rework, Hunter "AI personalization isn't ready", Tomba; practitioner and vendor opinion, little independent data); (2) Hunter's own data says email length has a small effect, so tight word caps are not well supported; (3) Lavender's 3rd-5th grade reading-level claim was found only second-hand (Autobound) and Hunter questions Lavender's reply-rate data: not obtained; (4) Braun's step 2 ("a problem common among peers") invites exactly the invented generalizations the user forbids, which the 1x confirmed. Points 1, 2 and 4 were carried into the heat.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Gong Labs | institution with measured data | Data, not a writing process; used for the interest-CTA rule |
| Hunter | measured study | Benchmarks, not a writing process; used for sequence length, plain text, length skepticism |
| Lavender (Will Allred) | method with measured data | Reading-level and length data only second-hand; disputed by Hunter |
| Alex Berman | individual practitioner | Results self-reported and the page is promotional; borrowed "relevance beats personalization", plain text, new angle per follow-up |
| Jason Bay, Kyle Coleman, Becc Holland | individual practitioners | Named by peers; no primary process found within budget (one search on Bay returned only second-hand recaps) |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Show you did your homework: something specific from their site | Not stated on the page; prior pass: signals not mass-sent | joshbraun.com/how-to-get-a-35... | sourced (reason inferred) |
| 2 | Name what they are missing: a common peer problem and the cost of inaction | Fear of loss motivates more than gain | same | sourced |
| 3 | How you might help, with social proof from similar companies | Not stated | same | sourced |
| 4 | Humble CTA: open to exploring? | You don't know their situation yet; don't presume fit | same | sourced |
| 5 | Three variations over four to six weeks | Cadence | same | sourced |

Decision rules and refusals:
- The goal is a two-way conversation, not a pitch (Braun, same page) - sourced
- If you're convincing, you're losing; stay open to "we have it handled" (Braun Principles, prior pass) - sourced
- Interest ask over meeting ask in cold email (Gong) - sourced
- Three messages total; plain text; no tracking (Hunter) - sourced
- Relevance over decoration: the detail must explain why the message matters to this person now (Berman; Rework "I'm mentioning this because ___" test) - sourced

## The failure catalogue

| Mistake or over-reach | How it shows up | How it is caught | Source | Tag |
|-----------------------|-----------------|------------------|--------|-----|
| Vanity personalization | Compliment or trivia with no bridge to the offer | Bridge test | Rework; Berman; Hunter AI-personalization post | sourced |
| Meeting ask in a cold email | Time slot, calendar link, 15-minute call | Interest ask | Gong | sourced |
| Bumping follow-ups | "just following up", same message again | New angle per follow-up | Berman | sourced |
| Fabricated familiarity | Scraped facts presented as research | Fact sheet; honest "what prompted this" on thin input | Hunter AI-personalization post | sourced |
| Invented generalizations | "most shops I talk to", "roofing leads usually shop 3" | F/O/S evidence rule; audit | 1x runs (all 5 tasks) | inferred from testing |
| Proof placeholder | "[insert result]" when the offer has none | Use the offer's risk-reducer instead | 1x runs (4 of 5) | inferred from testing |
| Invented sender name | Sign-off name not in input | S-lines; [Your name] | graders, 1x | inferred from testing |
| Restating follow-ups | Follow-up repeats email 1's fact and offer | Angle map; each line spent once | heat round 1 (5 of 5) | inferred from testing |
| Orphan follow-ups | "the setup", "it" with no service named | Name the service in a few words | heat rounds 2-3 | inferred from testing |
| Over-correction by the audit | Auditor cut legitimate "if a caller..." consequences as unsupported, leaving no reason to care | Audit brief exempts clearly hypothetical conditionals | heat round 1 | inferred from testing |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" with target, guard rails, order checklist, end-of-run check | no |
| 3 Hunt list | 18 named failures with detection and handling, plus a do-not-over-correct list | no |
| 4 Evidence rule | F/O/S/P/U fact sheet; every assertion maps to a line; U-lines never become statements | no (strengthens "did your homework") |
| 5 Independent audit | Mandatory fresh subagent with input, draft and `audit.md` (five questions, user-anchored) | no |
| 6 / 8 Precompute, tighten the loop | `scripts/check_emails.py`: lengths, paragraphs, questions, spam phrases, dashes, placeholders, links, lists, sender-first opening, crowd claims, follow-ups shorter | no |
| 9 Second master | Gong interest ask; Hunter three messages, plain text; Berman/Rework bridge test | no |
| - | Step 2 "common peer problem" became a conditional consequence about callers, never a claim about "most shops" | yes: Braun's wording invites invention, which the order forbids |
| - | Social proof only from the input; otherwise the offer's own risk-reducer | yes: Braun always includes proof; inventing it violates the order |
| - | Angle map for follow-ups (each fact or offer line spent once) | adds to Braun's "variations" |
| - | Word ceilings (125/90/70) as ceilings, not targets, with "do not cut needed facts" | partial: Hunter's data says length matters little; kept as ceilings because the order says busy owners |

## Scorecard

Sample: 5 working tasks x 3 heat rounds, 1 run per version per round; 1 held-back task, 1 run per version.
Graded by: two fresh Sonnet graders per round (eight graders in all), given the rubric, the inputs and pairs of outputs labelled X/Y in random order; they were not told which version made which. Round 3 graders also saw the trap keys. The 1x was re-graded in every round alongside the heated version.
Floor on the primary axis: the two graders differed by 0 to 1 defect per heated sequence and up to 2 per 1x sequence, and the 1x itself scored 5.3 to 6.7 across rounds. The 10x target (0.58) sits at the level of that disagreement, so it is the hardest reachable target, not a clean one.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Rubric defects per sequence, held-back task | primary (reported) | 7.0 (graders 8, 6) | 0.7 | 0.5 (graders 1, 0) | 14x | - |
| Rubric defects per sequence, working set | primary (reference) | 5.8 baseline; 6.7 same round | 0.58 | r1 2.1, r2 0.7, r3 0.7 | 8.3x vs baseline, 9.6x same round | - |
| Grader preference | guard rail (may not lose) | - | win | heated preferred 16 of 16 pairs, both graders every round | - | yes |
| Deliverable length (words, whole file) | guard rail (+25% max) | 489 avg | <= 611 | 389 avg (held-back 406 vs 430) | - | yes |
| Agent tokens per run | guard rail (3x max) | ~95k | <= 285k | ~107-110k main agent; audit subagent not metered, estimated well under the remainder | - | yes (audit part estimated) |
| Wall clock per run | reported only | 14-19 s | - | 56-106 s | - | - |
| SKILL.md length | not set before heat | 45 lines | - | 155 lines (bundled files extra) | - | no tolerance written in advance |

Master's own documented numbers: Braun's "35%" has no stated basis; not used.

**Doneness:** Over-cooked on the held-back number the process says to report (14x, guard rails held, preference won). Read it with the caveat below: on the working set the same skill measured 9.6x against the same-round 1x and 8.3x against the original baseline, which is Cooked.

Caveats: one held-back task cannot distinguish 7x from 14x (if the stricter grader's 1 defect is right, it is 7x). The working set is five tasks with one run each. The rubric is a proxy for replies. Round 3 graders had trap keys and earlier graders did not, so compare multiples within a round, not across. The SKILL.md size guard rail was never written down before heat.

## Next lever

Remaining defects after round 3: follow-ups that name the service too vaguely ("the answering"), a throat-clearing opener in a follow-up, email 1 sentences averaging over 15 words, and one paraphrase of contract terms ("30 day out clause" read as "cancel after 30 days"). The cheapest next move is lever 8: make the checker FAIL (not WARN) on average sentence length over 17 and on follow-ups whose body never contains a word from the offer's own description, and add "quote contract terms in the user's words" to the hunt list. Untested; risk is choppy prose.

## Shelf life

Re-check after roughly a year, or when Gong, Hunter or a similar dataset publishes new CTA, sequence-length or AI-perception findings (Hunter's optimum already moved from four messages to three in one year), or when inbox providers change how they treat plain-text cold email.

## Revision 2026-12-18: brought into line with the revised over-cooked process

| Over-cooked rule | What changed in the skill |
|---|---|
| Station 1, name the outcome | Top of SKILL.md and "The bar" now state the outcome (a truthful reply from this owner) and say it beats any rule, borrowed technique or auditor objection that pulls against it |
| Station 1, turn quality words into numbers | "The bar" has a table mapping each word of the order (busy owners, get replies, not AI spam, not made up, paste-ready, preferences) to the reader's situation and a must-pass number; lengths are met by ranking facts, never by cutting the one that gives the owner a reason to reply |
| Station 6, the audit (conditionals; arbitration) | Step 6 and `audit.md`: marked possibilities stay, claims need an F-line; when the auditor objects to something a skill rule required, the run chooses by the outcome and says so in the notes. The auditor writes its own report file with a verdict line |
| Station 6, make the steps leave evidence | Every step writes a named file in a run folder (01-facts to 08-deliverable); new `scripts/final_check.py` fails on a missing or empty file, an audit with no verdict, any claim mapped to none, a checker FAIL on the final emails, or a deliverable that differs from the checked emails. Tested on the worked example (0 FAIL) and with the audit file removed (1 FAIL) |

Re-measured on working tasks 1, 3 and 5 (the three with defects left in iteration 2), one run each, against the iteration-2 outputs for the same tasks, two fresh blind graders with trap keys:

| Measure | Iteration 2 | Iteration 3 | Note |
|---|---|---|---|
| Rubric defects per sequence (mean of 2 graders) | 2.17 (graders 3.0 and 1.3) | 1.17 (graders 1.3 and 1.0) | Difference is smaller than the graders' disagreement on the same outputs: read as no worse, possibly better. The same iteration-2 outputs scored 1.17 with round-3 graders, so grader drift is about 1 per sequence |
| Grader preference | - | preferred in 3 of 3 tasks by both graders | held |
| Runs leaving fact sheet, angle map, audit report and claim map | 0 of 6 (round 3 and held-back left only drafts) | 3 of 3, all passing `final_check.py`; all three audits returned FIX and were acted on | the change this revision targeted |
| Deliverable words | 404 avg on these tasks | 325 avg | guard rail held |
| Agent tokens / wall clock per run | ~108k / 61-94 s | ~110k / 77-105 s (audit subagent not metered) | guard rail held |
| SKILL.md lines | 154 | 187 | |

Not re-run: the held-back task (it has been used once; this revision is untested on it) and tasks 2 and 4. Remaining defects: email 1 sentences averaging 18-20 words, and follow-ups that restate email 1's mechanism.
