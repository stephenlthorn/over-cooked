---
name: csv-findings-memo
description: Analyze a CSV export (sales, support tickets, product usage, CRM, billing; up to a few thousand rows) to answer a boss's or stakeholder's question, and write a short findings memo that is correct and says plainly what the data cannot conclude. Catches duplicate rows, mixed units, averages that hide the story, partial periods, test records, mix shifts and causal over-reach. Use whenever someone hands over a CSV or spreadsheet export with a question ("did X hurt sales?", "are we getting faster?", "what's our average deal size?") and wants findings, a memo, a summary for an exec, or a number for a deck.
---

# CSV findings memo

Turn an export plus a question into a memo of at most 350 words that a boss can act on and that survives an analyst checking it. The process is adapted from Patrick Riley's published "Good Data Analysis" guide (Google), with the Quartz Guide to Bad Data as the trap catalogue; sources and evidence are in `references/recipe-card.md`.

Why this shape: most wrong conclusions from exports are not bad statistics, they are rows that should not be counted, values in the wrong unit, and summaries that average over a change in mix. So the work is front-loaded on validating the data, every number is printed by a script rather than written from memory, and the memo states its own limits.

Paths below are relative to this skill's folder. Python 3 stdlib is enough; do not rely on pandas being installed.

## The bar

Write the memo so every line below is true. Check them at step 8; a run that misses one is not done.

1. **Answer first.** The first three sentences answer the question asked (yes / no / a number / "can't tell yet, because...") with the headline figure, its unit, n and period.
2. **Short.** Body at most 350 words (method appendix excluded). Caveats that do not change the answer or the decision are cut.
3. **Every row counted is a row that should be.** Exact and near duplicates removed; test/internal records removed; record types the metric does not cover removed; each with a count. Starting and final row counts stated.
4. **Every value in one unit.** Unit columns and magnitude clusters checked; converted before any aggregate; currencies never summed together.
5. **The headline compares like with like.** It uses only full, mature periods and the population the question is about; partial or immature periods appear only as marked side figures, never inside the headline number.
6. **No average hides the story.** Median (or distribution) given where the data is skewed; with/without any single record that moves the headline; per-segment view where segment mix differs between the things compared.
7. **Numbers are right and traceable.** Every number in the memo is printed by the analysis script (`check_memo.py` passes). Each metric's numerator and denominator stated.
8. **Noise is named.** n beside every rate; the comparison the answer rests on has an interval or test; "not distinguishable from noise" is said when true and is not called "no effect".
9. **Can't-conclude is specific and actionable.** Each limit names this data's gap (missing population, partial or immature period, non-random rollout, no comparison group, an assumption you had to make) and, in the same bullet, what would settle it: the export to pull, the test to run, or the person to ask.
10. **No over-reach.** No causal claim from before/after data; look-alikes (legitimate repeats, real large values, distinct categories, legitimately blank fields) left alone and mentioned as checked; no invented figures or context.

Target: a tenth of the plain process's rubric defects (from about 5 per memo to about 0.5). Guard rails: memo body at most 350 words; tokens per run at most 1.5x the plain process. Measured so far: 2.0x on the held-back task, 10.5x on the studied set (see `references/recipe-card.md`). If you are evaluating a run, record which bar lines it missed; re-measure with `tests/` and `references/rubric.md`.

## Process

### 1. Pin the question before touching the data

Restate the boss's question as one precise question: the metric (with numerator and denominator), the population, the period or groups being compared, and the form of the answer (a number, a direction, a yes/no). Vague questions are where analysts diverge most (many-analysts research), so choose the reading a reasonable boss means, and say which reading you took in one line of the memo if another reading would change the answer. Then write a one-line sharp expectation ("I expect the median to be around N" or "I expect no change"), so a surprise is visible later.

### 2. Profile and open the rows

```
python3 scripts/profile_csv.py <data.csv> --json profile.json
```

Read every flag. Each one is a lead, not a verdict: open the example lines it names (`sed -n '<line>p'`) and the first and last 10 rows of the file, and decide. Then read `references/hunt-list.md` once, end to end, and for each item note "present / absent / checked-and-fine" for this file. The profiler catches the mechanical signs; the hunt list catches the ones that need judgement (the company's own email domain, an export that only contains finished records, a value that is real though extreme).

### 3. Clean in a script, with a ledger

Write `analysis.py` (in the output folder) that loads the raw CSV and applies each fix as a named step, printing a ledger line per step: `step, rule, rows before, rows removed or changed, rows after`. Order: structural junk, exact duplicates, near duplicates (by a normalized key), test/internal records, record types outside the metric, unit conversion, missing-value tokens and sentinels, label mapping (print the mapping), date parsing. Every fix needs evidence observed in this file, not a reason it might be true. Where there is no evidence, leave the data alone and print "checked, kept: <reason>". A filter that removes more than about a tenth of either side of the comparison also gets the answer computed without it, printed beside the answer with it.

### 4. Check coverage and what should not change

Print rows per period and per segment for each side of the comparison. Mark partial first/last periods, immature cohorts (outcomes that need time), and any jump in volume or mix. Ask what population the export leaves out (open tickets, lost deals, churned users) and which way that biases the answer.

### 5. Answer the question two ways

Compute the headline metric, then measure it a second way: median beside mean, per-segment beside pooled (`stats.mix_check`), with and without the top record, or a second reasonable definition. Put an interval or test on the comparison that carries the answer (`stats.prop_diff` for rates, `stats.boot_diff` for medians or means). Print everything the memo will cite, with labels, and save stdout: `python3 analysis.py > facts.txt`.

### 6. Try to knock the answer down

Tell yourself the story, then look for what would break it: does the effect hold in every segment and month, or come from one? Did the mix change? Is a launch or promo confounded with season or a new channel? Does it survive removing the single biggest record? Findings that appeared only after slicing many ways are "worth checking", not established. Fold what you learn back into the analysis and facts.txt.

### 7. Write the memo

Fill `assets/memo-template.md` and save as `memo.md`. Description before evaluation: say what the data shows, then (labelled) what it suggests. Use "after X, Y changed by Z", never "X caused Z", unless the data comes from a randomized test. Use only numbers from facts.txt. When the boss asked for "the average" and the data is skewed, give the median as the figure to use, the mean beside it, and a short reason.

### 8. Second pass from the input, then the checks

The second pass works from the data, not from your draft, because re-reading your own draft mostly finds what you already found. If you can spawn a subagent, give a fresh one only the CSV path, the question, `references/hunt-list.md` and `scripts/profile_csv.py`, and ask for "the list of data issues and limits a correct memo must mention, with counts"; meanwhile run the checks below. Without subagents, do it yourself: rerun the profiler, walk the hunt list again item by item against the memo, and write down anything present in the data and absent from the memo. Add what is missing, or record why it does not matter.

Then run:
```
python3 scripts/check_memo.py memo.md facts.txt
```
and fix until it passes. Finally, read the bar above line by line against the memo and fix any miss. Deliver `memo.md` (with `analysis.py` and `facts.txt` alongside, so anyone can rerun it).

## What not to do

- Do not compute numbers in your head or in prose; print them from the script.
- Do not delete a record because it is large, or merge categories because they look alike, without evidence.
- Do not refuse to answer because the data is messy. Clean it, answer, then caveat.
- Do not pad the memo with generic caveats ("correlation is not causation") in place of the specific limit of this data.
