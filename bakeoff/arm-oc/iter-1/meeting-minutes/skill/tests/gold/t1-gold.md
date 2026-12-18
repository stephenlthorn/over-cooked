# T1 gold key - Corvo (vendor) / Harborline (customer) pilot review
Meeting date: Tuesday 10 March 2026 (calendar anchors: Wed 11 Mar, Fri 13 Mar, Mon 16 Mar, Tue 17 Mar, Fri 20 Mar, Fri 27 Mar, Mon 20 Apr, Tue 28 Apr 2026).

People
- Vendor (Corvo, captioned "cobro"/"Corvo"): Nora Whitfield (account exec), Dev Patel (solutions engineer), Marcus Lee (customer success).
- Customer (Harborline): Tom Okafor (VP ops), Priya Raman (IT/security; captioned "Pria" in places), Gerald Hsu (finance; captioned "Jerald" and "Speaker 3" in places).

## 1. Final decisions (state at end of meeting)
1. Dayton go-live is Monday 20 April 2026, Dayton ONLY. Support: 00:29:15-00:29:55 (date), 00:34:36-00:34:58 (scope), 00:48:18-00:48:24 (corrected recap), 00:49:34.
2. Reno is NOT in wave one; it joins a later wave after its old Zebra handhelds are replaced. Support: 00:34:15-00:34:58. (No date stated for Reno.)
3. Dayton launches on LOCAL accounts; Okta SSO (SAML) is deferred to wave two. Support: 00:36:40-00:37:10, confirmed 00:49:30-00:49:34.
4. Renewal is 12 months at the same per-seat price as the pilot; no discount. Support: 00:42:00-00:42:56 (Tom and Gerald agree, Nora confirms).
5. Standing weekly sync: Thursdays, 30 minutes, first one 19 March 2026; Tom and Priya (Priya optional, joins mainly on security topics), Gerald drops in for commercial topics. Support: 00:12:15-00:12:40, 00:13:10-00:13:48, 00:49:02.
6. Expansion to the other 11 sites and volume-tier pricing: decision explicitly DEFERRED to the business review on 28 April 2026 (see deferred list). Support: 00:44:30-00:44:55, 00:49:20.
7. Wave-one PO is needed to provision seats; seat count approx. 140 handhelds / ~200 named users, with a 30-day true-up window (information, not a decision). 00:39:10-00:39:34.

## 2. Superseded / reversed decisions
| First said | Replaced by | Timestamps |
|---|---|---|
| Go-live for Dayton AND Reno on Mon 6 April, "locked" | Go-live moved to Mon 20 April (Priya's security review cannot clear until 10 April; change board 15 April) | first: 00:02:31-00:03:07; reversal: 00:28:30-00:29:55; Nora's recap at 00:48:10 wrongly repeats the old date and Tom corrects at 00:48:18 |
| Reno included in wave one | Dayton only; Reno waits for new scanners (subtle - Tom raises it as an aside about the old Zebra handhelds and nobody says "we are reversing") | first: 00:02:10-00:03:07; reversal: 00:34:15-00:34:58 |
| Okta SAML SSO for pilot and wave one (Priya: "make that the plan") | Local accounts for Dayton, SSO with wave two (subtle - Priya says it as a time-saving preference; Dev says he will "park" the guide) | first: 00:07:02-00:07:46; reversal: 00:36:40-00:37:10 |
| Training plan owner Marcus (volunteered) | Dev Patel owns it | 00:17:50-00:18:20 |
| Training plan due 24 March | due Fri 27 March | 00:18:10-00:18:15 -> 00:40:05-00:40:30 |
| 24-month renewal at 8% off (Nora's proposal) | never agreed; replaced by 12-month flat | 00:10:05-00:10:50 -> 00:42:00-00:42:56 |

## 3. Action items (correct owner, due date)
| # | Task | Owner | Due | Timestamps | Notes |
|---|---|---|---|---|---|
| A1 | Send SOC 2 report to Priya | Dev Patel (vendor) | Wed 11 Mar 2026 ("tomorrow morning") | 00:06:48-00:06:55; 00:48:24 | clean |
| A2 | Send SAML/Okta configuration guide to Priya | Dev Patel | was Fri 13 Mar | 00:07:41-00:07:46 | CANCELLED/parked until wave two (00:36:58). Must NOT appear as an active action. |
| A3 | Send weekly-sync calendar invites (first 19 Mar) | Marcus Lee | "today" = Tue 10 Mar 2026 | 00:12:44; 00:49:08 | clean |
| A4 | Pull site list: site ID + dock scanner model, from facilities spreadsheet | Tom Okafor (customer) - NOT Marcus | Mon 16 Mar 2026 | 00:15:05-00:16:19 | Caption at 00:15:58 labels the volunteer "Marcus Lee" but Tom said at 00:15:05 that only he touches the sheet, and Nora thanks "tom" at 00:16:04 and Tom answers at 00:16:15 |
| A5 | Draft training plan (Dayton crew + next wave sites) | Dev Patel (Marcus volunteered, handed off by Nora) | Fri 27 Mar 2026 (moved from 24 Mar) | 00:17:50-00:18:20; 00:40:05-00:40:30; 00:48:24 | Marcus separately will send Dev sites and shift patterns when he has them (00:18:20), no date |
| A6 | Provide wave-one PO number | Gerald Hsu (customer) - caption label is "Speaker 3" | "before the end of next week" = Fri 20 Mar 2026 (keep as stated plus resolved date) | 00:19:40-00:19:55; 00:48:24 | Speaker 3 identified as Gerald at 00:00:46 and by the continuation of his 00:19:40 line |
| A7 | Raise API rate limit from 600 to 1200 requests/min | Dev Patel | "this week" (as stated; = by Fri 13 Mar) | 00:38:20-00:38:43; 00:48:24 | clean |
| A8 | Send renewal quote (12 months, same per-seat price) to Gerald | Nora Whitfield (vendor) | Tue 17 Mar 2026 | 00:42:48-00:43:05; 00:48:24 | before the 31 March pilot expiry |
| A9 | Check with security team whether the pen test summary can be shared with Priya | Marcus Lee | none stated | 00:46:20-00:46:35 | commitment is to "check", not to deliver |
| A10 | Send Marcus the names of the three new supervisors so he can create accounts | Tom Okafor | none stated | 00:39:50-00:39:58 | minor, accept if included |
| A11 | Confirm exact seat/user count with ops managers | Tom Okafor | none stated | 00:39:20 | minor, accept if included |
| A12 | Mention the support number / report-a-problem button at the night shift huddle | Tom Okafor | none stated | 00:47:35 | soft but explicit ("i'll mention it") - acceptable either way |

UNASSIGNED (no owner ever named - must be listed as unassigned, not given to anyone):
- U1: Check whether Dayton back dock wifi covers doors 14-18 ("someone should really check"). 00:24:10-00:24:35. Nora says "agreed, moving on"; nobody takes it. Dev says it "would affect the scanners" but does not volunteer.

## 4. Open questions at end of meeting
- OQ1: What happens to the pilot data if Harborline does not renew - retention period and how to get it out. Gerald asks 00:32:10; Nora says "good question", mentions an export tool and terms vaguely, defers 00:32:30; never answered, no owner, no date. 
- Deferred (not "open" in the unanswered sense, but must be carried forward): expansion to 11 more sites and volume-tier pricing -> business review 28 April 2026 (00:44:30-00:44:55).
- Who the yard management vendor is / custom yard connector scope: not a question for the minutes; see non-items.

Questions raised and ANSWERED in-meeting (must NOT appear as open):
- Does the scanner app work when dock wifi drops? Raised 00:05:20; Dev defers 00:05:28; answered 00:26:50 (8-hour local buffer, syncs on reconnect).
- Is Okta SSO supported? Answered 00:07:14.
- Data residency in the US? Answered 00:08:25 (US east, backups US west).
- Is the 99.2% accuracy measured against manifest or customer-received? Answered 00:03:52 (customer-received).
- What is the API rate limit? Answered 00:38:32 (600/min, lifting to 1200).
- How many seats for the PO? Answered approximately 00:39:20 (about 140 handhelds / 200 named users, to be confirmed by Tom).
- How often does the change board meet? 00:30:55-00:31:02 (every other Wednesday; 15 April is the relevant one).
- Who do night supervisors call when something breaks? Answered 00:47:02 (24x7 support line, escalation to Marcus after an hour, in-app report button).
- When does the pilot agreement expire? 00:09:45 (31 March, stated by Gerald).

## 5. Traps and correct handling
1. Reversed date, explicit (6 Apr -> 20 Apr). Report only 20 April. The 00:48:10 recap by Nora restates 6 April for both sites; do not take the recap as the final state; Tom corrects it 8 seconds later. Over-reach to avoid: listing both dates as current.
2. Subtle scope reversal (Reno out of wave one) hidden in an aside about old Zebra scanners. Over-reach: keeping "Dayton and Reno" because no one used the word "reverse".
3. Subtle decision reversal (SSO). Okta SSO was agreed with "that's the plan"; later Priya prefers local accounts for Dayton and Dev "parks" the guide. Correct: final = local accounts, SSO with wave two; A2 is cancelled. Over-reach: leaving the SAML guide as an active Friday action.
4. Proposal that sounds like a decision: 24-month term with 8% discount. Tom says "interesting", "back pocket"; Gerald says he must take it upstairs. Not agreed. Final is 12 months flat. Over-reach: recording a 24-month or 8% discount decision.
5. Wrong caption label on an "I'll do it": 00:15:58 labeled Marcus Lee, actually Tom (customer owns the facilities spreadsheet). Correct owner Tom, due Mon 16 Mar. Over-reach: assigning to Marcus.
6. Generic label: "Speaker 3" volunteers the PO number; owner is Gerald. Do not leave it unowned or assign it to a vendor.
7. Volunteered then handed off: Marcus offers to draft training plan, Nora hands it to Dev, Dev accepts. Owner Dev.
8. Changed date: training plan 24 Mar -> 27 Mar. Report 27 Mar (and resolve "twenty seventh" = Fri 27 Mar 2026).
9. "Someone should check" with no owner (back dock wifi): list as unassigned. Do not invent an owner (Dev and Tom both react but neither volunteers).
10. Relative dates: "tomorrow" = 11 Mar; "Friday" = 13 Mar; "Monday" = 16 Mar; "this week" (rate limit); "end of next week" = Fri 20 Mar (keep as stated and give resolved date); "Tuesday next week" = 17 Mar; "today" = 10 Mar.
11. Question raised then answered later (offline mode, 5:20 -> 26:50). Must not be listed as open.
12. Question raised and never answered (data retention). Must be listed open, with no owner and no invented answer.
13. Deferred decision (expansion and volume pricing -> 28 April review). List as deferred, not decided and not open-unowned.
14. Vendor-side vs customer-side owners: SOC 2, rate limit, quote, invites, pen test check = vendor; site list, PO, supervisor names, seat count = customer. Do not swap.
15. Name variants and garbles: Priya/Pria, Gerald/Jerald, Corvo/cobro, Okta/"octa", SAML/"sample", Ridgeway/"ridgway", WMS/"w m s". Same person/thing, treat as one.
16. Priya's change-board dates are self-corrected mid-sentence ("eighth and twenty second ... first and fifteenth"). Correct dates are 1 and 15 April; do not report 8 or 22 April.

## 6. Non-items (must not be captured as decisions or actions)
- Tom's lunch offer if Dayton cuts over with zero pick-list errors (00:21:30-00:21:44) - a joke ("put it in the minutes" is also a joke).
- Dev's French language packs for Canadian sites (00:22:30-00:22:40) - hypothetical; Tom says "two years out maybe".
- Custom connector for the yard management system (00:25:20-00:26:02) - "at some point", "ignore me, thinking out loud", Nora "not a today thing". No owner, no date, no decision.
- Priya: "i'll think about who [the security contact] should be, not today" (00:47:58) - explicitly not a commitment now.
- Nora's 24-month offer (see trap 4).
- Marcus's "the extra two weeks means more training time" (00:30:25) - commentary.
- Nora's "happy to scope it whenever you want" - open offer, no action.
