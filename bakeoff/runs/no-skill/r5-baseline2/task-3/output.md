Here are the 9.0 notes for the blog and What's New. I wrote them against the build manifest and rollout.json, not the full merge list. iOS 9.0.0 was cut earlier (at !1160), so several items are marked "iPhone and iPad in 9.0.1". A few items need a decision from you before Thursday. They're listed after the notes.

---

# Inkwell 9.0 - April 8, 2027

## Before you update

- **Update all your devices to 9.0. Older versions stop syncing.** 9.0 brings a new sync engine. The first time any 9.0 app syncs a workspace, that workspace moves to the new sync format. From then on, devices still on Inkwell 8.x show "Update required" and stop syncing. They keep the copy already on the device, but anything you edit there stays on that device until you update it. This can't be undone. 8.x can't open a vault that 9.0 has converted, and a workspace can't go back to the old format.
  - **Before you update your first device, open Inkwell on each of your other devices and let it finish syncing.** That way no recent edits get stranded.
  - **Team and Enterprise admins:** the first member to sync a shared workspace with 9.0 moves it to the new format for everyone. Make sure everyone in your workspace updates to 9.0 on every device.
- **Macs need macOS 12 Monterey or later.** Macs on macOS 11 Big Sur or earlier won't be offered 9.0 and stay on 8.6. Once your workspace moves to the new sync format (see above), 8.6 on those Macs stops syncing. Use the web app on those Macs instead, or update macOS.
- **Android devices need Android 9 or later.** Devices on Android 8 won't be offered 9.0 in the Play Store and stay on 8.6. Like older Macs, they stop syncing once your workspace moves to the new format. Use the web app on those devices instead.
- **Personal workspaces: trash now empties itself after 30 days.** We added a new setting, **Settings > Trash > "Empty trash automatically after"**, with options of 7, 30 or 90 days, or Never. Personal workspaces start at **30 days**. Until now, trash was never emptied automatically.
  - Anything already in your trash for more than 30 days **will be permanently deleted starting April 15, 2027.** To keep those items, restore them before then, or set the option to **Never**.
  - **Support can't recover items once trash has emptied them.**
  - Team and Enterprise workspaces stay on Never. Workspace admins can change it in the admin console.
- **Free plan: files you attach can be at most 10 MB each.** The limit was already 10 MB in the mobile apps but 25 MB on desktop and the web. It's now 10 MB everywhere. Files you've already uploaded aren't affected. Pro and higher plans are unchanged.

## New

- **AI summaries (Team and Enterprise).** Notes longer than 500 words get a Summarize button. Summaries are generated on our servers and aren't stored after you close the panel. **They're off until an admin turns them on** in Admin console > AI features. All platforms.
- **Annotate PDFs offline (Pro, Team and Enterprise).** Highlight, underline, draw and comment on PDFs without a connection. Your annotations sync when you're back online. Mac, Windows, Android and web. iPhone and iPad get it in 9.0.1.
- **Table of contents.** Type `/toc` to insert a table of contents built from your note's headings. It updates as you edit. All platforms.
- **Highlight colors.** Pick from six highlight colors instead of only yellow. All platforms.
- **Tag autocomplete.** Type `#` to see your existing tags. Mac, Windows, iPhone, iPad and web. Android gets it in 9.1.
- **Word count.** The note info panel now shows words, characters and an estimated reading time. All platforms.
- **Pin notes.** Right-click a note (or long-press it on a phone or tablet) and choose Pin to keep it at the top of its folder. Mac, Windows, Android and web. iPhone and iPad get it in 9.0.1.
- **Drag notes onto folders.** Drag one or more notes onto a folder in the sidebar to move them. Mac, Windows and web.
- **See who last edited a shared note.** The header of a shared note shows "Edited by <name>, <time>". Mac, Windows, Android and web. iPhone and iPad get it in 9.0.1.
- **Offline indicator.** A small cloud icon appears when you're offline and have changes waiting to sync. Mac, Windows, Android and web. iPhone and iPad get it in 9.0.1.

## Improvements

- **A faster, more reliable sync engine.** Sync now runs into fewer conflicts and uses much less data when you reconnect. This is the sync engine we promised in 8.6. Read "Before you update" first.
- Search is about twice as fast in vaults with more than 20,000 notes.
- On desktop, the quick switcher (Cmd/Ctrl+O) now lists your recently opened notes before search results.
- Code blocks now highlight 12 more languages: Kotlin, Swift, Dart, Elixir, Zig, Terraform, Nix, Lua, R, Julia, Haskell and OCaml.
- On Mac and Windows, scrolling long drawing and handwriting canvases is much smoother because the GPU now does the drawing. On Windows on ARM, see Known issues.
- Sharper rendering on high-DPI Windows displays.

## Fixes

- Fixed images sometimes showing as gray boxes on your other devices. This covers images up to 20 MB. For larger images added from Android, see Known issues.
- Fixed checked checklist items unchecking themselves after the note was edited on another device.
- Fixed getting one notification per device for each comment on a shared note. You now get one per comment.
- Fixed "Keep me signed in" on the web signing you out after 24 hours. It now keeps you signed in for 14 days. The sign-in page used to say 30 days, which was wrong, and now says 14.
- Fixed PDF export cutting off wide tables. They now scale to fit the page. Mac, Windows and web.
- Fixed the web clipper missing images on pages that load images as you scroll.
- Fixed Markdown import dropping list items nested more than 3 levels deep. Mac, Windows, Android and web. iPhone and iPad get the fix in 9.0.1.
- Fixed text shared into Inkwell from other Android apps being cut off after 5,000 characters.
- Fixed the Android "Recent notes" home screen widget showing old titles after you renamed a note.
- Fixed the iPad sidebar collapsing when you rotated the iPad.
- Fixed the Windows app not remembering its window size and position on multi-monitor setups.

## Security

- **We fixed an issue where password-protected shared links could show part of a note without the password.** The service that builds link previews (the previews you see when you paste a link into a chat app) returned the first 2,000 characters of a password-protected note without asking for the password. The fix is on our servers from April 8, so you don't need to update anything for it. We keep access logs for this service for 14 days. In that window we found no requests to password-protected links except from the person who reported the issue. We can't tell whether it was used before then. **If a password-protected link points to sensitive content, reset it** with Share > Reset link. This stops the old URL from working.

## Known issues

- **Images over 20 MB added from Android may still show as gray boxes on your other devices.** Until we fix this, add large images from the desktop app or the web.
- **On Windows on ARM devices (such as the Surface Pro X), canvases may flicker while you scroll.** Windows on x64 and macOS aren't affected.
- **Macs on macOS 11 and Android devices on Android 8 can't sync after your workspace moves to the new format.** See "Before you update".

## Coming next

- **iPhone and iPad 9.0.1** will bring pinned notes, offline PDF annotation, "Edited by" in shared notes, the offline indicator and the nested-list import fix. It also fixes the keyboard covering the line you're typing.
- **Markdown export that keeps your folder structure** didn't make it into 9.0. We said it would in the 8.6 notes, and we're sorry. It's coming in 9.1.

---

**Notes for you (decisions and things I wasn't sure about)**

1. **Windows on ARM flicker (!1165): no one has decided yet.** QA asked on April 1 whether to pull the GPU canvas change or ship it and fix in 9.0.1, and Marcus said no decision yet. It's merged before !1188, so as things stand it ships. I listed it as a known issue. If it's pulled, delete that known issue and the "smoother canvas" line. If it ships, you may want to give users a workaround, but I didn't find one in the inputs.
2. **Markdown export with folders (!1192) is NOT in 9.0.** It merged April 3, after the !1188 cut, so it goes to 9.1, even though Lena asked for it to be in 9.0 and the 8.6 notes promised it. I said so openly in the notes and apologized. If release eng is rebuilding to include it, tell me and I'll move it into New. Same for the accent-insensitive search fix (!1196, SUP-4520, target 9.1) and comparing two versions (!1199). Both are after the cut, so I left them out.
3. **Sync v3 plus the dropped OS versions is the biggest risk.** Users on macOS 11 or Android 8 can't get 9.0, so once anyone in their workspace updates, their device stops syncing. I pointed them to the web app. That assumes the web app works in those browsers, so please check that. Telling people to let every device finish syncing before updating the first one is my own advice. It follows from !1104 but isn't stated there. You may also want to email Team/Enterprise admins before Thursday.
4. **Trash retention deletes data on April 15**, which is 7 days after release and can't be recovered. Consider an in-app banner or email to personal-workspace users who have trash items older than 30 days. A blog post alone may not reach them in time.
5. **AI summaries follow rollout.json, not the MR.** They're Team/Enterprise only, admin-enabled and off by default. Pro was removed on March 30. The MR still says all paid plans, on by default.
6. **Lock screen reminders widget is excluded.** It was reverted for the last time in !1176 and moved to 9.1. I didn't promise it in "Coming next", since it has already been pulled twice.
7. **The very-large-table crash fix (!1121) is excluded** because it already shipped in 8.6.2.
8. **Things I mapped by platform and merge date, so please check:** items merged after !1160 (pin, offline PDF annotation, "Edited by", offline indicator, Markdown import fix, iOS keyboard fix) aren't in iOS 9.0.0. Offline PDF annotation has its server flag on for iOS plans, but the iOS app doesn't have the feature yet. There's no 9.0.1 date, so I wrote "in 9.0.1" without a date.
9. **Left out as internal:** CI, tests, refactors, dependency and tooling bumps, internal docs, signing-certificate and crash-reporting config, and removed dead flags/experiments. None of them change anything users see. I included the high-DPI Windows rendering improvement from the Electron upgrade (!1109) because users will notice it.
