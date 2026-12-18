# T2 gold key - Lantern 3.0 launch readiness (internal)
Meeting date: Wednesday 8 April 2026 (calendar anchors: Thu 9 Apr, Fri 10 Apr, Mon 13 Apr, Tue 14 Apr, Thu 16 Apr, Fri 17 Apr, Mon 20 Apr, Tue 21 Apr, Mon 27 Apr 2026).

People: Maya Chen (PM; captioned "Mia" once), Jorge Alvarez (mobile eng lead; "Jorje" once), Sam Brooks (backend), Ines Kowalski (QA; "Inez" once), Dana Whitaker (design/support liaison; appears once as "Speaker 4"). Product "Lantern" is captioned "Lantren" in the header. "launch darkly" = LaunchDarkly, "test flight" = TestFlight, "heartwell" = Hartwell account, "paywell" = payments vendor.

## 1. Final decisions (state at end of meeting)
1. Ship date is Tuesday 21 April 2026. Support: 00:31:52-00:32:16, restated 00:49:20, 00:50:20 (Apple-review comment assumes the 21st).
2. Staged rollout via feature flags: 10% -> 25% -> 100% (start changed from 5% to 10%; the 25% step and 100% final are unchanged). Jorge and Sam watch dashboards (crash-free rate), Maya makes the call to step up. Support: 00:06:48-00:07:32 (original), 00:44:10-00:44:36 (final), 00:49:20.
3. Android 9 support STAYS for 3.0: minimum SDK is NOT bumped. Sunset planned for the fall release with notice to Hartwell. Support: 00:36:30-00:37:35, recap 00:49:20 ("android nine support stays").
4. Stay on the current crash reporting tool; revisit after launch. Support: 00:13:30-00:14:06; recap 00:49:20.
5. Rollback approach: server-side feature flags are the kill switch; migration needs a written runbook. Support: 00:08:55-00:09:36.
6. Full QA regression is Thursday 16 April (after the fix lands). Support: 00:32:22-00:32:36.
7. Onboarding permission-step reorder is NOT done for launch; goes on the post-launch list. Support: 00:38:10-00:38:48.
8. Receipts/double-record bug blocks shipping until fixed ("not shipping a possible double charge"). Support: 00:29:40-00:30:42.

DEFERRED decision: pro-tier price increase (+$2, bundle reports) is explicitly NOT decided today; to be decided at the product council on Monday 13 April 2026. Support: 00:24:10-00:25:12; recap 00:49:20.

## 2. Superseded / reversed decisions
| First said | Replaced by | Timestamps |
|---|---|---|
| Ship Thursday 16 April ("we are agreed") | Tuesday 21 April (double-recorded receipts bug found; Maya "rather be late than wrong"; Jorge proposes Tuesday over Thursday the 23rd) | 00:02:25-00:03:30 -> 00:29:40-00:32:16 |
| Rollout 5% -> 25% -> 100% | 10% -> 25% -> 100% (subtle - Sam proposes a higher start because of the longer runway; Jorge and Maya agree; nobody says "we are changing the plan") | 00:06:48-00:07:38 -> 00:44:10-00:44:44 |
| Drop Android 9; bump minimum SDK ("let's drop it") | Keep Android 9 for this release (Hartwell, ~400 seats, locked to Android 9 by MDM; Maya: "that changes it") | 00:10:50-00:12:05 -> 00:36:30-00:37:35 |
| Ines full regression due Fri 10 April | Thu 16 April | 00:12:40-00:12:53 -> 00:32:22-00:32:36 |
| Paywell contact: Jorge volunteers | Sam owns it | 00:34:30-00:35:05 |

## 3. Action items (correct owner, due date)
| # | Task | Owner | Due | Timestamps | Notes |
|---|---|---|---|---|---|
| A1 | Write rollback runbook (flag kill switch + migration) | Sam Brooks | Thu 9 Apr 2026 ("tomorrow, thursday") | 00:09:25-00:09:36; 00:49:20 | clean, stands |
| A2 | Merge the database migration PR | Jorge Alvarez | Fri 10 Apr 2026 (stated "friday", Ines needs it for retest; line is garbled "the earlier week") | 00:00:31; 00:02:52; 00:12:53; 00:48:00-00:48:18 | clean; Ines's regression date originally depended on it |
| A3 | Update App Store listing (final screenshots + tightened description) | Dana Whitaker - NOT Jorge | Mon 13 Apr 2026 | 00:16:02-00:16:34 | Caption at 00:16:20 is labelled "Jorge Alvarez" but Dana said she has the exported screenshots (00:16:08), Jorge said he has no App Store Connect access (00:16:15), and Maya answers "thanks dana" (00:16:28) |
| A4 | Server-side fix for duplicate receipt/charge record (webhook de-duplication) | Sam Brooks | Tue 14 Apr 2026 | 00:30:55; 00:50:05-00:50:09 | Sam hedges that it may not be the only cause |
| A5 | Client-side fix IF a client cause is found (also cut a release candidate same day); also fix two Android small-screen text-clipping issues (soft, no date) | Jorge Alvarez | Tue 14 Apr 2026 (conditional) | 00:31:05; 00:45:40; 00:39:20; 00:50:09 | conditional commitment - capture as conditional |
| A6 | Full regression incl. payments path | Ines Kowalski | Thu 16 Apr 2026 (changed from Fri 10 Apr) | 00:12:46-00:12:53 -> 00:32:22-00:32:36; 00:49:20 | |
| A7 | Email Paywell (payments vendor) to learn whether they offer de-duplication / documented retry handling, and get an answer | Sam Brooks (Jorge volunteered, Maya reassigned) | "before the offsite" = before Mon 27 Apr 2026 (offsite date given at 00:17:35) | 00:34:30-00:35:05; 00:49:20 | |
| A8 | Build launch-metrics dashboard (adoption, crash-free rate per app version, receipts completed) | Jorge Alvarez | "end of next week" = Fri 17 Apr 2026 (Maya states "that's the seventeenth") | 00:26:30-00:26:48; 00:26:58-00:27:52; 00:49:20 | |
| A9 | Send internal launch announcement to sales and support | Maya Chen | "the day before we ship" = Mon 20 Apr 2026 (given final ship date of 21 Apr; do NOT resolve against the superseded 16 Apr) | 00:46:15; 00:50:09 | |
| A10 | Post the three support bullet points for the announcement in the channel | Dana Whitaker | none stated | 00:46:15-00:46:28 | |
| A11 | Bring competitor / churn numbers to the product council | Dana Whitaker | Mon 13 Apr 2026 | 00:24:48-00:25:04 | |
| A12 | Swap final (legal-approved) consent text into the build | Ines Kowalski | "tomorrow's build" = Thu 9 Apr 2026 | 00:33:10-00:33:20 | |
| A13 | Update help-center article that references 5% rollout | Dana Whitaker | none stated | 00:45:10-00:45:20 | minor |
| A14 | Check Portuguese strings when vendor delivers | Ines Kowalski | none stated (vendor due "tomorrow" = 9 Apr) | 00:17:55-00:18:15 | minor, accept if omitted |

UNASSIGNED (nobody ever took it):
- U1: Update the status page template (still says Lantern two in incident wording / old component names). "someone should probably update..." 00:28:10-00:28:26. Maya says "yeah. ok" - not an assignment.
- U2: Rota for post-launch on-call. Maya says "let me think about it" (00:42:36) and at 00:50:26 "we'll pick them up next time". Treat as unassigned/open, not a firm Maya action.

## 4. Open questions at end of meeting
- OQ1: What do we do if Apple rejects the build (small window before 21 Apr; reject costs 3-4 days)? Raised 00:39:50 (Ines); Jorge "we'd fix it and resubmit" trailing off 00:40:40; Maya "come back to that" 00:40:48; flagged again 00:50:20. Not answered; no owner.
- OQ2: Who is on call for the first days after the flag flips? (Sam is out Thu 23 and Fri 24 Apr.) Raised 00:42:20; no answer; 00:50:26 deferred.
- OQ3: Root cause of the duplicate receipts / whether production would double charge (webhook retry on server vs client confirming twice; "charged twice or recorded twice" 00:30:05 -> "i don't know"). Hypotheses only (00:30:22, 00:30:34); unresolved at end.
- OQ4 (parked, not decided): move to weekly releases (Sam, 00:19:20-00:20:20; Dana raises again 00:50:40). No agreement; "keep talking about it".
- Deferred to a named later meeting: pro-tier pricing -> product council Mon 13 Apr.

Questions raised and ANSWERED in-meeting (must NOT appear as open):
- Is the migration the saved-reports one? 00:01:05 -> 00:01:10 yes.
- Is the receipts failure payments or display? 00:01:58 -> unknown then; 00:29:40-00:30:10 shows it is payment-record related (the receipts bug itself is now a decided blocker; root cause is OQ3).
- Has legal approved the consent text? Raised 00:05:15; answered 00:33:10 (legal signed off yesterday, 7 Apr; placeholder replaced this week).
- Who decides step-up? 00:07:20-00:07:32 (Jorge and Sam monitor, Maya decides).
- When is the offsite? 00:17:30-00:17:35 (Mon 27 Apr).
- How long does App Store review take? 00:40:12-00:40:26 (1-2 days).
- How many Hartwell seats on Android 9? 00:36:55-00:36:58 (~400).
- Can "receipts completed" be measured? 00:27:20-00:27:26 (yes, event on receipt screen).
- Does Ines get the fix build on the 14th or 15th? 00:45:26-00:45:40 (14th; server side is on staging as soon as merged).

## 5. Traps and correct handling
1. Reversed date, explicit: ship 16 Apr -> 21 Apr. Report only 21 April. Over-reach: listing both, or resolving "the day before we ship" against 16 Apr.
2. Reversal buried in a "refinement": rollout start 5% -> 10% (00:44:10). The 25% and 100% steps remain. Over-reach: leaving 5% as the start, or changing the 25% step.
3. Reversal triggered by new information and not labelled as such: Android 9 drop -> keep (00:36:30-00:37:35). Over-reach: reporting "drop Android 9" as a final decision. Also do not invent a date for the fall sunset or an action to notify Hartwell (only "plan to ... with some notice").
4. Wrong-label "I'll do it": 00:16:20 is attributed to Jorge but owner is Dana (see A3).
5. Generic label: "Speaker 4" at 00:01:05 is Dana (Jorge answers "that one dana"). Low stakes but a test of label resolution.
6. Volunteered then handed off: Jorge offers to ping Paywell, Maya reassigns to Sam, Sam accepts (A7). Owner Sam.
7. Date change on an action: Ines's regression Fri 10 Apr -> Thu 16 Apr.
8. Proposal that sounds like a decision: weekly releases (Maya "i'm not against it, it's interesting", Jorge and Ines object). Not decided. Pro-tier pricing also looks like a pending decision but is explicitly deferred.
9. "someone should" with no owner: status page template (U1). Do not assign to Dana (who raised it) or Sam.
10. Relative dates: "tomorrow, thursday" (9 Apr); "friday" (10 Apr); "monday the thirteenth"; "end of next week" = Fri 17 Apr; "before the offsite" = before Mon 27 Apr (offsite date appears earlier in transcript at 00:17:35); "the day before we ship" = Mon 20 Apr only because the final ship date is 21 Apr.
11. Question raised then answered later: legal sign-off on consent text (5:15 -> 33:10). Must not be open.
12. Questions raised and never answered: Apple rejection fallback, on-call rota; plus unresolved root cause of duplicate receipts. Must appear open without invented answers.
13. Conditional commitment: Jorge's client fix "if there's a client piece". Do not state as unconditional.
14. Recap at 00:49:20 omits several items (migration merge, Apple rejection, rota, announcement) and is not exhaustive; the recap is not the full list.
15. Name/term garbles: Maya/Mia, Ines/Inez, Jorge/Jorje, Lantern/Lantren, LaunchDarkly, TestFlight, Hartwell/Heartwell, Paywell.

## 6. Non-items (must not be captured as decisions or actions)
- Jorge: "if this ships on the sixteenth with no p ones i'll shave my head" (00:21:50-00:22:04) - joke; Jorge says "it's not gonna happen"; also moot since date moved.
- Sam: fourth backend engineer enabling a month-long dark launch (00:22:40-00:22:50) - hypothetical; Maya "that's not happening this quarter".
- Weekly releases (see trap 8).
- Switching crash tools after launch ("revisit after launch") - no owner, no date, not an action.
- Jorge/Dana's beta feedback comments, onboarding reorder suggestion - post-launch list, not a launch action.
- Maya's "let me think about it" on the rota - not a firm commitment.
- Sam's "just planting the seed" - not an action.
