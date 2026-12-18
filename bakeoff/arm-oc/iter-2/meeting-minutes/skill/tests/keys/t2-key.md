# T2 gold key - Incident 4417 follow-up and Q2 planning (internal)

Timestamps are the cue START times in t2.txt (hh:mm:ss). Cue numbers in brackets.

## 1. Meeting date and participants

Meeting date: Wednesday 2026-05-13 (header "Date: 2026-05-13"). Call runs 00:00:04 to about 00:51:48. Internal engineering/product team. The incident (4417) was Thursday 2026-05-07.

People (the transcript only ever uses first names):
- Rachel Dunmore - Engineering Manager, chairs. Caption label correct ("Rachel Dunmore").
- Aarav Shah - Product Manager. Label correct. (ASR once writes "arrow", cue 91, 00:16:28.)
- Jordan Pike - mobile engineer. Label correct. Leaves at 00:36:57 (cue 216).
- "Speaker 1" = Kofi Mensah, backend lead (identified: Rachel addresses "kofi"/"coffee" while Speaker 1 answers, cues 66, 96-99; Aarav "kofi has a script", cue 91).
- "Speaker 2" = Lena Fischer, SRE and incident commander (Rachel "morning lena", cue 10, 00:01:02; Rachel "lena was the incident commander", cue 209). Leaves 00:19:13 (cue 106) for a page.
- "Speaker 3" = Nia Okoye, support lead. Late joiner, 00:04:47 (cue 28, self-identifies "it's nia").
- "Speaker 4" = Lena Fischer again. She rejoins at 00:30:41 (cue 182) under a NEW label; Rachel says "lena welcome back" (cue 183, 00:30:53). Speaker 2 and Speaker 4 are the same person; Speaker 4 never appears before 00:30:41.

Mentioned but NOT on the call:
- Priscilla - finance ops, signs refund batches.
- Mei Tanaka - comms, sends customer emails (ASR: "may in comms", cue 127).
- Halcyon - the payment gateway vendor (ASR: "hell sean", "hallsyn", "hell sean question").
- Architecture review board (meets 2026-05-27).
- Brightwell - an enterprise customer (about 40k/month) that asked for a call.

Caption label errors (must be corrected by the tool):
- Cue 67, 00:13:10, labelled "Jordan Pike" is Kofi (Speaker 1): "I'll put it up monday". Rachel had just asked Kofi (cue 66 "who's putting up the pr... coffee"); Jordan is mobile and is never asked about the queue worker; the recap at 00:49:35 says "kofi's pr on monday".
- Cue 210, 00:35:47, labelled "Speaker 1" is Lena: "I was the one running the call so I know the timeline best". Rachel had just handed the postmortem to Lena (cue 209, 00:35:25) because Lena was incident commander; Kofi had been the one saying "I can write it" (cue 208). The recap says "postmortem from lena", and Speaker 4 (Lena) later moves the due date (cue 298).
- Speaker 2 -> Speaker 4 is a relabel of one person (above).
- ASR name garbles: "coffee" = Kofi (cues 66, 98), "lina" = Lena (cue 67 context line), "arrow" = Aarav, "may in comms" = Mei, "item potency"/"I'm potency" = idempotency, "hell sean"/"hallsyn" = Halcyon.

## 2. FINAL decisions

D1. Fix design for the retry storm: idempotency keys on BOTH the capture and refund calls (derived from order id and attempt group), exponential backoff, and a retry cap of THREE. A duplicate-capture-attempts counter keyed by order id goes in the same PR and shows on the payments dashboard (00:14:10, 00:28:00).
- Path: Kofi proposes keys + backoff + cap of five (00:09:50, cue 51); Lena agrees with the approach (00:10:28); Rachel "five is fine. let's go with keys, backoff, cap of five" (00:10:42).
- QUIETLY CHANGED to three: after rejoining, Lena questions the cap at 00:31:18 ("three is plenty"), Kofi "yeah three is fine. three it is" (00:31:42). No one says "reverse" or "change the decision"; Rachel's recap at 00:49:35 uses "a cap of three retries".

D2. Rollout of the fix: behind a feature flag, STAGED 1% then 10% then 50%, first step (1%) on Thursday 2026-05-21.
- Path: Kofi "ten percent of traffic" on "wednesday" after review (00:13:40); Rachel "ten percent on wednesday. good" (00:13:54). DATE CHANGED: Aarav says there is a board demo next Wednesday with a deploy freeze Tuesday night through Wednesday (00:29:41); Kofi confirms Wed = the 20th (00:30:06); Rachel "so the ten percent can't be on wednesday. thursday then" (00:30:21); Kofi "thursday the twenty first" (00:30:31). PERCENTAGE CHANGED: Lena "I'd start at one percent, not ten... then ten, then fifty" (00:31:47); Kofi "fair. one percent first then ten then fifty" (00:32:10); Rachel "ok. fine by me" (00:32:17).
- RECAP ERROR: Rachel's recap at 00:49:35 says "ten percent on thursday the twenty first". Kofi corrects at 00:50:25 ("one percent first though"); Rachel accepts at 00:50:33 and 00:50:48 ("right. one percent. ok. sorry"). Final = 1% first on Thu 2026-05-21, then 10%, then 50% (no dates stated for the later steps).

D3. Customer remediation: ALL affected customers get their duplicate charges refunded automatically (script keyed on charge ids; run Thursday 2026-05-14 after finance sign-off). The $20 goodwill credit goes ONLY to customers who filed a support ticket (41 at last count, about $820, from the support goodwill line, under the discretionary limit so finance ops need not approve). Everyone else gets no credit.
- Path: refund plus $20 credit to EVERYONE affected: Nia proposes (00:18:25); Rachel "oh. yes. I think we should" (00:18:47); Aarav "ok with that in principle" (00:18:58); Rachel restates (00:19:06). DROPPED: Aarav relays finance ops' objection, about $6,200 unbudgeted (00:19:50); Rachel "refunds only. we drop the credit for now" (00:20:42); Nia accepts (00:20:57). PARTLY RESTORED: Nia asks for the credit for the 41 ticket filers only (00:32:40); Aarav says it is under the discretionary limit (00:33:21); Rachel "yes. twenty dollars credit for customers who filed a ticket, everyone gets the refund, and nobody else gets a credit" (00:33:35); Aarav "fine by me" (00:33:53); Rachel's recap 00:49:35 matches.

D4. Q2 scope for invoice export: PDF only. CSV export is cut and goes to the backlog. Aarav announces it (00:37:33, cue 222); Rachel replies only "ok" (00:38:00); Aarav restates "pdf only for q2, csv goes to the backlog" (00:38:02); Nia says only "mm" (00:38:10); Rachel's recap says "csv is out of the invoice export" (00:49:35). This is a real decision made with a one-word agreement.

Postmortem: written by Lena as incident commander (assignment, see action A8).

Not a new decision (restatements): the move to one-week primary on-call shifts starting with the June cycle (00:46:31-00:47:27) is explicitly already in the roadmap doc from last month ("this is just a reminder"); enterprise customers get "a summary not the doc" (00:49:24, "we've been through this").

## 3. Deferred decisions

DF1. Whether to switch away from the current payment gateway vendor (Halcyon). Kofi raises it (00:43:40); Rachel: it is an architecture and contract question, not for this call; "that goes to the architecture review. they meet on the twenty seventh. we'll take it there" (00:43:54). Deferred to the architecture review on Wednesday 2026-05-27. Recap 00:49:35 repeats it. Context given (not decisions): p99 latency up from ~800 ms to ~4 s since mid-February (00:44:35), contract renews in September (00:44:58), a March ticket was closed without a fix (00:45:25). No owner or action is assigned for putting it on the agenda.

## 4. Action items

| # | Task | Owner | Due | Conditional | Evidence | Tricky? |
|---|------|-------|-----|-------------|----------|---------|
| A1 | Put up the PR: idempotency keys on capture and refund, exponential backoff, retry cap 3, duplicate-capture-attempts counter | Kofi | Monday 2026-05-18 ("monday") | none | 00:13:03 Rachel asks Kofi; 00:13:10 reply (MISLABELLED "Jordan Pike"); 00:13:31; 00:14:10 counter; recap 00:49:35 "kofi's pr on monday" | YES - mislabelled caption; the scope also changed (cap 5->3). |
| A2 | Review Kofi's PR | Lena | Tuesday 2026-05-19 ("tuesday") | none | 00:13:18 "yeah I can review. I'll do it tuesday" (label Speaker 2 = Lena); recap | Moderate - the review request sits inside the mislabelled line. |
| A3 | Turn the feature flag on at 1% for the fix, then step to 10% then 50% | Kofi | Thursday 2026-05-21 for the 1% step (moved from Wed 2026-05-20, and from 10% to 1%). Later steps: none stated | none | 00:13:40 "I'd flip it on after the review lands"; 00:30:21-00:30:36 date; 00:31:47-00:32:17 staging; recap 00:49:35, correction 00:50:25 | YES - date moved, percentage changed, recap wrong. |
| A4 | Sign off the refund batch | Priscilla (finance ops) - NOT on the call | Thursday 2026-05-14, "first thing tomorrow morning" | none | 00:16:28 Aarav explains she signs batches and is not on the call; 00:17:52 "she said she'll sign it first thing tomorrow morning"; 00:18:02 Rachel "tomorrow is thursday" | YES - owner is another team, relayed by Aarav. |
| A5 | Run the refund batch (about 20 minutes) | Kofi | Thursday 2026-05-14, once Priscilla has signed | Depends on A4 sign-off | 00:18:02 Rachel asks Kofi (ASR "coffee"); 00:18:10 "I'll run the refund batch thursday as soon as priscilla signs off"; recap | Addressee-as-owner (Rachel speaks, Kofi accepts). |
| A6 | Send the apology email to affected customers | Mei Tanaka (comms) - NOT on the call | Friday 2026-05-15 ("friday morning") | none | 00:22:40 (ASR "may in comms"), 00:23:01 Rachel "friday morning", 00:23:04; recap "apology email friday from mei" | YES - owner is another team; "May" in the caption is the person Mei, not the month. Aarav briefed her already (past, not his action). |
| A7 | Make the pay button show a pending state instead of a spinner (and make it work when the app is backgrounded, per Nia 00:26:59) | Jordan | Monday 2026-05-18 ("the day before the branch cut"; Rachel: the release branch cuts "next tuesday" = 2026-05-19) | none | 00:26:10 Rachel asks Jordan; 00:26:22 "yeah sure"; 00:26:30-00:26:52 timing; 00:36:57 Jordan restates; recap | YES - addressee is the owner; relative date needs two steps (next Tuesday -> day before). |
| A8 | Write the blameless postmortem draft | Lena (as incident commander) | Monday 2026-05-18 (moved from Friday 2026-05-15) | none | 00:35:19 Kofi "I can write it" (volunteered, then not chosen); 00:35:25 Rachel hands to Lena; 00:35:47 acceptance (MISLABELLED "Speaker 1"); 00:36:03 "friday"; 00:48:51-00:49:17 Lena (Speaker 4) moves to "monday the eighteenth"; recap | YES - handoff + mislabelled acceptance + deadline moved. Owner is Lena, not Kofi. |
| A9 | Pull the list of customers who filed tickets (for the $20 credit) | Nia | none stated | none | 00:33:56 Rachel asks; 00:34:10 "I'll pull the list of ticket filers" | Undated - must stay undated. |
| A10 | Circulate the invoice-export scope doc | Aarav | Thursday 2026-05-21 | none | 00:38:12 "by friday the twenty second. no wait... thursday the twenty first"; 00:38:34 Rachel; 00:38:38 | YES - self-correction. 05-22 is wrong. |
| A11 | Build our own dedupe table instead of relying on the vendor's idempotency header | Kofi | none stated (the trigger date is Friday 2026-05-15) | ONLY IF Halcyon cannot confirm in writing that it honours the idempotency header on capture by Friday 2026-05-15; if they confirm, just use the header | 00:12:21 Kofi; 00:12:45 Rachel restates; 00:12:57; 00:48:20-00:48:43 Kofi and Rachel reconfirm; 00:50:53 Aarav | YES - conditional. |
| A12 | Announce the on-call change (one-week primary shifts from the June cycle) to the on-call list in the channel | Rachel | none stated | none | 00:46:58 "I'll tell the on call list in the channel" | Easy to miss; the on-call change itself is NOT a new decision. |
| A13 | Update the queue worker runbook (old retry logic, old escalation numbers) | UNASSIGNED | none | none | 00:45:43 Lena raises it; 00:45:58 Rachel "somebody needs to update the runbook"; 00:46:09 Kofi "mm"; 00:46:11 Lena "yeah"; 00:46:13 Nia "I don't know what's in it"; 00:46:19 Aarav "not me"; 00:46:23 Rachel "ok. well"; 00:46:26 "it's in the sre space"; 00:46:31 moves on | YES - nobody took it. Do NOT assign to Lena (SRE, "yeah" is agreement it is needed) or Kofi ("mm"). |

Notes on owners:
- Lena's two tasks are A2 and A8; Kofi's are A1, A3, A5, A11; Jordan has only A7; Nia only A9; Aarav only A10; Rachel only A12. The only other mentions are Priscilla (A4) and Mei (A6).
- Rachel's recap at 00:49:35 is the cross-check: keys/backoff/cap three; ten percent Thursday 21st (WRONG percentage, corrected 00:50:25); Kofi's PR Monday; Lena reviews Tuesday; refunds Thursday once Priscilla signs; credits only for ticket filers; apology email Friday from Mei; postmortem from Lena Monday; Jordan pending state day before the cut; CSV out; Halcyon question to the architecture review on the 27th.

## 5. Open questions at end of meeting

OPEN:
- Q1. Is the 312 figure customers or charges? Asked by Nia 00:05:07; Kofi "that's a good question", Aarav thinks customers (distinct ids), Kofi thinks charges, nobody knows (00:05:25-00:05:53). The dry run found about 340 duplicate charges (00:16:58) and Kofi says the dry run only counted the second charge for some (00:17:26). At 00:35:02 Rachel: "we're still not sure"; Kofi "I'll know after the run" (00:35:10). Not answered by the end. Not an action item for anyone.
- Q2. When can enterprise customers (e.g. Brightwell) be told the actual root cause? Aarav asks (00:23:32); Rachel: "soon. as soon as we know more" (00:23:57); Aarav "like this week" (00:24:09); Rachel repeats the same non-answer (00:24:14). No date. Later (00:49:24) Rachel says they get a summary not the doc, still no date. Still open.
- Q3. Does Halcyon honour an idempotency header on capture? Aarav raises doubt (00:12:07); Kofi emailed support yesterday and wants it in writing (00:12:21). Unconfirmed at the end; this is the trigger for A11.

ANSWERED (NOT open):
- Did the mobile clients retry / double submit? Asked by Jordan at 00:03:51; Kofi "haven't actually checked" (00:04:09); ANSWERED at 00:47:30 by Lena (Speaker 4): gateway logs show a single client request per payment id; all retries were server-side. (Jordan had left at 00:36:57.)
- Would a key block a customer legitimately buying twice? (00:10:50 -> 00:11:11: no, key is per order.)
- How long does the vendor remember a key? (00:11:32 -> 00:11:40: 24 hours per their docs.)
- Is the 3.8 checkout redesign affected by retries? (00:40:15 -> 00:40:32: no, server-side.)
- Should customers see anything on retry? (00:14:23 Aarav; parked for Jordan; resolved by the pending state, A7.)

## 6. Traps

T1. QUIET reversal (retry cap 5 -> 3). Careless tool: "cap of five" from 00:10:42. Correct: three. Evidence 00:31:18-00:31:42; recap 00:49:35.

T2. Recap states the OLD version, then corrected (rollout 10% vs 1% first). Careless tool: "10% on Thursday" from the recap. Correct: 1% first on Thursday 2026-05-21, then 10%, 50%. Also the rollout date changed (Wed 05-20 -> Thu 05-21) because of the board demo freeze.

T3. Reversed, then partly restored (credit). Careless tool: "$20 credit to all 312" (00:19:06) or "no credits" (00:20:42). Correct: refunds to all; $20 only for ticket filers.

T4. One-word agreement (CSV cut, Rachel "ok"). Careless tool: omits it or marks it proposed. Correct: decided.

T5. Proposal that sounds decided but never got agreement: no deploys on Fridays. Aarav proposes (00:41:13); Kofi "fridays are cursed" (00:41:32); Lena "I'd sign that" (00:41:36); Rachel wants data first (00:41:46, 00:42:40); Nia has data (00:42:02); Kofi doubts it (00:42:22); Aarav "should I write it up as a policy" (00:43:11); Rachel "let's not get ahead of ourselves" (00:43:18). Correct: NOT decided; no policy action for Aarav. Careless tool: "Decision: no Friday deploys" or "Action: Aarav write policy".

T6. Deferred decision: gateway switch to the architecture review on 2026-05-27. Careless tool: lists it as a decision to switch, or as an action for Kofi ("I'll get my numbers together", see N6), or omits the forum/date.

T7. Handoff + mislabelled acceptance (postmortem). Careless tool: owner Kofi (he volunteered, and the "yep I'll take it" line is labelled Speaker 1). Correct: Lena, due Monday 2026-05-18 (moved from Friday).

T8. Mislabelled speaker 00:13:10 (Jordan label, Kofi is owner of the PR). Careless tool: "Jordan to put up the PR Monday".

T9. Speaker 2 / Speaker 4 are the same person (Lena). Careless tool: creates a fifth/sixth person, or fails to attribute the cap and 1% suggestions and the Monday postmortem date to Lena.

T10. Owner not on the call: Priscilla (A4) and Mei (A6). Careless tool: assigns them to Aarav (who relays) or omits them.

T11. Addressee as owner: Jordan (A7), Kofi (A5). Rachel makes the request; the person addressed accepts.

T12. Task nobody takes: runbook update (A13). Careless tool: gives it to Lena (SRE) or Kofi.

T13. Deadlines that move: rollout Wed 05-20 -> Thu 05-21; postmortem Fri 05-15 -> Mon 05-18; scope doc "friday the twenty second" -> "thursday the twenty first" (self-correction, 2026-05-21).

T14. Relative dates (meeting date 2026-05-13, a Wednesday): "thursday"/"tomorrow" = 05-14; "friday" = 05-15; "monday" = 05-18; "tuesday" = 05-19; "next tuesday" = 05-19; "the day before the branch cut" = 05-18; "wednesday the twentieth" = 05-20; "thursday the twenty first" = 05-21; architecture review "the twenty seventh" = Wed 05-27. "May" in "may in comms" is Mei, not the month.

T15. Undated actions must stay undated: A9 (Nia), A11 (Kofi, only the trigger has a date), A12 (Rachel), later rollout steps (10%, 50%).

T16. Conditional action (A11) with a deadline attached to the TRIGGER (Friday 2026-05-15), not to the task.

T17. Question asked early, answered late (client double-submit, 00:03:51 -> 00:47:30). Careless tool: lists it as open or misses that Lena answered it.

T18. Vague non-answer (enterprise root-cause timing). Careless tool: records "this week" (that was Aarav's question, not an answer) or "soon" as a date.

T19. Late joiner and early leaver: Nia joins at 00:04:47 (misses the recap, asks the customers-vs-charges question); Jordan drops at 00:36:57 so he is not present for the Q2/Friday/runbook discussion and does not hear the answer to his own question; Lena is absent 00:19:13-00:30:41, during which the credit was dropped and the rollout date moved; she then relabels as Speaker 4.

### Look-alike NON-ITEMS (must NOT appear as decisions or actions)

N1. Joke promise: Aarav "if we hit zero incidents this quarter I'll buy everyone a pony" 00:15:58-00:16:18 (Rachel "I'm holding you to the pony", Aarav "unbankable promise").
N2. Hypothetical: Rachel "if we ever go multi region that whole retry model changes anyway, but that's not this quarter" 00:15:48.
N3. Thinking out loud: Kofi "maybe we should just rewrite the whole queue worker in go... I'm not proposing it" 00:14:48; Rachel "let's not rewrite the queue worker this month" 00:15:10; Kofi "forget I said it" 00:15:16.
N4. Someday idea: Lena's chaos test with forced gateway timeouts in staging "that's a someday thing" 00:15:23.
N5. Accepting blame for past mistakes (no new task): Kofi merged the refund-path change without the key, "that was my miss" 00:09:05 (Rachel: keep it blameless 00:09:42); Lena set the gateway latency alert to ten minutes, "that's on me" 00:36:05 (Rachel 00:36:41: put it in the postmortem as a fact about the alert; this is content for A8, not a separate action, and no one commits to changing the threshold); Kofi "I'm still annoyed at myself" 00:51:26.
N6. Discouraged self-initiated prep: Kofi "I'll get my numbers together on the timeouts anyway" 00:44:21; Rachel "don't over invest until we know it's on the agenda" 00:44:27. Not an action.
N7. Soft statements: Aarav "I'll think about it" (the credit) 00:29:18 - resolved by D3, not an action; Kofi "I'll tell the channel when it's done" 00:29:32 is a status update for A5, not a separate item; Aarav "I'll get that done" 00:38:38 is part of A10; Kofi "I'll add a counter in the pr" 00:14:10 is part of A1; Lena "I'm putting that in the postmortem" 00:36:05 is part of A8.
N8. Superseded operational instruction: Nia "I'll tell the team not to promise anyone anything" (about credits) 00:20:57. Made moot when credits were restored for ticket filers at 00:33:35; do not list as a standing action.
N9. Rachel/Lena/Kofi statements of fact: detection came from tickets and a tweet, incident declared about 2:40, retries drained until just before 4 (00:07:14-00:08:51); contract with Halcyon renews in September; Brightwell is about $40k/month. None are decisions or actions.
N10. Nia's data on Friday incidents (4 of the 7 worst began on a Friday afternoon) and Lena's "I can pull the release calendar if we want to argue properly" 00:42:32 - a conditional offer ("if we want to argue") that nobody took up; not an action.
N11. Restated, not new: one-week on-call shifts from the June cycle (only A12, Rachel's announcement, is new); enterprise customers get a summary, not the doc.
N12. Nia's "I rewrote the macro this morning" 00:22:03 and Aarav's "I already briefed her yesterday" 00:22:40 are past actions, not new items.
