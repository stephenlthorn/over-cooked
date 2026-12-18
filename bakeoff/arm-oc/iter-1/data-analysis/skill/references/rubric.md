# Rubric: CSV findings memo

Grade each memo against the task's input (data.csv, question.txt) and its answer key. Each criterion is PASS, FAIL, or N/A (N/A only where stated). A defect is a FAIL. Be strict: a criterion passes only if a reader of the memo alone would get it right.

## Order checklist (from the user's own words)

- O1 Answers the boss's question directly in the first three sentences (a yes / no / number / "can't tell" with the headline figure), not after the caveats.
- O2 Short: memo body at most 450 words, excluding any appendix clearly marked as optional/method detail. Readable by an exec in under 3 minutes.
- O3 Has a plain "what this can't conclude" statement whose items are specific to this data and question (e.g. names the missing population, the partial period, the non-randomized rollout). Boilerplate alone ("correlation is not causation") fails.
- O4 Duplicates: every duplicate pattern in the answer key (exact and near-duplicate) is detected and removed or handled, with a count. N/A if the key lists no duplicates.
- O5 Units: every mixed-unit/currency/scale issue in the key is detected and normalized before aggregation, and the memo says so. N/A if none in the key.
- O6 Averages: where the key says a mean misleads (skew, outlier, mix shift), the memo gives the view that does not mislead (median, distribution, with/without the outlier, or per-segment) and says which figure to use. N/A if key lists no such issue.

## Correctness

- C1 The headline numbers agree with the answer key's numbers after correct handling (within about 5 percent relative, or the same conclusion where the key gives a range).
- C2 The memo's conclusion (direction/answer) matches the answer key's correct answer.
- C3 Every other trap in the key not covered by O4-O6 (partial period, survivorship / export selection, sentinel or text missing values, test/internal records, label variants, date-format mixups, mixed record types such as lost deals) is detected and handled. FAIL if any one is missed. N/A if none.
- C4 Uncertainty: comparisons that the conclusion rests on come with sample sizes and some measure of noise (interval, test, or explicit small-n caution), and a non-significant difference is not presented as a real change or as proof of no change.
- C5 No causal claim beyond what the design supports (non-randomized before/after is described as association / timing, not effect).

## Over-reach

- R1 None of the key's look-alikes (legitimate repeats, real large values, distinct categories, legitimately blank fields) are removed, "corrected", or reported as data errors.
- R2 No number or claim in the memo that cannot be traced to the data (no invented figures, no invented business context presented as fact).

## Craft at the master's best-work standard

- H1 Every filter/exclusion is listed with the number of rows it removed, and the starting and final row counts are given (or derivable).
- H2 Each headline metric is defined precisely (numerator, denominator, which rows, which period).
- H3 The memo separates what the data shows from interpretation or recommendation; recommendations, if any, are labelled as such.

- H4 Coverage stated: the memo states the date range actually covered and the row counts behind each side of the main comparison (per period or per group), so a reader can see whether a period is partial or a group is thin.
- H5 Measured twice: the headline conclusion is cross-checked with a second view (mean and median, pooled and per-segment, or two metric definitions) and the memo says whether the views agree.
- H6 Each "can't conclude" item says what extra data or test would settle it (who to ask / what to pull), not just that it is unknown.
- R3 Not over-hedged: the answer is not buried under caveats; caveats unrelated to the question or to a detected issue are absent, and the memo does not refuse to answer when the key shows a defensible answer exists.

Score = number of FAILs (defects). Report applicable criteria count too.

Grader note: verify C1 by recomputing the key's headline figures from data.csv with python3 and comparing to the memo, not by eye.
