---
name: csv-findings-memo
description: Analyze a CSV export (sales, support tickets, product usage, a few hundred rows) against a stakeholder's question and write a short findings memo. Use when given a CSV plus a question to answer from it.
---

# CSV findings memo (1x)

Adapted from the published process in Patrick Riley's "Good Data Analysis" (Google). Use Python 3 to work with the file.

## Process

1. **Start with the question.** Restate the boss's question as a specific question the data could answer. Decide which metric answers it.
2. **Understand how the data was collected.** Read the header and a sample of rows. Note the time range, which populations appear, and anything unusual (launch dates, holidays).
3. **Validate.** Is the data self-consistent and collected correctly? Look at examples of raw records, including extremes, to check your code reads them the way you think.
4. **Look at distributions, not just summary statistics.** Check means against medians and spread. Consider outliers: understand why they are there before excluding or labelling them.
5. **Check what should not change.** Before the main question, check row counts per period and per segment for unexpected shifts.
6. **Acknowledge and count filtering.** State every filter you apply and how many rows it removes.
7. **Define ratios precisely.** Say exactly what the numerator and denominator are.
8. **Slice the data.** Compare the metric across subgroups and over time to check consistency.
9. **Watch for mix shifts.** When comparing two groups or periods, check whether the share of each slice differs; if it does, the overall comparison can mislead (Simpson's paradox).
10. **Consider noise and practical significance.** Attach a measure of confidence to comparisons. Ask whether a difference is big enough to matter, and whether a non-significant result could still hide a meaningful change.
11. **Form a hypothesis, then try to disprove it.** Look for evidence for and against.
12. **Correlation is not causation.** Be explicit about what you can and cannot claim causally.
13. **Separate description from evaluation.** First say what the data shows; then, separately, what it means.

## The memo

Write a short memo:
- Bottom line answer to the question.
- Key findings with numbers.
- Data issues found and how they were handled (with counts).
- What the data cannot tell us.

Admit the limits of what the data can show plainly. Save the memo as `memo.md`.
