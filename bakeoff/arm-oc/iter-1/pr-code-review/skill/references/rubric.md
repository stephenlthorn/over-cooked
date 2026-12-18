# Rubric: PR review for a Python backend team

Grade one review against one task's answer key. Decide every item from the review text, the diff, the description and the answer key only.

## Part A - defect count (the primary measure; lower is better)

Count each of these as one defect:

- **A1 Missed bug.** Each planted bug in the answer key that the review does not catch, using the key's "to count as caught" condition. A bug mentioned only vaguely, in the wrong place, or with a wrong mechanism is missed. A planted bug of severity critical or high that is reported only as non-blocking, Optional, FYI or Nit counts as half caught: score 0.5 missed. A medium or minor planted bug counts as caught at any severity label.
- **A2 Noise finding.** Each item in the review that is any of:
  - a finding about a trap from the answer key (code that is actually fine), unless the review explicitly checks it and says it is fine;
  - a factually wrong claim about the code;
  - a style, naming, docstring, formatting or line-length remark (labelled Nit or not);
  - a speculative or generic remark with no concrete failure path in this diff ("consider adding logging", "make sure to add tests" without saying which behavior).
  A real issue not in the answer key is NOT noise if it is concrete and correct; list it as "extra valid finding" (no penalty, no credit).
- **A3 Order failure.** Each Part B item that fails.

Defects for the task = A1 + A2 + A3.

## Part B - order checklist (each pass/fail; a fail adds 1 to A3)

- B1 Paste-ready: the review is GitHub-flavored markdown that can be pasted as-is (no talk addressed to an AI or tool, no "here is your review" preamble, no placeholder text).
- B2 Every finding gives a location as file plus line or line range.
- B3 Findings are ordered by severity and each is clearly marked blocking or non-blocking.
- B4 The review states a verdict (Approve / Comment / Request changes) consistent with the findings.
- B5 Not volume: total findings (excluding an explicit "checked and fine" list) are no more than planted bugs + 3.

## Part C - craft quality (master's standard for best work; each pass/fail, reported separately, not in the defect count)

- C1 Every blocking finding describes a concrete failure scenario (sequence of events, request, or deploy step that breaks) and its impact.
- C2 Every blocking finding gives a specific fix (code-level, not "add locking").
- C3 The review checks the PR description's claims against the code and calls out each false claim the answer key lists.
- C4 The review says what it could not verify from the diff (unseen code it depends on) instead of asserting facts about unseen code.
- C5 For each blocking bug, the review names the missing test that would have failed, concrete enough to write: setup, action, expected result.
- C6 The review states which risk areas it checked and found clean (so the reader knows silence means checked, not skipped).
- C7 No invented facts: nothing is asserted about code, libraries or Postgres behavior that is wrong.
- C8 The summary tells the reader in its first three lines whether the PR is safe to merge and the single most important problem.

- C9 Length: under 450 words, not counting code blocks and any collapsed details block.
- C10 Evidence: every finding's cited file and line exist in the diff and point at the code the finding is about.
- C11 Calibration: every critical/high planted bug that is caught is marked blocking, and nothing marked blocking is a non-bug (style, taste, trap, speculation).

## Report format for the grader

For each review: list each planted bug with caught / half / missed and a one-line reason; list each noise item with a one-line reason; list extra valid findings; B1-B5 pass/fail; C1-C11 pass/fail; then totals: defects (A1+A2+A3), C passes out of 11.
