# Plan: over-cooked at 10x fewer defects than skill-creator

2026-12-22. **Stopped at the step 1 gate.** Steps 1a and 1b were run (results below). Neither model has enough room for 10x to be measured, so steps 2 to 4 were not started. They are kept for reference.

## Where it stands

Latest result per domain, 9 exams, 324 criteria each:

| | skill-creator misses | over-cooked misses | Ratio |
|---|---|---|---|
| Round 2 domains (over-cooked was revised against these) | 19 / 216 | 9 / 216 | 2.1x |
| Rounds 3 to 5 (not tuned against) | 5 / 108 | 2 / 108 | 2.5x, too few misses to trust |
| All | 24 / 324 | 11 / 324 | 2.2x (95% lower bound about 1.1x) |

Counts are from one grader per domain. Both graders gave the same totals in each.

## Why it isn't 10x

1. **There is almost nothing left to fix on these tasks.** skill-creator misses 7% of criteria overall and 5% on the untuned exams. Plain Opus with no skill missed 3 of 36 on the hardest exam so far. Being 10x better than 5% means missing 0.5%, about one criterion in 200.
2. **Over-cooked causes many of its own misses.** 6 of its 11 come from two causes repeated across all three tasks of a domain: follow-up emails with no ask (3), and memos over the length limit (3). In round 5, its only miss was advice it added itself.
3. **It designs before it knows what goes wrong.** It researches the expert, writes the skill, then measures. Effort goes into things Opus already does well.
4. **We don't know which parts work.** No round has tested over-cooked with a part removed, including the expert research.

## What "10x better" will mean

Fixed now, before any results:

- **Main number:** skill-creator misses divided by over-cooked misses on fresh, hidden, blind-graded exams. Target: 10 or more.
- **Enough misses to count:** at least 40 skill-creator misses. 40 vs 4 gives a 95% lower bound of about 4x. Proving at least 8x takes about 40 vs 1. These bounds treat misses as independent; misses within a task are not, so the final test resamples by task and its bound will be wider.
- **Guard rails:** readers prefer over-cooked in at least 80% of judgements, it never does worse than no skill, and a run costs at most 2x skill-creator's tokens, counting nested agents.
- **Wording:** we publish the measured ratio and its lower bound. "10x" is only claimed for the kinds of task and the model it was measured on.

## Step 1: Find out where a skill can matter

Go/no-go step. It needs no new skills.

**1a. Smaller model, existing skills.** Run the round 3 and round 5 exams on Haiku with no skill, skill-creator's skill, and over-cooked's skill. The skills and exams already exist, and neither was tuned against these exams. If over-cooked lets a small model do what skill-creator's skill can't, that is a real benefit: similar quality on a cheaper model.

**Result of 1a (2026-12-22): no room on these exams, and neither skill helped.** One run per arm, 6 tasks, two blind graders, balanced slots. Misses out of 144 judgements (72 criteria, graded twice):

| Haiku with | Misses | Tokens | Time |
|---|---|---|---|
| no skill | 8 | 323k | 7 min |
| skill-creator's skill | 11 | 376k | 11 min |
| over-cooked's skill | 8 | 518k | 36 min |

Head to head over 12 judgements: no skill beat over-cooked 8 to 4 and skill-creator 9 to 3; over-cooked beat skill-creator 8 to 4. The no-skill miss rate is under 6%, against the 30% this plan needs. The no-skill runs were given the user's full written brief, the same one the skills were built from. On this kind of writing task, a good brief does the job. The token counts leave out nested agents, so over-cooked's real cost is higher.

What this changes: no skill is now a required arm in every test, and beating it is the first thing v7 has to do.

**1b. Harder kinds of work, no skill.** Write short exams (2 tasks each) for 8 candidates and run them with no skill on Opus and Haiku. Favour work a script can grade, which also reduces the "Claude graded Claude" problem:

- scheduling under many constraints
- multi-sheet spreadsheet models with linked formulas
- reconciling ledgers across messy files
- database migrations that must preserve data
- slide or page layout with measurable overlap and overflow
- filling in long, strict forms from scattered documents
- keeping facts consistent across a very long document
- multi-file refactors with hidden tests

Keep a kind of task only if **no skill** misses 30% or more. Choose on the no-skill score alone, never on which skill wins.

**Gate:** at least 6 kinds of task qualify on one model (2 for development, 4 for the final test). If only Haiku has room, the 10x goal becomes a Haiku goal and we say so. If neither does, stop: 10x can't be measured, and the honest pitch is "about 2x".

**Result of 1b (2026-12-22): gate failed on both models.** One run per cell, graded by script:

| Misses of 24, no skill | Opus | Haiku |
|---|---|---|
| Strict forms | 0 | 0 |
| Ledger reconciliation | 0 | 0 |
| Database migrations | 0 | 0 |
| Long documents | 1 | 4 |
| Multi-file refactors | not run | 0 |
| **Total** | **1 of 96 (1%)** | **4 of 120 (3%)** |

A kind of work needed 8 or more misses to qualify, and none came close. The scan stopped early, once neither model could reach six:

- Opus was not run on refactors.
- The slide and spreadsheet exams were written but not run. LibreOffice was missing from the machine, and the spreadsheet proofs were only run on a stand-in calculator.
- The scheduling exam was stopped before it was finished.

Those kinds of work are untested, not shown to be easy. Even if all of them had qualified, Opus would have had four and Haiku three.

Limits: one run per cell, and Claude wrote the exams. Every task came with complete written rules, so this says nothing about work where the user leaves things out.

## Step 2: Build v7

In order of expected value:

1. **Mine failures first (new station, before the design).** Run the bare model on 6 or more practice tasks, 3 times each. List every miss, how often it happens and why. The skill's job is to remove that list.
2. **Turn each recurring miss into a check, not a sentence.** Use a script where possible. Otherwise use a fresh agent asking one narrow question. The run fixes and re-checks until it passes. This extends `step_gate.py`.
3. **Make every added rule earn its place.** Test the skill with and without it. Remove any rule that doesn't cut misses or that causes new ones. This targets the self-inflicted misses in reason 2.
4. **Keep the one named expert as the backbone, aimed at the failure list.** For each miss the bare model makes, find how that expert catches or avoids it. The expert's process stays step for step, as in v6.
5. **Repeat only the unstable steps.** Where the 3 practice runs disagree, do that step several times independently and reconcile. Everything else runs once, to hold the cost guard rail.

## Step 3: Prove the parts on 2 development tasks

Compare v6, v7, and v7 without expert research, 3 runs per task. Then revise v7 up to 3 times.

| Checkpoint | Needed to continue |
|---|---|
| v7 first build | fewer misses than v6, and at least 3x fewer than skill-creator |
| After revisions | at least 6x fewer than skill-creator, guard rails held |

If the expert research doesn't reduce misses, you decide: keep it as the skill's identity, or make it optional. If v7 stalls under 3x, stop and publish that.

## Step 4: Final test, once

- Freeze v7, then use 4 kinds of task it has never seen: 3 tasks each, 12 criteria per task, 3 runs per skill.
- Give skill-creator the same model and the same build budget, including its own test-and-improve loop.
- Check exam difficulty with a no-skill run before either skill sees it.
- Balance A/B positions instead of leaving them to chance. In rounds 4 and 5 one skill was "A" on all three tasks.
- Script grading where possible, two blind graders for the rest.
- No changes after unblinding. Whatever comes out gets published.

## Harness work (tests first)

- repeat runs per task, with a confidence range resampled by task
- balanced A/B positions
- automatic removal of file paths that reveal which skill wrote an output
- no "Cooked" or "Over-cooked" label unless the lower bound supports it (round 5 was labelled "2.00x Cooked" on a 2 vs 1 result)
- count tokens used by nested agents

## Rough cost

Based on logged averages: 238k tokens per over-cooked build, 193k per run of 3 tasks, 150k per grading pass. Nested agents are not in those figures, so real use will be higher.

| Step | Tokens | Can stop here? |
|---|---|---|
| 1a. Haiku on existing exams | about 2M | yes |
| 1b. Headroom scan | about 5M | yes |
| 2 and 3. Build and prove v7 | about 15M | yes, at each checkpoint |
| 4. Final test | about 11M | no, run once |

## Odds

My judgement, not a measurement:

- **3x on harder work:** likely.
- **10x on Opus:** unlikely unless step 1b finds work where Opus fails often for reasons a check can catch.
- **10x on a smaller model:** the best chance, because there is more to fix and checks matter more.

The main risk is that skill-creator's skills improve just as much where there is room, or that the remaining misses are ones no skill can fix. Step 3 shows that before the final test is paid for.
