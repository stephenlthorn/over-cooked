# Inkwell 9.0 - April 8, 2027

## Before you update
- **Update every device to 9.0. Older versions can't sync once your workspace moves to the new sync engine.** A workspace switches to the new engine the first time any 9.0 app syncs it. After that, devices still on 8.x show "Update required" and keep only the copy already on that device; anything edited there stays on that device until it is updated. There is no going back: 8.x can't open a vault that 9.0 has converted. Team and Enterprise admins: get every member onto 9.0. All platforms.
- **The Mac app now needs macOS 12 Monterey or later.** Macs on macOS 11 Big Sur or earlier aren't offered 9.0 and stay on 8.6.x, so they can't sync once your workspace moves to the new sync engine, and anything edited on that Mac after that stays on it. Update macOS to keep syncing on that Mac.
- **The Android app now needs Android 9 or later.** Devices on Android 8.x aren't offered 9.0 and stay on 8.6.x, so they can't sync once your workspace moves to the new sync engine, and anything edited on them after that stays on that device.
- **Trash now empties itself after 30 days in personal workspaces.** Until now, trash was never emptied automatically. Items already in your trash for more than 30 days will be permanently deleted starting April 15, 2027, and support can't recover them. To keep them, restore them before then, or set Settings > Trash > "Empty trash automatically after" to Never (the other choices are 7, 30 and 90 days). Team workspaces keep Never as the default; admins can change it in the admin console.
- **Free plan: attachments are now limited to 10 MB per file on every platform.** Until now, some platforms allowed up to 25 MB. Files you've already uploaded aren't affected.

## New
- **A faster, more reliable sync engine.** Fewer sync conflicts and much less data to download when you reconnect. All platforms.
- **AI summaries (Team and Enterprise).** A Summarize button on notes longer than 500 words. Summaries are generated on our servers and aren't stored after you close the panel. Off until an admin turns it on in Admin console > AI features. All platforms.
- **Offline PDF annotation (Pro, Team and Enterprise).** Highlight, underline, draw and comment on PDFs while offline; annotations sync when you're back online. Mac, Windows, Android and web; coming to iOS in 9.0.1.
- **Table of contents.** Type /toc to insert a table of contents built from your headings. It updates as you edit. All platforms.
- **Tag autocomplete.** Type # to pick from your existing tags. Mac, Windows, iOS and web; Android follows in 9.1.
- **Pin notes.** Right-click (or long-press) a note and choose Pin to keep it at the top of its folder. Mac, Windows, Android and web; coming to iOS in 9.0.1.
- **Highlight colors.** Choose from six highlight colors instead of only yellow. All platforms.

## Improvements
- Search results appear about twice as fast in vaults with more than 20,000 notes. All platforms.
- The note info panel shows word and character counts and estimated reading time. All platforms.
- Code blocks highlight 12 more languages: Kotlin, Swift, Dart, Elixir, Zig, Terraform, Nix, Lua, R, Julia, Haskell and OCaml. All platforms.
- Shared notes show who edited them last, and when. Mac, Windows, Android and web; coming to iOS in 9.0.1.
- A small cloud icon shows when you're offline and have changes waiting to sync. Mac, Windows, Android and web; coming to iOS in 9.0.1.
- Drag one or more notes onto a folder in the sidebar to move them. Mac, Windows and web.
- The quick switcher (Cmd/Ctrl+O) lists your recent notes first. Mac and Windows.
- Drawing and handwriting canvases scroll much more smoothly on desktop. On Windows on ARM, canvases may flicker while scrolling. Mac and Windows.

## Fixes
- Fixed images added on one device sometimes showing as a gray box on other devices. Images over 20 MB added from Android can still show as gray boxes; add those from desktop or web for now. All platforms.
- Fixed checked checklist items unchecking themselves after the same note was edited on another device. All platforms.
- Fixed getting one notification per device for each comment on a shared note. You now get one. All platforms.
- Fixed "Keep me signed in" signing you out of the web app after 24 hours. It now keeps you signed in for 14 days, and the sign-in page now says 14 days instead of 30.
- Fixed Markdown import dropping nested lists more than 3 levels deep. Mac, Windows, Android and web; coming to iOS in 9.0.1.
- Fixed PDF export cutting off wide tables. Mac, Windows and web.
- Fixed the web clipper missing images on pages that load images as you scroll.
- Fixed long text shared into Inkwell from other apps being cut off after 5,000 characters on Android.
- Fixed the Recent notes home screen widget on Android showing old titles after a note was renamed.
- Fixed the iPad sidebar collapsing when you rotate the iPad.
- Fixed several rendering problems on high-DPI Windows displays.
- Fixed the Windows app not restoring its window size and position on the right monitor.

## Security
- Fixed an issue where the beginning of a note shared through a password-protected link could be read without the password. The fix is on our servers, so you don't need to update your apps for it. Our logs cover the last 14 days and show no such access other than by the person who reported it; we can't tell whether it happened before that. If a password-protected link contains sensitive content, reset it from Share > Reset link, which stops the old link from working.

## Coming in 9.1
- Markdown export that keeps your folder structure (Mac, Windows and web). We promised this for 9.0; it missed the 9.0 builds and is coming in 9.1.
- Tag autocomplete on Android.

---

## For the release manager (not for publication)

Not sure about these (MR, question, what I did):
- !1151 / !1176 (lock screen widget) - please decide before Thursday. The widget was relanded on 03-19 (!1151) and reverted again on 03-29 (!1176), but the iOS 9.0.0 build was cut at !1160 on 03-23, between the two. So the approved iOS build very likely contains the widget, including the crash in its widget extension on iOS 17.0 to 17.3 that caused the revert. rollout.json says the widget has no server flag, so it can't be turned off remotely. I left it out of the notes, because product moved it to 9.1. If you rebuild and resubmit iOS, the notes are right as written. If iOS ships as is, add under New: "**Lock screen widget for reminders (iOS).** See your next three reminders on the lock screen. Needs iOS 17 or later." Add under Before you update or Fixes a warning that on iOS 17.0 to 17.3 the widget can crash; the input gives no workaround and no fix date, so you would need to supply one.
- !1192 (Markdown export keeps folder structure): merged 04-03, after the !1188 cut, so not in 9.0 although the 8.6 notes promised it for 9.0. I said in Coming in 9.1 that it missed 9.0. If you pick it into 9.0 builds, move it to New and drop that line.
- !1104 (sync engine): the web app also deploys 9.0 on April 8, so I expect a workspace to switch as soon as anyone opens it on the web that day, while Android is on a staged rollout and iOS is a manual release. Members whose phones haven't received 9.0 yet will see "Update required" until they do. The input does not say how long the Play staged rollout takes. I told everyone to update every device and admins to get members onto 9.0, as the MR asks, but did not promise any timing.
- !1109 and !1118 (macOS 12 / Android 9 minimums) combined with !1104: Macs on macOS 11 and phones on Android 8.x stay on 8.6.x and so lose sync once their workspace switches. Neither MR says this outright; I derived it from the sync MR ("8.x clients can no longer sync it"). The input gives no workaround (such as using the web app), so I did not offer one.
- !1136 (AI summaries): the MR says all paid plans and on by default; rollout.json (which says it overrides MR descriptions) says Team and Enterprise only, off until an admin turns it on, with Pro removed on 03-30. I followed rollout.json. Pro users may have been told otherwise. Also: note content is sent to our servers to generate summaries. Check with legal/privacy whether the notes or the privacy policy need more than "generated on our servers and aren't stored after you close the panel".
- !1114 (trash): items older than 30 days in personal trash are permanently deleted from April 15, 2027 and support can't recover them. "Personal workspaces" covers Free and Pro individuals, as I read it. This is data deletion customers might miss; consider an email or in-app warning on top of the notes.
- !1127 (Free attachment limit): the MR says the server allowed 25 MB and the mobile apps 10 MB. I wrote "Until now, some platforms allowed up to 25 MB", because the input does not say which clients followed the server's 25 MB limit.
- !1165 (GPU canvas): QA found flicker on Windows on ARM; no decision on pulling it, and the signed desktop build includes it. I included the improvement with a flicker warning for Windows on ARM. Drop the warning if it is fixed or pulled.
- !1158 (images after sync): partly fixed; images over 20 MB from Android still fail (not in 9.0). I said so in the Fixes line with support's workaround.
- !1147 (security): I left out the endpoint, the chat-app previews and the 2,000-character figure, and wrote "the beginning of a note". No CVE was given. Confirm the reporter agreed to disclosure on the release date.
- !1131 (web sign-in): the sign-in page text changed from 30 to 14 days, and that is visible to users. I stated it.
- iOS 9.0.1 has no date, so I wrote "coming to iOS in 9.0.1" with no date. !1173 (iOS keyboard covering the last line) is iOS-only and missed the iOS build, so it is not mentioned at all.
- !1196 (accented search) and !1199 (compare versions) missed the cut; left out and not put in Coming in 9.1. The input sets 9.1 as the target for !1196 only, so I did not promise either.

Style departures:
- "Coming in 9.0" from 8.6 becomes "Coming in 9.1", and it says openly that the Markdown export promise slipped.
- Platform scope is stated on almost every note, because the iOS build is missing several items. Earlier notes did this only where the scope was limited. Single-platform notes (web sign-in, web clipper) name the platform in the sentence.
- The notes are longer than in earlier releases: 9.0 has more changes and five items in Before you update.

