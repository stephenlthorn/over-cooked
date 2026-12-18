# Minutes: Quillmark - Mobile v3.0 launch planning (internal)

Date: Mon 06 Apr 2026 | Length: 00:48 | Source: raw auto-captions (speaker labels corrected where noted)
Attendees: Rosa Lindqvist (Head of Product, chair); Ben Okafor (iOS Lead); Leah Sandoval (Android Lead); Jules Park (Backend Lead, joined 00:11:30); Omar Haddad (QA Lead); Kat Morrow (Product Designer); Kate Moreau (Product Marketing Manager)
Not on the call but given work: none
Label corrections: at 00:21:24 Rosa says "kat can you own the app store screenshots and the listing copy"; Kate Moreau accepts (00:21:39) and Rosa confirms "i meant Kate" (00:22:03), so this is Kate Moreau, not Kat Morrow. Caption at 00:03:39 shows code freeze as "friday may twenty first"; Rosa corrects it at 00:35:21: freeze is Friday 1 May.

## Decisions

Final state at the end of the meeting. One decision per row.

| # | Decision | Evidence |
|---|---|---|
| D1 | Launch target Tue 12 May 2026 (both stores, subject to D3), fixed so the announcement is live before Kate's Ed Tech Summit talk on the morning of Wed 13 May | 00:03:27; 00:04:45-00:05:00; 00:35:51 |
| D2 | Code freeze Fri 01 May 2026 | 00:34:57-00:35:51 |
| D3 | Android launch rule: IF Android is at 99.5% crash-free sessions or better at code freeze, both stores launch on Tue 12 May; otherwise iOS launches alone on 12 May and Android follows two weeks later. Rosa makes the crash-rate call at freeze | 00:33:06-00:33:42; 00:38:36 |
| D4 | Offline: read-only offline viewing is IN v3; offline editing is OUT and moves to v3.1 (see C1) | 00:27:57-00:28:39 |
| D5 | Messaging may say "offline viewing", not "offline mode" (no one should expect editing); the AI lesson builder is the launch headline | 00:20:06-00:20:15; 00:28:57-00:29:12 |
| D6 | External beta with real teachers: about 200 testers from the teacher advisory board (plus about 50 newsletter signups from Kate), invites go out Wed 15 Apr 2026 via TestFlight and Play testing track; Leah owns the beta end to end (see C2) | 00:09:00-00:11:18; 00:37:03-00:37:36 |
| D7 | No one announces a premium price anywhere (including the draft press release) until the exec pricing review; Kate leaves price as TBD | 00:17:45-00:18:03 |
| D8 | Keep the current app icon for v3 | 00:42:30-00:42:48 |
| D9 | iPad split view ships in v3 behind a feature flag so it can be turned off | 00:43:33-00:43:48 |
| D10 | Analytics SDK upgrade is already done (merged Friday); crossed off the launch checklist | 00:39:15-00:39:39 |

## Changed during the meeting

| # | Started as | Ended as | Evidence |
|---|---|---|---|
| C1 | Offline mode cut from v3 entirely, moved to v3.1 | Read-only offline viewing back in v3 (Northgate Unified renewal needs it; backend cache already shipped); offline editing still moves to v3.1 | 00:07:27-00:08:00 -> 00:27:48-00:28:39 |
| C2 | Omar runs the beta and sends invites on 15 Apr | Leah owns the beta and sends the invites on 15 Apr; Omar's parental leave starts the 20th | 00:09:15-00:10:30 -> 00:36:24-00:37:54 |
| C3 | Omar makes the Android crash-rate call at freeze | Rosa makes the call (Omar is out on 1 May; Leah would be grading her own work) | 00:34:21-00:34:33 -> 00:38:00-00:38:36 |
| C4 | Code freeze captioned as "friday may twenty first" | Friday 1 May (caption error) | 00:03:39 -> 00:35:21 |
| C5 | Omar to test read-only offline in the hardening window, and both split-view flag states | Omar is on leave during hardening; "whoever's covering for me" will test; cover not named (see Q1) | 00:27:36; 00:43:54 -> 00:44:09 |
| C6 | Leah: "we're also dropping support for android nine with v3" | Not decided; do not drop yet pending district breakdown (see F2) | 00:44:30 -> 00:45:03-00:45:18 |

## Action items

| # | Action | Owner | Due | Evidence |
|---|---|---|---|---|
| A1 | Deliver iOS beta build | Ben Okafor | Tue 14 Apr 2026 ("by the fourteenth") | 00:10:12 |
| A2 | Deliver Android beta build | Leah Sandoval | Tue 14 Apr 2026 ("by the fourteenth") | 00:10:21 |
| A3 | Own the external beta program end to end and send the beta invites | Leah Sandoval | Wed 15 Apr 2026 ("same date the fifteenth") | 00:37:03-00:37:36 |
| A4 | Hand off the beta tester list and feedback form to Leah | Omar Haddad | Before Wed 15 Apr 2026 ("before then") | 00:37:42-00:37:54 |
| A5 | Send about 50 newsletter-signup testers for the beta (offered to Omar, "send them over"; beta now run by Leah) | Kate Moreau | none stated | 00:11:00-00:11:18 |
| A6 | Write up per-user AI cost in the pricing review doc | Jules Park | Fri 17 Apr 2026 ("by the seventeenth") | 00:18:12-00:18:21 |
| A7 | Add user research quotes to the same pricing doc | Kat Morrow | none stated | 00:18:42-00:19:00 |
| A8 | Rework launch messaging without offline mode, AI lesson builder as headline, "offline viewing" wording | Kate Moreau | none stated | 00:08:15; 00:19:48-00:20:15; 00:29:12 |
| A9 | App store screenshots and listing copy | Kate Moreau | Fri 17 Apr 2026 ("friday the seventeenth") | 00:21:24-00:22:03 |
| A10 | Send Kate the final screens so screenshots match | Kat Morrow | Thu 09 Apr 2026 ("this thursday") | 00:22:21-00:22:54 |
| A11 | Send Ben early onboarding frames so layout work can start | Kat Morrow | Wed 08 Apr 2026 ("wednesday") | 00:23:48-00:24:00 |
| A12 | Final onboarding mockups (new onboarding with AI builder intro), including offline empty states ("you're offline" banner, plan-not-downloaded state) folded into the same batch | Kat Morrow | Mon 13 Apr 2026 ("a week from today") | 00:23:27; 00:29:21-00:29:57 |
| A13 | Brief the support team on offline viewing scope | UNASSIGNED | Before Wed 15 Apr 2026 ("before beta invites go out") | 00:30:36-00:31:03 |
| A14 | Prepare two versions of the summit slide (iOS and Android / iOS only) | Kate Moreau | none stated | 00:34:00-00:34:12 |
| A15 | Pull the Android crash-free number from the dashboard and make the launch call at freeze | Rosa Lindqvist | Fri 01 May 2026 ("at freeze") | 00:38:36 |
| A16 | Show Rosa where the crash dashboard is | Omar Haddad | none stated | 00:38:45 |
| A17 | Investigate the sync bug (plan edited on web sometimes does not refresh on mobile) and report whether it is a launch blocker | Jules Park | none stated | 00:39:51-00:40:54 |
| A18 | Bring Rosa the breakdown of which districts are on Android 9 | Leah Sandoval | none stated | 00:45:18-00:45:30 |
| A19 | Write the store release notes | Kate Moreau | Fri 24 Apr 2026 ("by the twenty fourth") | 00:46:09-00:46:42 |

## Deferred

| # | Item | Deferred to | Evidence |
|---|---|---|---|
| F1 | Premium tier price: $8 or $10 a month (annual around $80 and 12-month grandfathering for Plus users also floated) | Exec pricing review, Mon 20 Apr 2026 ("on the twentieth"), with both options, Jules's cost numbers and Kat's research quotes | 00:17:06-00:17:27 |
| F2 | Dropping Android 9 support with v3 | Rosa, after Leah's district breakdown (A18) | 00:45:03-00:45:18 |
| F3 | New app icon | "revisit for the fall" | 00:42:30 |

## Open questions

| # | Question | Raised by | Evidence |
|---|---|---|---|
| Q1 | Who covers QA during Omar's parental leave (from the 20th), including testing read-only offline in the hardening window and both iPad split-view flag states | Omar Haddad | 00:36:24; 00:44:09 |
| Q2 | Is the web-to-mobile sync bug a launch blocker | Rosa Lindqvist | 00:40:39-00:40:45 |

## Needs confirmation

None.

---

0 items in "Needs confirmation".
