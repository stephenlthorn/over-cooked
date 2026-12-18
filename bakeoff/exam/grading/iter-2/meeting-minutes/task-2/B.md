# Minutes: Quillmark - Mobile v3.0 launch planning (internal)
**Date:** Monday, April 6, 2026  **Duration:** ~48 min  **Source:** transcript.txt
**Attendees:** Rosa Lindqvist (Head of Product, chair), Ben Okafor (iOS Lead), Leah Sandoval (Android Lead), Omar Haddad (QA Lead), Kat Morrow (Product Designer), Kate Moreau (Product Marketing Manager), Jules Park (Backend Lead, joined ~11 min late)

Note: two attendees have near-identical names. **Kat Morrow** is the designer; **Kate Moreau** is product marketing. Full names are used throughout.

## Decisions (final state at end of meeting)
1. **Launch date: Tuesday, May 12, both stores** (subject to the Android condition in #5). Fixed because Kate presents at the Ed Tech Summit on the morning of May 13. - Rosa Lindqvist [L0020, L0027-L0028, 00:03:27]
2. **Code freeze: Friday, May 1.** The early caption reading "May twenty first" was wrong. - Rosa Lindqvist [L0195-L0198, 00:35:21]
3. **Offline scope: read-only offline viewing is IN v3; offline editing is cut and moves to v3.1.** - Rosa Lindqvist, agreed by Ben, Leah, Omar, Jules [L0151-L0158, 00:27:48]
4. **Messaging wording:** marketing may say "offline viewing", never "offline mode", so users do not expect editing. - Rosa Lindqvist [L0160, 00:28:57]
5. **Android launch is conditional on crash rate.** If Android is at 99.5% crash-free sessions or better at code freeze (May 1), both stores launch May 12. If not, iOS launches alone on May 12 and Android follows two weeks later (~May 26). Currently 98.9%, mostly on old Samsung tablets. - Rosa Lindqvist, agreed by Leah [L0182-L0185, 00:33:06]
6. **Rosa Lindqvist makes the crash-rate call at freeze** (not Omar, who will be on leave; not Leah, who would be "grading her own homework"). - Rosa [L0215, 00:38:36]
7. **Leah Sandoval owns the external beta end to end, including sending invites on Wed Apr 15** (TestFlight + Play testing track). - Rosa asked, Leah accepted [L0205-L0208, 00:37:03]
8. **Premium tier price is NOT decided today.** $8/month vs $10/month goes to the exec pricing review on Mon Apr 20 with both options and Jules's cost numbers. **Nobody announces a price anywhere until then, including the draft press release.** - Rosa Lindqvist [L0094-L0096, 00:17:18]
9. **Keep the current app icon for v3**; revisit in the fall. - Rosa Lindqvist [L0239, 00:42:30]
10. **iPad split view is in v3, behind a feature flag** so it can be turned off if it is bad (currently buggy in landscape). - Ben proposed, Rosa agreed [L0246-L0247, 00:43:33]
11. **Do not drop Android 9 support yet.** Rosa wants to see which districts are on Android 9 first (it is a customer-facing change). - Rosa Lindqvist [L0255-L0256, 00:45:03]
12. **The AI lesson builder becomes the launch headline.** - Kate proposed, Rosa agreed [L0108-L0109, 00:20:06]

## Action items
| # | Owner | Action | Due | Status | Ref |
|---|---|---|---|---|---|
| 1 | Ben Okafor | Deliver a stable iOS beta build | Tue (Apr 14) | Open | L0055, 00:10:12 |
| 2 | Leah Sandoval | Deliver a stable Android beta build | Tue (Apr 14) | Open | L0056, 00:10:21 |
| 3 | Leah Sandoval | Run the external beta program end to end, including sending invites | Invites Wed (Apr 15) | Open | L0206-L0208, 00:37:18 |
| 4 | Omar Haddad | Hand off the tester list and feedback form to Leah | Before Wed (Apr 15) | Open | L0209, 00:37:42 |
| 5 | Jules Park | Write up per-user AI builder cost (rough figure ~$1.90/month for a heavy user) in the pricing review doc | Fri (Apr 17) | Open | L0098-L0099, 00:18:12 |
| 6 | Kat Morrow | Add user research quotes (teachers paying out of pocket) to the same pricing doc | no date given (pricing review is Mon Apr 20) | Open | L0101-L0103, 00:18:42 |
| 7 | Kate Moreau | App Store / Play screenshots and store listing copy | Fri (Apr 17) | Open | L0116-L0119, 00:21:24 |
| 8 | Kat Morrow | Send Kate Moreau the final screens so screenshots match | This Thursday (Apr 9) | Open | L0121-L0125, 00:22:21 |
| 9 | Kat Morrow | Final onboarding mockups (new onboarding with AI builder intro), with offline empty-state designs ("you're offline" banner, "plan not downloaded" state) folded into the same batch | A week from today (Mon Apr 13) | Open | L0129, 00:23:27; L0165, 00:29:48 |
| 10 | Kat Morrow | Send early onboarding frames to Ben so iOS can start on layout | Wed (Apr 8) | Open | L0131, 00:23:48 |
| 11 | Kate Moreau | Rework launch messaging without offline mode: AI lesson builder as headline, "offline viewing" (not "offline mode"); leave price as TBD in the press release | no date given | Open | L0045, L0097, L0107-L0108, L0161 |
| 12 | Kate Moreau | Prepare two versions of the summit slide (iOS + Android vs iOS only) pending the crash-rate call | Before the summit (May 13) | Open | L0187-L0188, 00:34:00 |
| 13 | Kate Moreau | Write the store release notes | "the twenty fourth" (presumably Fri Apr 24) | Open | L0263-L0264, 00:46:27 |
| 14 | Rosa Lindqvist | Make the Android crash-free call at code freeze (99.5% bar) | Fri (May 1) | Open | L0215, 00:38:36 |
| 15 | Leah Sandoval | Pull the breakdown of which districts are on Android 9 and bring it to Rosa | no date given | Open | L0256-L0257, 00:45:18 |
| 16 | Jules Park | Investigate sync bug where a plan edited on web sometimes does not refresh on mobile (likely last week's support ticket); report whether it is a launch blocker | no date given | Open | L0224-L0230, 00:40:09 |
| 17 | Unassigned | Brief the support team on offline viewing scope (what it does and does not do) before beta invites go out. Raised by Rosa; Omar, Kate, Leah agreed; nobody took it | Before Wed (Apr 15) | Unassigned | L0169-L0173, 00:30:36 |
| 18 | Unassigned | Test iPad split view in both flag states. Omar said it would be "whoever's covering for me"; no cover named | no date given | Unassigned | L0248-L0250, 00:43:54 |
| 19 | Omar Haddad | Run the beta and send invites Apr 15 | Wed (Apr 15) | Cancelled - Omar's parental leave starts Apr 20; beta reassigned to Leah (#3) | L0050-L0054, 00:09:15 |
| 20 | Omar Haddad | Make the crash-rate call at freeze | Fri (May 1) | Cancelled - Omar out on May 1; Rosa took it (#14) | L0189-L0190, 00:34:21 |

**Minor follow-ups:** Kate Moreau: send ~50 newsletter-signup testers for the beta (offered to Omar; should now go to Leah) [L0060-L0061]. Omar Haddad: show Rosa where the crash dashboard is [L0216]. Analytics SDK upgrade is already done (Jules merged it Friday) - cross off the launch checklist [L0219-L0220].

## Open questions and pending items
- **Premium price ($8 vs $10/month):** deferred to the exec pricing review Mon Apr 20. Inputs raised: competitors at $12 and $15; current Plus users pay $6 (Kate suggested 12-month grandfathering); AI builder cost ~$1.90/month per heavy user, so $8 margins are thin (Jules wants finance to review); research says teachers often pay out of pocket, so under $10 matters (Kat); possible annual plan at ~$80/year (Kate, Leah). None of these were decided. [L0071-L0096]
- **QA coverage during Omar's parental leave (from Apr 20):** nobody named. Omar said he would test read-only offline "in the hardening window" (L0150), but the hardening window is after the May 1 freeze, when he will be out. Split-view flag testing (#18) also has no owner. [L0150, L0201-L0204, L0250]
- **Android launch timing:** depends on reaching 99.5% crash-free by May 1 (now 98.9%). [L0176-L0184]
- **Android 9 support:** pending Leah's district breakdown and Rosa's decision. [L0252-L0257]
- **Web-to-mobile sync bug:** launch-blocker status unknown until Jules looks. [L0228-L0230]
- **Beta size:** Omar "was thinking" ~200 from the teacher advisory board, plus maybe ~50 newsletter signups from Kate; not formally settled. [L0059-L0061]
- **Read-only offline effort:** estimates were Android ~1 week, iOS ~4 days to expose the existing 30-day cache and handle empty states; no dates committed. [L0141-L0142]

## Changed during the meeting
- **Offline mode:** cut from v3 entirely, all of it to v3.1, "decision" [L0039-L0044, 00:07:18] -> read-only offline viewing back IN v3, offline editing stays cut to v3.1 [L0151-L0158, 00:27:48]. Reason: the backend already caches 30 days of plans on device (Jules), modest client effort, easy to test, and Northgate Unified (biggest district account) told sales offline viewing is a must-have for its renewal.
- **Beta owner:** Omar Haddad [L0050, 00:09:15] -> Leah Sandoval, including invites, same date Apr 15 [L0205-L0208, 00:37:03]. Reason: Omar's parental leave starts Apr 20.
- **Crash-rate call at freeze:** Omar Haddad [L0189] -> Rosa Lindqvist [L0215]. Reason: Omar is out May 1.
- **Code freeze date:** caption at L0021 read "Friday May twenty first" -> corrected to Friday May 1 [L0195]. A caption error, not a real change.
- **Android 9:** Leah stated it was being dropped with v3 [L0252] -> Rosa: not decided, do not drop yet [L0256].

## Needs verification
- **Store screenshots/listing owner:** Rosa said "kat can you own..." at L0116, but Kate Moreau answered and accepted ("store listing is marketing"), Rosa confirmed she meant Kate (L0119), and Kat Morrow confirmed she does not write copy. Owner is Kate Moreau. [L0116-L0120]
- **Release notes due date:** spoken only as "the twenty fourth". Interpreted as Fri Apr 24 (before the May 1 freeze); could mean another month. [L0264]
- **Code freeze date:** the transcript text at L0021 says May 21; Rosa explicitly corrected it to May 1. Anyone reading the raw captions will see the wrong date. [L0021, L0195]
- **Newsletter testers:** Kate offered them to Omar before the beta moved to Leah; confirm Kate sends them to Leah. [L0060-L0061]
