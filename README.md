<p align="center"><img src="assets/logo.png" width="160" alt="over-cooked logo: a pot boiling over on a flame"></p>

# over-cooked

**A Claude skill that builds other skills by finding the best-evidenced way anyone does the task, checking that claim, copying the process, and then pushing for a 10x bar it has to measure.**

It's an experiment, not a finished product. It's been tested against Anthropic's `skill-creator` in a blind bake-off across six domains. The results are below, including where it lost. I'm posting it so people can try to break it.

![Round 1 vs round 2 results](assets/results.png)

## Results so far

The exams were written by an agent that never saw either skill: 3 hidden tasks per domain, 12 pass/fail criteria per task. Each skill was then run by a fresh agent with no web access. The outputs were shuffled to A/B and scored by blind graders, who also said which output they'd rather receive. All agents were Claude Opus.

| | skill-creator defects | over-cooked defects | Reader preferred |
|---|---|---|---|
| **Round 1** (over-cooked v2, 5 domains, 1 grader) | 19 / 180 | 18 / 180 | skill-creator 10, over-cooked 5 |
| **Round 2** (over-cooked v3/v4, 6 domains, 2 graders) | 19 / 216 | 9 / 216 | over-cooked 25, skill-creator 4, tie 1 |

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

Every exam, answer key, output and grade is in [`bakeoff/`](bakeoff/). The raw numbers are in [`results/results.json`](results/results.json).

## Read this before trusting the numbers

- **It isn't a fair fight yet.** Between rounds I read which criteria over-cooked failed and revised it (v2 to v3 to v4). skill-creator's domain skills were built once and never revised against the exam. Some of the round-2 gain is the general fixes working, and some may be overfitting to these exams. **No fresh-domain confirmation has been run.** That's the most useful thing someone else could do.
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

## Changes since the bake-off (untested)

The numbers above are for v3/v4. v5 makes two changes that have **not** been re-measured:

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
