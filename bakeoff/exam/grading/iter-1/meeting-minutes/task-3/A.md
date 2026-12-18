# Minutes: Pinecrest Outfitters / Tallyline - Inventory sync failures escalation
**Date:** Wednesday, November 18, 2026  **Duration:** ~51 min  **Source:** transcript.txt
**Attendees:** Pinecrest: Renee Castillo (VP Operations), Chris Bauer (IT Integration Manager), Malik Johnson (E-commerce Manager). Tallyline: Kris Bowers (Account Manager, ran the call), Nadia Petrov (Director of Customer Escalations; Sev 1 incident commander; left ~00:48), Wes Tran (Senior Support Engineer), Hollis Grant (Engineering Manager, Integrations)

**Background as stated:** Three sync failures (Nov 9, Nov 13, Nov 16) in which inventory updates from Pinecrest's warehouse system did not reach the Shopify storefront for 2-6 hours each, causing **about 1,200 oversold orders** (corrected from "12,000", see Needs verification) and about $38,000 in goodwill credits. Root trigger: a Tallyline config change on Nov 9 cut webhook retries from 10 to 3 and dropped events after 3 failures instead of sending them to the dead letter queue. Pinecrest's rolling middleware deploys (~90 seconds of 503s per node) exposed it. Tallyline (Hollis) accepted that the config change was the root trigger. The retry config was reverted on Mon Nov 16 (back to 10 retries with the dead letter queue). Black Friday is Nov 27.

## Decisions (final state at end of meeting)
1. **Tallyline sync stays ON for Black Friday weekend, on three conditions:** (a) the dead-letter-queue hotfix is deployed, (b) the hourly reconciliation report is running, and (c) a 10% stock buffer is in place on the top 200 SKUs. This reverses Renee's earlier decision to turn sync off. - Renee Castillo [L0125-L0128, 00:26:27]
2. **Hotfix deploys to Pinecrest's tenant Thursday, Nov 19, 10:00 pm Central.** It alerts Tallyline when any event lands in the dead letter queue for Pinecrest's tenant and replays it automatically. Subject to Chris approving the change window under Pinecrest's holiday code freeze. - Hollis Grant; Chris Bauer approving [L0054-L0059, 00:11:21]
3. **Nadia Petrov (incident commander) owns the RCA**, with Wes Tran as main technical contributor (replaces Wes's offer to write it). Preliminary RCA (timeline, immediate fixes) Fri Nov 20. Final RCA (systemic changes, Tallyline CTO sign-off, service credit amount) Wed Dec 2. Tallyline's CTO is the named executive sponsor. - Nadia Petrov, accepted by Wes and Renee [L0082-L0087, 00:17:09; L0236, 00:48:06]
4. **There will be a service credit, but no amount was agreed.** It is calculated under the contract's SLA terms, needs Tallyline finance sign-off, and will be stated in the final RCA. Kris's earlier offer of a full December invoice credit was withdrawn. - Nadia Petrov [L0091-L0096, 00:19:17]
5. **No contract decision today.** Renee will decide on the termination-for-cause clause (repeated Sev 1s) after reading the final RCA; she is explicitly keeping the option open. - Renee Castillo [L0155-L0156, 00:31:59]
6. **Daily 15-minute status call at 9:00 am Central, starting Thu Nov 19, through Cyber Monday (Nov 30).** - Kris proposed, Renee accepted [L0191-L0194, 00:39:13]
7. **Severity stays Sev 1 through the weekend.** Hollis's team has a dedicated on-call for Pinecrest's tenant through the weekend regardless of severity. - Nadia Petrov, Hollis Grant [L0199, L0205, 00:40:29]
8. **Pinecrest middleware deploys are paused** under Pinecrest's holiday freeze from Friday (Nov 20), which also removes the deploy-503 trigger. - Chris Bauer, Hollis agreed [L0218-L0221, 00:44:20]

## Action items
| # | Owner (side) | Action | Due | Status | Ref |
|---|---|---|---|---|---|
| 1 | Chris Bauer (Pinecrest) | Approve the Thu 10:00 pm CT hotfix change window under Pinecrest's holiday code freeze | Thu (Nov 19), noon | Open | L0059, 00:12:36 |
| 2 | Hollis Grant (Tallyline) | Deploy the DLQ alert + auto-replay hotfix to Pinecrest's tenant | Thu (Nov 19), 10:00 pm CT | Open (needs #1) | L0054-L0057, 00:11:21 |
| 3 | Wes Tran (Tallyline) | Build and run the hourly reconciliation report: compare warehouse stock to storefront, flag any SKU that drifts, page both on-calls, replay missing events | Running by Fri (Nov 20) | Open | L0116-L0120, 00:24:39 |
| 4 | Malik Johnson (Pinecrest) | Set a 10% stock buffer on the top 200 SKUs | Mon (Nov 23) | Open | L0133-L0135, 00:27:57 |
| 5 | Nadia Petrov (Tallyline) | Send the preliminary RCA (timeline, immediate fixes; confirm the CTO's name as executive sponsor) | Fri (Nov 20) | Open | L0085-L0087, 00:17:59; L0236 |
| 6 | Nadia Petrov (Tallyline) | Send the final RCA (systemic changes, CTO sign-off, service credit amount); Wes Tran contributes technical sections | Two weeks from today (Wed Dec 2) | Open | L0083-L0087, 00:17:38 |
| 7 | Chris Bauer (Pinecrest) | Export webhook receiver nginx access logs for the three incident windows, plus middleware deploy history/timestamps, to the shared folder | Tomorrow morning (Thu Nov 19) | Open | L0071, L0138, L0216 |
| 8 | Wes Tran (Tallyline) | Finish comparing the warehouse change log against delivered events back to October to find any other gaps (Malik wants it before the weekend) | No date given - Wes to get back on timing | Open | L0244-L0246, 00:49:24 |
| 9 | Malik Johnson (Pinecrest) | Send Tallyline the breakdown of the ~$38K goodwill credits, to be reviewed with the service credit (not promised to be covered) | no date given | Open | L0100-L0101, 00:21:10 |
| 10 | Kris Bowers (Tallyline) | Set up the daily 9:00 am CT status call through Cyber Monday, including Pinecrest's on-call alias | Starts Thu (Nov 19) | Open | L0194-L0196, 00:39:48 |
| 11 | Kris Bowers (Tallyline) | Send a written follow-up email to everyone | Today (Wed Nov 18) | Open | L0232-L0233, 00:47:21 |
| 12 | Unassigned | Brief Pinecrest store managers, before the weekend, on what the hourly reconciliation report is and what to do with a flagged SKU (stores share the BOPIS inventory pool). Raised by Renee. Kris offered a one-pager; Renee said "maybe let's see"; nobody owns it | Before Black Friday weekend | Unassigned | L0223-L0229, 00:45:06 |
| 13 | Malik Johnson's team (Pinecrest) | Run manual inventory buffers on the storefront Fri-Mon with sync off | Black Friday weekend | Cancelled - sync stays on (Decision 1) | L0046, 00:09:48 |
| 14 | Wes Tran (Tallyline) | Write the RCA (draft by Friday) | Fri (Nov 20) | Cancelled - Nadia owns the RCA; Wes is main contributor | L0061-L0062, 00:12:50 |
| 15 | Kris Bowers (Tallyline) | Credit Pinecrest's full December invoice | - | Cancelled - withdrawn by Nadia; credit amount to come in the final RCA | L0039, 00:08:29 |

**Minor follow-ups:** Chris Bauer: send Pinecrest's on-call alias email address to Kris for the daily call invite [L0195-L0197].

## Open questions and pending items
- **Service credit amount and the $38K goodwill:** pending SLA calculation and Tallyline finance sign-off; due in the final RCA (Dec 2). Goodwill coverage is not promised. [L0091-L0100]
- **Contract / termination for cause:** Pinecrest legal thinks three Sev 1s in eight days "probably qualifies". Decision deferred until Renee reads the final RCA. [L0140-L0156]
- **Severity downgrade:** Nadia: if the hotfix runs through Sunday with zero sync failures, downgrade to Sev 2 on Monday; any failure keeps it Sev 1 with Hollis's team on 24/7 coverage. Renee asked to stay Sev 1 through Cyber Monday. To be discussed on Monday's status call. [L0200-L0203, 00:40:45]
- **DLQ alert to Pinecrest:** the hotfix alert goes only to Tallyline's on-call today. Chris wants Pinecrest alerted too; Hollis thinks a customer webhook is possible but "would have to check". Not committed. [L0168-L0171, 00:34:54]
- **Status page:** Chris raised that it showed "all systems operational" during all three incidents because it covers only platform-wide issues. Hollis called it fair feedback; no change agreed. [L0162-L0167]
- **Other gaps before November 9:** so far the three windows are the only gaps found; the check back to October is not finished and has no date. [L0075-L0078, L0242-L0246]
- **BOPIS coverage:** buy-online-pick-up-in-store uses the same inventory feed, so the buffer "should" cover it (Renee); not confirmed. [L0187-L0190]
- **Black Friday capacity:** Tallyline load tests at ~3x normal peak across all tenants. Pinecrest forecasts ~2.5x last year's peak hour. Wes said "is inside the envelope, I'll stand behind that". Shopify API throttling adds a few seconds of lag, not hours. [L0174-L0181]

## Changed during the meeting
- **Black Friday sync:** Renee: sync OFF for Black Friday weekend, manual buffers by Malik's team Fri-Mon [L0045-L0048, 00:09:29] -> sync stays ON, with the three conditions above [L0125-L0127, 00:26:27]. Reason: manual adjustments from 4-hourly warehouse reports, with 7 people for ~4,000 SKUs, would oversell more than sync on (Malik).
- **Service credit:** Kris offered a full December invoice credit [L0039, 00:08:29] -> Nadia withdrew that; a credit is coming, amount set by SLA terms in the final RCA [L0091-L0096, 00:19:17]. Kris: "I got ahead of myself".
- **RCA owner:** Wes Tran, draft Friday [L0061-L0062, 00:12:50] -> Nadia Petrov owns it (Sev 1 process), preliminary Friday and final Dec 2, with Wes contributing [L0082-L0085, 00:17:09].
- **Oversold order count:** "about 12,000" [L0022, 00:04:33] -> corrected by Malik to 1,200 [L0209, 00:42:47].

## Needs verification
- **Oversold orders = 1,200, not 12,000.** The caption at L0022 reads "12,000"; Malik explicitly corrected it to "twelve hundred, one thousand two hundred" and asked that 12,000 not appear in anyone's notes. [L0022, L0209]
- **Which Monday the Sev 2 downgrade refers to:** Nadia's "runs through Sunday... downgrade on Monday" most likely means Sun Nov 22 / Mon Nov 23 (the hotfix ships Nov 19, and Renee's counter of "through Cyber Monday" implies an earlier date). It was not stated explicitly. [L0199-L0203]
- **Hotfix condition depends on Chris's approval:** sync stays on only if the hotfix is in. If the Thu 10:00 pm CT window is not approved by noon Thursday, the condition for Decision 1 is at risk; no fallback was discussed. [L0058-L0059, L0127]
- **Kris was briefly disconnected** around 00:37:57 (status page / Shopify throttling discussion). Nothing assigned to him in that stretch. [L0184]
- **Tallyline CTO's name** is not given; Nadia will confirm it in the preliminary RCA. [L0236]
