<p align="center"><img src="assets/logo.png" width="160" alt="over-cooked logo: a pot boiling over on a flame"></p>

# over-cooked

**A Claude skill that builds other skills by finding the best-evidenced way anyone does the task, checking that claim, copying the process, and then pushing for a 10x bar it has to measure.**

It's an experiment, not a finished product. It's been tested against Anthropic's `skill-creator` in a blind bake-off across eight domains, the last two fresh, plus a harder re-exam of the eighth. The results are below, including where it lost. I'm posting it so people can try to break it.

**Try plain Claude first.** With a complete written brief, plain Claude with no skill often does as well. On Haiku, graders preferred no skill over over-cooked 8 to 4. See [the no-skill tests](#do-you-need-a-skill-at-all).

![Round 1 vs round 2 results](assets/results.png)

## Results so far

The exams were written by an agent that never saw either skill: 3 hidden tasks per domain, 12 pass/fail criteria per task. Each skill was then run by a fresh agent with no web access. The outputs were shuffled to A/B and scored by blind graders, who also said which output they'd rather receive. All agents were Claude Opus.

| | skill-creator defects | over-cooked defects | Reader preferred |
|---|---|---|---|
| **Round 1** (over-cooked v2, 5 domains, 1 grader) | 19 / 180 | 18 / 180 | skill-creator 10, over-cooked 5 |
| **Round 2** (over-cooked v3/v4, 6 domains, 2 graders) | 19 / 216 | 9 / 216 | over-cooked 25, skill-creator 4, tie 1 |
| **Round 3** (over-cooked v5, 1 fresh domain, 2 graders) | 3 / 36 | 1 / 36 | over-cooked 4, skill-creator 2 |
| **Round 4** (over-cooked v6, 1 fresh domain, 2 graders) | 0 / 36 | 0 / 36 | over-cooked 2, skill-creator 1, tie 3 |
| **Round 5** (round-4 skills, harder exam, 2 graders) | 2 / 36 | 1 / 36 | over-cooked 4, skill-creator 2 |

Round 2 by domain. The two independent graders gave identical defect counts in every domain.

| Domain | skill-creator | over-cooked | Preferred (6 judgements) |
|---|---|---|---|
| Cold email (v4) | 5 | 3 | over-cooked 4, skill-creator 2 |
| Data analysis (v4) | 6 | 5 | over-cooked 5, tie 1 |
| PR review (v3) | 2 | 0 | over-cooked 6 |
| Meeting minutes (v3) | 3 | 1 | over-cooked 4, skill-creator 2 |
| Contract review (v3) | 3 | 0 | over-cooked 6 |
| Python from a spec (v3) | 0 | 0 | not graded: both passed every hidden test |

In plain terms:
- **Round 1 was a tie.** over-cooked lost on cold email and PR review, and readers preferred skill-creator 2 to 1.
- **Round 2 has about half the defects** and wins reader preference. That's roughly 2x, **not 10x**. The 10x target in the name is what the skill aims for inside each skill it builds, not what it achieved against the baseline.
- **The code domain is a tie at the ceiling.** Both sides passed 30 of 30 machine-run hidden tests, named the planted spec contradiction, and delivered passing tests. A harder exam is needed to separate them there.

### Round 3: a domain neither side had seen

The biggest hole in rounds 1 and 2 was that over-cooked had been revised against those exams and skill-creator hadn't. Round 3 uses a domain neither builder had seen and that over-cooked was never tuned on: **drafting customer support replies** from a ticket thread, a policy doc and account details. The order is in [`bakeoff/orders/support-replies.md`](bakeoff/orders/support-replies.md). Both skills were built once, from the same order, with no revision after seeing the exam.

| Task | skill-creator | over-cooked | Preferred (both graders) |
|---|---|---|---|
| 1: outage credit, seat proration, a wrong promise by an earlier agent | 1 | 0 | over-cooked |
| 2: workspace deleted by the customer's own admin, refund window | 1 | 0 | over-cooked |
| 3: an agent's unauthorized offer, overage, pause dates | 1 | 1 | skill-creator |

The two graders failed exactly the same criteria on every output.

What the numbers actually say:
- **Accuracy was a tie.** Both sides got every refund, credit, proration and date right, caught the customer-caused and third-party-caused problems, and flagged the decisions that needed a human.
- **The whole gap is one design choice.** skill-creator's skill puts a `[[DECIDE: ...]]` placeholder inside the customer-facing reply when a manager decision is pending. The rubric counts that as not ready to send, which is what the order asked for. That is 2 of skill-creator's 3 defects. The third, missing "the overage isn't waived under policy", both sides shared.
- **1 vs 3 is not "3x better".** It's a small sample, and a different rubric might not penalize the placeholder at all. Read it as: on a fresh domain over-cooked did not fall behind, and it won where the order's "a reply I can send" was taken literally.
- **Confound:** no ticket stated today's date. skill-creator dated replies from the last message in the thread; over-cooked used the real date, Dec 21. Graders passed both under the answer key, but on task 3 one grader preferred skill-creator partly because its deadline didn't depend on the send date.
- **Cost:** for the three replies, over-cooked used about 1.3x the tokens and about 4x the wall clock (17 minutes against 4), from its separate checking agent and step files. Building cost about the same on both sides (about 35 minutes each).
- **A rule it broke:** over-cooked's builder capped replies at 400 words, which the order never asked for and its own rules say not to do. Here the cap didn't cost any criterion, but it's the same mistake that hurt it in round 1.

### Round 4: v6, imitating one expert, on another fresh domain

Round 4 tests v6, which must name one leading expert and copy their process. The domain is **writing customer release notes from merged pull requests** ([order](bakeoff/orders/release-notes.md)). Every task stated today's date, which removed round 3's date confound.

- **v6 did imitate one expert.** It picked the Kubernetes release-notes team's published process, the best-documented one it found and one other projects have adopted. It said plainly that nobody measures release-note quality, so the pick rests on documentation and adoption. Its recipe card counts 8 steps from that process and 3 added, none replacing an expert step. It set no word limit, because the order asked for none.
- **The exam couldn't separate them.** Both graders found zero defects on both sides, 36 of 36 each. Both skills used the release branch over the PR list, dropped reverted and flag-off work, kept the re-landed feature, worded the security fixes carefully, and put breaking changes first.
- **Readers leaned slightly to over-cooked.** Over 6 judgements: over-cooked 2, skill-creator 1, tie 3. On task 1 both graders preferred over-cooked for keeping the house section order and putting only true action items under "Action required". On task 2 one grader preferred skill-creator for listing an exit-code change under "Breaking changes".
- **The shuffle put over-cooked in slot A on all three tasks.** The labels were random, but a grader could have noticed the consistent style.
- **Cost:** over-cooked took about 75 minutes to build against 23 for skill-creator, and its runs took about 3x as long (14 minutes against 4) at about 1.2x the tokens.

Like the code domain in round 2, this is a tie at the ceiling. A harder exam would be needed to tell them apart, so round 4 neither confirms nor refutes v6.

### Round 5: the same skills on a harder exam

Round 5 reuses the round-4 release-notes skills unchanged. Only the exam is new ([tasks and rubrics](bakeoff/exam/release-notes-hard/)), so any difference comes from the exam.

- **The exam was checked against plain Opus first.** Before either skill saw it, a run with no skill took it. The first draft planted 12 cross-file traps per task across 76 to 94 PRs, and the no-skill run caught every one (0 of 36 failed), so it was rejected. Traps that look like traps get spotted. The second draft grades most criteria against a per-PR fact table, so every claim in the notes is checked, not only the planted spots. A fresh no-skill run, graded separately, failed 3 of 36. That is harder than round 4, but short of the 4 to 7 misses per task I was aiming for. Both no-skill outputs and their grades are in [`bakeoff/runs/no-skill/`](bakeoff/runs/no-skill/) and [`bakeoff/exam/calibration/`](bakeoff/exam/calibration/). The draft-1 grades refer to a rubric that was later rewritten in place.
- **Three unclear criteria were fixed before any skill output was read**, so the fixes could not favour either side.
- **Result:** skill-creator 2 of 36, over-cooked 1 of 36, no skill 3 of 36 (one grader). The two blind graders made the same pass/fail call on every criterion. skill-creator said an SMS fix applied to phone numbers already stored, and labelled a feature "all platforms" when it was missing from the iOS build. over-cooked added "Update macOS to keep syncing", advice the inputs never give. That defect only counts under the strict reading I chose for that criterion; both graders said it would pass under the lenient one.
- **Readers:** both graders preferred skill-creator on task 1 and over-cooked on tasks 2 and 3. The shuffle put skill-creator in slot A on all three tasks.
- **Cost:** over-cooked's runs took about 2.3x as long (15 minutes against 7) at about 1.1x the tokens.

A one-defect difference is noise, so round 5 is another tie in practice. The bigger finding is about the exam: both skills beat a no-skill run only slightly, which means these release-notes tasks are still close to what Opus can do unaided. Telling the skills apart will take an exam graded entirely on whole-output accuracy and calibrated against a no-skill run before either skill sees it.

Every exam, answer key, output and grade for rounds 1 to 5 is in [`bakeoff/`](bakeoff/). The raw numbers are in [`results/results.json`](results/results.json).

## Do you need a skill at all?

I planned to push over-cooked to 10x fewer defects than skill-creator ([the plan](PLAN-10x.md)). First I checked whether there was room for 10x. There wasn't, so I stopped.

**Test A: Haiku on the round 3 and round 5 exams.** Six tasks, one run per arm, two blind graders. The no-skill arm got the same full written brief the skills were built from.

| Haiku with | Defects, of 144 judgements | Tokens | Time |
|---|---|---|---|
| no skill | 8 | 323k | 7 min |
| skill-creator's skill | 11 | 376k | 11 min |
| over-cooked's skill | 8 | 518k | 36 min |

Over 12 head-to-head judgements, no skill beat over-cooked 8 to 4 and beat skill-creator 9 to 3. over-cooked beat skill-creator 8 to 4. Three defects in 144 is noise. Token counts leave out nested agents.

**Test B: harder work, no skill, graded by script.** Two tasks per kind of work, 12 checks per task, one run each. No skill was tested here.

| Checks failed, no skill | Opus | Haiku |
|---|---|---|
| Strict forms filled from scattered documents | 0 / 24 | 0 / 24 |
| Ledger reconciliation | 0 / 24 | 0 / 24 |
| Data-preserving database migrations | 0 / 24 | 0 / 24 |
| Consistency across a 21,000 to 25,000 word document | 1 / 24 | 4 / 24 |
| Multi-file refactors with hidden tests | not run | 0 / 24 |
| **Total** | **1 / 96** | **4 / 120** |

The plan needed six kinds of work where no skill fails at least 30% of checks on one model. None of these qualified. When plain Claude makes this few mistakes, no skill can be shown to make 10x fewer than another.

What this doesn't show:
- **Slides, spreadsheets and scheduling weren't run.** They are untested, not shown to be easy.
- **It doesn't test the main idea well.** over-cooked bets that an expert's method beats whatever the model does from its training. Every task here came with complete written rules, so test B mostly measured how well Claude follows instructions. The fairer test gives only the goal, and lets the skill supply the method. I haven't run that yet.
- **It's one run per cell, and Claude wrote the exams.** The scores for both tests are in [`results/`](results/). The exams and outputs for test B aren't published yet.

## Read this before trusting the numbers

- **It isn't a fair fight yet.** Between rounds I read which criteria over-cooked failed and revised it (v2 to v3 to v4). skill-creator's domain skills were built once and never revised against the exam. Some of the round-2 gain is the general fixes working, and some may be overfitting to these exams. Rounds 3 and 4 are fresh-domain checks: over-cooked held a small lead in round 3 that rests on one design choice, round 4 was a tie at the ceiling, and round 5's harder exam gave a one-defect gap. More fresh domains, run by someone other than me, would be the most useful thing to add.
- **The sample is small:** 3 tasks per domain. Graders disagreed by 1-2 defects per output in earlier passes, so the data-analysis lead (6 vs 5) means nothing on its own. The PR review, contract review and meeting minutes leads are clearer, but each rests on a handful of criteria. One grader judgement decided all three meeting-minutes defects: whether "minor follow-ups" count as action items.
- **Claude graded Claude.** The examiner, the runners and the graders are all the same model family.
- **It costs more.** Top-level runner tokens were about 1.4x skill-creator's. Wall clock was about 2-4.5x, mostly from an independent audit agent and parallel passes. Tokens used by nested subagents weren't captured, so the real cost is higher. One builder estimated its PR-review skill at about 4x tokens all in.
- **"Best in the world" never survived checking.** In all six domains the builders concluded that no person or method is *provably* best. They then picked the best-evidenced documented process and said so. Examples: the AlphaCodium test-first flow for code, and the lawyer-built CUAD clause checklist plus Common Paper standard terms for contracts. I have not independently verified every citation they used.

## What it does

over-cooked is a skill for building skills. You tell it what skill you want, and it works through eight stations:

1. **Take the order.** Pin down the task, the user's pain, and what "better" means as numbers.
2. **Find the chef.** Search for who or what is best at the task. Fame doesn't count as evidence.
3. **Check the chef.** Test the claim on results, peer verdict, whether the method transfers, and whether the process is documented. Tag every claim as verified, single-source, inferred or not obtained, and look for counter-evidence.
4. **Steal the recipe.** Extract the real documented process and the mistakes it catches.
5. **Plate it at 1x.** Write a faithful plain version first. This becomes the baseline it has to beat.
6. **Turn up the heat.** Set a measured 10x target and apply levers: hunt lists, independent audit agents, scripts that check the output, evidence files each step must leave.
7. **Taste test.** Blind-grade the result against the 1x on held-back tasks and report doneness honestly: Raw (under 2x), Cooked (2-10x), Over-cooked (10x or more), or Burnt (it broke a guard rail or lost on reader preference).
8. **Serve.** Ship the skill with a recipe card showing the sources, the scorecard and what wasn't tested.

The bake-off produced a handful of rules that are now in the skill:
- **The order is the spec, in both directions.** Don't invent limits the user didn't imply. v2 capped emails at 350 words on its own.
- **Turn quality words into numbers.** "Short" becomes a page budget met by ranking, not by cutting what changes the answer. v3 overcorrected and wrote 1,100-word memos.
- **Give every borrowed rule a boundary.** The user's order wins over a rule from the expert's playbook.
- **Make steps leave evidence.** Each important step writes a named file, and the final check fails if one is missing.
- **Lose the reader, lose the round.** If graders prefer the baseline, the result is Burnt whatever the defect count says.

## What changed in v6 (measured twice: two ties)

Round 3 showed the builder researching experts properly but never imitating one: in all seven domains it concluded nobody is *provably* best, blended several sources, and wrote the part that mattered most itself. That isn't what the skill promises. v6 changes:

- **Always one expert.** Station 3 must end with a single name: the best-evidenced person, team or method with a documented process. "Nobody is provably best" changes how the pick is worded, not whether it's made. If evidence is weak for everyone, it picks the strongest reputation plus the most complete documented process and says so. If the field has no documented process at all, it imitates the leading expert of the nearest field, labelled as borrowed.
- **The expert stays the backbone.** The plain 1x version is the expert's process, step for step, with nothing added. After the heat, every step is tagged `expert` or `added`. Added steps may not outnumber the expert's or replace one, and the recipe card shows the count.
- **No invented length limits.** Only a word about size ("short", "one page") becomes a word limit. Words about readiness ("a reply I can send") become checks for placeholders and edits, never a word count. Round 3's builder had turned "a reply I can send" into a 400-word cap.

Measured twice, both ties: round 4 at the ceiling, and round 5 on a harder exam with a one-defect gap.

## What changed in v5

Rounds 1 and 2 measured v2 to v4. v5 makes the two changes below, and round 3 is its only measurement so far (one domain):

- **A shared step gate.** Every winning skill in round 2 had its own script that refused to pass unless each key step had left its file. Each builder wrote that script from scratch. v5 ships one tested version, [`skill/templates/step_gate.py`](skill/templates/step_gate.py), driven by a small `gate.json` per skill. It checks for missing or stub step files, required markers (such as an audit verdict line), leftover placeholders, required sections and a word budget. It explains a malformed spec instead of crashing. Tests: `cd skill/templates && python3 -m pytest`.
- **An honest description.** The trigger text no longer promises "provably the best in the world", which the skill's own evidence rules forbid claiming.

## Install

```bash
git clone https://github.com/stephenlthorn/over-cooked
```

```bash
cp -R over-cooked/skill ~/.claude/skills/over-cooked
```

Then in Claude Code, ask for something like "over-cook me a skill for reviewing pull requests". Expect it to take a while and use a lot of tokens: it does web research, builds test tasks, and runs blind comparisons of its own.

## Reproduce or extend the bake-off

- `harness/bakeoff.py pack` shuffles two sides' outputs into blind A/B folders and writes the key.
- `harness/bakeoff.py score` unblinds the grades and totals them.
- `harness/test_bakeoff.py` holds the harness tests (17, run with `pytest`).
- `bakeoff/orders/` has the order given to both skill builders for each domain.
- `bakeoff/exam/` has the hidden tasks, rubrics, answer keys and every grading file.
- `bakeoff/arm-sc/` and `bakeoff/arm-oc/` hold the skills each side built.
- `bakeoff/runs/` holds every output.
- `bakeoff/agent-usage.csv` logs every agent's tokens and time.

All companies, people and data in the exams are fictional.

## What I'd like from you

- **Run it on a domain I didn't test** and post the result, good or bad.
- **Tell me where the method is wrong.** In particular: the 1x baseline the skill measures itself against, the doneness thresholds, and whether an LLM grader can be trusted at all here.
- **Re-run the bake-off with skill-creator also allowed to iterate** against the same exams. That's the fair version of this test.

Issues and pull requests are welcome.

## License

MIT
