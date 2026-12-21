# Recipe card: release-notes

Researched: 2026-12-21
Status: Measured

## The order

- Task: write customer-facing release notes from the merged pull requests of a release.
- Runs on: a release manager's list of merged PRs (titles, descriptions, labels, sometimes linked issues) plus the previous release notes for style.
- Order checklist: notes "our customers read"; previous notes "for style"; not "just reword the PR titles"; no "internal stuff customers don't care about"; don't "bury the breaking changes", put them "where they can't miss it"; nothing "reverted or never actually shipped", "accurate to what really shipped"; "tell customers what changed for them and what they have to do"; "tell me separately about anything you weren't sure belonged".
- No size word in the order, so the skill sets no length limit; length follows the house style.
- Primary axis: better (the pains the user names are all defects).
- Measure: defects per release against `rubric.md` (15 codes), averaged over two independent blind graders with an answer key. This is an inferred measure; no human was there to confirm it.
- Test tasks: 8 fictional releases written by separate agents from the order alone, before the design. t1-t5 first, then t6-t8 asked for as harder once the 1x had sailed through t1-t4's explicit reverts. Working set: t1, t2, t3, t4, t6, t7. Held back: t5, t8.

## The chef

**The expert being imitated:** the Kubernetes SIG Release Release Notes team process.

**Verdict, as strongly as the evidence allows:** the most fully documented public release-notes process of a major software project, and one whose conventions have been taken up by other projects. The field measures nothing (there is no benchmark for release-note quality), so the pick rests on peer adoption and documented process, not on measured results.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | No measured results exist for anyone in this field. K8s ships curated notes for every release; 1.19 had 388 entries | github.com/kubernetes/sig-release (release-team/role-handbooks/docs/editing-flow.md) | single-source (scale only, not quality) |
| Peer verdict | Other projects copy its conventions: the `release-note` PR block, "Urgent Upgrade Notes", "Action required" | github.com/kubernetes-sigs/kubespray (.github/PULL_REQUEST_TEMPLATE.md); newreleases.io/project/github/kubernetes-sigs/kubespray/release/v2.29.0 | verified (two sources, same project family) |
| Transfer | cri-o generates its release notes with the K8s release-notes library (scripts/release-notes/release_notes.go imports k8s.io/release); kubespray uses the same note conventions | github.com/cri-o/cri-o (gh code search); kubespray as above | verified |
| Documented process | Contributor guide, release-notes team handbook, editing flow, release notes template, tool README | kubernetes.dev/docs/guide/release-notes; github.com/kubernetes/sig-release/tree/master/release-team/deprecated/release-notes; .../role-handbooks/docs/relnotes-template.md; github.com/kubernetes/release/blob/master/cmd/release-notes/README.md | verified (primary sources read) |

**Counter-evidence found:** KEP-1733 (kubernetes.dev/resources/keps/1733) calls the process "fraught with inefficiencies" and says the markdown changelogs include changes end users may not need. That is real, and it is the user's "internal stuff" pain, so it fed the hunt list. An old K8s design proposal reportedly says summaries were written by people who knew little about the change (search snippet only, not obtained). A blogger says K8s release posts "blur together" (opinion). There is an audience mismatch: K8s writes for cluster operators, the user for customers. The K8s guide's rule that users "rarely know the PR's technical details" carries over. K8s relies on PR authors to declare user impact; an agent has no author to ask, which leaves a gap that is filled below. Searches run: "Kubernetes release notes criticism too long hard to read", a fetch of KEP-1733, and a search for krel/release-notes transfer.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Keep a Changelog | codified format | Principles and categories only; no process for deciding what shipped. It lends one technique (lever 9) |
| Stripe API changelog | team | Admired output (a Breaking/Non-breaking flag per entry), but the process is not public; only the index was read |
| GitLab release posts | team handbook | Handbook not read in full (not obtained); aimed at marketing posts |
| Linear changelog | team | Praised only in vendor roundups; no documented process |
| Django release notes | project | Contributor guidance not obtained |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Collect every PR merged in the release range; re-run to catch late merges | completeness | sig-release handbook, editing flow | sourced |
| 2 | Decide user-facing note or NONE per PR (list of qualifying change types; NONE for tests, build infra, fixes of unreleased bugs) | keep notes to what users see | kubernetes.dev guide | sourced |
| 2a | A change to something never released is not user-facing | users never saw it | release-notes tool README example | sourced |
| 3 | Each note: kind, user action, exact affected API/field/flag/feature, docs link, past tense | lets a user see quickly whether it touches them | kubernetes.dev guide | sourced |
| 4 | "action required" items go to "Urgent Upgrade Notes (No, really, you MUST read this before you upgrade)" at the top | so breaking changes can't be missed | guide + relnotes template | sourced |
| 5 | Group by kind | easier to scan | relnotes template | sourced |
| 6 | Review every note one by one: rephrase if it doesn't convey the full purpose, has no user impact, or is ungrammatical; read the PR for end-user effect; explain jargon | contributor notes are uneven | guide + handbook | sourced |
| 7 | Major themes, known issues, dependencies (validated by hand) | the headline story, what still breaks; automation errs | handbook + template | sourced |
| 8 | Confirm major items with the owning SIG leads before release | accuracy | handbook | sourced |
| 9 | Final copy edit to the style guide | one voice | handbook | sourced |

## The failure catalogue

| Mistake or over-reach | How it shows up | How the master catches it | Source | Tag |
|-----------------------|-----------------|---------------------------|--------|-----|
| Note doesn't convey the full purpose | a reworded title | rephrase from the PR | guide | sourced |
| Note with no user impact | refactor or CI notes | NONE | guide | sourced |
| Fix for an unreleased bug presented as a fix | "Fixed crash in new X" | NONE / fold into the feature | guide, tool README | sourced |
| Action required missing or buried | a break listed under Changed | action required -> Urgent Upgrade Notes | guide, template | sourced |
| Jargon, missing context | internal names | explain, add the problem being solved | handbook | sourced |
| Whole changelog dumped | volume | curate | KEP-1733 | sourced |
| Automated aggregation trusted | wrong dependency list | validate by hand | handbook | sourced |
| Over-alarm | everything marked action required | inferred from "indicator of any user action required" | - | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | Order checklist and gate written into "The bar" | no |
| 3 Hunt list | Passes A (did it ship), B (user-facing, hidden behavior changes), C (ACTION / HEADS-UP / don't over-alarm) | Pass A is added (K8s relies on authors); B and C are the K8s rules made explicit |
| 4 Evidence rule | Every ledger row quotes its evidence; every sentence traces to input; "no action needed" counts as a claim | no |
| 5 Independent audit | Fresh subagent answers five user-anchored questions | added |
| 6 Precompute | `ledger_check.py` (invented ids, invalid values, unshipped included, UNSURE not raised, ACTION/HEADS-UP without "Action:"), `step_gate.py` + `gate.json`, worked example | added |
| 8 Tighten the loop | Replaces SIG-lead confirmation with the release manager list, plus the audit | yes: an agent cannot ask owners, so doubts go to the release manager |
| 9 Second master | Keep a Changelog: no empty sections, "users should clearly see what will break" | no |
| Moved step | House-style profile done first instead of the final copy edit | yes, order only: the draft starts in the house shape. In 1x runs, style drift was 12 of 27 defects |

**Spine check:** 8 steps from the expert, 3 added. The added steps do not replace any expert step.

| Skill step | Origin |
|------------|--------|
| 1 Profile the house style | expert (style-guide copy edit, moved first) |
| 2 Ledger, one row per PR | expert (collect + NONE decision) |
| Pass A did it ship | added (lever 3, gap in the master's process) |
| Pass B user-facing | expert |
| Pass C can it break them | expert (action required) |
| 3 Write the notes | expert (note contents, rephrase rule) + evidence rule (lever 4) |
| 4 Arrange in house style | expert (urgent notes first, group by kind, themes/known issues/deps) |
| 5 Review every note | expert (editing flow) |
| 6 Release manager section | expert (confirm with owners), adapted |
| 7 Independent audit | added (lever 5) |
| 8 Fix, check, gate | added (levers 6, 8) |

## Scorecard

Sample: 6 working tasks and 2 held-back tasks, one run each per version. Runs were done by Sonnet subagents that saw only the skill and the task.
Graded by: two independent Sonnet graders per round, given the rubric and answer key, with outputs labelled A/B in random order; neither grader built the skill.
Floor on the primary axis: graders disagreed by up to 11 defects per round on the working set (round 1: 19 vs 8 on the same heated outputs), and several codes are judgment calls (style, the D11 unsure list). A 10x target (0.45 defects per release) sits at or below that noise floor, so 10x was the hardest reachable target, not a realistic one.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per release, held-back t5+t8 (reported number) | primary | 4.75 | 0.48 | 3.5 | 1.4x | - |
| Defects per release, working set, round 3 | primary (studied set) | 4.5 (27/6, first grading) | 0.45 | 0.75 (4.5/6) | 6.0x (7.3x against the same graders' re-grade of 1x: 33/6) | - |
| Blind preference | guard rail (must not lose) | - | win | 12/12 working, 4/4 held-back | - | yes |
| Customer-notes words | guard rail (<= 1x mean) | ~825 | <= 825 | ~596 working; held-back 688 vs 981, 905 vs 1,235 | - | yes |
| Tokens per run | guard rail (<= 3x) | 104-116k | <= 3x | 118-132k in the main run; the audit subagent's tokens were not reported separately (estimated under 1.5x in total) | ~1.2x+ | yes (partly measured) |
| Wall clock per run | guard rail (<= 5x) | ~62 s mean | <= 5x | ~215 s mean (round 3) | 3.5x | yes |
| SKILL.md lines | guard rail (<= 250) | 46 | <= 250 | 141 | - | yes |

Held-back breakdown: the final version's held-back defects were mostly D11 (questions the answer key wanted in the unsure list): 4.5 of 7 averaged. Leaving D11 out, held-back customer-text defects were 2.5 (final) against 8 (1x), about 3x. That split was made after the fact and is not the headline.

Master's own documented numbers: none (the K8s handbook gives hours per week, not quality).

**Doneness:** Raw on the reported held-back number (1.4x, under 2x), and Cooked on the working set (6x). All guard rails held, and the heated version won every blind preference vote. The working-set number is flattered because those tasks were studied. Two held-back tasks cannot show a large multiple with any confidence.

Caveats: small sample (one run per task), noisy and drifting graders (the same 1x outputs scored 27 at first and 33 in round 3), and fictional test tasks. The skill was not changed after the held-back run.

## Next lever

Lever 5b (independent passes) aimed at D11: a second fresh agent that only hunts doubts the release manager should hear about (contradictions, unstated scope, semver-surprising removals, unstated maturity, support-policy wording) and merges its findings into the release manager section. The risk is a padded doubt list, which the release manager would have to wade through.

## Shelf life

Re-check the chef if Kubernetes replaces its release-notes process (KEP-1733 follow-ups, a move of the team into Docs), if a public benchmark of release-note quality appears, or after about a year.
