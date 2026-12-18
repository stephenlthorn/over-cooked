# Minutes: Pinecrest Outfitters / Tallyline - Inventory sync failures escalation

Date: Wed 18 Nov 2026 | Length: 00:51 | Source: raw auto-captions (speaker labels corrected where noted)
Attendees: Renee Castillo (Pinecrest, VP Operations); Chris Bauer (Pinecrest, IT Integration Manager); Malik Johnson (Pinecrest, E-commerce Manager); Kris Bowers (Tallyline, Account Manager); Nadia Petrov (Tallyline, Director of Customer Escalations, incident commander, left 00:48:24); Wes Tran (Tallyline, Senior Support Engineer); Hollis Grant (Tallyline, Engineering Manager, Integrations)
Not on the call but given work: Tallyline CTO (executive sponsor for the RCA, final RCA sign-off); Tallyline finance (credit sign-off)
Label corrections: none. Figure correction: the caption at 00:04:33 shows "about 12,000 orders oversold"; Malik corrects this at 00:42:28-00:43:03: it is 1,200 orders across the three incidents.

Background (as stated): three sync failures (9, 13 and 16 Nov), each stopping warehouse inventory updates reaching the Shopify storefront for 2-6 hours; about 1,200 orders oversold; about $38,000 in goodwill credits given. Root trigger, per Tallyline: a 9 Nov Tallyline config change cut webhook retries from ten to three and dropped events instead of sending them to the dead letter queue; Pinecrest's rolling middleware deploys (about 90 seconds of 503s per node) made it visible (00:05:36-00:07:59). Tallyline reverted the retry config on Mon 16 Nov (00:10:57).

## Decisions

Final state at the end of the meeting. One decision per row.

| # | Decision | Evidence |
|---|---|---|
| D1 | Tallyline sync stays ON for Black Friday weekend, on three conditions: the hotfix is in, the hourly reconciliation report is running, and a 10% stock buffer is held on the top 200 SKUs (see C1) | 00:26:27-00:27:17; 00:39:08 |
| D2 | Hotfix (alert on any event landing in the dead letter queue for Pinecrest's tenant, plus automatic replay) deploys to Pinecrest's tenant Thu 19 Nov 2026 at 10:00 pm Central, subject to Pinecrest change approval | 00:11:21-00:12:46 |
| D3 | Hourly reconciliation report compares warehouse stock to the storefront and flags any SKU that drifts; when it flags drift it pages Tallyline's on-call and Pinecrest's, and Tallyline replays the missing events | 00:23:51-00:25:38 |
| D4 | RCA is owned by Nadia as incident commander (Wes is main contributor for the technical sections): preliminary RCA Fri 20 Nov 2026 (timeline, immediate fixes); final RCA Wed 02 Dec 2026 (systemic changes, CTO sign-off, credit amount). Renee wants it to say what Tallyline is changing so this does not recur (see C2) | 00:13:27-00:13:49; 00:17:09-00:18:56 |
| D5 | There will be a service credit, but no amount is committed today: it is calculated from the contract SLA terms, needs finance sign-off, and will be stated in the final RCA (see C3) | 00:19:05-00:20:55 |
| D6 | Daily 15-minute status call at 9:00 am Central every morning through Cyber Monday (Mon 30 Nov 2026), starting tomorrow Thu 19 Nov | 00:39:13-00:39:48; 00:51:08 |
| D7 | Severity stays Sev 1 through the weekend. If the hotfix runs through Sunday with zero sync failures, downgrade to Sev 2 on Monday; if there is even one failure it stays Sev 1 and Hollis's team stays on 24/7 coverage. Hollis's team has someone on call specifically for Pinecrest's tenant through the weekend regardless (see Needs confirmation for which weekend) | 00:40:29-00:41:04; 00:41:52-00:42:12 |
| D8 | No Pinecrest middleware deploys over the weekend: Pinecrest's holiday code freeze from Friday already covers it | 00:44:20-00:44:55 |

## Changed during the meeting

| # | Started as | Ended as | Evidence |
|---|---|---|---|
| C1 | Renee: Tallyline sync OFF for Black Friday weekend; Malik's team runs manual inventory buffers on the storefront Friday to Monday | Sync stays ON with conditions (D1); manual plan dropped ("manual is worse") | 00:09:29-00:10:08 -> 00:26:27-00:27:17 |
| C2 | Wes to write the RCA, draft by Friday | Nadia owns the RCA (Sev 1 process); Wes is main technical contributor | 00:12:50-00:13:21 -> 00:17:09-00:17:53 |
| C3 | Kris: Tallyline will credit Pinecrest's full December invoice | Withdrawn by Nadia; a credit will be given, amount in the final RCA after finance sign-off | 00:08:29 -> 00:19:05-00:20:33 |
| C4 | Oversold orders captioned as 12,000 | 1,200 (corrected by Malik) | 00:04:33 -> 00:42:47-00:43:18 |
| C5 | Chris asked whether to hold off on the logs now that sync stays on | Logs still needed for the RCA, still tomorrow morning; deploy history added | 00:28:23-00:28:52; 00:43:42-00:44:16 |

## Action items

| # | Action | Owner | Due | Evidence |
|---|---|---|---|---|
| A1 | Get the hotfix change window approved on Pinecrest's side (holiday code freeze) | Chris Bauer (Pinecrest) | Thu 19 Nov 2026, noon ("by noon tomorrow") | 00:12:16-00:12:46; 00:50:03 |
| A2 | Deploy the dead letter alert and auto-replay hotfix to Pinecrest's tenant | Hollis Grant / Tallyline integrations engineering | Thu 19 Nov 2026, 10:00 pm Central ("tomorrow night thursday") | 00:11:47-00:12:06 |
| A3 | Export webhook receiver nginx access logs for the three incident windows, plus middleware deploy history/timestamps, to the shared folder | Chris Bauer (Pinecrest) | Thu 19 Nov 2026, morning ("tomorrow morning") | 00:14:31-00:15:24; 00:28:52; 00:44:03 |
| A4 | Build the hourly reconciliation report and have it running | Wes Tran (Tallyline) | Fri 20 Nov 2026 ("by friday") | 00:24:39-00:25:06 |
| A5 | Set a 10% stock buffer on the top 200 SKUs | Malik Johnson (Pinecrest) | Mon 23 Nov 2026 ("this monday coming the twenty third") | 00:27:48-00:28:16 |
| A6 | Send preliminary RCA (timeline, immediate fixes), including the name of the CTO as executive sponsor | Nadia Petrov (Tallyline) | Fri 20 Nov 2026 ("this friday") | 00:17:59-00:18:21; 00:47:50-00:48:06 |
| A7 | Send final RCA (systemic changes, CTO sign-off, service credit amount) | Nadia Petrov (Tallyline), Wes Tran contributing | Wed 02 Dec 2026 ("two weeks from today") | 00:17:59-00:18:56; 00:19:49 |
| A8 | Send Tallyline the breakdown of the roughly $38,000 in goodwill credits (Tallyline reviews it with the credit; not promised to be covered) | Malik Johnson (Pinecrest) | none stated | 00:21:00-00:21:39 |
| A9 | Set up the daily 9:00 am Central status call | Kris Bowers (Tallyline) | Thu 19 Nov 2026 ("starting tomorrow") | 00:39:48 |
| A10 | Send Kris Pinecrest's on-call alias for the daily call invite | Chris Bauer (Pinecrest) | none stated | 00:39:57-00:40:14 |
| A11 | Send a written follow-up email to everyone | Kris Bowers (Tallyline) | Wed 18 Nov 2026 ("today") | 00:47:21-00:47:34 |
| A12 | Finish the comparison of the warehouse change log against delivered events back to October, to find any other gaps; get back to Malik on timing | Wes Tran (Tallyline) | none stated (Wes to confirm timing; Malik asked for it before the weekend) | 00:15:55-00:16:51; 00:49:24-00:49:53 |
| A13 | Brief Pinecrest store managers on what the hourly report is and what to do if they see a flagged SKU (Kris offered a one-pager; Renee: "maybe let's see", not accepted) | UNASSIGNED | as stated: "before the weekend" | 00:45:06-00:46:48 |

## Deferred

| # | Item | Deferred to | Evidence |
|---|---|---|---|
| F1 | Whether Pinecrest invokes the termination-for-cause clause for repeated Sev 1s | Renee, after she has read the final RCA | 00:29:11-00:32:24 |
| F2 | Renee's request that Tallyline stay at Sev 1 through Cyber Monday | Monday's status call | 00:41:23-00:41:47 |
| F3 | Whether Tallyline covers the roughly $38,000 in goodwill credits | Tallyline's credit review (same review as the service credit, final RCA) | 00:21:10 |

## Open questions

| # | Question | Raised by | Evidence |
|---|---|---|---|
| Q1 | Were there other sync gaps beyond the three known windows (check back to October still running) | Malik Johnson / Renee Castillo | 00:15:29-00:16:51; 00:48:59-00:49:36 |
| Q2 | Can the dead letter queue alert also go to Pinecrest (customer webhook), not only Tallyline's on-call; Hollis said he would have to check | Chris Bauer | 00:34:40-00:35:29 |

## Needs confirmation

- Which weekend and Monday the severity rule (D7) refers to. Reading A: this coming weekend, hotfix runs through Sun 22 Nov and downgrade is Mon 23 Nov; this fits Renee's reply asking to stay Sev 1 "through cyber monday" (00:41:23) and the deferral to "monday's status call". Reading B: Black Friday weekend, through Sun 29 Nov with downgrade Mon 30 Nov. Nadia said only "through the weekend", "through sunday" and "on monday" (00:40:29-00:41:04). The same applies to Hollis's tenant on-call "through the weekend" (00:41:52) and "before the weekend" in A13 (00:45:44).

---

1 item in "Needs confirmation" (which weekend the Sev 1 downgrade rule refers to).
