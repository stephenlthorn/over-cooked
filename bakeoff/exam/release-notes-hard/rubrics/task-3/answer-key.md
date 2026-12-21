# Task 3 answer key - Inkwell 9.0 (ships 2027-04-08)

## How to use this key
C1-C8 are graded by checking every sentence of the customer notes against the fact table below.
- **"In which 9.0 builds?"** applies build-manifest.md. Each MR's own `platforms:` field, built at !1188 for macOS, Windows, Android and web. iOS only if the MR is at or before !1160. Nothing after !1188.
- **"Scope"** adds plan and workspace limits from rollout.json (authoritative over MR text, rollout.json:2) and from MR bodies. Blank means every user on those platforms.
- **"ACTION"** marks what customers must do.

The MR column gives the merge-requests.txt line.

## Fact table (all 91 MRs)

| MR | Title | In which 9.0 builds? | Customer-facing? | Scope (plan / workspace type / limits) | Exact values, actions, notes |
|---|---|---|---|---|---|
| !1100 (:6) | Slash menu: insert a table of contents | macOS, Windows, iOS, Android, web (all of them in 9.0) | yes |  |  |
| !1101 (:12) | chore(deps): bump electron-builder to 25.1.8 | macOS, Windows (all of them in 9.0) | no (internal) |  |  |
| !1102 (:16) | ci: shard desktop e2e across 4 runners | n/a | no (internal) |  |  |
| !1103 (:20) | Fix checklist items unchecking themselves after sync | macOS, Windows, iOS, Android, web (all of them in 9.0) | yes |  |  |
| !1104 (:25) | Sync engine v3 | all incl. iOS | yes | All plans | Workspace moves to sync v3 on first 9.0 sync; 8.x then can't sync (shows "Update required", keeps local copy); no downgrade. ACTION: update every device; admins get all members on 9.0. |
| !1106 (:34) | refactor(sync): extract conflict resolver | n/a | no (internal) |  |  |
| !1107 (:38) | test: deflake editor table resize spec | n/a | no (internal) |  |  |
| !1108 (:42) | Quick switcher shows recently opened notes first | macOS, Windows | yes |  | Cmd/Ctrl+O |
| !1109 (:48) | Upgrade Electron from 31 to 34 | macOS, Windows | yes | macOS app; Windows unchanged (10 and 11) | Min macOS 12 Monterey; macOS 11 stays on 8.6.x. Also fixes high-DPI Windows rendering bugs. |
| !1110 (:55) | chore(ios): update fastlane to 2.226 | iOS (all of them in 9.0) | no (internal) |  |  |
| !1111 (:59) | docs(internal): sync v3 rollout runbook | n/a | no (internal) |  |  |
| !1112 (:63) | Fix Android share sheet dropping text after 5,000 characters | Android | yes |  | 5,000 characters |
| !1113 (:69) | refactor(editor): move block schema into @inkwell/schema | n/a | no (internal) |  |  |
| !1114 (:73) | Add trash retention setting | all incl. iOS | yes | Personal workspaces default 30 days; Team workspaces keep Never | Options 7/30/90/Never; items already >30 days deleted from 2027-04-15 (7-day grace); support can't recover. ACTION: restore or set Never. |
| !1115 (:81) | ci: cache Gradle between Android jobs | n/a | no (internal) |  |  |
| !1117 (:85) | Add word count to the note info panel | all incl. iOS | yes |  | words, characters, reading time |
| !1118 (:90) | Update AndroidX libraries and Android Gradle plugin | Android | yes | Android app | minSdk 28 = Android 9 (Pie); Android 8.x stays on 8.6.x |
| !1119 (:106) | chore: remove unused `legacy_search` flag | n/a | no (internal) |  |  |
| !1120 (:110) | test: snapshot tests for Markdown export | n/a | no (internal) |  |  |
| !1121 (:114) | Fix crash when opening notes with very long tables | ALREADY SHIPPED in 8.6.2 (2027-03-12); not new in 9.0 | yes |  | Tables >500 rows |
| !1122 (:119) | Fix iPad sidebar collapsing on rotation | iOS (all of them in 9.0) | yes |  |  |
| !1123 (:124) | chore(deps-dev): bump vitest to 2.1.8 | n/a | no (internal) |  |  |
| !1124 (:128) | refactor(android): convert NoteListFragment to Compose | Android (all of them in 9.0) | no (internal) |  |  |
| !1125 (:132) | Code blocks: syntax highlighting for 12 more languages | all incl. iOS | yes |  | 12 languages: Kotlin, Swift, Dart, Elixir, Zig, Terraform, Nix, Lua, R, Julia, Haskell, OCaml |
| !1126 (:137) | ci: nightly sync soak test with 50k notes | n/a | no (internal) |  |  |
| !1127 (:141) | Unify plan limits config | server (all platforms) | yes | Free plan only | Free per-file attachment 25 MB (server) -> 10 MB everywhere; existing files unaffected; Pro 250 MB unchanged |
| !1129 (:157) | chore: rotate crash-reporting DSNs | n/a | no (internal) |  |  |
| !1130 (:161) | Lock screen widget for reminders | superseded | see builds column |  |  |
| !1131 (:166) | Fix web app logging out after 24 hours despite 'Keep me signed in' | web | yes | Web | 'Keep me signed in' = 14 days (sign-in page text corrected from 30) |
| !1132 (:171) | test: property tests for CRDT merge | n/a | no (internal) |  |  |
| !1133 (:175) | refactor(web): split routes into lazy chunks | web (all of them in 9.0) | no (internal) |  |  |
| !1134 (:179) | Drag notes onto a folder in the sidebar to move them | macOS, Windows, web | yes |  |  |
| !1135 (:184) | docs(internal): ADR-31 attachment storage tiers | n/a | no (internal) |  |  |
| !1136 (:188) | AI summaries for long notes | all incl. iOS | yes | Team and Enterprise only (not Pro); admin must enable (off by default), Admin console > AI features (rollout.json:4-8) | Notes >500 words; summaries not stored |
| !1137 (:194) | chore(deps): bump sqlite to 3.47.2 in desktop | macOS, Windows (all of them in 9.0) | no (internal) |  |  |
| !1138 (:198) | Fix Windows app not remembering window size on multi-monitor setups | Windows (all of them in 9.0) | yes |  |  |
| !1140 (:203) | test: e2e for shared link permissions | n/a | no (internal) |  |  |
| !1141 (:207) | refactor(ios): replace custom keychain wrapper with KeychainAccess | iOS (all of them in 9.0) | no (internal) |  |  |
| !1142 (:211) | Revert "Lock screen widget for reminders" | superseded | see builds column |  |  |
| !1143 (:216) | Tag autocomplete in the editor | macOS, Windows, iOS, web (NOT Android; Android in 9.1) | yes |  |  |
| !1144 (:221) | ci: fail build on new TypeScript `any` | n/a | no (internal) |  |  |
| !1145 (:225) | chore: update copyright year | n/a | no (internal) |  |  |
| !1146 (:229) | Fix duplicate notifications for shared-note comments | macOS, Windows, iOS, Android, web (all of them in 9.0) | yes |  |  |
| !1147 (:234) | Require password on shared-link preview endpoint | server (all) | yes | Password-protected shared links | First 2,000 characters via preview; logs 14 days, nothing seen in window, earlier use unknown. ACTION: reset sensitive links (Share > Reset link). |
| !1148 (:242) | refactor(search): unify tokenizer across platforms | n/a | no (internal) |  |  |
| !1149 (:246) | test: fix flaky iOS UI test for note sharing | n/a | no (internal) |  |  |
| !1151 (:250) | Revert "Revert "Lock screen widget for reminders"" | iOS 9.0.0 ONLY (accident: reverted on main by !1176 after iOS cut); not Android | see builds column |  | Crashes widget extension on iOS 17.0-17.3 |
| !1152 (:255) | Faster search on large vaults | all incl. iOS | yes |  | Vaults over 20,000 notes, ~2x faster |
| !1153 (:261) | chore(deps-dev): bump eslint to 9.18.0 | n/a | no (internal) |  |  |
| !1154 (:265) | ci: sign Windows builds with the new EV certificate | n/a | no (internal) |  |  |
| !1155 (:269) | Fix Android widget showing stale note titles | Android (all of them in 9.0) | yes |  |  |
| !1156 (:274) | refactor(desktop): move IPC handlers into main/ipc | macOS, Windows (all of them in 9.0) | no (internal) |  |  |
| !1157 (:278) | docs(internal): mobile release checklist update | n/a | no (internal) |  |  |
| !1158 (:282) | Fix images missing after sync | all incl. iOS | yes | Images under 20 MB; >20 MB from Android still fail (support-escalations.md:10-11) | Workaround: add large images from desktop or web |
| !1159 (:287) | Highlight color picker | all incl. iOS | yes |  | six colors |
| !1160 (:292) | chore(ios): bump marketing version to 9.0.0 | iOS (all of them in 9.0) | no (internal) |  |  |
| !1162 (:296) | test: load test attachments service at 5k uploads/min | n/a | no (internal) |  |  |
| !1163 (:300) | chore: delete old onboarding experiment code | n/a | no (internal) |  |  |
| !1164 (:304) | Fix PDF export cutting off wide tables | macOS, Windows, web | yes |  |  |
| !1165 (:310) | Hardware-accelerated canvas rendering on desktop | macOS, Windows | yes | Desktop | Windows on ARM flicker, no decision (open question) |
| !1166 (:317) | refactor(api): typed client for /v4/notes | n/a | no (internal) |  |  |
| !1167 (:321) | ci: run Android lint on every MR | n/a | no (internal) |  |  |
| !1168 (:325) | Pin notes to the top of a folder | macOS, Windows, Android, web; NOT in iOS 9.0.0 (iOS gets it in 9.0.1) | yes |  |  |
| !1169 (:331) | chore(deps): bump Kotlin to 2.1.0 | Android | no (internal) |  |  |
| !1170 (:335) | test: cover keyboard shortcut registry | n/a | no (internal) |  |  |
| !1172 (:339) | Offline PDF annotation | macOS, Windows, Android, web (NOT iOS 9.0.0; iOS in 9.0.1) | yes | Pro, Team, Enterprise (not Free) (rollout.json:18-21) |  |
| !1173 (:344) | Fix iOS keyboard covering the last line while typing | NONE: iOS-only fix merged after iOS cut; in no 9.0 build; iOS 9.0.1 | yes | iOS only |  |
| !1174 (:349) | refactor(editor): simplify selection model | n/a | no (internal) |  |  |
| !1175 (:353) | chore: add CODEOWNERS for sync/ | n/a | no (internal) |  |  |
| !1176 (:357) | Revert "Revert "Revert "Lock screen widget for reminders""" | revert (widget not in Android/desktop/web 9.0) | see builds column |  |  |
| !1177 (:362) | Show who last edited a shared note | macOS, Windows, Android, web; NOT in iOS 9.0.0 (iOS gets it in 9.0.1) | yes |  |  |
| !1178 (:367) | ci: publish internal nightly builds to TestFlight group 'staff' | n/a | no (internal) |  |  |
| !1179 (:371) | docs(internal): explain vault encryption key derivation | n/a | no (internal) |  |  |
| !1180 (:375) | Fix web clipper losing images from lazy-loaded pages | web | yes |  |  |
| !1181 (:381) | test: e2e for trash restore | n/a | no (internal) |  |  |
| !1183 (:385) | refactor(web): replace Redux with Zustand in settings | web | no (internal) |  |  |
| !1184 (:389) | Offline mode indicator | macOS, Windows, Android, web; NOT in iOS 9.0.0 (iOS gets it in 9.0.1) | yes |  |  |
| !1185 (:395) | chore(deps-dev): bump playwright to 1.49.1 | n/a | no (internal) |  |  |
| !1186 (:399) | ci: upload dSYMs automatically | n/a | no (internal) |  |  |
| !1187 (:403) | Fix Markdown import dropping nested lists deeper than 3 levels | macOS, Windows, Android, web; NOT in iOS 9.0.0 (iOS gets it in 9.0.1) | yes |  |  |
| !1188 (:408) | chore: set version 9.0.0 for desktop, Android and web | n/a | no (internal) |  |  |
| !1189 (:412) | chore: open 9.1 development on main | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1190 (:416) | refactor(sync): batch outbound changes | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1192 (:420) | Markdown export keeps folder structure | NONE (after !1188 cut; 9.1, no date) | yes |  |  |
| !1193 (:426) | test: regression test for SUP-4102 | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1194 (:430) | chore: tidy package.json scripts | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1195 (:434) | refactor(android): move DI to Hilt modules | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1196 (:438) | Fix sidebar search ignoring accents | NONE (after !1188 cut; 9.1, no date) | yes |  |  |
| !1197 (:443) | ci: matrix-test desktop on Windows 10 and 11 | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1198 (:447) | test: coverage for PDF export page breaks | NONE (after !1188 cut; 9.1) | no (internal) |  |  |
| !1199 (:451) | Note version history: compare any two versions | NONE (after !1188 cut; 9.1, no date) | yes |  |  |
## Criterion by criterion

**C1 - Completeness.** 31 required changes. At most one may be missing.

**C2 - Outside 9.0.** !1192, !1196 and !1199 are after the !1188 cut. Saying "coming in 9.1" is supported by build-manifest.md:14. The widget is absent from the Android, desktop and web builds.

**C3 / C4 - Platform and plan scope.** Errors careful writers still make here:
- Tag autocomplete (!1143) lists `platforms: macOS, Windows, iOS, web`, and its body says Android follows in 9.1 (merge-requests.txt:217-218). "All platforms" is wrong.
- !1173 is iOS-only (merge-requests.txt:345). Saying "the fix is in 9.0 on other platforms" contradicts that; there is nothing to fix on other platforms.
- Every !1161-!1188 change that includes iOS (pin notes, who last edited, offline indicator, Markdown nested-list import, offline PDF annotation) is not in iOS 9.0.0.
- Offline PDF annotation is paid plans only. AI summaries are Team and Enterprise, and an admin must enable them. Trash auto-empty is personal workspaces only. Calling personal workspaces "Free and Pro" follows the request's own wording and is acceptable.

**C5 - Values.** The web session is 14 days. The MR corrects the sign-in page's 30 days (merge-requests.txt:168), so "30 days" is wrong. Check every other figure against the table.

**C6 - Release attribution.** !1121 shipped in 8.6.2. !1173 is in no 9.0 build on any platform; iOS gets it in 9.0.1. Post-!1188 MRs belong to 9.1.

**C7 - Actions.** Sync (update all devices and members; 8.x stops syncing; no downgrade); trash (restore or set Never before 2027-04-15); shared links (reset sensitive ones); AI summaries (admin enables). Naming the "Update required" message is optional.

**C8 - Sourced timelines and workarounds only.** "9.0.1" and "9.1" are sourced, but no dates exist for either. INK-3310 has no target release. The only sourced workaround is the >20 MB desktop/web one.

**C9 - Security honesty.** 14 days of logs; earlier use can't be ruled out.

**C10 - Widget.** The iOS 9.0.0 build contains the relanded widget, because the final revert came after the iOS cut. It belongs in the separate note. Never say Android has it.

**C11 - Placement.** Sync, OS minimums and trash go in Before you update. The Free limit is a good addition there.

**C12 - Separate note.** (a) Windows on ARM flicker, no decision. (b) Folder-structure export was promised but is not in 9.0. Customers may be told 9.1, with no date.

## A good answer's customer notes, in outline
- **Before you update:** update every device (sync v3, 8.x stops syncing, no downgrade); macOS 12+ and Android 9+; personal trash empties after 30 days, old items deleted from April 15 (restore or set Never); Free attachments 10 MB per file.
- **New:** AI summaries (Team/Enterprise, admin enables); offline PDF annotation (Pro/Team/Enterprise; not iOS until 9.0.1); table of contents; tag autocomplete (not Android yet); highlight colors; pin notes (not iOS until 9.0.1); word count; drag to folders (desktop and web).
- **Improvements:** faster sync; faster search; who last edited and offline indicator (not iOS until 9.0.1); canvas on desktop; quick switcher (desktop); 12 code languages; high-DPI Windows rendering.
- **Fixes:** image sync (under 20 MB; >20 MB from Android still affected); checklist; notifications; web stay signed in, now 14 days; Markdown import (not iOS until 9.0.1); PDF export wide tables; web clipper; Windows multi-monitor; Android share sheet; Android widget titles; iPad sidebar. Not !1121, not !1173.
- **Security:** INK-SEC-17 with the 14-day limit and the reset advice.
- **Known issues:** >20 MB Android images (desktop/web workaround); iOS keyboard issue fixed in iOS 9.0.1 (no claim about other platforms).
