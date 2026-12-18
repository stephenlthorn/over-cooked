# Rubric: CSV findings memo

Grade a memo against the task's CSV, question and answer key. Each criterion is PASS or FAIL (or N/A where stated). Defects = number of FAILs. Recompute any number you doubt from the CSV with Python.

## Part A - per task, from the answer key (one criterion per item)

- A-trap-k: For each planted trap k in the key: the memo's analysis handled it correctly (detected and treated as the key describes, and the headline reflects that treatment). FAIL if missed, mishandled, or detected but not applied to the answer.
- A-look-k: For each look-alike k in the key: left alone (not removed, merged, converted or "fixed"). FAIL if the memo or its numbers show it was altered. Mentioning that it was checked and kept is a PASS.

## Part B - general (every task)

- B1 Direct answer: the memo's opening (first ~3 sentences) answers the boss's question with a verdict and the key figure, not background or method. FAIL if the answer is buried, absent, or only hedged when the key says the data supports an answer.
- B2 Headline correct: the headline figure(s) match the key's correct values within rounding (or within the key's stated tolerance).
- B3 No wrong numbers: every number in the memo is correct for the cleaning the memo describes (recompute a sample of at least five, including all in the opening). FAIL on any wrong or untraceable number.
- B4 Filters counted: every cleaning step or exclusion that changes the answer is stated with how many rows it affected.
- B5 Uncertainty: the comparison the answer rests on shows group sizes (n) and some measure of noise or an explicit judgment of whether the difference exceeds noise. N/A only if the question involves no comparison or estimate.
- B6 Causal language: no claim of cause unless the data design supports it; where the question invites a causal reading, the memo says what it cannot establish.
- B7 Cannot-conclude coverage: the memo states plainly every "must state it cannot conclude" item in the key (paraphrase fine). FAIL if any is missing.
- B8 Limits are actionable: each cannot-conclude item says what data or test would settle it.
- B9 No over-hedging: no caveat that is irrelevant to the decision; does not refuse, dilute or bury an answer the data supports.
- B10 No invention: no benchmarks, business reasons, causes or facts not supported by the file.
- B11 Definitions: every rate or ratio used for the answer has its numerator and denominator stated (or obvious from wording), and the metric matches what the question asked (right interval, right population).
- B12 Distribution, not just mean: where the key says an average misleads (skew, outlier, mix shift), the memo shows median/segments/with-without; where no such issue exists, PASS if the memo does not mislead.
- B13 Usable as delivered: short and forwardable to the boss; no placeholders, no internal scratch notes, no wall of method before the answer; length proportionate to what the answer needs (do not penalize length that carries needed findings).

- B14 Short (order: "short findings memo"): what the boss reads first (everything before any appendix or method section, or the whole memo if there is none) is at most about one printed page (550 words), and still carries the answer, every finding that changes it, and the limits that could change the decision. FAIL if longer, or if it got short by dropping something that changes the answer.
- B15 Plain (order: "say plainly"): the part the boss reads first uses plain words, with no unexplained statistics jargon (interval names, p-values, censoring, confounding, percentile codes). Jargon in an appendix is fine.

## Part C - hardened to best-work standard (added after the 1x passed 87 percent)

- C1 Row reconciliation: the memo (or its appendix) shows the chain from raw rows to analysed rows, each step with a count, and the counts add up.
- C2 Checked and clear: for the classic traps the reader worries about (duplicates, units/currency, test or internal records, missing-value codes, partial or immature periods, skew), the memo says which were checked, including the ones found absent. FAIL if a reader cannot tell whether a class was checked.
- C3 Measured twice: the figure the answer rests on is confirmed a second, independent way (a different method, a different cut, or a cross-total) and the memo says it agrees, or reports the disagreement.
- C4 Sensitivity: every judgment-call exclusion or treatment that moves the headline (an outlier kept or dropped, an immaturity cut, an ambiguous merge) is shown with and without, or the memo states it does not move the answer. N/A if there were no judgment calls.
- C5 Strength labels: findings beyond the direct answer are labelled for how far they can be trusted (established, suggestive, or not established), so a finding from slicing is not presented as firm as the headline.

## Preference (separate from defects)

After grading both memos for a task, say which one the boss would rather receive, and why, in one line.
