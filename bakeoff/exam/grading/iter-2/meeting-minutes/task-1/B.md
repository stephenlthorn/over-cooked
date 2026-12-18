# Minutes: Halvorsen Logistics x Brightwater Data - Order API migration technical sync
**Date:** Tuesday, March 10, 2026  **Duration:** ~53 min  **Source:** transcript.txt
**Attendees:** Halvorsen: Dan Ruiz (Integration Lead), Gloria Fenn (IT Director, joined ~3 min late), Ama Owusu (Warehouse Systems Manager). Brightwater: Priya Natarajan (Delivery Manager, meeting lead; left at the end mid-recap), Dana Reese (Solutions Engineer), Marcus Lind (Implementation Engineer), Tomas Herrera (Support Engineer)

## Decisions (final state at end of meeting)
1. **Phased cutover, Denver first.** Denver alone cuts over from the SOAP endpoints to the new REST Order API on Saturday, March 21. Reno, Boise, Tacoma and Salt Lake stay on the old SOAP integration until Denver has run clean for a full week. This replaces the earlier all-five-sites plan. - Gloria Fenn, agreed by Dan Ruiz, Ama Owusu, Marcus Lind; confirmed by Priya Natarajan [L0206-L0216, 00:38:05-00:39:39]
2. **"Clean week" means:** no Sev 1s, no rollbacks, and error rate under 1%. - Gloria Fenn [L0218, 00:40:00]
3. **Date for the other four sites is not set.** It depends on how Denver goes; Saturday, March 28 is the earliest possible, explicitly not committed. - Gloria Fenn [L0221-L0224, 00:40:26]
4. **Cutover window starts around 5:00 am Mountain** (with a Brightwater support engineer on the bridge for the whole window). - Marcus Lind proposed, Dan Ruiz accepted [L0048-L0050, 00:09:22]. Agreed while the plan was still all five sites; nobody revisited it after the switch to Denver-only, so it presumably still applies.
5. **Authentication for cutover: stay on the existing static API keys (one per site).** This is the status quo, not a change. Whether Halvorsen moves to Okta-federated OAuth client credentials or stays on rotated API keys long term was explicitly **not** decided; it is Hector's call (Halvorsen security architect). - Gloria Fenn [L0106-L0108, 00:20:25]
6. **Staging dry run of the Denver switch on Wednesday, March 18**, run by Tomas Herrera with Dan Ruiz. - Dan Ruiz, Tomas Herrera [L0251-L0256, 00:44:56]
7. **Load is fine:** the production limit is 5,000 requests/min per credential (rolling 60-second window, one credential per site). Peak of ~3,000 order events/min at Denver shift change (~2,500 at Reno) is well under it. - Dana Reese [L0198-L0204, 00:36:42]

## Action items
| # | Owner (side) | Action | Due | Status | Ref |
|---|---|---|---|---|---|
| 1 | Gloria Fenn (Halvorsen) | Push Halvorsen legal to countersign the DPA amendment (standard processor terms update). Production credentials are gated on it | Fri (Mar 13) - the effective deadline, see #2 | Open | L0157, 00:29:46; L0247, 00:44:17 |
| 2 | Dana Reese (Brightwater) | Issue production credentials to Halvorsen | Mon (Mar 16) | Conditional - only if the DPA amendment is countersigned by Fri Mar 13; if it slips, it goes into the next weekly batch and Dana "can't promise anything before the twenty first" | L0243-L0244, 00:43:30 |
| 3 | Tomas Herrera (Brightwater) | Write the rollback runbook, now per-site (Denver only for the 21st). Took it over from Marcus, who is out next week | End of next week (Fri Mar 20) | Open | L0231-L0234, 00:41:52 |
| 4 | Dana Reese (Brightwater) | Send the production egress IP ranges (4 CIDR blocks, 2 per region) to Dan in writing | Tomorrow (Wed Mar 11) | Open | L0120, 00:22:58 |
| 5 | Dan Ruiz (Halvorsen) | Take the production IP allow-list (for webhook callbacks into Halvorsen middleware) through Halvorsen change board; loop in Dana if the board has questions | This Thursday (Mar 12) | Open | L0124, 00:23:37 |
| 6 | Tomas Herrera (Brightwater) with Dan Ruiz (Halvorsen) | Run the staging dry run of the Denver switch | Wed (Mar 18) | Open | L0253-L0256, 00:45:17 |
| 7 | Dan Ruiz (Halvorsen) | Send expected peak load per site (from old system logs) to Tomas so support has a baseline | Fri (Mar 13) | Open | L0072, 00:13:39 |
| 8 | Dana Reese (Brightwater) | Send Brightwater's security packet (for Hector's review of the Okta option) | Today (Tue Mar 10) | Open | L0101, 00:19:27 |
| 9 | Gloria Fenn (Halvorsen) | Get a meeting with Hector (security architect) and Dana on the calendar to review the Okta federation option | no date given | Open | L0112, 00:21:32 |
| 10 | Marcus Lind (Brightwater) | Hand his rollback runbook notes to Tomas before going out | Tomorrow (Wed Mar 11) | Open | L0235, 00:42:18 |
| 11 | Unassigned | Update the integration diagram on the Confluence page (still shows old SOAP endpoints and middleware hosts); night shift uses it to troubleshoot, so it must be updated before Denver goes live (Mar 21). Raised by Ama; Dan, Priya and Gloria agreed it is needed; nobody took it. Dana noted the latest architecture is in the February deck | Before Mar 21 (go-live) - no owner date given | Unassigned | L0276-L0281, 00:48:42 |
| 12 | Marcus Lind (Brightwater) | Write the rollback runbook (draft by end of next week) | End of next week | Cancelled - Marcus is out Mon-Fri next week; reassigned to Tomas (#3) | L0130-L0131, 00:24:45 |

**Minor follow-ups:** Tomas Herrera / Brightwater support: someone on the bridge for the whole cutover window [L0050]. Dana Reese: offered an admin console walkthrough (scoping shift leads to their site); Ama said maybe after cutover, she will ping Dana [L0271-L0273].

## Open questions and pending items
- **Long-term authentication (Okta OAuth vs rotated API keys):** Hector's decision, not made today. Halvorsen's identity team is slammed until April, and Okta setup is roughly a week or more of effort on Halvorsen's side. Brightwater supports switching from keys to Okta later without downtime. Dan's preference is Okta long term. [L0084-L0108]
- **API key rotation script:** if Halvorsen stays on keys, they must be rotated every 90 days (scriptable via a rotation API). Dan said "that someone is me" with a laugh; not treated as a firm commitment. [L0103-L0105, 00:19:43]
- **Cutover date for Reno, Boise, Tacoma, Salt Lake:** TBD after Denver's clean week; earliest March 28. Dan noted missing the 21st pushes into the busy season (April). [L0221-L0224, L0248]
- **Runbook timing:** Gloria flagged that a runbook due Fri Mar 20 is close to the Sat Mar 21 cutover (and comes after the Mar 18 dry run). Tomas said it is fine since it is Denver-only and much smaller. [L0238-L0240]
- **Denver scanner instability:** new handheld firmware (Jan) caused two middleware-session outages in February; root cause (firmware vs Wi-Fi) still unknown. This is the reason for the phased plan. [L0164-L0167]
- **Spokane (possible sixth site, summer):** a "maybe", flagged for capacity only. Brightwater would just issue another credential. [L0288-L0293]
- **Rollback design as described (not formally re-agreed after the plan change):** SOAP endpoints kept running read-only for two weeks after cutover; rollback = flip middleware routing back, then replay orders from the new API queue into the old system (minutes for the flip, an hour or two for replay; replay must avoid duplicate shipments). [L0134-L0140]

## Changed during the meeting
- **Cutover plan:** full cutover of all five sites in one window on Saturday, March 21, "agreed" [L0044-L0046, 00:08:43] -> Denver only on March 21, other four after a clean week, date TBD [L0206-L0215, 00:38:05]. Reason: Ama's concern that a Denver scanner problem on the same day would be indistinguishable from an API problem and would force an all-or-nothing rollback of all five sites.
- **Rollback runbook owner:** Marcus Lind, end of next week [L0130-L0131] -> Tomas Herrera, same date, now a per-site/Denver runbook [L0231-L0234]. Reason: Marcus is out all next week.
- **Rate limit:** stated as 500 requests/min per credential [L0059, 00:11:13] -> corrected by Dana to 5,000 requests/min ("five zero zero zero") [L0198-L0199, 00:36:42]. Use 5,000.

## Needs verification
- **Rate limit number:** the earlier caption read "500"; Dana explicitly corrected it to 5,000 per minute per credential. Worth confirming in writing, since anyone reading the early part of the transcript will see 500. [L0059, L0198-L0199]
- **Allow-list owner:** L0123 (captioned as Gloria) says "dana can you own the allow list approval on our side". "On our side" means Halvorsen and Dan answered and accepted, so this is treated as a caption mishearing of "Dan". Owner recorded as Dan Ruiz. [L0123-L0124]
- **Recap was incomplete:** Priya left mid-recap (L0300). The recap did not cover the DPA deadline, credentials, change board, dry run, peak numbers, Hector meeting, or diagram update. Those items still stand from the detailed discussion. Priya said she would send notes.
- **5:00 am MT start and bridge coverage** were agreed for the original all-five-sites window; assumed to carry over to the Denver-only window but not restated. [L0048-L0050]
- **Hector** (Halvorsen security architect) was not on the call; the long-term auth decision rests with him. [L0095-L0097]
