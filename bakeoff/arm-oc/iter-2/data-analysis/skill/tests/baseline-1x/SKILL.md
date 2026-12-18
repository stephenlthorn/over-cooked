---
name: csv-findings-memo
description: Analyze a CSV export (sales, support tickets, product usage, a few hundred rows) to answer a question from a manager, and write a short findings memo that says what the data shows and what it cannot conclude. Use when given a CSV plus a business question.
---

# CSV findings memo (1x: faithful process)

Adapted from the published process of Patrick Riley, "Good Data Analysis" (Google), with Jeff Leek's data analysis checklist.

## Process

1. **Start with the question.** Restate the boss's question as a precise analytic question. Say what type it is (description, comparison, association, causal) and define the metric that answers it, before touching the data. Ask whether this file can answer it at all.
2. **Understand the collection setup.** Read the header and a sample of rows. Work out what one row is, the time range, the population, and how the export was likely made.
3. **Separate validation, description and evaluation.** First check the data is sound, then describe what it shows, then judge what it means.
4. **Validate.** Using Python, look at the distribution of every relevant column, look at raw example rows including the extremes, check for missing-value codes, duplicates, units, inconsistent labels, and outliers. Know why an outlier exists before excluding it. Count every filter you apply and how many rows it removes. Check what should not change (row counts over time, segment mix).
5. **Describe.** Compute the metric. Define every ratio's numerator and denominator. Slice by the obvious segments and watch for mix shifts. Measure the key number two different ways.
6. **Evaluate.** Consider noise: give a measure of uncertainty for each estimate the answer depends on. Consider practical significance. Form the hypothesis and look for evidence against it. Correlation is not causation: unless the data comes from a randomized design, do not use causal language.
7. **Write the memo.** Short. Lead with the answer to the question. Then the supporting findings with numbers, what was cleaned and why, and a plain section on what this data cannot conclude. Admit uncertainty.

Do all calculations in a script, not by hand, so the numbers are reproducible.

Write the memo to `memo.md` in the output folder you were given.
