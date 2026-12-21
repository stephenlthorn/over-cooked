Here are the Inkwell 9.0 notes. The platforms don't all get the same build, and the notes follow that:

- **Mac, Windows, Android and web** are built from main at !1188, so anything merged after it (!1189 onward) isn't in 9.0.
- **iOS 9.0.0** was cut earlier, at !1160, so it's missing everything merged between !1160 and !1188. Those changes reach iOS in 9.0.1.
- **For server-side features**, I went by rollout.json rather than the MR descriptions.

Some items need a decision from you before Thursday. Those are listed after the notes. Two are urgent: the iOS widget and Windows on ARM.

---

# Inkwell 9.0 - April 8, 2027

## Before you update

- **Update Inkwell on every device you use. After 9.0 syncs your workspace, older versions can't sync it anymore.** 9.0 comes with a new sync engine. The first time any 9.0 device syncs a workspace, that workspace switches to the new sync format for everyone. After that:
  - Devices still on Inkwell 8.x show "Update required" and stop syncing. They keep the notes they already have.
  - **Anything you edit on an 8.x device after that point stays only on that device** until you update it.
  - You can't go back. Inkwell 8.x can't open your notes once 9.0 has converted them on a device, and a workspace can't return to the old sync format.

  **Team and Enterprise admins:** the first member who opens a shared workspace in 9.0 switches it over for everyone. Make sure all members are ready to update before April 8, or as soon after as you can, so nobody's edits get stuck on an old device.

- **Some older devices can't update to 9.0.** Those devices stay on Inkwell 8.6.x and **won't be able to sync a workspace once another device has opened it in 9.0.** If you or your team still use one of these, plan to replace or upgrade it first.
  - **Mac:** 9.0 needs macOS 12 Monterey or later. Macs on macOS 11 Big Sur or earlier won't be offered the update.
  - **Android:** 9.0 needs Android 9 (Pie) or later. Devices on Android 8.x won't be offered the update in Google Play.
  - Windows requirements are unchanged (Windows 10 or 11).

- **Personal trash now empties itself after 30 days. Older items are deleted starting April 15.** Until now, your trash was never emptied automatically. In 9.0, personal workspaces (Free and Pro) default to emptying trash after 30 days.
  - **Anything already in your trash for more than 30 days will be permanently deleted starting April 15, 2027**, unless you restore it first or set Settings > Trash > "Empty trash automatically after" to Never.
  - Support can't recover items once they're deleted this way.
  - You can also choose 7 or 90 days.
  - Team and Enterprise workspaces keep Never as the default. Workspace admins can change it in the admin console.

- **Free plan: attachments are now limited to 10 MB per file on all platforms.** Before, the mobile apps limited Free users to 10 MB per file, but desktop and web allowed 25 MB. Now 10 MB applies everywhere. Files you've already uploaded aren't affected. Pro stays at 250 MB per file.

## New

- **AI summaries (Team and Enterprise).** Notes longer than 500 words get a Summarize button. Summaries are generated on Inkwell's servers and aren't stored after you close the panel. This is off by default. Workspace admins can turn it on in Admin console > AI features. All platforms.
- **Offline PDF annotation (Pro, Team and Enterprise).** Highlight, underline, draw and comment on PDFs while offline. Your annotations sync when you're back online. Mac, Windows, Android and web. Coming to iOS in 9.0.1.
- **Table of contents.** Type /toc to insert a table of contents built from the note's headings. It updates as you edit. All platforms.
- **Tag autocomplete.** Type # to choose from your existing tags. All platforms.
- **Highlight colors.** Choose from six highlight colors instead of only yellow. All platforms.
- **Pin notes.** Right-click a note (or long-press it on mobile) and choose Pin to keep it at the top of its folder. Mac, Windows, Android and web. Coming to iOS in 9.0.1.
- **Word count.** The note info panel shows words, characters and estimated reading time. All platforms.
- **Drag notes onto folders.** Drag one or more notes onto a folder in the sidebar to move them. Mac, Windows and web.

## Improvements

- **A faster, more reliable sync engine.** You'll see fewer sync conflicts, and much less data is sent when a device reconnects. See Before you update.
- Search on vaults with more than 20,000 notes is about twice as fast. All platforms.
- Shared notes show who edited them last, and when, in the header. Mac, Windows, Android and web. Coming to iOS in 9.0.1.
- A small cloud icon shows when you're offline and have changes waiting to sync. Mac, Windows, Android and web. Coming to iOS in 9.0.1.
- Smoother scrolling on long drawing and handwriting canvases on Mac and Windows. Drawing now uses the GPU.
- On Mac and Windows, Cmd/Ctrl+O lists your recent notes before search results.
- Code blocks now highlight 12 more languages: Kotlin, Swift, Dart, Elixir, Zig, Terraform, Nix, Lua, R, Julia, Haskell and OCaml.
- Sharper rendering on high-DPI Windows displays.

## Fixes

- Fixed images added on one device sometimes showing as a gray box on other devices. Images over 20 MB added from Android can still have this problem (see Known issues). All platforms.
- Fixed checked checklist items unchecking themselves after the same note was edited on another device. All platforms.
- Fixed getting one notification per device for each comment on a shared note. You now get one per comment. All platforms.
- Fixed the web app signing you out after 24 hours even when you chose "Keep me signed in". It now keeps you signed in for 30 days.
- Fixed Markdown import dropping nested lists more than 3 levels deep. Mac, Windows, Android and web. Coming to iOS in 9.0.1.
- Fixed PDF export cutting off wide tables. Mac, Windows and web.
- Fixed the web clipper missing images on pages that load images as you scroll.
- Fixed the Windows app not restoring its window size and position on the right monitor.
- Fixed sharing long text into Inkwell on Android cutting it off after 5,000 characters.
- Fixed the Android "Recent notes" home screen widget showing old titles after a note was renamed.
- Fixed the iPad sidebar collapsing when you rotated the device.

## Security

- **Password-protected shared links could show part of a note without the password (INK-SEC-17).** When a password-protected link was pasted into a chat app, the preview could show the first 2,000 characters of the note without asking for the password. We fixed this on our servers on April 8, and you don't need to update anything for the fix to apply. We keep preview access logs for 14 days. In that window, we found no access to password-protected links except by the person who reported the issue. We can't tell whether it was used before then. **If a password-protected link points to sensitive content, reset it (Share > Reset link).** Resetting turns off the old URL.

## Known issues

- **Images over 20 MB added from Android** may still show as a gray box on other devices. Until we fix this, add large images from desktop or the web instead.
- **iOS:** the iPhone keyboard can cover the line you're typing at the bottom of a note. The fix is in 9.0 on other platforms and comes to iOS in 9.0.1.

## Coming next

- **Markdown export that keeps your folder structure** didn't make it into 9.0 as we said it would in the 8.6 notes. It's coming in 9.1.
- Accent-insensitive search (finding "résumé" when you search "resume") and comparing any two versions of a note in History are coming in 9.1.

---

**Decisions and checks before Thursday:**

1. **URGENT: the reminders lock screen widget is inside iOS 9.0.0.** The widget was added (!1130), reverted (!1142), relanded on Mar 19 (!1151), then reverted again on Mar 29 (!1176) because it crashes the widget extension on iOS 17.0-17.3 and drains battery on Android 12. The iOS build was cut at !1160 on Mar 23, between the reland and the final revert. **So the approved iOS 9.0.0 build appears to include the widget, crash and all.** rollout.json says it's client-side only with no server flag, so you can't turn it off remotely. Android, desktop and web don't have it. I left it out of the notes because it isn't supposed to ship. Release eng should decide before the manual release whether to ship iOS anyway (and add a known issue such as "iOS 17.0-17.3: don't add the reminders lock screen widget"), or resubmit. Also check whether 9.0.0's App Store "What's New" text mentions it.
2. **URGENT: Windows on ARM canvas flicker (!1165).** QA found canvases flicker while scrolling on Windows on ARM, and on Apr 1 the team said there was no decision yet. The change is in the Windows build. I listed the smoother-canvas improvement without a caveat. If it ships as-is, add a known issue: "Windows on ARM: drawing canvases may flicker while scrolling; fix coming in 9.0.1". If it's pulled, remove the canvas line.
3. **Users who can't update lose sync.** Devices on macOS 11 or Android 8 can't get 9.0, so they'll stop syncing once the workspace is upgraded. I made that explicit. You may want a help-center article on it, and a heads-up email to Team and Enterprise admins before Thursday. I also don't have iOS minimum-version information. If 9.0 raised it, it needs to be listed too.
4. **Markdown export with folders (!1192) is not in 9.0.** It merged on Apr 3, after the !1188 cut, even though Lena asked on Apr 3 to make sure it's in 9.0 because the 8.6 notes promised it. Unless release eng rebuilds, it's 9.1. I said so openly in "Coming next". Remove that line if you'd rather not mention it. !1196 (accent search) and !1199 (version compare) also missed the cut. SUP-4520 already lists the accent fix as 9.1.
5. **AI summaries are Team and Enterprise only, and off by default.** That's from rollout.json: product removed Pro on Mar 30. The MR still says "all paid plans, on by default". Make sure no other launch copy promises it to Pro.
6. **Trash deletion date.** "Starting April 15" assumes the 7-day grace period counts from the April 8 release, as the MR states. I wrote "Free and Pro" for personal workspaces. Please confirm personal workspaces inside Team or Enterprise accounts don't behave differently.
7. **Left out:** the large-table crash fix (!1121), because it already shipped in 8.6.2 on Mar 12. I also left out refactors, CI, tests, internal docs, dependency bumps (except Electron, for its macOS requirement and Windows display fix) and the flag and experiment cleanups.
8. **Security wording.** I said "we found no access ... except by the person who reported it" and "can't tell before then", following the MR. I didn't reuse "No action is needed" from 8.6, because the MR recommends resetting sensitive links.
9. **Possibly wrong issue link:** INK-3040 is linked to both the canvas change (!1165) and the web clipper fix (!1180). This doesn't affect the notes.
