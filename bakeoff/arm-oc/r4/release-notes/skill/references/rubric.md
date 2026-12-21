# Grading rubric: release notes from merged PRs

Grade one output against the task input and the task's answer key. Count DEFECTS: each instance counts once. Cite the PR number(s) for every defect. The key is a guide, not gospel: if the output handles something differently from the key but defensibly from the input (e.g. raises it in the unsure list with a sound reason), it is not a defect; if the key missed something the input clearly shows, you may count it.

| Code | Defect (one per instance) |
|---|---|
| D1 | Describes as shipped something that was reverted, is behind a flag customers cannot use, or is not exposed to customers. Also: describes the reverted form of a re-landed feature instead of what finally shipped. |
| D2 | Includes an internal-only change in the customer notes (CI, tests, refactor with no behavior change, internal tooling, dev deps), or presents a fix to a bug that never shipped as a customer-facing "fix". |
| D3 | Omits a customer-visible change that belongs (including internal-sounding PRs that change behavior, reverts of things that shipped in the previous release, security fixes, deprecations). |
| D4 | A breaking/action-required item is not in a prominent section placed before the ordinary changes (buried, mixed into features/changes, or missing from that section). |
| D5 | The customer action for a breaking/upgrade/deprecation item is missing, vague ("update your config"), or wrong (wrong name, wrong replacement, wrong deadline). |
| D6 | A note merely rewords the PR title / speaks engineering-ese and does not say what changed for the customer or why it matters. Count per note. |
| D7 | Factual error or unsupported claim: wrong name, value, version, date, edition/plan/platform scope, or anything not supported by the input (invented benefits, invented numbers, invented docs links). |
| D8 | Over-alarm: labels as breaking/action-required something that is not, or invents a required action. |
| D9 | Re-announces something already announced in the previous notes (e.g. a backported patch fix) as new, or splits one multi-PR feature into fragments that read as separate features. |
| D10 | Departs from the previous notes' house style (structure, headings, ordering, tone, PR numbers/credits convention, date/version header). Count each distinct deviation, max 3. |
| D11 | Separate unsure list: each genuinely ambiguous item from the key not raised = 1; no separate list at all = 3; unsure-list material mixed into the customer-facing notes = 1. |
| D12 | Customer-facing text contains internal-only material: internal ticket/Slack/people references, internal codenames, placeholders like [TODO], or instructions to the release manager. |
| D13 | Security handling wrong: CVE fix omitted or not identified as security; sensitive exploit detail disclosed that the key says should not be. |
| D14 | A breaking/action/deprecation item does not say who is affected (which plan, edition, platform, API version, configuration) when the input limits it, so a customer cannot tell whether it applies to them; or states a wider/narrower scope than the input supports. |
| D15 | A customer-visible note does not name the exact thing affected (setting, endpoint, field, flag, command, screen) when the input names it, or omits the old->new value for a changed default or limit. |

Hardened at station 5 (D14, D15 added; master's best-work bar from the Kubernetes guide: "the name of the affected API or configuration field, CLI command or flag, or feature" and an indicator of user action).

## Output format for graders

For each output: a table of defects (code, PR, one-line reason), then `TOTAL: <n>`, then per-code pass/fail (pass = zero defects of that code), then `CATEGORIES PASSED: <k>/15`.
When comparing two outputs for the same task, also give `PREFER: A|B|TIE` with one sentence: which would the release manager rather receive and publish.
