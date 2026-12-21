---
name: release-notes
description: Write customer-facing release notes from the merged pull requests of a release, matching the style of the previous release notes. Use when the user gives merged PRs (titles, descriptions, labels, linked issues, a gh/GitHub/GitLab export or pasted list) and asks for release notes, a changelog entry, "what's new", or an upgrade guide for customers. Filters out internal and reverted or unshipped work, puts breaking changes and required actions at the top, and lists separately anything it was not sure belonged.
---

# Release notes from merged PRs

Adapted from the published release-notes process of the Kubernetes SIG Release Release Notes team (contributor guide, release-notes team handbook, editing flow, release notes template), with one technique from Keep a Changelog. Provenance and measurements: `references/recipe-card.md`.

**Outcome:** customers learn, accurately, what changed for them and what they must do, and nobody is blindsided by a breaking change. When a rule below works against that outcome, the outcome wins.

**Inputs:** the merged PRs for the release (titles, descriptions, labels, comments, linked issues, merge dates) and the previous release notes. Use whatever header the user gives (version, release cut date, branch).

**Output:** `deliverable.md` = the customer notes in the house style, then a line `---`, then `## For the release manager (not for publication)` with the items you were not sure about and any deliberate departure from the house style.

## Run folder

Work in `release-notes-<version>/` in the current directory unless the user names another place. Save the user's input as `input.md` there first. Every step below writes a named file; the last step refuses to pass if one is missing. In testing, runs skipped written-only steps under pressure, so the files are the proof the step happened.

## Process

### 1. Profile the house style -> `01-style.md`

The Kubernetes team copy-edits the final notes against a style guide; here the previous notes are the style guide, and you profile them before writing so the draft is born in that shape. Write down, from the previous notes only:

- **Sections:** every heading, in order, with its exact name.
- **Breaking placement:** the heading the house uses for breaking changes or upgrade steps (and any softer tier such as "Heads up"), and where it sits.
- **Tone:** greeting/intro and sign-off if any, person ("you" or "users"), tense, how chatty.
- **Length:** roughly how many words per note and in total.
- **Conventions:** PR numbers, credits, links (such as a "full diff" or compare link), dates, version header, platform/edition grouping, bold or labels.
- **Standing notices:** lines the house repeats every release (a deprecation countdown, a support window). Carry each one forward if the input does not show it ended, updating any count.
- **Empty sections:** does the house keep a section when it has nothing (a "None" line), or drop it?

Rules for using it: use only the house's sections, in the house's order, with the house's names. Add no section the previous notes do not have, with one exception: if a breaking/action section is needed and the house has none at the top, add one at the very top (the order's "where they can't miss it" beats house style) and record that in the release manager section. Treat empty sections the way the house does; if the house shows no habit, leave them out (Keep a Changelog dropped empty sections as clutter). Keep fixed elements such as a compare link when you can fill them by mechanically swapping version numbers into the house's own pattern; when you cannot, leave the element out and say so in the release manager section, never invent a URL. No "Known issues" unless the input reports one; no intro or highlights unless the house has them.

### 2. Ledger: one row per PR -> `02-ledger.md`

Kubernetes collects every PR merged in the release range and gives each one a decision: a user-facing note, or NONE. Do the same in a table, one row per PR, nothing skipped, with these columns:

`| PR | Title | Shipped | User-facing | Impact | Affects | Decision | Note or reason | Evidence |`

- Shipped: YES / NO / PARTIAL / UNCLEAR. User-facing: YES / NO / UNCLEAR. Impact: ACTION / HEADS-UP / NONE. Affects: who (all, a plan, edition, platform, API version, config). Decision: INCLUDE / EXCLUDE / UNSURE.
- Note or reason: for every INCLUDEd ACTION or HEADS-UP row, include `Action: <what the customer does>` (or `Action: none` and why). Deprecations count: the action is the replacement and the deadline. Working this out in the ledger is what keeps the action from going vague in the notes.
- Evidence: a short quote or pointer to the PR text (body, label, comment, issue, merge date) that settles the row. A row you cannot evidence is UNSURE, not a guess. A close call either way (you excluded something a customer might notice, or included something on inference) is also UNSURE.

Read every PR in full, including comments and linked issues; titles mislead. Then walk the three hunt passes below against the whole list. Decide the net effect of the range, not PR by PR: a later PR can undo, narrow, or switch on an earlier one.

#### Pass A: did it really ship? (added to the Kubernetes process, which relies on authors)

| Look for | Correct handling |
|---|---|
| Reverts by any name: "Revert", "Restore previous...", "Roll back", "Back out", "Turn off/disable X for all", a config PR that sets a flag false | Reverted within this release: EXCLUDE both PRs and do not mention the feature. Revert of something that shipped in the previous release: INCLUDE, it is a change customers will notice |
| Re-land in a changed form; partial revert | Describe only the final form / the part that remains |
| Merge date after the release cut, or merged to a branch that is not the release | NO, not in this release. UNSURE only when the cut date is missing or the date is borderline |
| Flag default off, staff/internal only, "planned to turn on later", "a follow-up will expose this", code not reachable by customers | NO. Exception only when the input states customers can turn it on themselves (a documented opt-in or beta toggle): INCLUDE as opt-in with how to enable. If you are inferring that customers can reach the flag (say, a settings page exists) rather than reading it, mark UNSURE and leave it out |
| A PR that flips a flag on, or widens a rollout to everyone | The feature ships now; write the feature note from the PRs that built it |
| Partial rollout (percentage, some regions, some plans) | INCLUDE scoped exactly as stated, or UNSURE if it is unclear whether customers have it at release time |
| A description superseded by a later comment or PR ("update: we changed the approach") | The last word wins |
| A fix for something new in this release | Not a customer "fix": fold into the feature note or drop (Kubernetes: fixes for unreleased bugs get no note) |
| A fix already announced in the previous notes, including their patch releases (forward-port, backport, cherry-pick) | EXCLUDE: already announced |

#### Pass B: does a customer see it?

User-facing (Kubernetes list): API, CLI, UI, configuration or behavior changes; output or error format; noticeable speed or availability; new or dropped platform or runtime; deprecations; fixes of bugs customers had; security fixes; dependency changes customers depend on. Not user-facing: tests, CI and build, internal tooling, refactors with no behavior change, dev dependencies, docs-site infrastructure, typo fixes in internal docs.

Read the body of every `chore`, `deps`, `perf`, `refactor`, `cleanup` and unlabeled PR. Hidden behavior changes live there: changed defaults, removed or renamed fields, tightened validation, new minimum OS/runtime/TLS/browser version, changed error codes, changed limits or rate limits, rounding or timezone changes, new permissions. A dependency bump matters to customers only if it fixes a vulnerability they are exposed to, changes a minimum version, or changes behavior they see.

#### Pass C: can it break them? (Kubernetes "action required" -> Urgent Upgrade Notes at the top)

- **ACTION:** something stops working or behaves wrongly unless the customer acts: removal or rename without an alias, tightened validation, new minimum version, required migration or re-configuration, a deadline.
- **HEADS-UP:** behavior changes that could disrupt existing use (automations, integrations, saved workflows, results, bills) even though nothing has to be done: changed default, new permission prompt, changed ordering or results, a slow migration that runs on upgrade. Say how to keep the old behavior when the input says how. Not HEADS-UP: new features, cosmetic or layout changes, and deprecations that only warn; these go in their normal sections (a deprecation goes in the house's deprecation section, or the top section only if the house has no other place for it).
- **Do not over-alarm:** a `breaking` label on an internal-only API is not breaking for customers; an optional step is not "required"; a deprecation warning with no removal in this release is not ACTION. Alarm on everything and the real break gets lost.

### 3. Write the notes -> `03-draft.md`

One customer-visible change = one note, even when several PRs built it; group platform tags inside the note when the house groups by platform. Each note says, in the house's tense and voice (Kubernetes default: past tense):

- what changed **for the customer**, not what the code does. If you could have written the note from the title alone, rewrite it from the body and linked issue (Kubernetes: rephrase any note that "doesn't communicate the full purpose of the change");
- the exact name of what is affected: setting, endpoint, field, flag, command, screen; old -> new value for any changed default or limit;
- who is affected, when the input limits it (plan, edition, platform, version);
- for ACTION and HEADS-UP items, the action in concrete terms: what to change, from what to what, by when, how to check. Link docs only if the input gives the link.

**Evidence rule:** every sentence must trace to the input. No invented benefits, numbers, option names, workarounds, doc links, scope claims ("already fixed in cloud"), or reassurance the PRs do not state. "No action needed" and "no code changes required" are claims too: write them only when the input says so. If customers need a detail the input lacks, write the note without it and put the question in the release manager section.

An action is concrete when a customer can do it without asking a follow-up question: the setting or call to change, from what to what, by when, and how to check. "Review your configuration" or "update your integration" is not an action.

Keep out of customer text: internal ticket or issue ids, people, Slack, codenames, internal service names, and PR numbers unless the house shows them.

Security fixes: every shipped security fix gets a customer line, even when a PR says "do not publish details": that instruction limits the detail, not the existence of the note (raise the disclosure level in the release manager section if unsure). Name the affected area at the level a customer needs to decide, the impact class (for example "could expose documents to another account"), who should upgrade or what to rotate, and the CVE id if one is given. Never the mechanism: not which header, parameter, redirect or id-guessing path made it possible. Write "Fixed an issue that could show attendee names on a shared calendar to signed-out visitors", not "Fixed a cache-key bug where /share responses were cached without the session cookie".

### 4. Arrange in the house style

ACTION and HEADS-UP items go first, in the house's breaking/upgrade section (or its softer tier for HEADS-UP if it has one). The rest follow in the house's sections and order. Major themes, known issues and dependency sections only where the house has them and the input supports them (Kubernetes: themes, known issues, dependencies, each validated by hand).

### 5. Review every note, one at a time

The Kubernetes editing flow reviews each note individually. For each: does it state the full customer-facing purpose? does it affect any customer at all? is it grammatical and in house voice? is jargon explained? Then read the whole document once as a customer: is anything that could break you missable?

### 6. Release manager section

The Kubernetes team confirms major items with the owning SIG leads before release. You cannot, so list for the release manager every real doubt: every UNSURE ledger row, and in particular shipped status unclear, rollout not at 100%, empty or contradictory description, customer impact plausible but unstated, scope unclear, how much to say about a security fix, wording customers see that changed (messages, error text, emails), legal, licensing, privacy or data-collection changes, two sources in the input that disagree (description vs comment, PR vs issue, two PRs), a change stated for one install method, package or platform with the others left unsaid, dates, thresholds or limits you had to interpret, a removal or break in a release whose version number promises compatibility (a minor or patch release), maturity labels (beta, GA) you had to infer, a house header value (such as the release date) the input does not give, and a detail the notes need that the input lacks. One line each: PR, the question, what you did by default. Then list any deliberate departure from the house style and why. Only real doubts; this list is not a place to pad.

Write `deliverable.md`.

### 7. Independent audit -> `05-audit.md` (not optional)

In testing, audits were the largest single difference between good and bad runs; a run that skips them ships its own blind spots. Start a fresh subagent that has not seen your ledger or reasoning. Give it: the user's request, `input.md`, `deliverable.md`, and Passes A-C above as its hunt list. It answers, citing the input for each:

1. Does the deliverable answer everything the request asked, directly?
2. Is every claim, name, value, scope and date supported by the input? Is anything described as shipped that was reverted, gated, merged after the cut, or already announced?
3. Could the release manager publish the customer part exactly as is? Placeholders, internal references, missing actions?
4. Is anything there because a rule said so rather than because this release calls for it (an added section, an alarm that is not a break)?
5. Walking Passes A-C against the input: what customer-visible change, break, or doubt did the deliverable miss?

It writes its answers numbered 1 to 5 with the evidence for each, and ends with `VERDICT: SHIP` or `VERDICT: FIX`. Save its report as `05-audit.md`, noting at the top who did the audit. Where the auditor objects to something these rules required, take whichever choice serves the outcome. Without subagents, answer the same questions in a separate pass that starts from the input, not from your draft.

### 8. Fix, check, gate

Fix what the audit found; write one line per change (or "no changes" and why) to `06-fixes.md`, and update the ledger to match. Then run, from this skill's folder:

```
python3 scripts/ledger_check.py <run>/input.md <run>/02-ledger.md <run>/deliverable.md --out <run>/07-ledger-check.txt
python3 scripts/step_gate.py <run> --spec scripts/gate.json
```

Resolve every FAIL. For each WARN, add the missing PR to the ledger or confirm it is not a PR of this release. Deliver only when the gate prints `SUMMARY: 0 FAIL`. Give the user the deliverable and the run folder path.

## The bar

- **Target:** a tenth of the defects of the plain Kubernetes-process version (1x: 4.5 defects per release on the rubric in `references/rubric.md`; target 0.45). See the recipe card for what was measured.
- **Guard rails:** the release manager must prefer this output; no more than 3x the tokens of the 1x; customer notes no longer than the house style implies.
- **Order checklist (must pass every run):**
  1. Written for customers: each note says what changed for them, not a reworded PR title.
  2. Follows the previous notes' structure, headings, tone, length and conventions.
  3. No internal-only work in the customer notes.
  4. Nothing reverted, gated, merged after the cut, or already announced is described as shipped.
  5. Every breaking change and changed default sits at the top, before ordinary changes.
  6. Every item that needs customer action says the concrete action.
  7. Every sentence traces to the input; no placeholders.
  8. A separate release manager section lists the real doubts.
- **End-of-run check:** `07-ledger-check.txt` ends `LEDGER: PASS`, the gate prints `SUMMARY: 0 FAIL`, and you have re-read the top section asking "could a customer miss a break?".
