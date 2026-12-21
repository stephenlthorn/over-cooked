## Part 1 - Release notes (customer-facing, ready to publish)

### Version A - Blog, and in-app What's New on Mac, Windows, Android and web

# Inkwell 9.0 - April 8, 2027

## Before you update
- **Update every device you use, and admins, get your whole team onto 9.0.** 9.0 brings the new sync engine we announced in 8.6: fewer conflicts and much less data to download when you reconnect. On first launch, 9.0 converts the notes stored on your device to the new format, and a workspace switches to the new sync engine the first time any 9.0 app syncs it. From then on, devices still on 8.x can't sync that workspace: they show "Update required" and keep only the copy already on that device, and anything edited there stays on that device until it's updated. There's no going back: 8.x can't open notes converted by 9.0, and a workspace can't be switched back. Team and Enterprise admins: make sure every member updates all their devices. On Android, 9.0 rolls out gradually through Google Play.
- **Macs on macOS 11 Big Sur or earlier, and Android devices on Android 8, can't update to 9.0.** The Mac app now needs macOS 12 Monterey or later, and the Android app needs Android 9 or later. These devices stay on 8.6.x, so once your workspace moves to the new sync engine they will stop syncing it (see above). Windows requirements are unchanged (Windows 10 and 11).
- **Trash now empties itself after 30 days in personal workspaces.** Until now, trash was never emptied automatically. Items already in your personal trash that are older than 30 days will be permanently deleted starting April 15, 2027, and support can't recover them. To keep them, restore them before then, or set Settings > Trash > "Empty trash automatically after" to Never. You can also choose 7, 30 or 90 days. Team workspaces keep Never as the default; admins can change it in the admin console.
- **Free plan: the per-file attachment limit is now 10 MB everywhere.** It was 25 MB on desktop and web and 10 MB in the mobile apps. Files you've already uploaded aren't affected. Pro keeps its 250 MB limit.

## Security
- Fixed an issue where the link preview shown in chat apps for a password-protected shared link could include the start of the note without asking for the password. The fix is on our servers, so it applies as soon as 9.0 is live, whatever version you use. Our logs for the last 14 days show no such requests other than from the person who reported it; we can't tell whether it happened before that. If a password-protected link contains sensitive content, we recommend resetting it (Share > Reset link), which stops the old URL from working.

## New
- **AI summaries (Team and Enterprise).** A Summarize button on notes longer than 500 words gives you a quick summary. Summaries are generated on our servers and aren't stored after you close the panel. Off by default: admins turn it on in Admin console > AI features.
- **Offline PDF annotation (Pro, Team and Enterprise).** Highlight, underline, draw and comment on PDFs while offline. Annotations sync when you're back online.
- **Table of contents.** Type /toc to insert a table of contents built from your note's headings. It updates as you edit. All platforms.
- **Pin notes to the top of a folder.** Right-click (or long-press) a note and choose Pin. All platforms.
- **Highlight colors.** Choose from six highlight colors instead of only yellow. All platforms.
- **Tag autocomplete.** Type # to pick from your existing tags. Mac, Windows, iPhone, iPad and web; Android in 9.1.
- **Word count.** The note info panel now shows words, characters and estimated reading time. All platforms.
- **Drag notes onto a folder to move them (Mac, Windows and web).** Works with several selected notes at once.

## Improvements
- Search results appear about twice as fast in vaults with more than 20,000 notes.
- Shared notes show who edited them last, and when, in the header.
- A small cloud icon shows when you're offline and have changes waiting to sync.
- Code blocks now highlight Kotlin, Swift, Dart, Elixir, Zig, Terraform, Nix, Lua, R, Julia, Haskell and OCaml.
- Scrolling long drawing and handwriting canvases is much smoother on Mac and Windows.
- The quick switcher (Cmd/Ctrl+O) lists your recent notes before search results (Mac and Windows).

## Fixes
- Fixed images added on one device sometimes showing as a gray box on other devices. Images over 20 MB added from Android can still show as gray boxes; see Known issues.
- Fixed checked checklist items becoming unchecked when the same note was edited on another device.
- Fixed getting one notification per device for each comment on a shared note. You now get one per comment.
- Fixed the web app signing you out after 24 hours even with "Keep me signed in" selected. It now keeps you signed in for 14 days, and the sign-in page now says 14 days.
- Fixed PDF export cutting off wide tables (Mac, Windows and web).
- Fixed Markdown import dropping nested lists deeper than 3 levels.
- Fixed the web clipper missing images on pages that load images as you scroll.
- Fixed several rendering issues on high-DPI displays on Windows.
- Fixed the Windows app not restoring its window size and position on the right monitor.
- Fixed text being cut off after 5,000 characters when sharing into Inkwell on Android.
- Fixed the Android "Recent notes" home screen widget showing old titles after a note was renamed.
- Fixed the iPad sidebar collapsing when you rotated the iPad.

## Known issues
- Images over 20 MB added from Android may still show as a gray box on other devices. Until this is fixed, add large images from desktop or web instead.
- On Windows on ARM devices, canvases may flicker while scrolling.

## Coming to iPhone and iPad in 9.0.1
The iOS and iPadOS 9.0 update doesn't include these yet: pinned notes, offline PDF annotation, who-edited-last in shared notes, the offline indicator, and the Markdown import fix. They arrive in 9.0.1, along with a fix for the keyboard covering the line you're typing.

## Coming in 9.1
- Markdown export that keeps your folder structure. We announced this for 9.0, but it didn't make it into this release.
- Tag autocomplete on Android.

---

### Version B - In-app What's New on iPhone and iPad (iOS 9.0.0)

# Inkwell 9.0

## Before you update
- **Update every device you use, and admins, get your whole team onto 9.0.** 9.0 brings our new sync engine: fewer conflicts and much less data to download when you reconnect. Once any 9.0 app syncs a workspace, devices still on 8.x can't sync it anymore, and there's no going back. Macs on macOS 11 or earlier and Android devices on Android 8 can't update to 9.0, so they will stop syncing once your workspace moves over.
- **Trash now empties itself after 30 days in personal workspaces.** Items already in your personal trash that are older than 30 days will be permanently deleted starting April 15, 2027, and support can't recover them. Restore them before then, or set Settings > Trash > "Empty trash automatically after" to Never. Team workspaces keep Never as the default.
- **Free plan: the per-file attachment limit is 10 MB on every platform.** Files you've already uploaded aren't affected.

## Security
- Fixed an issue where link previews for password-protected shared links could include the start of the note without the password. If such a link contains sensitive content, we recommend resetting it (Share > Reset link).

## New
- **AI summaries (Team and Enterprise).** Summarize notes longer than 500 words. Admins turn it on in Admin console > AI features.
- **Table of contents.** Type /toc to insert one built from your headings.
- **Tag autocomplete.** Type # to pick from your existing tags.
- **Highlight colors.** Six colors instead of only yellow.
- **Word count** in the note info panel, with reading time.

## Improvements
- Faster search in vaults with more than 20,000 notes.
- Code blocks highlight 12 more languages.

## Fixes
- Fixed images sometimes showing as a gray box after syncing.
- Fixed checklist items unchecking themselves after sync.
- Fixed duplicate notifications for comments on shared notes.
- Fixed the iPad sidebar collapsing on rotation.

## Coming in 9.0.1
Pinned notes, offline PDF annotation, who-edited-last in shared notes, the offline indicator, and a fix for the keyboard covering the line you're typing.

---

## Part 2 - Review before publishing (for you, not customers)

### Needs your decision
- **The approved iOS 9.0.0 build contains the lock screen reminders widget that was pulled (!1130 -> !1142 -> !1151 -> !1176).** iOS was cut at !1160, after the re-land (!1151) and before the final revert (!1176). The revert says the widget crashes the widget extension on iOS 17.0-17.3 (the battery problem was on Android). It's client-side only with no server flag, so it can't be turned off remotely. Notes don't mention it. Decide whether to resubmit iOS, or accept it and prepare support. Desktop/Android/web builds don't include it.
- **Sync v3 vs. devices that can't get 9.0 (!1104, !1109, !1118).** macOS 11 Macs and Android 8 devices stay on 8.6.x and will lose sync once any 9.0 client upgrades the workspace. Android's Play staged rollout means some up-to-date Android users won't have 9.0 on day one either, while desktop/web may upgrade their workspace on April 8. Draft states this plainly. Confirm the wording with the sync team, and whether there is anything those users can do (export? web app?) that we can add.
- **Markdown export that keeps folders (!1192) is NOT in 9.0.** It merged after the !1188 cut; the 8.6 notes promised it "Coming in 9.0" and PM asked it be in 9.0. Draft says it moved to 9.1. If release eng rebuilds to include it, swap this into New.
- **Hardware-accelerated canvas (!1165) flickers on Windows on ARM**, no decision recorded. It is in the desktop build, so the draft lists the improvement and a known issue. If you pull it, remove both lines.
- **Trash retention (!1114)** - permanent deletion starting April 15 for personal-workspace items older than 30 days. Put second in Before you update. Consider an email to affected users too.
- **Security (!1147)** - internal ID, the 2,000-character detail and the endpoint path are left out. No embargo or CVE is mentioned in the input; check with security before the blog post goes out. "Whatever version you use" is my reading of "needs no client update".
- **AI summaries (!1136)** - MR says Pro, on by default; rollout.json (authoritative) says Team/Enterprise only, admin default off. Draft follows rollout.json. Check whether the server-side processing needs a privacy/subprocessor update.
- **"Coming in 9.0.1" / "Coming in 9.1" sections** are commitments: 9.0.1 has no date, and the 9.1 items come from the manifest (post-!1188 MRs go to 9.1) and !1143 (Android tag autocomplete). Remove if you don't want to promise. I didn't list the accent-insensitive search fix (!1196, target 9.1) or the widget there.
- **"Keep me signed in" (!1131)** - the sign-in page promised 30 days; the real limit is 14. Draft frames it as a fix and notes the corrected text. Some users may see this as a reduction.
- **Free attachment limit (!1127)** - labelled a refactor, but it lowers the Free per-file limit from 25 MB to 10 MB on desktop/web. Treated as breaking.

### Left out on purpose
- !1130, !1142, !1151, !1176 - lock screen widget added, reverted, re-landed, reverted (net: not in desktop/Android/web; see the iOS item above).
- !1121 - big-table crash fix already shipped in 8.6.2.
- !1173 - iOS-only keyboard fix merged after the iOS cut; mentioned only as coming in 9.0.1.
- Merged after !1188 and not in any 9.0 build: !1189, !1190, !1192 (see above), !1193, !1194, !1195, !1196 (accent search, target 9.1), !1197, !1198, !1199 (compare any two versions).
- !1160, !1188 - version bumps.
- !1119, !1163 - removed unused flag / experiment code, no behavior change.
- !1101, !1110, !1137, !1169 - build tooling and dependency patch updates with no user-visible change; !1123, !1153, !1185 - dev dependencies.
- !1102, !1115, !1126, !1144, !1154 (same publisher name), !1167, !1178, !1186 - CI.
- !1107, !1120, !1132, !1140, !1149, !1162, !1170, !1181 - tests.
- !1106, !1113, !1124, !1133, !1141, !1148, !1156, !1166, !1174, !1183 - refactors, no behavior change.
- !1111, !1135, !1157, !1179 - internal docs; !1129, !1145, !1175 - chores.

### Assumptions and gaps
- Shipped scope per platform is from build-manifest.md: desktop/Android/web at !1188, iOS at !1160 (MRs listed after !1160 are not in iOS 9.0.0). Plan availability is from rollout.json.
- Wrote two versions because the iOS build is missing several features; Version B is for the iOS in-app What's New. Use Version A for the blog.
- Moved Security right after Before you update (8.6 had it after Fixes). Added Known issues and "Coming in" sections (8.6 had "Coming in 9.0").
- Connected sync v3 to the 8.6 "Coming in 9.0" promise.
- Free/Pro attachment limits for Team/Enterprise aren't in the input, so I didn't mention them.
- "Scrolling long canvases is much smoother" and "about twice as fast" are kept as stated in the MRs; there are no exact figures.
