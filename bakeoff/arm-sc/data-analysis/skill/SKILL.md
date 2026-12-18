---
name: csv-findings-memo
description: Analyze a CSV export (sales, support tickets, product usage, survey, finance, or any tabular data of a few hundred to a few thousand rows) to answer a specific business question, and write a short findings memo that is correct and says plainly what the data cannot conclude. Catches the usual traps before they become conclusions - duplicate rows, mixed units or currencies, partial periods, averages hiding skew or mix shifts (Simpson's paradox), missing values that are not random, and correlation read as causation. Use this whenever someone hands over a CSV/spreadsheet export with a question ("did X go up", "which region", "is feature Y working", "what does this data say", "write this up for my boss"), even if they do not say "analysis" or "memo".
---

# CSV findings memo

The person using this has been burned by confident wrong conclusions. The memo they need is short, but every number in it has to survive a skeptical boss, and anything the data cannot support has to be said out loud rather than left out. A memo that says "the data can't tell us that, here is what it can tell us" is a success. A memo with a crisp headline built on duplicated rows is a failure, however well written.

So the work is mostly done before writing: understand the question, find out what is wrong with the data, fix or fence it off, compute carefully, and check the answer a second way.

## Workflow

### 1. Pin down the question (2 minutes, before touching the data)

Write down, in your working notes:
- The question as asked, and the decision it feeds ("where to put a new rep" is a different question from "which region grew most").
- The metric that answers it, precisely: which column, which unit, sum vs average vs rate vs median, over what rows (closed deals only? customers only? resolved tickets only?), over what time window.
- What comparison is implied (before/after, A vs B, trend) and what would count as a real difference.

If the question is vague ("what does this data say?"), pick the two or three questions the data is plainly built to answer, and say in the memo that you chose them.

If the question asks for something the data cannot measure (a cause, a forecast, a column that does not exist), do not quietly answer an easier question instead. Answer what can be answered and label the gap.

### 2. Profile the file with the bundled script

```bash
python3 <skill-dir>/scripts/profile_csv.py data.csv            # auto-detects ID columns
python3 <skill-dir>/scripts/profile_csv.py data.csv --key order_id
```

It reads every cell as text, so nothing is silently converted. Every line marked `CHECK` needs a decision. Read the whole output. It covers: exact duplicates and where they concentrate, repeated IDs with different values, literal `NA` strings that pandas would turn into missing (e.g. region "NA" = North America), currency/unit columns and unit suffixes, numbers stored with symbols, skew and extreme values, negative values, sentinel codes, mixed or ambiguous date formats, partial first/last months, total/subtotal rows, groups whose values differ by roughly 60x/100x/1000x (a hidden unit change such as cents vs dollars), and whether missing values cluster in one category or in the most recent dates.

Then look at 15-20 raw rows yourself (`head`, plus a few random rows). The script finds patterns; eyeballing finds meaning (a "status" of `test`, a rep named `DO NOT USE`, a total row at the bottom).

If you load with pandas, use `pd.read_csv(path, dtype=str, keep_default_na=False, na_values=[""])` and convert columns explicitly. The defaults turn "NA", "None", and "null" into missing and can turn IDs like `0012` into numbers.

### 3. Decide how to handle each issue, and log the decision

Keep a running decision log (you will put a condensed version in the memo). For each issue: what you found, how many rows, what you did, and whether it changes the answer. Read `references/pitfalls.md` for the domain checklist (sales, support, usage, generic) - it lists the traps specific to each kind of export.

Default rules, with the reasoning:

- **Exact duplicate rows:** in exports these are almost always glitches (pagination overlap, joined twice). Drop them, and report how many and where they sat. If they concentrate in one group, say what the naive answer would have been, because that is the trap your reader would have fallen into.
- **Same ID, different values:** not a glitch you can drop blindly. Figure out the grain: line items of one order, a reopened ticket, a re-export with updated counters. Pick the row that represents the entity (usually the latest) or aggregate to the entity level. Say which.
- **Mixed units or currencies:** convert to one unit before any sum, mean, or comparison. If you need an exchange rate or conversion that is not in the data, use a clearly stated approximate rate, and test whether the conclusion changes across a plausible range. If it would, say the conclusion depends on the rate.
- **Partial periods:** never compare a partial month or quarter's total to a full one. Use per-day or per-month run rates, or compare only complete, equal-length windows. State the cut-off date.
- **Missing outcomes that are not random** (open tickets with no resolution time, recent signups with no 30-day retention yet): dropping them silently biases the result toward fast or short outcomes in the newest period. Either restrict to cohorts old enough to be complete, or show the result both ways.
- **Non-customer rows** (internal/test accounts, staff domains, test orders, refunds when the question is about bookings): exclude when the question is about customers, and report the count.
- **Extreme values:** do not delete a real value because it is big. Report the result with and without it when it changes the story. One deal is a real deal, but it is not a trend.

Profiler flags are prompts, not verdicts: skew and extreme values in a mixed-unit column often vanish after conversion, and a large gap between groups may be real. After cleaning, run `profile_csv.py` again on the cleaned file to confirm the CHECK lines you resolved are gone and nothing new appeared.

Write the cleaned data to a new CSV (keep the original untouched) with clean columns (e.g. `amount_usd`, `resolution_hours`, `period`). Note the row counts at each step: raw -> after dedupe -> after exclusions -> used in analysis. Those counts must reconcile.

### 4. Compute the answer, with the views that catch misleading averages

Do the arithmetic in code, never in your head. For each headline comparison:

- Report **n** for every group. A rate over 12 users is not the same claim as a rate over 1,200.
- Report the **median alongside the mean** for anything skewed (amounts, durations, session counts). If they tell different stories, the distribution is the story.
- **Break the comparison down by the obvious segment** (category, plan, region, channel, team). If the mix of segments differs between the groups being compared, the overall number can move even when nothing changed inside any segment - or move in the opposite direction (Simpson's paradox).
- **Put an uncertainty range on differences** between two groups, especially with small n.

The bundled script does all four:

```bash
python3 <skill-dir>/scripts/group_compare.py clean.csv --metric resolution_hours --group period --segment category
python3 <skill-dir>/scripts/group_compare.py clean.csv --metric retained --group used_export --segment plan --stat mean
python3 <skill-dir>/scripts/group_compare.py clean.csv --metric amount_usd --group region --stat sum
```

It flags when a few rows drive a total, when the bootstrap range includes zero, and when the within-segment differences disagree with the overall one. Name group values so they sort in the order you want (e.g. `1_before`, `2_after`); the second group is compared against the first.

### 5. Check the answer before believing it

- **Recompute the headline number a second, independent way** in a separate few-line script (e.g. a plain loop with the csv module if the first pass used pandas, or sum of parts vs total). Totals must reconcile with row counts. This catches filter and join mistakes that rereading your own code will not.
- **Ask what else changed.** Before/after comparisons pick up everything else that changed in the same window (seasonality, a pricing change, a different customer mix). Group-vs-group comparisons pick up how the groups differ in the first place (power users adopt features and also retain).
- **Ask whether the answer survives the decisions.** If dropping one outlier, choosing a different exchange rate, or including/excluding the partial month flips the conclusion, the honest conclusion is "it depends on X", not the version you like.
- **Check that the answer still addresses the question as asked.**

### 6. Write the memo

Save it as a markdown file (e.g. `findings_memo.md`) next to the cleaned data unless told otherwise. Aim for something a busy manager reads in two minutes: 300-500 words plus at most one small table. Test runs of this skill tended to drift to 700+ words by narrating every check; the reader needs the answer, the limits, and the issues that changed the answer. Everything else goes in the notes file. Plain language, specific numbers, no jargon without a one-line gloss ("median: the middle value, so one huge deal can't move it").

Use this structure:

```markdown
# [The answer in 12 words or fewer] - e.g. "Churn rose in March, but only on monthly plans"

**Bottom line:** 2-3 sentences that answer the question directly, with the key number and how confident you are. If the answer is "the data can't tell us", say that here and say what it can tell us.

## What the data shows
- 3-5 bullets, each a finding with its number, the comparison, and n.
- A small table if it is the clearest way to show the comparison.

## What this data can't tell us
- Each limit stated plainly with why: causation from observational data, small samples, missing fields, partial periods, assumptions (exchange rate) that the conclusion depends on.
- Where it matters, say what would answer it (an A/B test, two more weeks of data, a field the export lacks).

## Data issues found and how they were handled
- One line each: issue, rows affected, what was done, and whether it changed the answer. Lead with the ones that would have changed the conclusion. Issues that changed nothing can share one line at the end.
- Row counts: raw -> deduped -> excluded -> analyzed.

## Method (one short paragraph)
Metric definitions, time windows, conversions, and the files produced.
```

Writing rules:
- Every number in the memo comes from code you ran, rounded sensibly (no "43.2817%"). Do not introduce a number in prose that you did not compute.
- Say "associated with" for observational comparisons; only say "caused", "drove", or "because of" when the design supports it (a randomized test). This matters most for feature-adoption and before/after questions, which are exactly the ones bosses want causal answers to.
- If the naive reading of the data gives a different answer from the careful one, say so in one sentence ("A straight average shows West up 40%; that is 12 duplicated orders and one bulk purchase"). This is what protects the reader from the conclusion they would otherwise have reached on their own.
- Confidence words should match the evidence: "clearly" for large gaps with ranges far from zero, "probably" or "suggests" for modest gaps, "can't tell" when the range includes zero.
- Close the loop on the decision behind the question. If the boss is setting a threshold, staffing a region, or deciding a rollout, say what the findings imply for that decision and what they do not, using numbers the data does support (e.g. "about 60% of orders fall under $100") rather than stopping at "the data can't pick the number".
- Keep the memo short. Detail belongs in the cleaned CSV and the decision log, not in the memo.

## Deliverables

1. `findings_memo.md` - the memo.
2. The cleaned CSV, so the numbers can be reproduced.
3. Optionally a short `analysis_notes.md` with the full decision log and the commands run, when there were many decisions.

## Reference files

- `references/pitfalls.md` - domain checklists (sales, support tickets, product usage, generic). Read the section for the export type before step 3.
- `scripts/profile_csv.py` - data-quality profile, stdlib only.
- `scripts/group_compare.py` - group comparison with n, mean/median, segment mix check, and bootstrap range, stdlib only.
