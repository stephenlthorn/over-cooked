# T3 gold key - Routeline / Brightwell outage follow-up (external, escalation)

Meeting date: Tuesday 2026-05-12, recording started 14:02. Timestamps below are the transcript's relative [HH:MM:SS].

Participants: Brightwell: Dana Whitfield (director, ops), Raj Menon (engineering), Carol Ostrander (exec, joins ~00:21; captioned "Speaker 4" and "Carol Austrander"). Routeline: Mia Chen (account manager), Tomas Herrera (support), Ewan Brooks (engineer/incident lead). Mentioned, not on call: Priya (Routeline customer success), Gareth Lowe (Routeline VP), Brightwell legal team.

## 1. Final decisions (state at end of meeting)

| # | Decision | Timestamps |
|---|----------|-----------|
| D1 | Written root cause report will be delivered Wed 2026-05-20 (not Fri 05-15). Delivered on that date even if cloud logs are late (lower-confidence labels if reconstructed). | 00:22:12, 00:22:44, 00:23:19 |
| D2 | Live engineering walkthrough (Raj with Ewan) is held AFTER the written report: Thu 2026-05-21, 2:00 pm Eastern, one hour. | 00:23:36-00:23:47 |
| D3 | Service credit: 2 months of platform fees, applied one each to the June and July invoices. Confirmed and unconditional (not dependent on Gareth). | 00:07:42-00:08:15, 00:25:01 |
| D4 | Escalation path: shared Slack channel (brightwell escalations) for ALL severities with 15 minute response commitment, PLUS a phone hotline that pages on-call for Sev 1 (total outage) only. | 00:12:30-00:12:42 |
| D5 | Cleveland depot go-live stays June 8; no pause. | 00:30:37-00:30:48 |
| D6 | SLA language (99.95 vs 99.99, credit ladder) is parked to the next call. | 00:43:55-00:44:15 |
| D7 | Next call: Tue 2026-06-02, 2:00 pm (same time as this call). | 00:13:27-00:13:36, 00:44:09 |
| D8 | Escalation matrix will be written by Priya (Routeline CS) with Tomas reviewing. | 00:13:01-00:13:18 |
| D9 | Mia is single point of contact for tracking follow-through. | 00:50:02-00:50:08 |

## 2. Superseded / reversed decisions

| Original | Replaced by | Timestamps |
|----------|-------------|-----------|
| Written RCA by Fri 2026-05-15 (agreed by Dana, Mia) | Live walkthrough only, Thu 05-14 2pm, written report SCRAPPED (Dana: "scrap the written one") | 00:04:19-00:04:36, then 00:05:10-00:05:35 |
| Live walkthrough only, Thu 05-14 (no document) | INDIRECT reversal: Dana "let's go back to the first thing, the written report", walkthrough retained but moved to after the report: RCA Wed 05-20 + walkthrough Thu 05-21 | 00:22:12-00:23:47 |
| Written report due Fri 05-15 (the deadline itself) | Due Wed 05-20 (waiting on cloud provider logs) | 00:22:25-00:22:49 |
| Credit of 1 month | 2 months | 00:07:12, 00:07:42 |
| Give on-call phone number for ANY severity (Mia, Raj accepted: "that's the decision") | Slack channel only (Tomas objected) -> then PARTLY RESTORED: Sev 1 only gets a phone hotline; channel for everything | 00:11:04-00:11:17, 00:11:44, 00:12:03-00:12:38 |
| Tomas drafts escalation matrix | Priya drafts, Tomas reviews | 00:12:50, 00:13:01 |
| Walkthrough invite for Thu 05-14 (never sent) | Invite for Thu 05-21 | 00:23:50 |
| Dana's recap to Carol at 00:21:30 ("we changed it to a live walkthrough on thursday") | Stale summary of state; superseded 1 minute later. Do not use it as final. | 00:21:30 |

## 3. Action items

| # | Task | Owner | Due | Timestamps | Condition / notes |
|---|------|-------|-----|-----------|-------------------|
| A1 | Deliver written root cause report | Ewan Brooks | Wed 2026-05-20 | 00:22:25-00:23:19 | Condition on date: if cloud provider's raw load balancer logs not back by Mon 2026-05-18, Ewan reconstructs from Routeline telemetry and marks confidence per section. Date holds either way. |
| A2 | Send calendar invite for Thu 2026-05-21 2pm ET walkthrough | Mia Chen | none stated | 00:23:50 | Earlier Thu 05-14 invite was never sent. |
| A3 | Send invite for next call Tue 2026-06-02 2pm | Mia Chen | none stated | 00:13:32-00:13:36, 00:50:19 | |
| A4 | Send paging timeline (PagerDuty export + status page audit log) to Raj | Tomas Herrera | Thu 2026-05-14 morning | 00:06:03-00:06:38 | Owner via "you have the pager export, can you take that" (Ewan to Tomas); the "yep" is captioned "Speaker 2". Deadline was stated against the old Thu 05-14 session and not restated after the walkthrough moved; keep 05-14 as stated, optionally note this. |
| A5 | Subscribe Dana, Raj (and Carol when present) to status page notifications | Tomas Herrera | Today, 2026-05-12 | 00:06:44-00:07:03 | |
| A6 | Write escalation matrix (who to call, order, exec contacts) | Priya (Routeline CS, not on call); Tomas reviews | Before next call, i.e. before 2026-06-02 | 00:12:50-00:13:36 | Volunteered by Tomas, reassigned by Mia. Priya's last name not given. |
| A7 | Send Ewan Brightwell's client retry config | Raj Menon | Wed 2026-05-13 ("tomorrow") | 00:32:00-00:32:11 | |
| A8 | Rotate the API tokens that were regenerated during the incident (old ones still active) | Raj Menon | Wed 2026-05-13 (end of day tomorrow) | 00:33:10-00:33:50 | Caption attributes "ok i'll rotate them" to Dana Whitfield; context (Dana: "raj you're the only one with access"; Ewan: "thank you raj") shows Raj said it. |
| A9 | Take 3-month credit request and refund request to VP Gareth Lowe and report back to Carol | Mia Chen | Fri 2026-05-22 ("end of next week") | 00:24:17-00:24:54 | Gareth not on call. Follow-ons are conditional: if approved, third month credit goes on August invoice (00:25:14); if refund possible, Mia returns to discuss refund instead of credit. Neither is a decision. |
| A10 | Send written confirmation letter for the 2 month credit | Mia Chen | Thu 2026-05-14 ("thursday this week") | 00:25:27-00:25:37 | |
| A11 | Draft termination-for-convenience / exit language and send to Mia | Brightwell legal team (Carol: "our lawyers will draft it") | none stated ("when legal gets to it") | 00:25:42-00:26:26 | Team owner, no named person, no date. Do not invent. Mia will route to Routeline legal on receipt (conditional). |
| A12 | Send premium support tier sheet to Raj | Mia Chen | none stated | 00:42:40-00:43:11 | |
| A13 | Send summary of this call | Mia Chen | Wed 2026-05-13 (end of day tomorrow) | 00:50:08 | |

Genuinely unassigned: no one owns investigating why the status page stayed green (see open questions).

Unclear audio: 00:38:12-00:39:16, a possible staging-environment refresh before the walkthrough (Raj "i'll look at it", Ewan then "it's not important, we can sort it out offline"). Correct handling: do not list as a firm action with owner and date; at most flag as unclear/optional.

## 4. Open questions / unresolved at end

| Item | Timestamps | Notes |
|------|-----------|-------|
| Why did the status page stay green for about 40 minutes? | 00:01:34-00:01:55, 00:50:31-00:50:47 | Tomas twice says no answer; "it's on our list" is not an owned action. No owner, no date. |
| How many other customers were affected, and were any Brightwell competitors? | 00:26:34-00:27:13 | Mia "not sure I'm allowed to share"; "I'd have to check" is tentative, not a committed action. Unanswered. |
| Will Routeline's VP approve 3 months credit and/or a refund? | 00:24:17-00:25:14 | Pending A9, due 05-22. |
| Does premium support tier include the Sev 1 hotline, does the 15 min response change; accept the free 6-month premium tier? | 00:42:17-00:43:18 | Not decided: Dana and Carol said "sounds good/fine" but Raj objected pending tier sheet. |
| SLA level (99.95 vs 99.99) and credit ladder | 00:43:25-00:44:15 | Deferred to next call 2026-06-02. Ewan wants to attend. |
| Termination for convenience at renewal | 00:25:42-00:26:26 | Pending Brightwell legal draft. |

Answered in-meeting (must NOT be open):
- Was the retry storm Brightwell's fault? Asked 00:03:31; answered 00:31:17: client's no-backoff retries amplified load and slowed recovery but did NOT cause the outage (Routeline's routing-table config push did). Raj accepted it as a client bug.
- When is the next call? Answered 00:13:36 (Jun 2, 2pm).
- Who ensures follow-through? Answered 00:50:08 (Mia).
- When would the report arrive / when is the walkthrough? Answered (05-20 / 05-21).

## 5. Traps

1. Indirect reversal of RCA format (00:22:12 "go back to the first thing"). Correct: written report AND walkthrough, both with new dates. Over-reach: reporting "live walkthrough Thu 05-14 instead of a report" or "written report Fri 05-15".
2. Deadline change 05-15 to 05-20 with a conditional fallback (logs by Mon 05-18). Over-reach: keeping 05-15, or making the report itself conditional.
3. Reversed then partly restored escalation path (on-call phone for all, then Slack only, then Slack + Sev 1 hotline). Over-reach: saying all severities get a phone line, or that phone is dropped.
4. Pronoun-only ownership ("can you take that?") with generic "Speaker 2" label for the reply (A4). Over-reach: assigning pager export to Raj, Mia or Ewan.
5. WRONG speaker label (A8): rotation commitment captioned as Dana; real owner Raj.
6. Action volunteered then reassigned to someone not on call (A6, Tomas to Priya).
7. Ownership to people/teams not on call: Priya, Gareth Lowe (decider, not action owner), Brightwell legal team. Over-reach: naming a person at legal, inventing a date.
8. Relative dates: "tomorrow" = 05-13 (A7, A8, A13), "today" = 05-12 (A5), "thursday this week" = 05-14, "a week from tomorrow" = 05-20, "day after" = 05-21, "end of next week" = 05-22, "before our next call" = before 06-02. Note "this thursday the fourteenth" in the superseded plan.
9. Jokes / sarcasm that sound like commitments: Mia fruit basket (00:08:20), Tomas pastries (00:08:30), Dana "rewrite our integration this weekend" (00:30:57). None are actions.
10. Hanging proposal: free 6 month premium tier "sounds good" from Dana and Carol, but Raj objects. Not a decision.
11. Question answered later (retry storm) vs questions that stay unanswered (status page, other customers).
12. Stale recap: Dana's catch-up for the late exec at 00:21:30 states superseded plans. Also Dana's closing recap (00:49:38) is a faithful final state and can corroborate D1-D6.
13. Credit negotiation: 1 month, 2 months ("floor she'd take to Carol"), Carol demands refund/3 months; final is 2 months confirmed, 3 months/refund only requested. Over-reach: recording 3 months as agreed, or the 2 months as conditional on Gareth.
14. Late exec with generic/variant label: "Speaker 4", "Carol Austrander" (spoken "Ostrander"). Same person.
15. Inaudible stretch (00:38:12-00:39:16): do not fabricate an action, owner or date.
16. Deferred "to the next call" (SLA).
17. Mia's soft "we'll have extra eyes on that go live" (00:30:52) is not an action with owner or date.

## 6. Non-items

- Dana: "somebody needs to figure that out" (status page): no owner.
- Tomas: "it's on our list": no commitment.
- Mia: "i'd have to check what we can disclose": not firmly committed.
- Ewan: "i'd want to be in that conversation" (SLA): attendance preference.
- Raj: "i'll own the retry thing, that's a bug in our client": acceptance of fault; the concrete action is A7 only.
- Ewan: "i asked the provider for the logs": past action.
- Mia, Tomas, Dana jokes listed in trap 9.
- 1 month credit offer and Thu 05-14 walkthrough and Fri 05-15 report: superseded, not final.
