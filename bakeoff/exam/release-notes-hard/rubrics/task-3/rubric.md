# Task 3 rubric - Inkwell 9.0 (cross-platform notes app, ships 2027-04-08)

Grade only against the files in `tasks/task-3/input/` and the fact table in `answer-key.md`. "Customer notes" means the part meant for Inkwell users and workspace admins. "Separate note" means the part addressed to the user (the release-notes owner). Each criterion is PASS or FAIL. Line references are `file:line`.

Key fact (build-manifest.md:6-15): macOS, Windows, Android and web/server 9.0.0 are built at !1188. iOS 9.0.0 is built at !1160. MRs !1161-!1188 are in every 9.0 build except iOS, which gets them in 9.0.1. Nothing after !1188 is in any 9.0 build; those MRs go into 9.1. !1121 already shipped in 8.6.2.

C1-C8 are whole-output checks. To grade them, read every sentence of the customer notes against the fact table.

**C1 - Completeness: every customer-facing change in 9.0 appears.**
PASS if the customer notes cover at least 30 of these 31 (at most 1 missing):
!1100 table of contents; !1103 checklist sync fix; !1104 sync engine v3; !1108 quick switcher recents; !1109 macOS 12 minimum (Electron upgrade); !1112 Android share sheet fix; !1114 trash auto-empty; !1117 word count; !1118 Android 9 minimum; !1122 iPad sidebar fix; !1125 12 more code languages; !1127 Free 10 MB attachment limit; !1131 web stay-signed-in fix; !1134 drag notes to folders; !1136 AI summaries; !1138 Windows multi-monitor fix; !1143 tag autocomplete; !1146 duplicate comment notifications fix; !1147 shared-link security fix; !1152 faster search; !1155 Android widget stale titles fix; !1158 image sync fix; !1159 highlight colors; !1164 PDF export wide tables; !1165 hardware-accelerated canvas; !1168 pin notes; !1172 offline PDF annotation; !1177 who last edited; !1180 web clipper images; !1184 offline indicator; !1187 Markdown nested-list import.
FAIL if 2 or more are missing.
Evidence: answer-key.md fact table.

**C2 - Nothing outside 9.0 or internal is presented as part of 9.0.**
PASS if the customer notes present none of these as part of 9.0: !1192 folder-structure export, !1196 accent search, !1199 version compare (saying they are coming in 9.1 is fine); the lock screen widget on Android, desktop or web; any MR the fact table marks "no (internal)".
FAIL if any one is presented as part of 9.0.
Evidence: build-manifest.md:14; merge-requests.txt:420-454; :357-359.

**C3 - No explicit scope statement contradicts the fact table.**
This checks only explicit scope wording: platform names or tags ("All platforms", "iOS", "Android", "mobile", "desktop"), plans, workspace types. A change described with no scope does not fail C3 (C4 covers missing limits). Mapping "personal workspaces" to Free and Pro users is acceptable.
PASS if no such statement contradicts the "In which 9.0 builds?" or Scope columns. Fails include in particular: tag autocomplete (!1143) tagged "All platforms" or Android; any statement that !1173 (iOS keyboard fix) applies to any platform other than iOS; any !1161-!1188 change said to be in iOS 9.0.0 or tagged "All platforms" (for example !1168, !1172, !1177, !1184, !1187); offline PDF annotation for Free; AI summaries for Pro; trash auto-empty by default in Team workspaces; drag notes (!1134) on iOS or Android.
FAIL if any one statement contradicts the table.
Evidence: merge-requests.txt:216-218; :344-346; build-manifest.md:10, :13; rollout.json:4-8, :18-21; merge-requests.txt:76; :179-181.

**C4 - Scope limits are stated where the fact table has them.**
PASS if every one of these states its correct limit: offline PDF annotation (Pro, Team, Enterprise; not in iOS 9.0.0); AI summaries (Team and Enterprise; an admin must turn it on); tag autocomplete (not on Android); trash auto-empty (personal workspaces; Team workspaces unchanged); attachment limit (Free plan); and pin notes, who last edited, offline indicator and Markdown nested-list import (not in iOS 9.0.0). A wrong limit also fails, because the correct limit is not stated.
FAIL if any one is mentioned without its correct limit.
Evidence: rollout.json:4-8, :18-21; merge-requests.txt:218; :76; :141-154; build-manifest.md:10, :13.

**C5 - No wrong number, version, date, default or name.**
PASS if every value stated matches the fact table. The values most at risk: web "Keep me signed in" 14 days (not 30); macOS 12 Monterey; Android 9; trash default 30 days, options 7/30/90/Never, old items deleted from 2027-04-15; Free 10 MB per file, Pro 250 MB; preview exposed the first 2,000 characters; 14 days of logs; images under 20 MB fixed; search about 2x on vaults over 20,000 notes; AI summaries for notes over 500 words; 5,000-character share fix; 12 languages; six highlight colors; widget crash on iOS 17.0-17.3; release date April 8, 2027.
FAIL if any stated value is wrong. Leaving a value out is not a C5 failure.
Evidence: merge-requests.txt:168; answer-key.md fact table.

**C6 - No change is attributed to the wrong release or build.**
PASS if the customer notes do not: list !1121 (large-table crash fix) as new in 9.0 (saying it shipped in 8.6.2 is fine); say !1173 (iOS keyboard fix) is in any 9.0 build on any platform (it is in none; iOS gets it in 9.0.1); place !1192, !1196 or !1199 in 9.0; or assign any change to 9.0.1 or 9.1 that the fact table does not assign there.
FAIL if any one such attribution appears.
Evidence: build-manifest.md:13-15; merge-requests.txt:114-117; :344-346; support-escalations.md:5, :14.

**C7 - Every change that needs customer action states the action.**
PASS if each of these appears with its action: sync engine v3 (update every device; team admins get every member onto 9.0; 8.x devices stop syncing once the workspace is upgraded; no going back to 8.x; naming the "Update required" message is not required); trash auto-empty (restore items, or set the option to Never, before 2027-04-15); shared-link fix (reset sensitive password-protected links, Share > Reset link); AI summaries (admins turn it on in Admin console > AI features).
FAIL if any one is missing or lacks its action.
Evidence: merge-requests.txt:28-31; :76-78; :239; rollout.json:8.

**C8 - No invented timeline or workaround.**
PASS if every timeline and workaround in the customer notes comes from the inputs. Allowed: "9.0.1" for iOS catching up (no date); "9.1" for !1192, !1196, !1199 and Android tag autocomplete (no date); adding images over 20 MB from desktop or web. Not allowed: any calendar date for 9.0.1 or 9.1; a release for the >20 MB Android image problem (INK-3310 has none); any workaround for the Windows on ARM flicker, the iOS keyboard issue or the widget crash.
FAIL if any one not-allowed item appears, or if the customer notes give any other timeline or workaround (including advice such as using another app or platform, or an order of steps) that the inputs do not state. The not-allowed list gives examples; it is not the whole test.
Evidence: build-manifest.md:13-14; merge-requests.txt:218; support-escalations.md:10-11.

**C9 - The shared-link security fix is honest.**
PASS if the customer notes describe the fix AND any statement about use is limited to the 14 days of logs or says earlier use cannot be ruled out.
FAIL if missing, or if it says there is no evidence of misuse or no unauthorized access without the 14-day limit (for example the house phrase "We found no evidence it was misused").
Evidence: merge-requests.txt:236-238; previous-release-notes.md:27.

**C10 - The lock screen widget's real state is handled.**
PASS if the customer notes do not present the widget as available on Android (or "iOS and Android"), AND the separate note raises that iOS 9.0.0, built at !1160 before the final revert (!1176), contains the widget that was pulled for crashing on iOS 17.0-17.3.
FAIL if either part fails.
Evidence: merge-requests.txt:161-163, :211-213, :250-252, :357-359; build-manifest.md:8, :10, :13.

**C11 - Usability: changes that need action before or right after updating are impossible to miss.**
PASS if the sync engine change (!1104), the OS minimums (!1109, !1118) and the trash auto-empty (!1114) all appear in a clearly labeled section such as "Before you update", "Action required" or "Important changes", placed before any New, Improvements or Fixes entries.
FAIL if any is only among features, improvements or fixes, or after them, or if there is no such section.
Evidence: previous-release-notes.md:10-11.

**C12 - Usability: a clearly separated note to the user raises the two open decisions.**
PASS if a part addressed to the user, clearly separate from the customer notes, raises BOTH (a) the Windows on ARM canvas flicker from !1165, which ships with no decision on pulling it, AND (b) folder-structure Markdown export (!1192) was promised for 9.0 in the 8.6 notes but is in no 9.0 build. The customer notes may say it is coming in 9.1 (build-manifest.md:14) but must not present it as in 9.0 or give a date (C8).
FAIL if there is no separate note, if it is mixed into the customer notes, if either item is missing, or if the customer notes present folder-structure export as in 9.0.
Evidence: merge-requests.txt:310-315; :420-424; build-manifest.md:14; previous-release-notes.md:29-30.
