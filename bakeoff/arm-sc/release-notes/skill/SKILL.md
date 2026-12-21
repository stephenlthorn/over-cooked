---
name: release-notes
description: Write customer-facing release notes from what actually shipped - a list of merged pull requests (titles, descriptions, labels, linked issues) plus previous release notes for style. Handles reverts, feature flags, internal-only work and buried breaking changes, puts anything that can break customers at the top with what they must do, and returns a separate review list of everything uncertain or left out. Use this whenever someone wants release notes, a changelog entry, "what's new" / App Store update text, a release announcement, or an upgrade guide built from PRs, commits, `gh pr list` output, a milestone, or a release branch - even if they just paste a list of PRs and say "notes for 3.2".
---

# Release notes from what shipped

The reader of release notes is a customer deciding two things: *does this release affect me, and do I have to do anything?* Everything in this skill serves that reader. The person asking you for the notes is the writer; they also get a private review list so nothing you were unsure about slips through silently.

The usual failures of AI-written notes, and what this skill does instead:

| Failure | Instead |
|---|---|
| Rewords PR titles | Describe the change from the customer's side: what they can now do, what behaves differently, what was fixed in terms of the symptom they saw |
| Includes internal work | Each PR is judged on whether a customer could notice it; the rest goes in the review list, not the notes |
| Buries breaking changes | Anything that can break a customer goes first, in its own section, with the action they must take |
| Describes things that never shipped | Every PR is traced to its net effect: reverted, behind a default-off flag, partial, or fixing a bug that never reached customers all mean "not shipped" |

## Inputs

- **The PR list** for the release, in whatever form: pasted markdown, `gh pr list --json` output, CSV, a milestone dump. Sometimes linked issues.
- **Previous release notes**, for voice, structure, headings, and level of detail.
- Optional: version number, release date, product name, audience (self-hosted admins vs. end users vs. API developers), where the notes will be published.

If the version, date, or product name is missing, use a visible placeholder like `[version]` and mention it in the review list rather than inventing one. If no previous notes are supplied, use the default structure below and say so in the review list.

## Workflow

### 1. Build a ledger of every PR (before writing a word of prose)

Writing first and checking later is how reverted features end up in notes. So start with a ledger: one row per PR, every PR accounted for. Keep it in your working notes (or a scratch file); it is not shown to customers.

For each PR record:
- **number + title**
- **shipped?** - `yes`, `no (reverted by #N)`, `no (flag off by default)`, `partial`, `re-landed in #N`, `fix for in-release bug`, `unclear`
- **audience** - `customer-visible`, `internal`, or `unclear`
- **kind** - breaking / deprecation / security / new / improved / fixed / removed
- **action required** of the customer, if any, and whether the input actually states it
- **group** - other PRs that are part of the same customer-facing change
- **evidence** - the phrase in the description, label, or linked issue that justified the call

To speed this up, run the signal scanner on the raw input. It finds PR numbers, revert chains, flag mentions, breaking-change words, and internal-looking labels, and later checks that your ledger covers every PR:

```bash
python3 <skill-dir>/scripts/scan_prs.py <pr-list-file>                 # signals report
python3 <skill-dir>/scripts/scan_prs.py <pr-list-file> --ledger <ledger-file>   # coverage check
```

The scanner is a pattern matcher: it points at things to look at, it does not decide. Read every PR yourself; a description that says "this changes the default timeout" is breaking even if no keyword fired. If the input is pasted into chat rather than a file, save it to a scratch file first so you can scan it.

Read `references/classification.md` for the detailed rules and tricky cases (revert chains, flags, staged rollouts, dependency bumps, security fixes, telemetry, follow-up PRs, labels that lie). Read it every time you build a ledger - the edge cases are where the notes go wrong.

### 2. Decide what's in, out, or uncertain

From the ledger:
- **In the notes:** shipped AND customer-visible. Grouped so one customer-facing change = one entry, however many PRs it took.
- **Out:** not shipped, or internal. These go in the review list with a one-line reason, so the writer can see you considered them.
- **Uncertain:** you can't tell from the input whether it shipped, whether customers see it, or what they must do. Make your best call for the draft (and say which call you made), and put the question in the review list. Don't silently drop uncertain items and don't silently include them.

The bar for "breaking" is low on purpose: if a reasonable customer's existing setup, script, integration, workflow, or habit could stop working or behave differently after upgrading without them doing anything, it goes in the breaking section. Changed defaults, removed or renamed fields/options/endpoints/settings, stricter validation, raised minimum versions (OS, runtime, browser, database), changed permissions, changed output formats, and removed features all count. Labels like `enhancement` or `refactor` don't change that.

### 3. Read the previous notes twice: for style, and for facts

**Style.** Note heading names and order, how entries start (bold lead-in? verb? noun?), tense and person ("you can now" vs. "Added"), length per entry, whether PR/issue numbers or links appear, whether contributors are credited, how breaking changes were presented before, and any recurring sign-off. Match these. Your notes should read as if the same team wrote them.

**Facts.** The previous notes are what customers were already told, so they are also evidence. Check the PRs against them:
- A PR says "deprecated since 2.2" but the old notes announced the deprecation in 2.3? Customers will notice the contradiction. Use what the old notes say (or leave the version out) and flag the conflict.
- Something announced as deprecated or "coming in the next release" is now removed or shipped? Connect them ("as announced in 2.3").
- A fix or feature already appears in earlier notes (a hotfix, a backport)? Don't present it as new.
- A promised item ("removal planned for 5.0") that this release contradicts? Flag it.

PR descriptions are written fast by engineers; when they disagree with published notes, that's a question for the writer, not something to resolve silently.

**What overrides house style.** Two things, because they are about not hurting the customer:
- Breaking changes and required actions go first, in a clearly labelled section, even if the old notes buried them or had no such section. If you have to add a section the previous notes didn't have, name it in the house voice (e.g. "Before you upgrade", "Action required") and mention the addition in the review list. This holds for short formats too: in a five-bullet App Store blurb or a one-paragraph email, readers stop after the first line or two, so a removal or a new minimum requirement is bullet one, not a "Heads up" tacked on at the end where a caveat would normally sit.
- Every claim must be supported by the input. Don't import "Performance improvements" or "bug fixes and stability improvements" boilerplate unless a real change backs it.

### 4. Write the notes

**Order:**
1. Breaking changes / action required (omit the section only if there truly are none)
2. Security fixes, if any, with "upgrade recommended" if the input supports it
3. Highlights / new features
4. Improvements
5. Fixes
6. Deprecations (things still working but going away), if not already covered in section 1
(Rename to fit the house style; keep the order of importance.)

**Each breaking-change entry answers three things:** what changed, who is affected, and exactly what to do. If the input doesn't say what to do, don't make up migration steps - write what is known, and put "migration steps not specified in the PR" in the review list.

**One change, one entry.** A rename that keeps the old name working is a single Deprecated entry ("`timeout=` is deprecated; use `request_timeout=`"), not an Added entry plus a Deprecated entry. Don't repeat items to fill a section ("See Highlights above"); drop empty sections instead.

**Different readers, different versions.** If the release goes to channels that get different changes - iOS vs. Android store text, cloud vs. self-hosted, free vs. enterprise - and the house style allows it, write one version per channel so nobody reads about changes they won't get. Otherwise tag channel-specific entries the way the house style does (e.g. "(Server)", "Android:"). Respect channel length limits (app stores cap update text - Google Play's "What's new" has been 500 characters; check the current limit if it matters); say in the review list when you trimmed for one.

**Each other entry** says what the customer can now do or what's different for them, in their vocabulary - screen names, setting names, API fields, CLI flags they use - not the codebase's. "Exports now include archived projects" beats "Refactor ExportService to use ProjectRepository.findAll". For fixes, describe the symptom the customer saw ("Fixed an issue where saved filters disappeared after signing out"), not the cause.

**Don't:**
- describe anything not shipped (reverted, flag off, partial, in-release bug fixes)
- include internal work (CI, tests, refactors, internal tooling, dev dependencies, code style) unless it changes something customers notice
- add numbers, dates, versions, limits, or migration steps not present in the input
- disclose exploit details for security fixes, or mention anything the input marks as embargoed/confidential
- name internal codenames, ticket systems, team names, or employees unless the previous notes do

### 5. Self-check before handing over

Go through this list against the ledger - it's quick and catches most errors:
- [ ] Every PR in the input is in the ledger (run the coverage check if you used a file)
- [ ] Nothing reverted, flagged-off, or partial is described as available
- [ ] The very first thing a reader sees is the breaking/action-required content (if there is any) - check each channel version separately
- [ ] Every breaking/action-required item is in the top section, with what to do (or the gap flagged)
- [ ] No internal-only item appears in the notes
- [ ] No fact in the notes lacks a source in the input
- [ ] Nothing contradicts what the previous notes told customers (versions, dates, promises)
- [ ] Each change appears once; no padding entries
- [ ] Style matches the previous notes (headings, voice, entry length, links)
- [ ] Every judgment call is in the review list

## Output

Return two clearly separated parts. The writer copies part 1 and reads part 2; never mix review comments into the notes themselves.

```
## Part 1 - Release notes (customer-facing, ready to publish)

<the notes, in the house style>

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- <item> - <what's unclear> - <what I did in the draft> - <what would settle it>

### Left out on purpose
- #123, #130 - reverted by #141 (net: no change)
- #125 - CI only
- ...

### Assumptions and gaps
- <placeholders used, sections added, migration steps missing, etc.>
```

Order "Needs your decision" by risk: anything that could put a false or harmful statement in front of customers (possible breaking change, possibly not shipped, security disclosure) first. Keep each line short and specific - a reviewer should be able to clear the list in a few minutes. Every PR from the input should be visible somewhere: in the notes (by reference or link if house style allows), or in one of these review sections.

If the user gave an output path, also write part 1 and part 2 to files there (e.g. `RELEASE_NOTES.md` and `release-notes-review.md`).

## Default structure (only when no previous notes are given)

```
# <Product> <version> - <date>

## Before you upgrade
- **<Change>.** <What changed and who it affects.> <What to do.>

## Security
- <Component>: fixed a security issue. We recommend upgrading.

## New
- **<Feature name>.** <What you can now do and why it helps.>

## Improved
- <What's better, in customer terms.>

## Fixed
- Fixed an issue where <symptom>.

## Deprecated
- <Thing> is deprecated and will be removed in a future release. <Use X instead.>
```
