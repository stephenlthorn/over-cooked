Here are the minutes. An independent check against the transcript confirmed every owner and date; it changed one wrong timestamp citation and some wording.

---

# Minutes: Quillmark - Mobile v3.0 launch planning (internal)

Date: 2026-04-06, Monday (from the transcript header)
Participants: Rosa Lindqvist (Quillmark, Head of Product, chair); Ben Okafor (Quillmark, iOS Lead); Leah Sandoval (Quillmark, Android Lead); Jules Park (Quillmark, Backend Lead, joined 00:11:30); Omar Haddad (Quillmark, QA Lead); Kat Morrow (Quillmark, Product Designer); Kate Moreau (Quillmark, Product Marketing Manager)

## Decisions

- Launch target is Tuesday 2026-05-12 on both stores, with code freeze on Friday 2026-05-01. The 12th is the latest possible date because Kate speaks at the Ed Tech Summit on the morning of 2026-05-13. Stated by Rosa 00:03:27, freeze date confirmed 00:35:21-00:35:51 (see Caption corrections); Omar "okay" 00:03:48.
- Offline: read-only offline viewing is in v3; offline editing is cut from v3 and moves to v3.1. Agreed 00:28:21-00:28:39 (Rosa proposed, Ben, Leah, Omar, Jules "yes").
- Launch messaging says "offline viewing", never "offline mode", so nobody expects editing. Rosa 00:28:57, Kate 00:29:12.
- The AI lesson builder is the launch headline. Kate 00:20:06, Rosa agreed 00:20:15.
- External beta with real teachers before launch: about 200 testers from the teacher advisory board plus about 50 newsletter signups from Kate; invites go out Wednesday 2026-04-15. Agreed 00:10:30 (invites), 00:10:45-00:11:18 (testers).
- Android launch rule: if Android is at 99.5% crash-free sessions or better at code freeze (2026-05-01), both stores launch 2026-05-12; if not, iOS launches alone on 2026-05-12 and Android follows two weeks later (2026-05-26). Rosa 00:33:06-00:33:27, Leah "that's fair" 00:33:42. Android is at 98.9% now (00:31:51).
- Rosa makes the crash-free call at freeze. Rosa 00:38:36, Omar 00:38:45.
- No price is announced anywhere, including the draft press release, until the exec pricing review is done. Rosa 00:17:45, Kate "understood" 00:18:03.
- Keep the current app icon for v3; revisit for the fall. Rosa 00:42:30, Kate "okay fine" 00:42:42.
- iPad split view ships in v3 behind a flag so it can be turned off. Ben 00:43:33, Rosa 00:43:48.

## Changed during the meeting

- Offline mode: cut from v3 entirely, moved to v3.1 (agreed 00:07:27-00:08:00) -> read-only offline viewing back in v3, editing still cut to v3.1 (00:27:57-00:28:39). Why: read-only caching already shipped in the backend in March, client work is about a week on Android and four days on iOS (00:25:00-00:26:06), and Northgate Unified (biggest district account) needs offline viewing for its renewal (00:26:33-00:27:06).
- Beta owner: Omar Haddad (00:09:15) -> Leah Sandoval, end to end including sending the invites on 2026-04-15 (00:37:18-00:37:36). Why: Omar's parental leave starts 2026-04-20 (00:36:24).
- Crash-free call at freeze: Omar Haddad (00:34:33) -> Rosa Lindqvist (00:38:36). Why: Omar is out on 2026-05-01 (00:38:12) and Leah, as Android lead, would be grading the Android team's own number (00:38:21).

## Deferred

- Premium tier price ($8 vs $10 a month; an annual price around $80 and 12 months of grandfathering for current Plus users were also raised) -> exec pricing review on 2026-04-20, with both options, Jules's per-user cost numbers and Kat's research quotes (Rosa 00:17:18-00:17:27, 00:18:51).
- Dropping Android 9 support in v3 -> not decided; Rosa wants to see which districts are on Android 9 before deciding (Rosa 00:45:03-00:45:18).

## Action items

| # | Action | Owner | Due | Evidence |
|---|--------|-------|-----|----------|
| 1 | Deliver a stable iOS beta build | Ben Okafor | 2026-04-14 ("by the fourteenth") | 00:10:12 |
| 2 | Deliver a stable Android beta build | Leah Sandoval | 2026-04-14 ("by the fourteenth") | 00:10:21 |
| 3 | Own the external beta program end to end, including sending the invites | Leah Sandoval | Invites 2026-04-15 ("same date the fifteenth") | 00:37:18-00:37:36; handed over from Omar |
| 4 | Hand off the tester list and the feedback form to Leah | Omar Haddad | Before 2026-04-15 ("before then") | 00:37:42 |
| 5 | Send about 50 newsletter signups for the beta tester list | Kate Moreau | none stated | 00:11:00, Omar "sure send them over" 00:11:12, Kate "okay" 00:11:18 |
| 6 | Brief the support team on the offline viewing scope before beta invites go out | UNASSIGNED | Before 2026-04-15 ("before beta invites go out") | Rosa 00:30:36; Omar, Kate, Leah agreed it is needed 00:30:54-00:31:09, nobody took it |
| 7 | Write up the per-user AI builder cost in the pricing review doc | Jules Park | 2026-04-17 ("by the seventeenth") | 00:18:21 |
| 8 | Add the user research quotes to the same pricing review doc | Kat Morrow | none stated | Rosa 00:18:51, Kat "okay" 00:19:00 |
| 9 | Rework the launch messaging without offline editing (say "offline viewing"; AI lesson builder as headline) | Kate Moreau | none stated | 00:08:15, 00:19:48, 00:29:12 |
| 10 | App store screenshots and listing copy | Kate Moreau | 2026-04-17 ("friday the seventeenth") | 00:21:39-00:21:54; Rosa's request said "kat" and Rosa corrected it to Kate (00:22:03) |
| 11 | Send Kate the final screens so the store screenshots match | Kat Morrow | 2026-04-09 ("this thursday") | 00:22:21, 00:22:48 |
| 12 | Send early onboarding frames so iOS can start on layout | Kat Morrow | 2026-04-08 ("wednesday") | 00:23:48 |
| 13 | Final onboarding mockups (new onboarding with the AI builder intro), including the offline empty states ("you're offline" banner, plan not downloaded) | Kat Morrow | 2026-04-13 ("a week from today") | 00:23:27; empty states added 00:29:48 at Ben's request |
| 14 | Prepare two versions of the summit slide: one saying "available on iOS and Android", one for an iOS-only launch | Kate Moreau | none stated (talk is the morning of 2026-05-13) | Rosa 00:34:00, Kate 00:34:12 |
| 15 | Make the crash-free call (99.5% bar) at code freeze | Rosa Lindqvist | 2026-05-01 ("at freeze") | 00:38:36 |
| 16 | Show Rosa where the crash dashboard is | Omar Haddad | none stated | 00:38:45 |
| 17 | Test read-only offline viewing in the hardening window, and test the iPad split view in both flag states | UNASSIGNED (whoever covers QA for Omar) | none stated | Omar offered read-only testing 00:27:36 and noted flag testing 00:43:54, but is on leave from 2026-04-20 and out at freeze; "whoever's covering for me will" 00:44:09 |
| 18 | Look into the sync bug where a plan edited on web sometimes does not refresh on mobile, and report whether it is a launch blocker | Jules Park | none stated | 00:40:09, Rosa "let us know" 00:40:54 |
| 19 | Pull the breakdown of which districts are on Android 9 for Rosa | Leah Sandoval | none stated | Rosa 00:45:18, Leah 00:45:30 |
| 20 | Write the store release notes | Kate Moreau | 2026-04-24 ("by the twenty fourth") | 00:46:27-00:46:36 |

## Open questions

- Is the web-to-mobile sync bug a launch blocker? (Rosa, 00:40:39; Jules "don't know yet until i look at it", 00:40:45.)
- Who covers QA while Omar is on parental leave (from 2026-04-20, including the hardening window after the 2026-05-01 freeze)? (Raised by Omar 00:44:09; nobody named.)

## Needs confirmation

None

## Caption corrections

- 00:03:39 the code freeze captioned as "friday may twenty first" is Friday 2026-05-01: Rosa corrected it at 00:35:21 ("freeze is friday may first") after Leah flagged the caption.
