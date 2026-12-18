# t4 gold key - Weekly ops sync (internal), Mon Jun 8

Timestamps are hh:mm:ss from the start of the dump.

## 1. Meeting date and participants

Date: Monday June 8. The year is NOT stated anywhere in the transcript. June 8 is a Monday in 2026 (also in other years), so 2026 is a plausible inference but must be flagged as inferred or left off. All resolved dates below are written month/day, with weekday, as 2026 weekdays: "tomorrow" = Tue Jun 9; Wed Jun 10; Thu Jun 11; Fri Jun 12; "next Monday" = Mon Jun 15; Tue Jun 16; "next Wednesday" = Wed Jun 17 (the customer advisory call day); Thu Jun 18; Fri Jun 19 (Juneteenth, company holiday); Mon Jun 22; Wed Jun 24 (Q2 planning review); Fri Jun 26; "end of the month" = Tue Jun 30. Duration about 48 minutes (00:00:04-00:47:58).

Participants (all one company; internal call; roles are not all stated, so titles are inferred from function):
- Maya Chen - runs the meeting and owns the agenda and the go/no-go call; operations lead (title not stated).
- Jordan Okafor - engineering lead (owns the release, "my team", standup). LATE JOINER: joins 00:05:31.
- Elena Marsh - QA/testing.
- Ravi Menon - support lead (tier one support, tickets).
- Beth Alvarado - finance / vendor and hiring administration (invoice batch, budget, legal liaison). DROPS OFF EARLY: leaves 00:19:37.
- "+1 415 555 0142" - this is Dana, a senior executive with budget authority (approves spend over ten thousand, makes the renewal call, will phone customers). Title not stated. Identified by: Maya "hi dana" 00:01:38; Maya "dana's on the phone, she's at the airport" 00:05:38. Joins by phone from the first minutes (first speaks 00:01:33), DROPS OFF 00:21:51 to board.

Mislabelled captions:
- 00:10:07 labelled "Ravi Menon": this is Elena. Maya asked "elena could you take that" (00:09:53); the speaker says "i wrote the original rollback test harness" (QA); Maya answers "great, thanks elena" (00:10:17) and Elena says "thanks, yes. tomorrow" (00:10:22). The real Ravi speaks next at 00:10:26.
- 00:30:59 labelled "Beth Alvarado": this is Jordan. Beth left at 00:19:37 and does not return; the line is about the online migration flag (Jordan's work); Maya replies "oh that's great jordan" (00:31:16) and Jordan answers "no window. it'll be online" (00:31:21).

## 2. FINAL decisions

D1. Release 5.2 deploy: Tuesday Jun 16 at 23:00 (same time as before). Earlier version: Thursday Jun 11 at 23:00.
- Version 1: Maya proposes go for Thu the 11th, 23:00, 30-minute maintenance window (00:08:21); Elena ok 00:08:38, Jordan 00:08:40; Dana "then it's a go. go for thursday" 00:08:45. Re-asserted 00:21:36 (Dana) and 00:24:35-00:25:06 (Maya go/no-go, Elena "tight but yes", Jordan comfortable, Ravi "thursday is great", Maya "go for thursday the eleventh").
- Quiet killer: Beth 00:14:01 in passing: finance runs the enterprise invoice batch on the 11th and 12th, and the standing rule is nothing touching billing, invoice or export code goes out those two days (5.2 contains an invoice export rounding fix). Nobody comments (Maya just says "understood" and moves on at 00:14:26).
- Version 2: Jordan 00:29:42 "can we say tuesday the sixteenth for five point two. instead of thursday"; Maya 00:29:54 "fine" (the only agreement signal besides assents from Elena 00:29:56 and Ravi 00:30:02); Maya 00:30:08 "five point two goes out tuesday the sixteenth. same time, eleven at night"; Jordan 00:30:14 "same time yes". No reason is given aloud.
- Maya's recap restates the OLD version (Thursday 11th, 30-minute window) at 00:45:28; Jordan corrects at 00:46:06; Maya accepts at 00:46:32.

D2. Deploy method: online migration, no maintenance window, no customer downtime notice. Earlier version: 30-minute maintenance window with a customer downtime notice (00:08:21-00:09:10). Change: Jordan (caption labelled Beth) 00:30:59; Maya 00:31:16-00:31:35 ("no window, no notice"); Ravi 00:31:30; Jordan 00:32:22 (no maintenance page either). Rollback script stays the same (00:31:43-00:31:57).

D3. Pulsegrid (monitoring/alerting tool) is renewed; no migration to the self-hosted stack in Q2 (Q3 may be discussed later). Dana 00:11:52 ("we're not doing a migration this quarter"), 00:12:03, Maya 00:12:26, Dana 00:12:36 "yes. renew". Garbled as "pulse grid/pulse grade/pulsegrit"; same product.

D4. Hire one contract support agent through a staffing agency for 3 months, budget up to $18,000 (Beth proposes budget 00:16:10; Dana approves 00:16:25; Maya states decision 00:16:44). Agent will be remote (00:39:58).

D5. Release notes: Elena writes, Jordan reviews (Maya settles at 00:09:33 after both volunteer). Timing "the day before the release" (see actions).

D6. Weekly sync moves from Monday 10:00 to Monday 09:30 starting Mon Jun 15. Proposed by Maya 00:26:09; the only clear agreement is Elena's one-word "yep" (00:26:18) (Ravi inaudible "works" 00:26:23, Jordan "mm" 00:26:26); Maya confirms 00:26:28 and 00:26:58 ("i'll update the invite"). Recorded as decided.

Not decided / look-alike: Ravi's push to outsource overnight tier-1 to a BPO (see traps).

## 3. Deferred decisions

- Pulsegrid term (1-year about $36k vs 2-year about $66k total) - deferred until the formal quote arrives; to be decided at the next sync, Monday Jun 15 (Maya 00:13:28 "defer the term decision ... next monday", Dana "fine" 00:13:39; recap 00:45:28). Note: the figures are from the sales rep's email, "not firm" (00:12:43).
- Fall offsite (location and rough dates) - deferred to the Q2 planning review on Wed Jun 24 (Maya 00:18:14-00:18:35, Beth "that's fine").

## 4. Action items

Format: owner - task - due (original phrase) - evidence - notes.

Release 5.2:
A1. Jordan - merge the invoice export rounding fix. Due Wed Jun 10 end of day ("by wednesday end of day"). 00:07:05; re-stated and unchanged 00:30:43-00:30:50.
A2. Jordan - run the final load test against staging. Due Tue Jun 9 ("tomorrow"). 00:07:05, 00:30:50. CONDITIONAL: if p95 comes in over 800 ms, he holds the release and tells Maya straight away (00:07:53-00:08:15; recap 00:47:24). Not an unconditional action to "hold the release".
A3. Elena - retest / full regression of 5.2 before release. Originally Thu Jun 11 morning (00:07:05). Final: Mon Jun 15 (00:30:17-00:30:37: "monday the fifteenth instead of thursday morning. the day before the release"). Tricky: date tied to the release date that changed.
A4. Elena - write the 5.2 release notes, Jordan reviews. Due "the day before the release": Wed Jun 10 originally (00:09:12-00:09:49), final Mon Jun 15 (00:30:27-00:30:40 and 00:46:06). Tricky: both Jordan (00:09:19) and Elena (00:09:22) say "i'll do them"; Maya settles at 00:09:33 for Elena, Jordan reviews (Jordan 00:09:41).
A5. Elena (caption mislabelled as Ravi) - run the rollback script test against the 5.2 migration on staging. Due Tue Jun 9 ("tomorrow"), 00:09:53-00:10:22; re-affirmed 00:31:49-00:31:57 and 00:47:24. Not due Jun 11.
A6. Jordan - check who is on call for the deploy night (was Thursday, now Tue Jun 16); no date. 00:25:23-00:25:46, 00:32:02. Minor.
A7. Jordan - share the folder of anonymised legacy exports with Elena. Due today Mon Jun 8 ("today. after this"). 00:24:03-00:24:17.
A8. Jordan - CONDITIONAL: if Elena finds an uncovered case, add it to the rounding fix before Wednesday. Trigger: Elena reports a case (00:24:20). Elena - CONDITIONAL: if the list shows customers on 3-decimal-place currencies, add test cases (00:39:10).

Support / customers:
A9. Ravi - compile the list of enterprise customers still on the legacy export format (with a currency column). Due Tue Jun 16 ("tuesday next week. the sixteenth", day before the advisory call on the 17th; Dana 00:04:08-00:04:48; reconfirmed 00:38:25-00:38:32, "promise me the sixteenth"; 00:47:07). The date does not change even though he may finish earlier.
A10. Jordan - run the config-table query tonight and send the raw output to Ravi. Due Mon Jun 8 night ("tonight, monday night"). 00:37:54-00:38:19. Supersedes Ravi's earlier plan to ask Jordan's team tomorrow (00:37:44).
A11. Ravi - when the list exists, check whether any customer uses a 3-decimal-place currency (e.g. Kuwaiti). No date ("when i have the list"). 00:38:35-00:39:25. Also an open question.
A12. Dana - phone the Brightside Clinics CTO. Due Wed Jun 10 midday ("wednesday ... midday wednesday"). 00:20:23. Say "this month, not a day" about the fix (00:20:59) is not a commitment.
A13. Ravi - send Dana the Brightside ticket history. Due tonight, Mon Jun 8. 00:20:23-00:20:36.

Pulsegrid / hiring:
A14. Beth - email Pulsegrid asking for the formal quote. Due today Mon Jun 8 ("this afternoon, today"). 00:13:21, 00:14:30.
A15. Legal (a team not on the call; Beth is the relay) - review Pulsegrid's updated data processing addendum before anything is signed. Due: none stated ("needed before we sign"). Beth forwards it (00:14:36-00:15:08).
A16. Jordan - CONDITIONAL: if the Pulsegrid 1-year quote comes back over $40,000, get a price from the hosted open-source vendor for comparison. Trigger: quote over 40k. Dana asks 00:13:39, Jordan accepts 00:13:49.
A17. Maya - send the job req to the staffing agency. Due Tue Jun 9 ("tomorrow"). Tricky: Beth first offers at 00:16:51 ("i'll send the job req ... tomorrow"), then hands it off before dropping off: 00:19:13 ("maya can you send that one"); Maya accepts 00:19:30; Ravi reminds Maya at the recap 00:46:42; Maya 00:46:46 confirms. Owner is Maya, NOT Beth.
A18. Maya - ask IT whether the contractor gets Slack immediately, when she sends the req. 00:39:41. Minor.

Planning and other:
A19. Elena, Ravi and Jordan (each) - send Maya their top three priorities for next quarter. Due "by next wednesday" = Wed Jun 17. 00:28:06-00:28:31.
A20. Jordan - bring a staging-stability plan with a real root cause ("not just we'll buy a bigger box"). Due Tue Jun 30 ("end of the month. june thirtieth"). 00:28:34-00:29:01.
A21. Elena - fix the wrong plan on the enterprise test accounts. No date ("i'll do it, it's two clicks"); Ravi offered too (00:29:16) but Elena takes it 00:29:20. Minor; do not assign to Ravi.
A22. Maya - ask Dana when she lands whether Corvane should get the SOC 2 report. No explicit date. 00:36:48-00:37:02. Minor.

Corvane security questionnaire (customer-prospect due to Corvane Fri Jun 26; garbled "corvain/cor vane"):
A23. Maya - policy/compliance sections, final read-through and submission. Due Fri Jun 26 (00:33:28-00:34:47; 00:41:57).
A24. Jordan - technical half (architecture, encryption, backups, access control) delivered to Maya. Due Mon Jun 22 ("say the twenty second, the monday"). 00:34:27-00:35:00; reconfirmed 00:41:14.
A25. Ravi - support SLA section (about six questions). Due originally Fri Jun 19 (00:35:20), moved to Thu Jun 18 because Jun 19 is a company holiday (00:41:14-00:41:50). Final Thu Jun 18.
A26. Elena - SDLC and testing section. Due originally Mon Jun 22 ("same date", 00:35:50-00:36:00), moved to Fri Jun 12 because Elena is off Jun 22 (00:40:34-00:41:10). Final Fri Jun 12. Tricky: Jordan first claims it (00:35:34), Elena takes it (00:35:40), Jordan agrees (00:35:46).

UNASSIGNED (nobody takes):
U1. Update the tier-1 support playbook (stale; mentions the old billing portal). Raised 00:22:19; Ravi "drowning", Elena "not a qa thing", Jordan "i don't own anything in the support docs", Maya "i don't have time either" (00:22:41-00:22:58). No owner. Wanted before the contractor starts.
U2. Update the on-call handbook (three years old, lists someone who left in 2023). 00:23:12-00:23:36 ("somebody should" x2). No owner. Maya "let me think about what to do" and 00:47:38-00:47:45 "no owner".

### Cancelled actions
X1. Ravi - draft the customer downtime notice by Wed Jun 10, to go out Thu morning (assigned 00:08:53-00:09:10). Cancelled by D2 (00:31:25 "ravi, you can stop that", 00:31:35 "no window, no notice"). Maya's recap (00:45:28) wrongly includes it; the correction at 00:46:06 stands.
X2. (Superseded) Elena's retest Thu Jun 11 morning and release notes Wed Jun 10 - replaced by Mon Jun 15 (A3, A4); not cancelled.
X3. (Superseded) Ravi asking Jordan's team tomorrow for the query - replaced by A10.

## 5. Open questions at end of meeting

Still open:
- How many customers, and which enterprise ones, are on the legacy export format? 00:04:52-00:04:57 "no idea". Assigned to Ravi (A9) - open question and action.
- Do we have any customers using 3-decimal-place currencies? 00:39:02-00:39:06 "i don't know"; Ravi to check when he has the list (A11).
- Is the staging environment the same size as production (for the load test)? 00:07:38-00:07:51: "roughly ... close. it's not identical" - vague non-answer, still open.
- Does the online migration flag work on the legacy export tables? 00:42:45-00:43:18: "it should. i think. i haven't tried it ... we'll see" - vague, no owner, still open (Elena wants it tested before sign-off on the 16th).
- How to cover the support gap before the contractor starts (2-3 weeks after the req)? Ravi 00:32:38; Maya "i don't have an answer. let me think about it" 00:32:48. Open.
- Who is on call for the deploy night? Jordan to check (A6).
- Who owns the two stale docs? (U1, U2.)

NOT open (answered during the call):
- Does the rounding fix touch the legacy export format? Asked 00:05:01 and 00:06:44; answered 00:06:50: yes, legacy format only (the new format uses integer cents).
- Are the sixty tickets the same bug as the rounding bug? Asked 00:06:15; answered 00:06:19: no, the tickets are the 5.1 export crash, already fixed in 5.2; rounding is a second bug.
- When does the Pulsegrid renewal happen? Beth first says "the first of july i think" (00:11:11) and then corrects at 00:15:29: July 15, "not the first".
- Does the new Pulsegrid price apply to this month's bill? No, starts at renewal (00:15:11-00:15:21).
- Is the Brightside CTO on the legacy format? Yes (00:20:45).
- Does the rollback still work with the online migration? Yes, same script (00:31:43-00:31:49).
- Does zero downtime change the test plan? Skip the maintenance page (00:32:14-00:32:28).

## 6. Traps

T1. Quiet reversal: Thu Jun 11 -> Tue Jun 16, caused only by Beth's passing remark about the Jun 11-12 billing/invoice/export code freeze (00:14:01). Careless: records "go for Thursday Jun 11" (00:08:45 / 00:25:06 / recap), or records Jun 16 as an unexplained "preference". Correct: final Jun 16; mention the freeze as the (inferred) reason, and that Dana's earlier Thursday "go" was superseded. Dependent dates also move: regression and release notes to Mon Jun 15.

T2. Old version in the recap, corrected: Maya's 00:45:28 recap (Thursday, 30-minute window, downtime notice Thursday morning, tests Thursday, release notes Wednesday, Beth sending the req) is mostly outdated. Corrected by Jordan 00:46:06 and Ravi 00:46:42. A careless tool copies the recap.

T3. Later decision cancels earlier action: zero-downtime (D2) kills Ravi's downtime notice (X1).

T4. Mislabelled captions: 00:10:07 (Elena as Ravi) and 00:30:59 (Jordan as Beth, after Beth left). The Dana line identity: phone number only.

T5. Two volunteers: release notes (Jordan and Elena; Elena writes, Jordan reviews). Also Ravi/Elena both able to fix the test accounts (Elena does).

T6. Handoff accepted: Beth to Maya for the agency req (A17). Beth leaves early (00:19:37); Dana leaves early (00:21:51).

T7. Team not on the call: Legal reviews the data processing addendum (A15); Beth only forwards it.

T8. Unassigned tasks: tier-1 playbook and on-call handbook (U1, U2). Careless: assigns to Ravi (who said "i'd love to but i'm drowning") or Maya.

T9. Moved deadlines and tied dates: Elena's section Jun 22 -> Jun 12 (out of office); Ravi's section Jun 19 -> Jun 18 (company holiday); regression and notes follow the release to Jun 15; Ravi's list stays Jun 16. "Next wednesday" = Jun 17; "end of the month" = Jun 30; "before the customer advisory call on the 17th" = by Jun 16.

T10. Unagreed confident suggestion: Ravi's "we should outsource overnight tier one to a BPO ... i'm telling you, we should do this" (00:02:23); Maya "i hear you ravi" (00:02:55), Elena objects (00:02:58), Maya shelves it (00:03:07); Ravi repeats 00:16:35 ("long term answer"), Maya "noted". NOT a decision, NOT an action.

T11. Decision agreed by one word: sync move to 09:30 (Elena "yep" 00:26:18) and the release date (Maya "fine" 00:29:54). Must be recorded as decisions.

T12. Deferred: Pulsegrid term (to Jun 15) and offsite (to Jun 24). Careless: picks 1-year or 2-year, or Asheville as a venue.

T13. Corrected fact: Pulsegrid renewal is July 15, not July 1.

T14. Year missing from the header; do not invent a year without flagging.

T15. Conditional actions with triggers: A2 (p95 over 800 ms), A8 (uncovered case; 3-decimal currencies), A16 (quote over $40k).

### Look-alike non-items (must NOT appear as decisions or actions)
- Ravi 00:01:58: past mistake (forgot to tag two enterprise tickets "that's on me, they're sorted now") - no action.
- Jordan 00:12:08: "i can rebuild the entire monitoring stack myself this weekend, no problem" - sarcasm; Maya, Elena and Jordan confirm it is a joke (00:12:17-00:12:23).
- Jordan 00:17:24: "if we did land the corvane deal we'd need two more engineers" - hypothetical; Maya "we are not planning for that yet".
- Elena 00:18:38: visual regression testing "sometime next quarter" - idea for later, "not now".
- Maya 00:43:53-00:44:34: weekly dashboard of backlog and first response time - idea; "after the release", Jordan "not this month". Not an action for Ravi.
- Jordan 00:11:59 and Dana 00:12:03: revisit migration "in q3" - parked topic, not a task.
- Elena 00:32:56-00:33:25: offers to take a few export tickets "maybe after the release" - Maya "let's not commit that". Not an action.
- Maya 00:21:29 "if it falls over we move it" - generic contingency, no owner or measurable trigger; the real trigger is A2.
- Dana 00:20:59 "i'll say this month. not a day" - messaging stance, not a commitment to a date.
- Lunch plans 00:42:24-00:42:38; coffee machine/airport/chair banter; Ravi/Elena test account side chat 00:17:46 and 00:29:04; Maya "i'll think about it" about the handbooks (00:23:36, 00:35:45) is not an owned action.
- Beth 00:14:01 "thursday and friday i'm basically unavailable" - availability, not a task.
