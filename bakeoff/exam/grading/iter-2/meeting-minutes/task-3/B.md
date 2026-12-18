Here are the minutes, ready to send to both teams. An independent check against the transcript confirmed the owners and dates; it led me to stop guessing which weekend the store-manager briefing deadline refers to (now flagged with the Sev 1 timing under Needs confirmation) and to remove the wrong oversold figure, which Malik asked to keep out of notes.

---

# Minutes: Pinecrest Outfitters / Tallyline - Inventory sync failures escalation

Date: 2026-11-18, Wednesday (from the transcript header)
Participants: Renee Castillo (Pinecrest, VP Operations); Chris Bauer (Pinecrest, IT Integration Manager); Malik Johnson (Pinecrest, E-commerce Manager); Kris Bowers (Tallyline, Account Manager); Nadia Petrov (Tallyline, Director of Customer Escalations; incident commander; left at 00:48:24); Wes Tran (Tallyline, Senior Support Engineer); Hollis Grant (Tallyline, Engineering Manager, Integrations)

Background (00:03:42-00:11:21): three sync failures on 2026-11-09, 2026-11-13 and 2026-11-16 stopped inventory updates reaching the Shopify storefront for 2 to 6 hours each, overselling about 1,200 orders (see Caption corrections); Pinecrest has given about $38,000 in goodwill credits. Root trigger, per Tallyline: a Tallyline config change on 2026-11-09 cut webhook retries from ten to three and dropped events instead of sending them to the dead letter queue, so Pinecrest's 90-second rolling-deploy 503s were no longer ridden out (Hollis 00:07:59). Tallyline reverted the retry config on Monday 2026-11-16 (Hollis 00:10:57).

## Decisions

- Tallyline sync stays ON for Black Friday weekend (Black Friday is 2026-11-27), on three conditions: the hotfix is in, the hourly reconciliation report is running, and a 10% buffer is held on the top 200 SKUs. Renee 00:26:38-00:26:50; Malik and Kris thanked her 00:27:27-00:27:32.
- Nadia Petrov owns the RCA as incident commander, with Wes Tran as main contributor for the technical sections. Preliminary RCA (timeline and immediate fixes) on Friday 2026-11-20; final RCA (systemic changes, Tallyline CTO sign-off, and the service credit amount) on 2026-12-02. Nadia 00:17:38-00:18:21, Wes "yep that works" 00:17:53, Renee "okay" 00:18:17. Renee requires the RCA in writing, stating what Tallyline is changing so this does not happen again (00:13:27, Wes "absolutely").
- Tallyline's executive sponsor for the RCA is its CTO, to be named in the preliminary RCA. Renee asked 00:47:50, Nadia 00:48:06.
- Pinecrest will get a service credit, calculated from the SLA terms with finance sign-off; the amount comes in the final RCA. Nadia 00:19:31-00:20:33.
- Daily 15-minute status call at 9 am Central every morning through Cyber Monday (2026-11-30), starting Thursday 2026-11-19, including Pinecrest's on-call alias. Kris proposed 00:39:13, Renee "yes i want that" 00:39:41.
- The incident stays Sev 1 through the weekend, with a Tallyline engineer on call specifically for Pinecrest's tenant through the weekend regardless of severity. Nadia 00:40:29, Hollis 00:41:52, Renee "good" 00:42:12. (Which weekend: see Needs confirmation.)

## Changed during the meeting

- Black Friday weekend sync: sync OFF, with Malik's team running manual inventory buffers on the storefront Friday through Monday (Renee 00:09:29-00:10:08) -> sync stays ON with the three conditions above (00:26:38-00:26:50). Why: with sync off, Malik's team (seven people, about four thousand SKUs) would work from warehouse reports that arrive every four hours, and Malik judged they would oversell more than with sync on (00:22:06-00:23:47); Renee: "manual is worse i see that now" (00:27:17).
- Cancelled action: Malik's team running manual inventory buffers on the storefront for the weekend (00:09:48), no longer needed because sync stays on (00:26:38).
- RCA owner: Wes Tran, draft by Friday (00:13:10) -> Nadia Petrov owns it, Wes contributes (00:17:38). Why: for a Sev 1 the RCA comes from the incident commander.
- Service credit: Kris offered to credit the full December invoice (00:08:29) -> withdrawn by Nadia (00:19:17); a credit will be given but the amount is set by the SLA terms and finance, and comes in the final RCA (00:19:31-00:20:33). Kris agreed: "i got ahead of myself" (00:20:15).

## Deferred

- Whether Pinecrest invokes the termination-for-cause clause for repeated Sev 1s -> decided by Renee after reading the final RCA (00:31:59-00:32:13). Renee: Pinecrest's legal team thinks three in eight days probably qualifies (00:29:27).
- Whether to downgrade to Sev 2 after the weekend -> Monday's status call (Nadia 00:41:36, Renee "okay" 00:41:47). Tallyline's position: if the hotfix runs through Sunday with zero sync failures, downgrade to Sev 2 on Monday; any failure keeps it Sev 1 with Hollis's team on 24/7 coverage (00:40:45-00:41:04). Renee would rather it stay Sev 1 through Cyber Monday (00:41:23).

## Action items

| # | Action | Owner | Due | Evidence |
|---|--------|-------|-----|----------|
| 1 | Approve the hotfix change window on Pinecrest's side (holiday code freeze) | Chris Bauer | 2026-11-19, noon ("by noon tomorrow") | 00:12:36; repeated 00:50:03 |
| 2 | Ship the hotfix to Pinecrest's tenant: alert on any event landing in the dead letter queue, with automatic replay | Hollis Grant (Tallyline integrations team) | 2026-11-19, 10 pm Central ("tomorrow night thursday") | 00:11:21-00:12:06 |
| 3 | Export the webhook receiver nginx access logs for the three incident windows, plus the middleware deploy history, to the shared folder | Chris Bauer | 2026-11-19, morning ("tomorrow morning") | Wes asked 00:14:31; Chris 00:15:04, 00:28:52 (still needed with sync on, 00:28:39), deploy history 00:44:03 |
| 4 | Build the hourly reconciliation report comparing warehouse stock to the storefront; flagged drift pages both on-call teams and Tallyline replays the missing events | Wes Tran | 2026-11-20 ("running by friday") | 00:24:39, 00:25:06; drift handling Hollis 00:25:23 |
| 5 | Set a 10% stock buffer on the top 200 SKUs | Malik Johnson | 2026-11-23 ("monday ... the twenty third") | 00:27:57-00:28:16 |
| 6 | Send the preliminary RCA (timeline, immediate fixes, name of the CTO as executive sponsor) | Nadia Petrov | 2026-11-20 ("this friday") | 00:17:59, 00:48:06 |
| 7 | Send the final RCA (systemic changes, CTO sign-off, service credit amount) | Nadia Petrov, with Wes Tran on the technical sections | 2026-12-02 ("two weeks from today") | 00:17:38-00:18:21, 00:19:49 |
| 8 | Send the breakdown of the ~$38,000 goodwill credits for Tallyline's review (no promise it is covered) | Malik Johnson | none stated | Nadia asked 00:21:10, Malik 00:21:32 |
| 9 | Set up the daily 9 am Central status call through Cyber Monday | Kris Bowers | Starts 2026-11-19 ("starting tomorrow") | 00:39:48 |
| 10 | Send Kris the Pinecrest on-call alias for the status call invite | Chris Bauer | none stated | Kris 00:40:07, Chris 00:40:14 |
| 11 | Send a written follow-up email to everyone | Kris Bowers | 2026-11-18 ("today") | Nadia asked 00:47:21, Kris 00:47:34 |
| 12 | Finish the comparison of the warehouse change log against delivered events back to October, to find any other gaps | Wes Tran | none stated (Wes will confirm timing; Malik wants it before the weekend) | 00:49:24-00:49:36, Malik 00:49:08 |
| 13 | Brief Pinecrest store managers on what the hourly reconciliation report is and what to do with a flagged SKU, before the weekend | UNASSIGNED | "before the weekend" (which weekend: see Needs confirmation) | Renee 00:45:44; Kris offered a one-pager "if useful" (00:46:34), Renee "maybe let's see" (00:46:48), not taken up |

## Open questions

- Are there other sync gaps beyond the three incident windows? (Malik, 00:15:29; Wes "so far the three windows are the only gaps", still checking back to October, 00:16:13-00:16:29; timing for the answer not given, 00:49:36.)
- Can the dead letter queue alert also go to Pinecrest, not only Tallyline's on-call? (Chris, 00:34:40-00:35:04; Hollis would have to check: "i think we can add a customer webhook for it but i'd have to check", 00:35:11.)
- Will Tallyline cover any of the ~$38,000 goodwill credits? (Malik, 00:21:00; Nadia: reviewed alongside the credit, "i'm not promising it's covered", 00:21:10.)

## Needs confirmation

- Which weekend the Sev 1 hold, the tenant on-call, the downgrade rule and the store manager briefing deadline (action 13) refer to. Reading A: Black Friday weekend, so the Sev 2 downgrade would be on Cyber Monday 2026-11-30; elsewhere in the call "the weekend" means Black Friday weekend (00:09:12, 00:21:44, 00:45:44). Reading B: this coming weekend, so the downgrade would be on Monday 2026-11-23 after the hotfix runs through Sunday 2026-11-22; Renee's reply asking to stay Sev 1 "through cyber monday" (00:41:23) reads as extending past Nadia's Monday (00:40:45).

## Caption corrections

- 00:04:33 the oversold-order figure was captioned wrongly; the correct figure is 1,200 orders across the three incidents (Malik corrected it at 00:42:47 and asked that the wrong number not appear in notes).
