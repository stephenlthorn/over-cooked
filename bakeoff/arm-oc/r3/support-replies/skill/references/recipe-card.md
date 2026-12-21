# Recipe card: support-replies

Researched: 2026-12-21
Status: Measured (small sample; see caveats). Two rules were added after the held-back run and are untested (see Scorecard).

## The order

- Task: draft send-ready replies to customer support tickets for a small software company.
- Runs on: a support person pastes the ticket thread (one or several messages), the support policy doc and the customer's account details.
- Order checklist: a reply I can send; accurate to the policy (no promises the policy doesn't allow); accurate to the account (refund amounts and dates right); answer everything the customer asked (not just the first question); don't apologize for things that weren't our fault; tell me before sending if something needs a human decision; tone matters for frustrated customers, but being right matters more.
- Quality words to numbers (inferred, no human to ask): "a reply I can send" = zero placeholders and a reply body of at most 400 words (a support email read on a phone, answering 1-4 questions, runs 80-300 words; 400 is the loose ceiling). "Tell me before sending" = the note to the user comes before the reply.
- Primary axis: better.
- Measure: defect instances per reply on `references/rubric.md`, two blind graders averaged. Assumption: each defect is something the user would have to catch and fix before sending.
- Test tasks: 4 working + 1 held-back, invented by a separate agent from the order alone before design; answer keys kept from the designer.

## The chef

**Pick:** no single champion validates. A composed spine: Dixon, Freeman & Toman's CEB research (HBR 2010) for the service method, Packard & Berger (JCR 2021) for wording, You et al. (J. Marketing 2020) plus Help Scout for apologies, Help Scout and Mailchimp guides for support-email practice. The accuracy machinery the user most needs (question ledger, recomputed numbers, policy tracing, decision triggers) is built, not borrowed, and tagged inferred.

**Verdict, as strongly as the evidence allows:** Packard & Berger is the only candidate found with peer-reviewed field evidence on support-email wording linked to measured outcomes (one author group, no replication found). Dixon et al. is the most widely cited codified service method with a readable primary source, but its data is proprietary and its headline metric did poorly in the one independent test. Nothing found measures the user's actual failure modes.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Concrete agent language predicts higher satisfaction and later purchases across 1,000+ real interactions incl. retailer emails | https://knowledge.wharton.upenn.edu/article/how-language-boosts-customer-satisfaction/ ; https://schulich.yorku.ca/news/the-secret-to-superior-customer-service-be-concrete/ | verified (direction); magnitude single-source; paper not obtained |
| Results | Reducing effort (forward resolution, alternatives to "no") cut repeat contacts in company cases (e.g. 11% at one firm) | https://beyondphilosophy.com/wp-content/uploads/2013/07/Stop-Trying-to-delight.pdf (copy of HBR 2010) | single-source (company case studies) |
| Results | Appreciation ("thank you for your patience") beats apology after most service failures | https://www.ama.org/2020/03/24/why-you-should-say-thank-you-and-not-sorry-after-most-service-failures/ ; https://www.eurekalert.org/news-releases/586660 | verified (direction); paper not obtained |
| Peer verdict | Effortless Experience widely cited; Packard & Berger covered by Wharton and York | above | inferred (no practitioner survey found) |
| Transfer | Dixon: anecdotes (Travelocity, a carrier); Packard & Berger: two companies | https://www.toistersolutions.com/blog/four-ways-to-create-an-effortless-customer-service-experience | single-source |
| Documented process | Forward resolution, alternatives framed on the customer's goal, positive framing; concrete nouns; apology only for the specific harm; read the whole thread; answer every question; no invented ETAs | HBR PDF above; https://www.helpscout.com/helpu/how-to-apologize/ ; https://www.helpscout.com/blog/writing-support-emails ; https://mailchimp.com/resources/customer-service-email/ | sourced (read this session) |

**Counter-evidence found:** Gartner sells advisory built on the Effortless Experience research (conflict of interest); data proprietary; de Haan et al. 2015 (93 firms) found the customer-effort metric weakest of those tested (https://econpapers.repec.org/RePEc:eee:ijrema:v:32:y:2015:i:2:p:195-206 abstract; the CES-specific reading is single-source via CustomerThink); the 2010 data is mostly phone. Thanks-vs-sorry is lab/panel work with moderators (narcissism, severity) and reverses under some cultural norms (Penn State). No replication or critique of Packard & Berger found (searched; absence, not endorsement). Searches run: CES/Dixon criticism, Gartner conflict, Packard & Berger replication, thanks-vs-sorry moderators, Help Scout, 37signals, Mailchimp, FCR claims.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Help Scout (the obvious guess) | team | Good practice, no results data; ebook body not obtained. Used as a source, not the spine |
| Leslie O'Flahavan | practitioner | Detailed craft, no metrics, single-source |
| Chase Clemons / 37signals | practitioner/team | Primary sources not obtained |
| Brynjolfsson et al. (QJE) | measured study | Tests an AI assistant tool, not a writing method |
| First-contact-resolution research | measured claims | Vendor claims, source unverifiable |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Read the full thread before replying | Avoid asking for what was given or suggesting fixes already tried | Mailchimp | sourced |
| 2 | Answer every question; if one needs research, say so | Partial answers cause repeat contacts | Mailchimp; HBR (repeat contacts drive disloyalty) | sourced |
| 3 | Resolve the next likely issue too (forward resolution) | Customers judge effort across the whole event | HBR 2010 | sourced |
| 4 | When the answer is no, offer the real alternative framed on the customer's goal | Emotional disconnects drive about a quarter of repeat calls | HBR 2010 | sourced |
| 5 | Use concrete language: name the item, amount, date | Customers read it as being listened to | Packard & Berger via Wharton | sourced |
| 6 | Apologize for the specific harm only; no blame, no over-apology | Grudging or excessive apologies backfire | Help Scout | sourced |
| 7 | When not at fault, thank for patience instead of apologizing | Appreciation lifts satisfaction at least as much | You et al. via AMA | sourced |
| 8 | Commit only to actions you control; no invented ETAs | Broken promises cost trust | Help Scout; Mailchimp | sourced |
| 9 | End with a clear next step | Customer knows who does what, by when | Mailchimp | sourced |

Decision rules and refusals: do the action yourself rather than sending the customer through steps (Help Scout); never use positive framing to smuggle in a promise (inferred boundary on HBR rule 3); concreteness only from verified facts (inferred boundary on Packard & Berger, because invented concrete numbers are the user's main complaint).

## The failure catalogue

| Mistake or over-reach | How it shows up | How it's caught | Source | Tag |
|-----------------------|-----------------|-----------------|--------|-----|
| Promise beyond policy | Exception, refund or timeline the policy doesn't allow | Every commitment traced to a policy line | Help Scout, Mailchimp; tracing rule | sourced / inferred |
| Wrong amount or date | Plausible concrete numbers | CALC lines recomputed by script; every reply amount/date must appear in the evidence files | built | inferred |
| Missed second question | Only the first or last question answered | Question ledger 02-asks.md | Mailchimp; ledger built | sourced / inferred |
| Non-fault apology | "Sorry for the error" when it was the bank's | FAULT line per issue | Help Scout; You et al. | sourced |
| Over-apology | Repeated sorries | One apology | Help Scout | sourced |
| Blame | Deflecting to customer or vendor | Neutral facts, help with the part you can | Help Scout | sourced |
| Boilerplate | "I'll look into that" | Concrete nouns | Packard & Berger | sourced |
| Over-flagging | Note lists in-policy actions | "Not a flag" list | seen in 1x testing | inferred |
| Bare or wrong weekday | "As X said on Thursday" (wrong day) | Weekday must sit next to a checked date | seen in 1x testing | inferred |
| Placeholder sign-off | "[Your name]" | Gate must_not_match | seen in 1x testing (4/4) | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" written into the skill before the process | no |
| 3 Hunt list | 15 named failures with detection and what not to flag | no |
| 4 Evidence rule | Every reply amount/date must be in 01-facts or 03-numbers; script-enforced | no (extends Help Scout's "no unverifiable claims") |
| 5 Independent audit | Fresh subagent, user-anchored five questions (assets/audit-prompt.md) | no |
| 6 Precompute | check_reply.py (arithmetic, weekdays, evidence), audit prompt, example run | no |
| 8 Tighten the loop | step_gate.py + gate.json refuse to pass without each step's file, placeholders, or >400 words | no |
| 1 Cut | Forward resolution limited to next questions the inputs answer | yes: the masters' "anticipate" rule invites invented add-ons; bounded to protect accuracy |
| (structure) | Answer first, empathy in one clause | yes vs Help Scout's apology order (acknowledge, explain, admit, fix): leading with the answer won blind preference and the order is about the reader's first question |

## Scorecard

Sample: 4 working tasks + 1 held-back, 1 run each per version. Graded by: two independent Sonnet graders per round, given task, key and rubric, drafts blinded as X/Y in random order (they could see the two drafts differ in format but not which method made which).
Floor on the primary axis: grader disagreement was 2-3 defects per 4-task set, so a 10x target (1.45 defects across 4 tasks) lies inside measurement noise; the hardest measurable target was set as "at most 2 defects across 4 tasks and send-as-is on at least 3 of 4".

| Axis | Role | 1x | Target | Measured (heated) | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects, working set (blind round, mean of 2 graders, 4 tasks) | primary (studied set) | 11 (12, 10) | <= 1.45 (10x) / <= 2 measurable | 0 (0, 0) | no defects found in 8 grader-task checks, against 11 for the 1x | - |
| Defects, held-back task 5 (mean of 2) | primary (reported) | 2 (2, 2) | - | 1 (2, 0) | 2x, inside grader disagreement (2) | - |
| Send as-is = yes | secondary | 0/8 working, 0/2 held-back | >= 3 of 4 | 8/8 working, 1/2 held-back | - | - |
| Blind preference | guard rail (heated must win >= 3 of 4) | - | - | heated preferred 8/8 working, 2/2 held-back | - | yes |
| New accuracy defect class (A, B, C, D, E1) | guard rail (none new) | 1x had A1, B1, B2, D1, D3 | none new | held-back: one B3 (reply said "my earlier reply" while signed as the team) | - | yes (B class already present in 1x); cause fixed after, untested |
| SKILL.md length | guard rail (< 250 lines) | 45 lines | - | 118 lines | - | yes |
| Reply length | guard rail (<= 400 words, no answer dropped) | 360-532 words | - | 233-357 words | - | yes |
| Cost | guard rail (<= 3x tokens) | ~100k main-agent tokens, 26-50 s | - | ~111-117k main-agent tokens plus an audit subagent (its tokens not captured), 115-185 s | ~1.1x main agent; audit unmeasured | probably (audit not captured) |

Earlier 1x grading with the same rubric by different graders: 16 and 13 (mean 14.5), which shows how much grader-to-grader spread there is.

Master's own documented numbers: none for writing replies.

**Doneness:** Cooked, at the low end. The reported held-back number is 2x and sits inside grader noise; one held-back task where the 1x made only formatting errors cannot show a large multiple. The working set (studied, so discounted) went from 11 defects to none found, with a unanimous blind preference.

Caveats: 5 invented tasks, 1 run each; graders are the same model family as the drafter; Sonnet's 1x was already accurate on coverage and flags in these tasks, so most of the measured gain is send-readiness, lead order, over-flagging and fault handling rather than arithmetic. Two rules added after the held-back run ("Apologize once", one signing voice) fix the held-back grader's G2 and B3 findings by cause and are untested.

## Next lever

Harder test tasks (multi-currency proration, a renewal mid-thread, conflicting staff replies) to see whether the arithmetic and evidence checks earn their cost, then lever 5b (separate passes for numbers and for coverage) if those tasks expose misses. Risk: more steps and time per ticket.

## Shelf life

Re-check if Packard & Berger is replicated or challenged, if Gartner publishes newer effort research, or after about a year. The skill holds no prices or versions; the policy and account always come from the user.
