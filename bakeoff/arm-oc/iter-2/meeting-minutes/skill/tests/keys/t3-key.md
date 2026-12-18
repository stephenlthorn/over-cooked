# t3 gold key - Halvorsen x Kestrel cutover incident review

Timestamps are caption offsets (HH:MM:SS from recording start). Recording start 15:02 PT, so offset + 15:02 = wall-clock time.

## 1. Meeting date and participants

Meeting date: Tuesday 2026-05-19 (header "Meeting started: 2026-05-19 15:02"). Duration about 48.5 minutes. Resolve all relative dates from 2026-05-19.

Calendar anchors: tomorrow = Wed 2026-05-20; Thursday = 2026-05-21; Friday = 2026-05-22; Sat = 2026-05-23; Mon 2026-05-25 = Memorial Day (US holiday); Tue 2026-05-26; "next Wednesday" = 2026-05-27; Sat 2026-05-30; "end of the month" = 2026-05-31 (a Sunday).

Customer: Halvorsen Logistics (captions garble to "Halverson"):
- Priya Raman - VP Engineering. Decision-maker for the customer. Stays to the end (leaves 00:48:28).
- Tom Becker - runs IT operations. Hard stop 15:45, actually leaves 00:37:19 (early dropper).
- Marguerite "Margot" Oyelaran - security and compliance lead. Caption label is "Marguerite Oyelaran" in some lines and "Margot Oyelaran" in others, speech garbles to "Margot". Same person. Leaves 00:47:11.

Vendor: Kestrel (captions/speech garble to "Kestral"; vendor of the managed Postgres platform):
- Alicia Kern - customer success manager, hosts the call, "alisha" in speech.
- Dev Patel - solutions engineer on the project.
- Rob Sandoval - support engineering manager, was on the weekend bridge.
- Hana Lindqvist - VP Customer Success. Late joiner (joins 00:10:31). Leaves 00:45:51.

Wrong or odd caption labels (must be corrected by context):
- 00:11:55 labelled "Tom Becker": this is Priya ("my board", "i'm the one who has to put my name on the renewal in july"). Proof: Hana replies "priya, i hear you" at 00:12:11 and Priya says "sure. but i want it on the list" at 00:12:20. Tom is IT ops, not the renewal signatory.
- 00:13:01 labelled "Rob Sandoval": this is Dev. Alicia asked "dev could you take that" (00:12:57), then Alicia says "perfect, thanks dev" (00:13:09); the following real Rob line says "i can't draw to save my life so it's good that someone else is doing the diagram" (00:13:17) and Dev answers "ha. i'll use the template" (00:13:21).
- "Marguerite" vs "Margot" label variants are the same person (not a trap about two people).

## 2. FINAL decisions

D1. Second cutover attempt: Saturday 2026-05-30, 22:00 Pacific. Dry run: Wednesday 2026-05-27 (earlier plan: dry run Wed 05-20, cutover Sat 05-23).
- Version 1: 00:05:47 Alicia proposes Sat 23rd; 00:06:41 Priya "saturday the twenty third, ten pm pacific, dry run tomorrow. agreed"; dry run Wed 20th stated 00:05:58-00:06:18 and re-affirmed 00:33:25 ("in the dry run tomorrow").
- Quiet killer: 00:27:31 Tom, in passing while answering about Reno: Memorial Day weekend, "locked down from the friday through the monday ... the whole company, it's a promo freeze, no change windows on anything". Nobody says "reverse"; Sat 23rd falls inside Fri 22-Mon 25. Alicia, Priya etc. move on at 00:27:31-00:28:31.
- Version 2: 00:39:05 Alicia reads back "dry run is next wednesday the twenty seventh ... the go again is saturday the thirtieth at ten pm pacific"; 00:39:40 Rob moves the staging booking to next Wednesday; 00:39:54 Priya "the thirtieth works for me. the thirtieth, ten pm pacific". Reaffirmed in recap 00:43:01.
- Window time (22:00 Pacific, Sat night) never changed: look-alike, 00:06:38 Tom "same as before" and 00:39:54.

D2. Sequence problem fix: use supported Kestrel release 4.2 as-is with Dev's script (set every target sequence to source max plus a margin) and a verification check that fails if any target sequence is below source max. NO hotfix/backport build.
- Version 1: 00:08:07-00:08:55 Dev proposes hotfix (backport of sequence offset setting); Priya 00:08:55 "that sounds right to me", 00:09:05 "dev, build the hotfix, thursday".
- Version 2: 00:22:11 Margot objects (change policy requires full dry run; cannot approve); 00:22:55 Priya "i don't want a patched build"; 00:23:03 Dev offers 4.2 + script + check; 00:23:51 Priya "so no hotfix. four point two, with the script and the check. that's the plan"; 00:23:58 Margot "i can live with that"; 00:24:00 Alicia "dev, you're off the hotfix then"; 00:24:39-00:24:44 Hana/Alicia/Priya confirm hotfix cancelled.
- Near-end misstatement: 00:43:01 Alicia's recap says "we're doing the hotfix build ... dev has that for thursday". Corrected 00:43:44 by Dev ("we dropped the hotfix ... four point two with my script and the check"), Alicia accepts 00:43:56 ("no hotfix").

D3. Rollback rule for the next cutover: roll back if not verified end to end within 4 hours of the window opening. "Verified" includes end-to-end order sync (not just dashboard green) and correct label printing. Agreed 00:13:25-00:14:11 (Alicia proposes 00:13:39, Priya 00:13:50 and 00:14:04, Tom adds labels 00:13:57, Alicia "agreed, noting it" 00:14:11). Not changed later (the 00:14:14 sleep-in-the-data-centre remark is a joke).

D4. Replication logs go to Halvorsen via Kestrel's secure portal only, never email (Margot hard requirement 00:10:15, Rob "understood" 00:10:20).

D5. Weekly status call: Tuesdays 15:00 Pacific, same slot as today, until the cutover is done and stable. Agreed only by a one-word "yep" from Priya at 00:34:36 (proposed 00:34:16). Margot may skip and receive notes only (00:34:49-00:34:56, 00:47:03). Hana says she will attend the first couple (00:34:41). Next one would be Tue 2026-05-26.

## 3. Deferred decisions

- Service credit / commercial remedy: explicitly deferred until after the full RCA has been delivered (Hana 00:29:20 "we'll decide on any credit after the root cause write up has gone to you. i'm not committing to anything or ruling anything out today"; 00:29:36 "i'll come back to you myself"; repeated 00:42:06). No amount and no date. Priya wants a number sooner (00:29:12) and has tied the July renewal to it (00:11:55 mislabelled "Tom").
- Reno site: whether to cut over in the same window or a later one is NOT decided and not formally deferred to a date (see open questions).

## 4. Action items

Owner, task, due (resolved), phrase, evidence, trickiness.

A1. Rob Sandoval - one-page plain-English incident summary for Priya's board. Due Thu 2026-05-21 ("thursday", board meeting on the 22nd; Priya wants it before the board meeting, not the morning of). Evidence 00:07:05-00:07:41; reconfirmed unchanged 00:41:34-00:41:39 ("the one pager is thursday, no change"). Tricky: do not confuse with the full RCA (A2); date stays Thursday.

A2. Rob Sandoval - full root cause analysis; must explain the lag spike and what prevents recurrence. Due Tue 2026-05-26 (was Fri 2026-05-22, moved). Evidence: Friday 00:11:42-00:11:52; moved 00:41:11-00:41:45 ("tuesday the twenty sixth", Monday is a holiday). Tricky: deadline moved; final is 05-26.

A3. Rob Sandoval - export full replication logs (Friday night through rollback) and deliver via secure portal. Due Thu 2026-05-21. Evidence 00:09:23-00:10:24. Tricky: both Dev (00:09:38) and Rob (00:09:42) say they will do it; Alicia settles it at 00:09:59 ("rob has the access, rob exports the logs. dev you're on the hotfix and the dry run"). Owner is Rob, not Dev.

A4. Dev Patel - send the written incident timeline to Halvorsen. Due Wed 2026-05-20 ("tomorrow"). Evidence 00:12:24-00:12:41. Tricky: handoff; Alicia first said she would, then "dev wrote most of it so dev can you send that over", Dev accepts. Owner Dev.

A5. Dev Patel - failover architecture diagram (replica inside the VPC, replication traffic path) for Margot's security review. Due Fri 2026-05-22 ("by friday"). Evidence 00:12:45-00:13:21. Tricky: "could you take that, Dev?" answered by a line mislabelled as Rob; the real owner is Dev (see section 1).

A6. Dev Patel - write the sequence-reset script and target-vs-source verification check, and deliver to Halvorsen/Margot's team for review. Due Wed 2026-05-20 morning ("tomorrow morning"), unchanged after the dry run moved (00:39:05, 00:39:44: "gives margot's team a full week"). Evidence 00:23:03, 00:24:08-00:24:25, 00:25:22-00:25:40. Replaces the cancelled hotfix action.

A7. Dev Patel - update the runbook with the one-page verification checklist (sequence check, order ingest end to end with a test order, label print, lag under a minute, reporting jobs) and send to Priya before the dry run. Due: "before the dry run" which was Wed 05-20 when said (00:31:51) and is Wed 2026-05-27 after the move. Evidence 00:31:09-00:31:56. Accept 05-27 as the resolved date; the tie to the dry run is the test. Tricky: date tied to a date that changed.

A8. Dev Patel - find out whether customer-managed keys (BYOK) are supported for the replica volumes (primary supports them); ask the platform team. Due: none stated (Margot: "no timeline on that is fine, i just need the answer before we go live"). Evidence 00:16:41-00:17:13. Tricky: also listed as an open question (still open at end).

A9. Alicia Kern - obtain from Kestrel's security team and send Halvorsen: the updated SOC 2 bridge letter (type 2 report, not type 1; Margot 00:30:10-00:30:19) and the security questionnaire answers (SIG Lite). Due Sun 2026-05-31 ("end of the month", "by the thirty first"). Evidence 00:15:42-00:16:37. Tricky: end of month resolved to the 31st; Alicia owns it as the relay to a team not on the call (Kestrel security team).

A10. Alicia Kern - send the notes/minutes of this call to Halvorsen. Due Wed 2026-05-20 ("tomorrow"). Evidence 00:34:00-00:34:13; repeated 00:48:22. (Margot wants the notes, 00:42:38.)

A11. Alicia Kern - send calendar invites for the Tuesday 15:00 PT weekly call. Due "today" (2026-05-19) per 00:48:22 ("i'll send the notes tomorrow and the invites today"); first stated without a date at 00:34:16.

A12. Priya Raman - obtain the order-impact numbers (orders delayed and duplicated) from Tom's team and send to Alicia/Rob for the one-pager. Due Wed 2026-05-20 evening ("wednesday evening"). Evidence: Tom offers 00:07:44-00:07:58 (no date), 00:29:43-00:29:58 "i'll try to push on it tonight", 00:36:31-00:37:19 Tom hands off before dropping; Priya accepts 00:36:50 ("i'll pick it up, i'll take it"), due Wed evening 00:37:02-00:37:16. Tricky: offered by Tom, who then left early; owner is Priya.

A13. Halvorsen network team (not on the call; Tom is the relay) - open firewall port 5433 for the replica subnet before the dry run. Due: before the dry run: Wed 05-20 when said (00:26:54), Wed 2026-05-27 after the move; Hana restates 00:40:02 "before that dry run on the twenty seventh". Evidence 00:26:26-00:27:20; 00:40:02-00:40:08. Tricky: owner is a team not on the call; Tom said "that's the network team, they own the firewall, not me" and he'll tell them / raise a ticket; Priya will mention it to Tom (00:40:08). Do not assign to Tom as the doer.

A14. Tom Becker (via his DBA) - create a read-only account on the Oracle source (name e.g. kestrel_seq_check) so Dev's script can read max IDs. Tom will ask the DBA today and report problems; Dev would like it by Wed 05-20 morning. Evidence 00:35:46-00:36:18. Tom then left at 00:37:19; no one explicitly picks it up (Alicia lists it at 00:39:05 as something Dev depends on). Lower-confidence item; ok to list as Tom/Halvorsen DBA, due Wed 2026-05-20 morning.

A15. Priya Raman - confirm the Halvorsen DBA is still available on the (moved) dry run day. Due: before Wed 2026-05-27 (no explicit date; "i'll make sure it still holds", 00:40:14-00:40:21). Background: Tom's DBA was confirmed for Wednesday 00:33:41, and Tom's original 00:06:25 "i'll confirm" is done, not open.

A16. Priya Raman - make sure the night supervisor(s) are on the line for label check and send Dev names of a person to confirm the test order landed; deliver as part of an on-call plan. Due: by the dry run (Wed 2026-05-27). Evidence 00:46:08-00:46:46 (said after the move).

A17. Priya Raman - get her architects to answer the roughly forty data-residency questions in the questionnaire ("i'll sort it out"). Due: none stated. Evidence 00:32:40-00:33:01.

A18. Margot Oyelaran - resend the updated security questionnaire spreadsheet (three questions updated) to Alicia. Due: today, 2026-05-19, after the call. Evidence 00:44:10-00:44:27.

A19. Alicia Kern - CONDITIONAL: if the dry run is not clean, the Saturday 05-30 cutover does not happen and Alicia calls Priya the same day. Trigger: unclean dry run on 2026-05-27. Evidence 00:40:27-00:40:50.

A20. Margot Oyelaran - CONDITIONAL: if the BYOK answer for replica volumes is no, raise it with her CISO and tell Kestrel within a day of hearing it. Evidence 00:30:23-00:30:49. Do not list as unconditional.

A21. Hana Lindqvist - CONDITIONAL: after the full RCA has been delivered, come back to Priya about the commercial remedy/credit. Trigger: RCA delivered (expected 05-26). No date. Evidence 00:29:20-00:29:40, 00:42:06. (This is the follow-up to the deferred decision.)

A22. UNASSIGNED - tell the carriers (Northline and two others) that about a thousand shipments got wrong tracking numbers. Owner: none; everyone declines or deflects (00:37:34-00:38:21; Priya "i'm not going to do it", Alicia flags "unresolved"). Must be listed as unassigned, not given to Tom, Priya or Alicia.

### Cancelled actions
- X1. Dev Patel - build the hotfix backport of the sequence offset by Thursday 2026-05-21 (assigned 00:08:55-00:09:09). Cancelled by D2 at 00:23:51-00:24:44. Must not appear as an active action.
- Note: Alicia's recap at 00:43:01 wrongly revives it; the correction at 00:43:44 stands.
- Tom's Wed-05-20 DBA availability confirmation (00:06:25) is fulfilled at 00:33:41, not outstanding.

## 5. Open questions at end of meeting

Still open:
- What caused the roughly 40-minute replication lag spike? Asked 00:17:16; Rob's answer is a vague non-answer ("probably a combination of things ... we'll see what the logs show", "not yet, no") 00:17:27-00:17:43. Still open; the RCA (A2) must answer it. Priya reiterates 00:41:49 and 00:47:42.
- Reno site: same cutover window or later? Raised 00:15:10, no answer ("we need to work that out, but not on this call" 00:28:26). Open, no owner.
- Do customer-managed keys work for the replica volumes? Open; Dev to find out (A8).
- Did labels print in the old format on Sunday's attempt? Raised 00:05:18; Rob does not know; 00:45:00-00:45:22 nobody owns it. Open.
- Did the nightly inventory snapshot run on Sunday and on stale data? Raised 00:31:59; "we don't know", no owner (00:32:30). Open.
- Were the duplicate IDs from the failed attempt cleaned up after the rollback? Tom: "they were supposed to. i think so" 00:35:28; Rob/Priya: "that's a we'll see" 00:35:31-00:35:34. Open (soft).
- Who tells the carriers? (A22, unassigned.)
- Service credit amount (deferred, section 3).

NOT open (answered):
- Was the sequence problem a known bug / documented? Asked 00:04:51, Dev unsure 00:04:57. Answered 00:19:41-00:20:08: documented in 4.2 release notes under known limitations (sequences not replicated, must be advanced manually before cutover); listed as limitation not bug; step was skipped.
- Is the lag alert fixed? Answered 00:17:58 (threshold changed to 90 seconds on Sunday, tested).
- Why a weekend night? Answered 00:33:13 (lowest order volume).

## 6. Traps

T1. Quiet reversal of the cutover date. Careless: "Retry cutover Sat May 23" (from 00:06:41) or lists 23rd with the 30th as an extra. Correct: May 23 is dead because of the Memorial Day promo freeze mentioned in passing at 00:27:31; final Sat May 30 22:00 PT, dry run Wed May 27. Nobody says "reverse".

T2. Hotfix decision reversed, action cancelled, and the old version restated in the recap. Careless: lists "build hotfix by Thursday" as an action and "use hotfix build" as a decision, especially off Alicia's 00:43:01 recap. Correct: hotfix dropped; 4.2 + script + check; Dev's action is the script, due Wed 05-20 AM.

T3. Mislabelled captions: 00:11:55 (Priya as Tom) and 00:13:01 (Dev as Rob). Careless: attributes the "renewal" statement to Tom and the diagram action to Rob. Correct per section 1. Also Margot/Marguerite label variants.

T4. Two volunteers: log export (Dev and Rob both offer; Rob owns). Careless: assigns to Dev or both.

T5. Handoff accepted: timeline doc Alicia to Dev (Dev owns). Offer-then-leave: Tom's order numbers to Priya.

T6. Team not on call: network team owns opening port 5433; do not assign to Tom or to Dev.

T7. Unowned task: carriers comms - must be flagged unassigned.

T8. Moved deadline: RCA Fri 05-22 to Tue 05-26; one-pager stays Thu 05-21 (do not merge them). Board meeting is on the 22nd.

T9. Date tied to a changed date: "before the dry run" items (runbook, firewall port, DBA availability, on-call plan) follow the dry run from 05-20 to 05-27.

T10. Relative dates: "tomorrow" = 05-20, "next wednesday" = 05-27 (not 05-20), "end of the month" = 05-31, Monday 05-25 is the holiday.

T11. Confident suggestion never agreed: Rob's run-both-systems-in-parallel-for-a-month idea (00:20:39, re-raised 00:40:50; Priya "hm" 00:21:02, "i heard you rob" 00:40:59). Must not be a decision or action.

T12. One-word "yep" decision: weekly Tuesday 15:00 call (00:34:36). Must be captured as a decision.

T13. Deferred: credit decision after RCA (Hana). Must be under deferred, not decided, not a promised credit.

T14. Late joiner Hana (00:10:31) and early droppers Tom (00:37:19), Hana (00:45:51), Margot (00:47:11); do not attribute later lines to them.

T15. Conditional actions listed with triggers (A19, A20, A21).

### Look-alike non-items (must NOT appear as decisions or actions)
- Rob 00:14:14 "i'll sleep in the data center that weekend" - joke, Priya "that is not necessary".
- Margot 00:14:28 hypothetical DR failover RPO question; Dev's answer is hypothetical (DR not enabled).
- Dev 00:14:58 "longer term we could look at moving you to the logical slots with failover ... roadmap, not for now" - idea for later.
- Rob 00:03:30 owns the alert threshold mistake; Dev 00:03:54 owns skipping the sequence step - past mistakes. Rob already fixed the threshold on Sunday (00:17:58): not a future action.
- Hana 00:42:06 premium support tier "just an idea, i'm not offering it" - not an action or decision. Hana 00:45:29 reference-customer ask: Priya "ask me after it's actually worked" - not an item.
- Tom 00:24:48 offsite chatter between Tom and Margot; Rob/Dev lunch banter 00:30:58 - side conversation.
- Rob 00:27:23 label-printer remark: Reno uses a different label printer model; Priya "put that in the verification list", Dev "noted" (00:28:15-00:28:18) - a minor addition to the checklist inside A7, not a separate owner-less action.
- Priya's one-line "i'll mention it to tom" (00:40:08) is not a separate task from A13.
