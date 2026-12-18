# Minutes: Halvorsen Logistics x Brightwater Data - Order API migration technical sync

Date: Tue 10 Mar 2026 | Length: 00:53 | Source: raw auto-captions (speaker labels corrected where noted)
Attendees: Dan Ruiz (Halvorsen, Integration Lead); Gloria Fenn (Halvorsen, IT Director, joined 00:03:07); Ama Owusu (Halvorsen, Warehouse Systems Manager); Dana Reese (Brightwater, Solutions Engineer); Marcus Lind (Brightwater, Implementation Engineer); Priya Natarajan (Brightwater, Delivery Manager, chair, left 00:52:36); Tomas Herrera (Brightwater, Support Engineer)
Not on the call but given work: Hector (Halvorsen, Security Architect, owns federation decisions); Halvorsen legal team (DPA amendment)
Label corrections: at 00:23:27 the caption has Gloria asking "dana can you own the allow list approval on our side"; "our side" is Halvorsen and Dan Ruiz answers at 00:23:37, so the addressee is Dan, not Dana. Caption at 00:11:13 shows the rate limit as "500 requests per minute"; Dana corrects this at 00:36:42-00:37:19: the limit is 5,000 per minute per credential.

## Decisions

Final state at the end of the meeting. One decision per row.

| # | Decision | Evidence |
|---|---|---|
| D1 | Phased production cutover: Denver goes first, by itself, on Sat 21 Mar 2026. Reno, Boise, Tacoma and Salt Lake stay on the old SOAP integration until Denver has run clean for a full week (replaces the all-five-sites plan, see C1) | 00:38:05-00:39:34; 00:51:52 |
| D2 | "Clean" for Denver means: no Sev 1s, no rollbacks, error rate under 1% | 00:40:00; 00:40:13 |
| D3 | Cutover window on Sat 21 Mar starts around 5:00 am Mountain; Brightwater support stays on the bridge for the whole window | 00:09:22-00:09:32; 00:09:42 |
| D4 | Authentication: stay on the existing static API keys (one per site) for cutover. The long-term choice (Okta OAuth client credentials vs rotated API keys) is not decided today (see F2) | 00:20:38-00:20:51; 00:21:09-00:21:14 |
| D5 | Staging dry run of the Denver switch on Wed 18 Mar 2026, run by Tomas and Dan | 00:44:56-00:45:35 |
| D6 | Rollback runbook becomes a per-site (Denver) runbook. Rollback approach as described by Marcus: SOAP endpoints stay up read-only for two weeks after cutover; rollback = flip middleware routing back and replay orders from the new API queue into the old system (replay is the step needing care to avoid duplicate shipments) | 00:25:16-00:26:49; 00:41:00-00:41:10 |
| D7 | Load confirmed within limits: production limit is 5,000 requests/min per credential (rolling 60-second window, one credential per site, 429 with Retry-After when exceeded); Denver peak is about 3,000 order events/min and Reno about 2,500 | 00:36:42-00:37:50 |

## Changed during the meeting

| # | Started as | Ended as | Evidence |
|---|---|---|---|
| C1 | Full cutover, all five sites in one window on Sat 21 Mar | Denver only on Sat 21 Mar; other four follow after a clean week, date not set (Gloria changed her mind after Ama raised Denver scanner instability) | 00:08:43-00:09:01 -> 00:38:05-00:39:34 |
| C2 | Rollback runbook: Marcus, draft by end of next week (Fri 20 Mar), covering a five-site window | Tomas owns it, same date (Fri 20 Mar), now a per-site/Denver runbook; Marcus is out Mon 16 to Fri 20 Mar | 00:24:45-00:25:00 -> 00:41:18-00:42:25 |
| C3 | Rate limit captioned as 500 requests/min per credential | 5,000 requests/min per credential (caption error, corrected by Dana) | 00:11:13 -> 00:36:42-00:37:19 |
| C4 | Staging VPN tunnel for Ama's team was still on Tomas's list | Already done (set up Friday, tested from Denver Monday); no action | 00:27:00 -> 00:27:23-00:27:44 |

## Action items

| # | Action | Owner | Due | Evidence |
|---|---|---|---|---|
| A1 | Send expected peak load numbers per site (from old system logs) to Brightwater support | Dan Ruiz (Halvorsen) | Fri 13 Mar 2026 ("by friday") | 00:13:08-00:13:49 |
| A2 | Send Brightwater security packet (for Hector's review of the Okta option) | Dana Reese (Brightwater) | Tue 10 Mar 2026 ("today") | 00:19:09-00:19:35 |
| A3 | Book a meeting with Hector and Dana on the long-term auth decision | Gloria Fenn (Halvorsen) | none stated | 00:21:22-00:21:40 |
| A4 | Send the production egress IP ranges (four CIDR blocks) to Dan in writing | Dana Reese (Brightwater) | Wed 11 Mar 2026 ("tomorrow") | 00:22:58-00:23:11; 00:52:13 |
| A5 | Take the IP allow list for webhook callbacks through Halvorsen change board | Dan Ruiz (Halvorsen) | Thu 12 Mar 2026 ("this thursday") | 00:23:27-00:23:50 |
| A6 | IF change board has questions about the ranges: loop in Dana | Dan Ruiz (Halvorsen) | none stated | 00:23:55-00:24:06 |
| A7 | Write the per-site (Denver) rollback runbook | Tomas Herrera (Brightwater) | Fri 20 Mar 2026 ("end of next week") | 00:41:52-00:42:10; 00:52:08 |
| A8 | Hand rollback runbook notes to Tomas before going on leave | Marcus Lind (Brightwater) | Wed 11 Mar 2026 ("tomorrow") | 00:42:18-00:42:25 |
| A9 | Chase Halvorsen legal to countersign the DPA amendment (production credentials are gated on it) | Gloria Fenn (Halvorsen) | Fri 13 Mar 2026 ("by this friday", the countersign deadline) | 00:29:46; 00:43:30-00:44:17 |
| A10 | Countersign the DPA amendment (standard processor terms update) | Halvorsen legal team (not on call) | Fri 13 Mar 2026 ("by this friday") | 00:28:28-00:29:36; 00:43:30-00:44:09 |
| A11 | IF Halvorsen legal countersigns the DPA amendment by this Friday (Fri 13 Mar): issue production credentials on Monday. If it slips past Friday it goes into the next weekly batch and nothing is promised before the 21st | Dana Reese (Brightwater) | Mon 16 Mar 2026 ("on monday") | 00:43:23-00:44:04 |
| A12 | Run the staging dry run of the Denver switch | Tomas Herrera and Dan Ruiz | Wed 18 Mar 2026 ("wednesday the eighteenth") | 00:45:17-00:45:35 |
| A13 | Provide support coverage on the bridge for the whole cutover window | Tomas Herrera / Brightwater support | Sat 21 Mar 2026 (cutover window) | 00:09:42 |
| A14 | Update the Confluence integration diagram (still shows old SOAP endpoints and middleware hosts; used by night shift). Dana noted the latest architecture is in the February deck | UNASSIGNED | Before Sat 21 Mar 2026 ("before Denver goes live") | 00:48:42-00:49:37 |
| A15 | Send meeting notes | Priya Natarajan (Brightwater) | none stated | 00:52:36 |

## Deferred

| # | Item | Deferred to | Evidence |
|---|---|---|---|
| F1 | Cutover date for Reno, Boise, Tacoma and Salt Lake | Not set; depends on Denver running clean for a week. Earliest Sat 28 Mar ("earliest would be the twenty eighth"), explicitly not fixed | 00:40:18-00:40:52; 00:51:52 |
| F2 | Long-term authentication: Okta federation vs rotated API keys (90-day rotation) | Hector (not on call), via the meeting Gloria is booking (A3) | 00:18:20-00:18:48; 00:20:25-00:20:51 |

## Open questions

| # | Question | Raised by | Evidence |
|---|---|---|---|
| Q1 | Root cause of the Denver handheld scanners dropping middleware sessions (February outages): new firmware or wifi | Ama Owusu | 00:31:09-00:31:33 |

## Needs confirmation

None.

---

0 items in "Needs confirmation".
