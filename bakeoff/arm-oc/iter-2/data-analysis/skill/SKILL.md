---
name: csv-findings-memo
description: Analyze a CSV export (sales, support tickets, product usage, billing, leads; up to a few thousand rows) to answer a manager's question, and write a short findings memo that gets the numbers right and says plainly what the data cannot conclude. Catches duplicate and near-duplicate rows, test records, mixed units and currencies, missing-value codes, partial periods, immature outcomes, skewed averages and mix shifts before they reach a conclusion. Use whenever someone hands over a CSV or spreadsheet export with a question like "what does this say", "did X improve", "which segment is best", "write up the findings", or asks for a data memo or analysis write-up.
---

# CSV findings memo

Turn a CSV export plus a boss's question into a short memo whose numbers survive checking and whose limits are stated plainly. The user of this skill has been burned by duplicate rows, mixed units and averages that hid what was going on, so the memo has to show that those were checked, not just avoid them silently.

Adapted from the published process of Patrick Riley, "Good Data Analysis" (Google), with Jeff Leek's data analysis checklist (The Elements of Data Analytic Style) and the Quartz Guide to Bad Data. Provenance and measurements: `references/recipe-card.md`.

Paths below are relative to this skill's folder (`SKILL_DIR`). Work in an output folder (`OUT`): the one you were given, or a new folder beside the CSV. Python 3 standard library is enough; use pandas only if it is installed and you prefer it.

## The bar

Read this before starting; check it before handing over.

Target: zero defects against the order checklist and the hunt list. Measured: the plain version of this process averaged about 5 defects per memo on a 28-31 point rubric; this version measured 0.75 per memo on the working set and 0.5 on the held-back task (see the recipe card for the sample and caveats).

Order checklist (the user's own words, each must pass):
1. **"A question from my boss"**: the memo's first lines answer that question directly, with the figure, not background or method.
2. **"The analysis to be right"**: every number in the memo was printed by the analysis script, and the auditor recomputed the headline independently.
3. **"Duplicate rows"**: exact and near-duplicates (normalized IDs, case and whitespace) were checked, and the memo says what was found, including "none".
4. **"Mixed units"**: unit and currency columns and magnitude clusters were checked; nothing was summed across units or currencies.
5. **"Averages that hide what's really going on"**: the headline uses the median, segments, or a with/without view wherever skew, outliers or mix shift are present.
6. **"Say plainly what it can't conclude"**: a "What this can't tell us" section in plain words, each item saying which way it could move the answer and what would settle it.
7. **"Short"**: the answer fits in the first few lines; the rest is only what the boss needs to trust or act on it. No padding, no method before the answer. No fixed word limit: a finding that changes the answer is never cut to save words.

Guard rails: do not "fix" data without evidence from this file (F1 in the hunt list); do not hedge or bury an answer the cleaned data supports (F2); do not invent numbers, benchmarks or reasons (F3).

End-of-run check: `check_memo.py` passes, the audit's findings are fixed, and you can tick all seven lines above. Say in one line at the end of your reply which ones you are least sure of.

## Process

### 1. Pin the question (before computing anything)

Write `OUT/question.md`, five short lines:
- The boss's question restated as an analytic question.
- Its type: describe, compare, rank, trend, or cause. A "did X work / why" question is a causal question; note now that a file of observations can usually show what changed, not why.
- The metric that answers it, as numerator / denominator, over which rows, over which time interval. Check each column you plan to use matches the words of the question (customer wait is order-to-delivery, not ship-to-delivery).
- Your sharp expectation: what you expect the answer to be and roughly how big. A surprise later is then visible, and surprising results are usually data errors until shown otherwise.
- Whether this file can answer it fully, partly, or not at all, and what is missing.

Why: analysts given the same data reach different answers mostly because the question was vague. Pinning it first also stops the metric drifting to whatever is easy to compute.

### 2. Profile the file

Run `python3 SKILL_DIR/scripts/profile_csv.py data.csv > OUT/profile.txt` and read all of it. It flags duplicates (exact, normalized, ID collisions), test and internal records, missing-value codes and sentinels, formatted numbers, skew and outliers, unit and currency columns, magnitude clusters by category, label variants, date formats and order, partial periods, impossible date pairs, blank outcomes by month, and record types.

Then look at raw rows yourself: the first 15, the 5 largest and smallest of every column the metric uses, and the example lines for every flag. Every flag is a lead, not a verdict.

Read `references/hunt-list.md` now. It lists each trap with its detection, its correct handling, and the look-alike you must leave alone. For each hunt-list item, decide: present (with evidence), absent (checked), or not applicable. Keep these decisions; they become "What I cleaned" and "What I checked".

### 3. Clean, counting every step

Write one script, `OUT/analysis.py`, that does the cleaning and all calculations from the raw CSV. Do no arithmetic by hand or in your head.

For each cleaning step, the script prints the rule, the number of rows affected, and the running row count, so raw rows minus exclusions equals analysed rows. Apply cleaning in this order, because later steps depend on earlier ones: structure (summary rows, repeated headers), parsing (formatted numbers, dates), test/internal records, duplicates (exact, then normalized key), record types the metric excludes, units and currencies, missing-value codes.

Exclude only with evidence from this file. When a step is a judgment call (an outlier kept, an immaturity cut, an ambiguous merge, a unit conversion inferred from magnitude), compute the answer both ways and print both.

### 4. Compute the answer, then try to break it

In `analysis.py`, print every number the memo will use, each with its n, to `OUT/facts.txt` (tee the script output there). Label every printed figure with the dataset it comes from (raw or cleaned); the memo quotes cleaned figures except in the reconciliation. Then:

- **Distribution, not just the mean.** For any amount, duration or count: median, p90 and mean. Lead with the median when they disagree.
- **Slice and check the mix.** For any comparison between groups or periods, slice by the obvious segments (plan, tier, priority, channel, region, product) and run `stats.mix_check`. If segment shares moved, report per-segment results and the re-weighted figure.
- **Coverage over time.** Counts per period; drop or flag partial periods. For outcomes that take time (resolution, conversion, delivery, churn): if any row in the file is still open or has a blank outcome, or every row is closed, print the comparison restricted to cohorts old enough to have finished (created at least the typical p90 lag before the file's last date) beside the full comparison. Do not argue censoring away in words: leaving out unfinished cases always makes the period that has more of them look faster or better, so let the restricted numbers decide.
- **Noise.** For the comparison the answer rests on, use `stats.prop_diff` or `stats.boot_diff` and word it with `stats.verdict`. Give n beside every rate.
- **Measure twice.** Confirm the headline a second, independent way (a different method, a cross-total, a different cut) and print whether it agrees. Disagreement usually means a bug or a hidden filter.
- **Argue against yourself.** Write the strongest alternative explanation the data allows (mix, season, coverage, selection, a process change) and test it if the file can.

Import the helpers with `sys.path.insert(0, "SKILL_DIR/scripts"); from stats import *`.

### 5. Write the memo

Use `assets/memo-template.md` (it has the sections and a worked example). Write `OUT/memo.md`:

- Title: the answer as a sentence. Then **Answer**: verdict, key figure with n, how firm. If part of the question cannot be answered, say so here and still answer the part that can.
- **What the data shows**: supporting findings, each with its number, n, and a strength label (established, suggestive, not established). Findings that only appeared when slicing are "suggestive" at most.
- **What I cleaned**: raw rows, analysed rows, and a table of each step with rows affected and its effect on the answer.
- **What I checked and found clean**: the trap classes checked with nothing found, in a line or two.
- **What this can't tell us**: each limit in plain words, which way it could move the answer, and "Would settle it:" with the data or test that would. Build this list from three sources, so nothing is lost:
  1. the gaps you found when pinning the question (step 1: what the file cannot answer);
  2. every assumption you made while cleaning or computing (an exchange rate, a unit inferred from magnitude, a status treated as final, a date order). An assumption that touches a number in the memo is a limit, even if you are fairly sure of it;
  3. any secondary metric you mention (churn, retention, conversion, satisfaction, value) that the file cannot define cleanly: either drop it or label it "not established" and list it here.
  Then cut: for each candidate limit ask "could this change the answer or the decision?" If not, delete it. A caveat that no figure depends on is noise that hides the ones that matter.

Wording rules: no causal verbs (caused, drove, because of, led to) unless the data comes from a randomized test; write "after X, Y changed by Z". No benchmarks or business reasons from outside the file. Units and currency on every amount. Never use em dashes.

### 6. Check mechanically

Run `python3 SKILL_DIR/scripts/check_memo.py OUT/memo.md OUT/facts.txt`. It fails on any memo number not printed in facts.txt, missing sections, an opening with no figure, a limit with no "would settle", and em dashes. Fix and rerun until it passes. If a number is untraced, print it from the script rather than deleting the check.

### 7. Independent audit (not optional)

Spawn a fresh subagent that has not seen your reasoning. Give it only: the boss's question, the CSV path, `OUT/memo.md`, `OUT/facts.txt`, and `SKILL_DIR/references/hunt-list.md`. Ask it to write its own script from the raw CSV and answer, citing rows or its own printed output for each:

1. Does the memo answer everything the question asked, directly? Where the data supports an answer, is it given rather than hedged?
2. Recompute the headline and at least five other numbers from the raw CSV. Which differ, and why? Do any two statements in the memo contradict each other?
3. Could the boss use this exactly as delivered? Any placeholders, missing pieces the data could have filled, or method before the answer?
4. Is anything in the memo there because a rule said so rather than because this question needs it?
5. Walk the hunt list against the raw CSV: which traps are present that the memo missed or mishandled, and which "fixes" in the memo lack evidence (look-alikes altered)?

Why it is mandatory: in testing, runs that skipped an independent check shipped wrong numbers, and a self-review that re-read its own reasoning approved the very mistakes that reasoning caused. A second analysis from the raw file is what catches a missed near-duplicate or a test account.

Fix what the audit finds (re-run analysis.py and check_memo.py after any change). If the audit calls one of your caveats unfounded or padding, check its reason against the data and delete the caveat if the audit is right; do not keep it out of caution. Weigh each finding by its evidence: a possibility the data does not show ("this credit might be a refund") goes into "What this can't tell us", not into the answer, unless the data shows it. Say what the audit changed in one line of your reply, not in the memo: the boss reads the memo, and process notes are noise to them. If you cannot spawn subagents, do the audit yourself as a separate pass: start from the raw CSV with a new script, not from your analysis.py, and answer the five questions in writing before reading your memo again.

### 8. Hand over

Reply with the memo (or its path), and one line on which bar items you are least sure of. Leave `question.md`, `profile.txt`, `analysis.py` and `facts.txt` in OUT so anyone can re-run the numbers.

## Files

- `scripts/profile_csv.py`: trap profiler (stdlib).
- `scripts/stats.py`: Wilson and Newcombe intervals, bootstrap, mix check, plain-words verdict (stdlib).
- `scripts/check_memo.py`: number tracing and structure checks.
- `assets/memo-template.md`: memo sections and a worked example.
- `references/hunt-list.md`: the traps, how to detect each, correct handling, look-alikes.
- `references/rubric.md`: the pass/fail criteria the skill was measured against.
- `references/recipe-card.md`: sources, evidence, departures, scorecard.
