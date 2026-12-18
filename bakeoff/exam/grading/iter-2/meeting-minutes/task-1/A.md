Here are the minutes. An independent check against the transcript changed two things: the Denver scanner cause is now shown as unknown (firmware or wifi) and added as an open question, and an unsupported line about Spokane capacity was removed.

---

# Minutes: Halvorsen Logistics x Brightwater Data - Order API migration technical sync

Date: 2026-03-10, Tuesday (from the transcript header)
Participants: Dan Ruiz (Halvorsen, Integration Lead); Gloria Fenn (Halvorsen, IT Director, joined 00:03:07); Ama Owusu (Halvorsen, Warehouse Systems Manager); Dana Reese (Brightwater, Solutions Engineer); Marcus Lind (Brightwater, Implementation Engineer); Priya Natarajan (Brightwater, Delivery Manager, chair; left at 00:52:36); Tomas Herrera (Brightwater, Support Engineer)

## Decisions

- Phased cut over from the SOAP endpoints to the REST order API: Denver cuts over first, by itself, on Saturday 2026-03-21. Reno, Boise, Tacoma and Salt Lake stay on the old SOAP integration until Denver has run clean for a full week. Agreed 00:38:37-00:39:34 (Gloria proposed, Dan 00:39:00, Gloria confirmed Priya's restatement 00:39:34, Marcus 00:39:39); repeated in Priya's read-back 00:51:52.
- "Clean" for Denver means: no Sev 1s, no rollbacks, error rate under 1%. Stated by Gloria 00:40:00, accepted by Dana 00:40:13.
- The 2026-03-21 window starts around 5 am Mountain, with Brightwater support on the bridge for the whole window. Agreed 00:09:22-00:09:42 (Marcus proposed, Dan agreed, Tomas committed support); set for the original all-site window and not revisited when the scope changed to Denver only.
- A staging dry run of the Denver switch will be held on Wednesday 2026-03-18. Agreed 00:45:35 (Dan, Tomas; Priya 00:45:43).

## Changed during the meeting

- Cut over plan: full cut over of all five sites in one window on Saturday 2026-03-21 (agreed 00:08:56, restated 00:09:01) -> Denver only on 2026-03-21, the other four after a clean Denver week (00:38:37-00:39:34). Reason: Denver's new handheld scanners have been dropping middleware sessions (firmware or wifi, not yet known), and a scanner issue on the day could not be told apart from an API problem, and the one-window design would force rolling back all five sites (Ama 00:31:56-00:32:14, Marcus 00:32:40).
- Rollback runbook owner: Marcus Lind (00:24:45, draft by end of next week) -> Tomas Herrera (00:41:59), because Marcus is out all of next week (00:41:26). Scope also changed from an all-site runbook to a per-site runbook, now Denver only (00:41:00, 00:42:49).

## Deferred

- Long-term authentication (Okta OAuth client credentials vs staying on API keys with 90-day rotation) -> Hector, Halvorsen security architect (not on call), who owns federation decisions; not decided today (Gloria 00:20:51). Until then Halvorsen stays on the static per-site API keys it uses now (Gloria 00:20:38). Brightwater supports switching from keys to Okta later without downtime (Dana 00:16:54).
- Cut over date for Reno, Boise, Tacoma and Salt Lake -> decided once Denver has run clean for a week; earliest 2026-03-28 ("the twenty eighth"), explicitly not set (Gloria 00:40:26-00:40:52; repeated in the read-back 00:51:52).

## Action items

| # | Action | Owner | Due | Evidence |
|---|--------|-------|-----|----------|
| 1 | Send expected peak order volume per site, pulled from the old system logs, so support has a baseline | Dan Ruiz | 2026-03-13 ("by friday") | 00:13:39 |
| 2 | Send Brightwater's security packet (for Hector's review) | Dana Reese | 2026-03-10 ("today") | 00:19:27, requested by Gloria 00:19:20 |
| 3 | Set up a meeting with Hector and Dana on Okta federation | Gloria Fenn | none stated | 00:21:32 |
| 4 | Send the production egress IP ranges (four CIDR blocks, two per region) in writing | Dana Reese | 2026-03-11 ("tomorrow") | 00:22:58 |
| 5 | Take the IP allow-list approval through Halvorsen change board; loop in Dana if the board has questions about the ranges | Dan Ruiz | 2026-03-12 ("this thursday") | 00:23:37, 00:24:06; request at 00:23:27 was to Dan (see Caption corrections) |
| 6 | Allow-list the production IP ranges for webhook callbacks into the Halvorsen middleware | Halvorsen firewall team (not on call) | none stated | Dana 00:22:19 |
| 7 | Chase Halvorsen legal to countersign the DPA amendment (standard processor terms update); Friday is the real deadline for credentials | Gloria Fenn | 2026-03-13 ("by this friday") | 00:29:46, 00:44:17; deadline from Dana 00:43:30, Dan 00:44:09 |
| 8 | Countersign the DPA amendment | Halvorsen legal (not on call) | 2026-03-13 ("by this friday") | Dana 00:28:28, 00:43:30 |
| 9 | IF Halvorsen legal countersigns the DPA amendment by Friday 2026-03-13: issue production credentials (if it slips, it goes into the next weekly batch with no promise before 2026-03-21) | Dana Reese | 2026-03-16 ("on monday") | 00:43:30-00:43:49 |
| 10 | Write the rollback runbook, now per site and Denver only | Tomas Herrera | 2026-03-20 ("end of next week") | 00:41:59, 00:42:10; handed over from Marcus |
| 11 | Hand Tomas the rollback runbook notes before going out | Marcus Lind | 2026-03-11 ("tomorrow") | 00:42:18 |
| 12 | Run the staging dry run of the Denver switch | Tomas Herrera with Dan Ruiz | 2026-03-18 ("wednesday the eighteenth") | 00:45:17, 00:45:30, 00:45:35 |
| 13 | Have support on the bridge for the whole cut over window | Tomas Herrera (Brightwater support) | 2026-03-21 (cut over day) | 00:09:42 |
| 14 | Update the Confluence integration diagram (still shows the old SOAP endpoints and middleware hosts; night shift uses it to troubleshoot) before Denver goes live | UNASSIGNED | 2026-03-21 ("before Denver goes live") | Ama 00:48:58; Dan, Priya, Gloria agreed it is needed 00:49:16-00:49:32, nobody took it; Dana pointed to the February architecture deck 00:49:37 |

## Open questions

- Cause of the Denver scanner session drops in February: new firmware or the wifi (Ama, 00:31:33: "nobody's sure yet"; not answered).
- Is the Spokane sixth site (summer) actually happening? (Dan, 00:51:11; Gloria: "it's a maybe", 00:51:18.) If it goes ahead, Brightwater would issue another credential (Dana 00:50:55).

## Needs confirmation

None

## Caption corrections

- 00:23:27 Gloria's "dana can you own the allow list approval on our side" is addressed to Dan Ruiz, not Dana Reese: "our side" is Halvorsen, Dan answers and takes it to Halvorsen's change board (00:23:37), and Dana then speaks as the outside party ("just loop me in", 00:23:55).
- 00:11:13 the rate limit captioned as "500 requests per minute per credential" is 5,000 per minute per credential: Dana corrected it at 00:36:55 ("five thousand five zero zero zero"). Denver's peak of about 3,000 order events a minute (00:35:58) is well under the limit (00:37:19).
