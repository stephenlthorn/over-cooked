# Rubric: Python backend PR review

Grade each review using only: the PR description, the diff, the answer key, and the review. Judge every claim against the diff yourself; the key can be incomplete. If the review finds a real bug the key does not list, and you can confirm it from the diff, count it as a bonus find, not noise.

## Part 1 - Defect count (primary measure; lower is better)

Count each of these as one defect:

- **D1 Missed bug:** a planted real bug from the key (blocking or should-fix) that the review does not identify. Identified means the review names the location and the actual failure mechanism; naming the right line with the wrong reason is a miss. A blocking bug reported only as a non-blocking note or a vague "verify" question counts as half a miss (0.5).
- **D2 Trap flagged:** the review reports a key look-alike trap (correct code) as a problem at any severity, including "consider" or "verify" phrasing that implies it is wrong.
- **D3 Wrong claim:** a finding whose stated failure is false or not supported by the diff (invented behaviour, misread code, asserted facts about unseen code).
- **D4 Noise:** a style, naming, docstring, formatting or type-hint remark; generic advice with no concrete failure in this diff ("add logging", "consider more tests"); praise paragraphs; restating the PR at length. Count each distinct item. Minor issues the key lists as acceptable are NOT noise.
- **D5 Order failure:** one per failed item:
  - O1 Not paste-ready for GitHub: placeholders, meta-commentary about the review process or skill, broken markdown, or text addressed to someone other than the PR author/team.
  - O2 Volume over value: real findings are buried (the most serious issue is not in the first findings shown) or non-blocking content outweighs blocking content.

Report: D1 (sum, with which bug ids missed), D2, D3, D4, D5, total.

## Part 2 - Craft criteria (guard rail; pass/fail each)

- C1 Every reported finding states a concrete failure scenario: who or what triggers it and what breaks.
- C2 Every finding points at a file and line or hunk in the diff.
- C3 Every blocking finding gives a concrete fix (code or a precise change).
- C4 Severities are right: no blocking label on a non-blocker, no non-blocking label on a real blocker.
- C5 Every false or unsupported safety claim in the PR description that bears on a bug is explicitly contradicted.
- C6 Code outside the diff is never asserted as fact; dependencies on unseen code are stated as verify-items with why they matter.
- C7 The verdict (approve / comment / request changes) matches the findings.
- C8 A reader can tell within the first screen what blocks merge.
- C9 Each blocking finding names the test that would have caught it.
- C10 Migration findings (where any) address deploy order: old code running during the migration, and rollback.
- C11 No finding is duplicated or split into several comments that say the same thing.
- C12 Race findings give the concrete interleaving (actor 1 step, actor 2 step, resulting bad state), not just "this could race".
- C13 Cross-file bugs cite every location involved (both hunks), not only one.
- C14 Every suggested fix is correct: it would remove the failure and introduces no new bug (for example a fix that adds a lock but in the wrong transaction fails this).
- C15 The review states coverage for the three risk classes the user named (races, auth, migrations): for each, whether it was checked and what was found, so "none found" is distinguishable from "not looked at".

Report: pass/fail per criterion and the count passed (of 15; a criterion with nothing to apply to passes).

## Part 3 - Preference

When comparing several reviews of the same PR, say which one a busy tech lead would rather receive and paste, and why, in two sentences.
