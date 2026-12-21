# Classifying PRs: shipped? customer-visible? breaking?

Read this while building the ledger. Each section is a situation that commonly produces wrong release notes, with the call to make and why.

## Contents
1. Did it ship? (reverts, re-lands, flags, rollouts, partial work, in-release bugs)
2. Does a customer see it? (internal work, dependencies, telemetry, docs, performance)
3. Is it breaking? (labels that lie, defaults, minimums, removals)
4. Security fixes
5. Grouping PRs into one entry
6. When the input is thin

---

## 1. Did it ship?

The question is "after upgrading, does the customer have this?", not "was a PR merged?".

**Revert in the same release.** A PR and its revert cancel out. Neither goes in the notes. Put both in "Left out on purpose" (`#210 Add bulk delete - reverted by #233`). Look for: titles starting with `Revert`, "This reverts #N" / "reverts commit", descriptions saying "rolling back", "backing out", "undo".

**Revert of a revert (re-land).** `Revert "Revert "Add bulk delete""`, or "re-land #210 with fix". If the re-land is in this release, the feature shipped - describe it once, as of its final state. Follow the chain to the last link; an odd number of reverts after the original means it's out, an even number means it's in.

**Revert of something from a previous release.** This *is* a customer change: something they had is gone or behavior went back. Treat it like a removal (often breaking) or a fix, depending on what it undoes. If the input doesn't say what the original did, flag it.

**Partial revert.** "Reverts the CSV part of #210" - only the remainder shipped. Describe only what's left.

**Feature flags.**
- Flag default **off**, not customer-controllable (internal toggle, "dark launch", "behind `ff_new_editor`, will enable later") -> not shipped. Review list.
- Flag default **off**, but customers can turn it on (documented setting, `--enable-x`, "beta toggle in Settings > Labs") -> shipped as opt-in / preview. Say how to turn it on, if the input says.
- Flag default **on** -> shipped. If customers can turn it off, that's useful to mention.
- Flag flip PR ("enable new editor for everyone") -> this is the PR that ships the feature, even if the code landed in an earlier release. Describe the feature here.
- Flag removal / cleanup after full rollout -> internal, unless the opt-out goes away (then customers who opted out are affected - mention it).

**Staged / percentage rollouts, A/B experiments.** "Rolling out to 10% of workspaces", "experiment", "holdout" -> not something every customer has. Default: leave out of the notes (or mention as "gradually rolling out" only if previous notes do that), and put it in the review list.

**Partial work.** "Part 1 of 3", "backend only, UI in a follow-up", "API endpoint not yet exposed", "scaffolding" -> customers can't use it yet. Leave out; review list. Exception: if the part that landed is itself usable (e.g. the API works and is documented), describe that part only.

**Bug introduced and fixed in the same release.** A fix PR whose bug was caused by another PR in the same list ("fixes regression from #301", "follow-up to #301", linked issue opened after the last release) -> customers never saw the bug. Don't list it as a fix; fold it into #301's entry if anything. When you can't tell whether the bug existed in the last release, it's a review-list question.

**Merged but not in this release.** Merged to a different branch, "backport to 2.x only", "targeting next release", "do not include in release notes", merged after the stated cut-off -> out, with the reason in the review list.

**"Fixes" that only partially fix.** "Mitigates", "reduces the frequency of", "workaround for" -> describe honestly ("Reduced how often X happens"), don't claim it's fixed.

## 2. Does a customer see it?

Ask: could a customer notice this - in the UI, API, CLI, config, output, behavior, performance, requirements, pricing/limits, data handling - without reading the code?

**Usually internal (leave out, list in review section as a group):** CI/CD and build pipeline, tests, refactors with no behavior change, linting/formatting, internal tooling, developer docs/README/CONTRIBUTING, dev-only dependencies, internal logging, code ownership files, repo housekeeping.

But check each one. Build and packaging PRs that add a platform (new OS/arch binaries, a Homebrew formula, a Docker image), change installers, or change how the product is signed or distributed are customer-visible. A refactor PR that also "changes the error message for invalid tokens" or "now returns 404 instead of 400" is customer-visible (and possibly breaking). Read the description, not just the label.

**Dependency bumps.** Leave out unless one of these holds:
- it fixes a vulnerability customers would track (CVE, advisory) -> Security section, mention the component; CVE ID only if the input gives it
- it raises a minimum requirement or changes a supported platform -> breaking
- it changes behavior customers see (new rendering engine, different date parsing) -> describe the behavior
- the product is a library/SDK and the dependency is a runtime dependency customers also install (version constraints can conflict with theirs) -> mention, often in breaking or improvements

**Telemetry, analytics, data collection.** New or changed collection of customer/user data matters even if labeled `internal` or `chore` - customers have privacy and compliance obligations. Never let it pass silently; where it goes depends on where the collection happens:
- **In software the customer installs or runs** (SDK, library, CLI, desktop app, self-hosted server, agent) and it phones home: disclose it in the notes - usually in the breaking/notable section or "Changed", not "Added" - with what's sent and how to opt out if the input says. Customers' security teams need to see this; finding out from a firewall log destroys trust. Flag the wording in the review list too.
- **Server-side in a hosted product** (product analytics events, a new analytics vendor, a new subprocessor) or **a vendor swap in a mobile app**: this is normally handled through the privacy policy, subprocessor list, or App Store privacy label / Play Data safety form rather than release notes. Put it at the top of the review list ("new data flow to Segment - check privacy policy/subprocessor list; if you want it in the notes, suggested line: ...") and leave it out of the notes by default.
- Either way, never present collection as a feature ("New: product analytics"). It's a disclosure, not a benefit.
Removal of collection can be mentioned as a positive.

**Docs.** Customer-facing docs (help center, API reference) changes are usually not release-note items unless the previous notes list them. Internal docs never.

**Performance.** Include only with a customer-visible effect described in the input ("dashboard loads ~2x faster for large workspaces"). Keep any number exactly as stated; don't round up or generalize. "Optimize query" with no stated effect -> review list, or a modest wording if previous notes do that.

**Admin/ops-facing changes in self-hosted products** (new env var, changed port, migration that takes downtime, new required service) are customer-visible to the people who run it - often breaking or action-required.

## 3. Is it breaking?

Labels are written by the PR author for reviewers, not by customers. Decide from what the change does.

Breaking / action required if any of these happen on upgrade without the customer doing anything:
- a default value changes (page size, timeout, sort order, retention, permissions for new members)
- a field, endpoint, parameter, flag, setting, config key, event, or export column is removed or renamed
- a response shape, status code, error code, output format, or file format changes
- validation gets stricter (inputs that worked now fail)
- a minimum version rises (OS, browser, language runtime, database, server, app version for sync)
- a feature or integration is removed
- authentication, permission, or rate-limit behavior changes
- a data migration runs that needs downtime, a backup, or manual steps
- a deprecation period ends (the thing actually stops working)

Deprecations (still works, will stop later) are not breaking yet but belong high up, with what to use instead and any stated timeline.

For each breaking item, the notes say: **what changed, who is affected, what to do.** Pull the "what to do" from the PR description, migration guide, or linked issue. If none exists, write what's known and flag "migration steps missing" in the review list. Don't invent steps; a wrong migration instruction is worse than none.

## 4. Security fixes

- Mention that a security issue was fixed, in which area, and that upgrading is recommended - if the input supports that.
- Don't describe how to exploit it, the vulnerable code path, or payloads.
- If the input mentions an embargo, coordinated disclosure, a pending CVE, or "don't announce yet", keep details out and put the timing question at the top of the review list.
- If the input gives a CVE ID and nothing says to hold it, include it.
- If you can't tell whether a fix is security-relevant ("validate redirect URL", "escape HTML in comment preview" often are), flag it; a generic "security hardening" line is a reasonable draft choice.

## 5. Grouping

One customer-facing change = one entry, however many PRs it took. A feature PR, its two follow-ups, and its docs PR become one line describing the final state. Follow-ups that fix in-release bugs disappear into the parent. If house style lists PR numbers, list all of them on the one entry.

Conversely, one PR that does two customer-visible things (a feature and an unrelated fix) can produce two entries.

## 6. When the input is thin

Titles with no description ("Fix sync bug", "Update settings page") are common. Options, in order of preference:
1. Use linked issues, labels, and neighbouring PRs to work out the customer effect.
2. If you can write a true but general entry ("Fixed an issue that could cause sync to fail"), do so and flag it so the writer can make it specific.
3. If you can't tell whether customers see it at all, leave it out of the notes and put it at the top of the review list.

Never pad a thin entry with a guessed specific ("Fixed sync failing on large files") - specific-sounding guesses are exactly the inaccuracy customers notice.
