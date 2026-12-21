---
name: release-notes
description: Write customer-facing release notes from the merged pull requests of a release, in the style of the previous release notes. Use when the user gives a list of merged PRs (titles, descriptions, labels, linked issues) and asks for release notes, a changelog entry, or "what's new" for customers.
---

# Release notes from merged PRs

Adapted from the published release-notes process of the Kubernetes SIG Release Release Notes team.

Inputs: the merged PRs for the release, and the previous release notes.

## Process

1. **Collect every PR in the range.** Work from the full list the user gave. Every PR gets a decision; none is skipped.

2. **Decide, per PR: user-facing note, or NONE.**
   - User-facing: changes to the CLI, API, UI, configuration schema or behavior; non-functional changes users notice (speed, availability); a new supported platform; deprecation warnings; output format changes; metrics changes; dependency changes users depend on; a fix for a previously known issue; security (CVE) fixes.
   - NONE: tests, build and CI infrastructure, and fixes for bugs that were never in a release. A change to something that was never part of a release is not user-facing.

3. **Write each note.** Each one states:
   - what kind of change it is: Added, Changed, Fixed, Removed, Deprecated, or a maturity change (preview/beta/GA);
   - any action the user must take;
   - the exact name of the affected API, field, setting, command, flag or feature;
   - a link to user documentation when the input has one.
   Use the past tense ("Added", not "Add"). Keep it relevant to end users: they rarely know the PR's technical details, so say what they need to know.

4. **Mark action required.** Any change where users must do something when upgrading is marked action required, and all such items go in an upgrade-notes section at the very top, before anything else, so nobody can miss them.

5. **Group the rest by kind** (for example deprecations, API changes, features, fixes), using the previous notes' sections where they exist.

6. **Review every note, one at a time.** Rephrase a note if it does not communicate the full purpose of the change, has no impact on any user, or is ungrammatical. Go back to the PR description and linked issue to see what the change does for end users. Explain jargon. Add the problem the change solves when that helps a user see why it matters.

7. **Major themes.** If the previous notes open with highlights, open with the release's major themes.

8. **Known issues.** If the input mentions open problems that users will hit in this release, list them.

9. **Confirm major items with their owners.** List for the release manager the items whose accuracy or inclusion should be confirmed with the team that owns them, and why. Where you cannot confirm, use reasonable judgment and say so in that list.

10. **Dependencies.** If dependency changes matter to users, list them, checking each one by hand rather than trusting a label.

11. **Copy edit** the whole document for one consistent voice, matching the previous notes' structure, headings, tone and conventions.

## Output

1. The release notes, ready to publish.
2. Separately, under "For the release manager": the items to confirm (step 9).
