# Recipe card: cold-email

Researched: 2026-12-18
Status: Measured (small sample; see caveats)

## The order

- Task: write one cold outreach email plus two follow-ups for an AI-automation consultant selling to home-service companies.
- Runs on: a fresh agent with file and shell tools, no web, no human; input is a few prospect facts (company, owner, what the sender noticed) plus the sender's offer.
- Order checklist: (1) one email plus two follow-ups; (2) gets replies from busy owners; (3) does not sound like AI spam; (4) does not make things up about the prospect. Inferred: HVAC, plumbing, roofing (and multi-trade) prospects; paste-ready.
- Primary axis: better. The pain is "my emails get ignored", AI-sounding copy and invented facts, which are quality problems, not speed.
- Measure: rubric defects per sequence (24 pass/fail criteria in `rubric.md`, graded blind by a separate agent). Assumption: fewer rubric defects means more replies. Real reply rate could not be measured here; the rubric encodes the measured reply-rate findings (length, one interest ask, no tracking-style elements, three messages) plus the order checklist.
- Test tasks: 4 working + 1 held-back, written by a separate subagent from the order alone, before any research or design, including thin-input, negative-observation, inflated-offer and ambiguous-owner cases plus a clean look-alike. The held-back task was not read until the final run.

## The chef

**Pick:** Josh Braun's published cold email process (spine), with measured findings from Gong Labs and Hunter (stacked second master) and one rule from Alex Berman.

**Verdict, as strongly as the evidence allows:** Josh Braun is the cold email practitioner most often named by other practitioners whose process is public in his own writing. No individual in this field has independently audited results, so nobody can be called provably best; the measured part of the recipe comes from vendor datasets (Gong, Hunter), which are large but self-published.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Braun's "35% response rate" appears only as an essay title; no sample, period or population is given anywhere fetched. No client before/after numbers found | https://joshbraun.com/how-to-get-a-35-cold-email-response-rate/ ; search for training case studies returned none | not obtained (no data exists publicly for any candidate individual) |
| Results (method) | Interest CTAs outperform specific-time and open-ended CTAs for cold emails (304,174 emails, success = meeting in 10 days); guilt lines and "thoughts" raise replies but cut meetings | https://www.gong.io/blog/this-surprising-cold-email-cta-will-help-you-book-a-lot-more-meetings ; https://www.gong.io/blog/cold-email-stats | single-source (one vendor, two posts) |
| Results (method) | 3-message sequences replied 6.8% vs 3.3% for 1; more than 3 lowered replies; no open tracking 7.4% vs 4.4%; manual edits 5.2% vs 4.4%; 69% of US decision makers bothered by AI-written cold email unless it feels human (31M emails, 2025) | https://hunter.io/the-state-of-cold-email | single-source |
| Results (method) | Short emails reply better: Gong ~100 words or fewer, Reply.io 54-word best, Woodpecker 50-125 words; Gong also says 30-150 books more meetings than under 30 | search summaries of gong.io, reply.io, woodpecker.co; https://www.gong.io/blog/cold-email-stats | verified in direction (multiple vendors), exact numbers single-source |
| Peer verdict | Braun is named among 20 sales leaders in Close's roundup (with Jason Bay, Will Allred, Kyle Coleman); he is the most-summarized cold email practitioner on aggregator sites (11x guide, eChai library) | https://www.close.com/de/blog/cold-email-tips-linkedin ; https://www.11x.ai/guides/josh-braun-cold-outreach-method (search result, not fetched) | verified (two independent sources) |
| Transfer | No published case of a team following his method and measuring the result | search "Josh Braun training ... results case study" | not obtained |
| Documented process | Four-sentence formula with stated reasons; ten Principles; Before and After page | https://joshbraun.com/how-to-get-a-35-cold-email-response-rate/ ; https://joshbraun.com/principles/ ; https://joshbraun.com/before-after-cold-emails/ | verified (primary) |

**Counter-evidence found:** Searches run: "Josh Braun cold email critique OR criticism", "poke the bear questions manipulative OR backfire OR overused", "Josh Braun training results case study". No direct criticism of Braun found. General practitioner opinion warns that question-based hooks read as tricks when generic or mass-produced (carried forward: one question per email, built on real facts). The 35% figure is unsupported, so it is not repeated. His Before and After page recommends images in cold emails; that conflicts with Hunter's tracking data and Berman's plain-text rule, and the skill departs from it. Gong's data that "hope all is well" correlated with +24% meetings conflicts with the order's "no AI spam"; the skill bans it (departure, below). Several sources say residential HVAC owners are hard to reach by cold email at all and recommend commercial targets; the skill cannot fix targeting, so it is noted here.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Gong Labs | institution with measured data | Data, not a writing process; used as the stacked second master for CTA and phrase rules |
| Hunter / Belkins / Instantly / Saleshandy benchmarks | measured studies | Benchmarks of outcomes, no writing process; Hunter used for sequence length, tracking, manual editing |
| Lavender (Will Allred) | method with measured data | Benchmark pages fetched but word-count and reading-level breakdowns are images; reading-level claim (3rd to 5th grade, +67%) only seen second-hand: not obtained |
| Alex Berman | individual practitioner | Self-reported results (no audit), weaker peer citation in sources found; borrowed one rule: every follow-up brings a new angle, plain text, read aloud |
| Jason Bay, Kyle Coleman, Becc Holland | individual practitioners | Named by peers but no primary process fetched within budget |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Open by showing you did your homework: something specific from their site, acknowledged sincerely | Signals the email was not mass-sent | joshbraun.com/how-to-get-a-35-cold-email-response-rate/ | sourced |
| 2 | Name what they are missing: a problem common among peers, and the cost of inaction | Fear of loss motivates more than promise of gain | same | sourced |
| 3 | Say how you might help, with social proof from similar companies | Proof builds credibility without a hard pitch | same | sourced |
| 4 | Humble call to action: would they be open to exploring | You do not yet know their situation, so do not presume fit | same | sourced |
| 5 | Send three variations over four to six weeks | Cadence | same | sourced |

Decision rules, quality bars, and things the master refuses to do:

- The goal is a two-way conversation, not a pitch (how-to-get-a-35 page) - sourced
- If you're convincing, you're losing; ask a question that makes them think and stay open to "we have it handled" (Principles 8) - sourced
- People resist being changed and want autonomy; do not pressure (Principles 1, 4) - sourced
- Lead with their situation, not your product; cut every sentence about you (Before and After, via eChai summary) - single-source (summary of primary)
- Contrast the world before and after (Before and After page) - sourced
- Use an image (Before and After page) - sourced; not adopted

## The failure catalogue

| Mistake or over-reach | How it shows up | How it is caught | Source | Tag |
|-----------------------|-----------------|------------------|--------|-----|
| Self-first opener | "We're a leading provider", "I wanted to reach out" | Lead with their situation; cut sentences about you | Braun (Before and After summary); Berman mistakes page | sourced |
| Meeting ask in a cold email | 30-minute call, calendar link, specific slot | Interest CTA | Gong CTA post; Berman | sourced |
| Bloated copy | Feature lists, long paragraphs | Under ~100 words, zero wasted words | Gong; Berman | sourced |
| Bumping follow-ups | "Just bumping this", "circling back" | Each follow-up brings a new angle | Berman | sourced |
| Guilt lines | "I never heard back" | Raises replies, cuts meetings 14% | Gong cold-email-stats | sourced |
| Tracking, images, links | Lower reply rate | Plain text | Hunter; Berman | sourced |
| AI-written feel | Decision makers bothered by AI copy | Manual-feel language, banned phrase list, read aloud | Hunter survey; Berman | sourced |
| Inference stated as fact | "You're missing calls" from "goes to voicemail" | Fact sheet + evidence check | test grading (1x run) | inferred |
| Offer inflation | "typically 80%" becomes "80%"; one shop becomes "clients" | O-lines with scope | test grading | inferred |
| Faked specificity on thin input | "Family-run Tulsa shop" | Honest general opener + note | test grading | inferred |
| Over-correction: hedging proof to nothing, refusing user preferences, flagging genuine "Re:" | Weak copy, ignored instructions | "Do not over-correct" list | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" section with target, order checklist and the run-end check | no |
| 3 Hunt list | 13 named failures with detection and handling, plus a do-not-over-correct list | no |
| 4 Evidence rule | F-line / O-line fact sheet before drafting; every prospect or offer claim must map to a line | no (strengthens "did your homework") |
| 5 Second pass from input | Step 5 re-reads the input, not the draft; fresh subagent when available | no |
| 6 Precompute / 8 Tighten the loop | `scripts/check_emails.py`: lengths, paragraphs, one question that ends the email, subject length, banned phrases, call asks, price in email 1, quotes, lists, links, placeholders, dashes, sender-first openings | no |
| 9 Second master | Gong interest CTA; Hunter three messages and plain text; Berman new angle per follow-up | partly: Braun's spacing (4-6 weeks) changed to day 0 / ~4 / ~14 (inferred, not sourced) |
| 10 Shrink | Hard word budgets (90/65 aim, 100/75 max), 40-word paragraphs, one question | no |
| - | Social proof only if the offer supplies it | yes: Braun always includes proof; inventing it violates the order |
| - | No images | yes: Braun recommends them; Hunter and Berman data on plain text, and agent output is text |
| - | Ban "hope all is well" | yes: Gong correlates it with more meetings; the order says no AI-spam tells |
| - | Price, deadlines and guarantees kept out of email 1 | not from Braun; inferred from Gong ROI-language finding and the rubric |

## Scorecard

Sample: 4 working tasks (1 run per version per round), 1 held-back task (1 run per version).
Graded by: a fresh Sonnet subagent per round, given only the rubric, inputs and outputs under neutral names; it was not told which version made which output. The held-back pair was graded side by side under labels X/Y.
Floor on the primary axis: 0 defects is reachable in principle, but grader noise between rounds was about 1 to 2 defects per output on near-identical skills (round 1 total 6, round 2 total 9 after small edits). The 10x target (0.68 defects per sequence) sits at or below that noise floor, so it is the hardest reachable target, not a clean one.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Rubric defects per sequence, held-back | primary | 7 | 0.7 | 1 | 7x | - |
| Rubric defects per sequence, working set | primary (reference) | 6.75 (27/4) | 0.68 | round 1: 1.5; round 2: 2.25; round 3: 1.75 | 3.0x to 4.5x (round 3: 3.9x) | - |
| Output length (words in whole output file, held-back) | guard rail (may not grow) | 698 | <= 698 | 404 | - | yes |
| Agent tokens per run | guard rail (may at most double) | ~95k | <= 190k | ~100k | - | yes |
| Wall clock per run | guard rail (may at most double) | 20-50 s | <= 2x | 19-43 s | - | yes |
| SKILL.md length | guard rail (under 150 lines; fixed during heat, not before it) | 44 lines | < 150 | 130 lines | - | yes, but see caveats |

Master's own documented numbers, if any: Braun's "35%" response rate is a title with no stated basis; not used. Multiple against those: not computable.

**Doneness:** Cooked (7x on the single held-back task, 3.9x on the last working round; guard rails held).

Caveats: one held-back task is a sample of one; the working set is four tasks, one run each. Grader noise is of the same size as the remaining defects. The rubric is a proxy for replies; no emails were sent. The working-set grader for the 1x had B13 clarified ("Re:" in-thread is genuine) after its first pass and re-graded B13 only. The SKILL.md size guard rail was not written down before heat began; it more than doubled from the 1x, which is acceptable for a SKILL.md well under 500 lines but would break a stricter "grow by at most half" tolerance.

## Next lever

Lever 5 done properly: make the evidence check a mandatory fresh-subagent pass (input plus emails only) rather than optional. The remaining defects (offer widening, repeated angles, "it" without a referent) are exactly what an outside reader catches and a self-check misses. Risk: roughly doubles tokens per run.

## Shelf life

Re-check after roughly a year, or when Gong, Hunter or a similar dataset publishes new CTA, length or sequence-length findings (Hunter's optimum already moved from four messages to three between years), or when inbox providers change how they treat plain-text cold email.
