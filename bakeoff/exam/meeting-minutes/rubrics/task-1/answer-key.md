# Task 1 answer key - Halvorsen x Brightwater migration sync

Meeting date: Tuesday, March 10, 2026. Line numbers count the header as line 1.

## Planted difficulties

1. **Decision reversed ~29 minutes later (medium/hard).** L44-L46 (09:01): "agreed full cut over all five sites saturday the twenty first". L162-L188 (from 30:30): Ama raises Denver scanner firmware risk and the group discusses one site first; at L205-L214 (38:05-39:21) Gloria: "i'm changing my mind... Denver goes first by itself on saturday the twenty first... the other four stay on the old soap integration until Denver has run clean for a full week"; Priya: "we're replacing the plan from earlier". Final: Denver only on Sat Mar 21; others follow after one clean week. "Clean" = no Sev1s, no rollbacks, error rate under 1% (L218).
2. **Explicitly not set, with a tempting date (hard).** L219-L224: "earliest would be the twenty eighth but let's not put that in stone... not set". Correct: date for Reno, Boise, Tacoma, Salt Lake is open. Priya's read-back L296 confirms "date tbd".
3. **Action volunteered then reassigned (medium).** L130-L131 Marcus: "i can write the rollback runbook... draft by end of next week". L226-L234: Marcus is out next week (wedding); Priya: "Tomas can you take the rollback runbook instead"; Tomas accepts, same date. Owner: Tomas Herrera. Marcus hands notes to Tomas "tomorrow" = Wed Mar 11 (L235). The runbook is now a Denver/per-site runbook (L225, L239).
4. **Relative deadline (easy/medium).** "End of next week" said Tue Mar 10 = Friday, March 20, 2026 (L131, L233-L234), the day before the Sat Mar 21 cutover (L237-L239).
5. **Similar names plus caption mislabel (hard).** L123 caption: "dana can you own the allow list approval on our side"; L124 the person who answers is Dan Ruiz ("i'll take it to change board they meet thursdays so this thursday"). "Our side" and change board are Halvorsen's, Dan is Halvorsen. Owner: Dan Ruiz, Thursday, March 12, 2026. Separately Dana Reese sends production IP ranges "tomorrow" = Wednesday, March 11, 2026 (L120). Priya's read-back L298 confirms Dana sends the ranges.
6. **Caption error on a number, corrected ~25 minutes later (medium).** L59 caption: "the limit is 500 requests per minute per credential". L197-L201: Dana: "the limit is five thousand per minute per credential... the live captions earlier had it as five hundred that's wrong it's five thousand". Correct: 5,000 req/min per credential (one credential per site). Peak 3,000/min Denver (L193) is under the limit.
7. **Discussed at length, explicitly not decided (medium).** L78-L108: Okta OAuth vs rotated API keys. Gloria L106 "i'm not deciding it today", L108 "Hector's call and we're not deciding that today". Status quo: stay on API keys for now (L107). Open question for Hector, the security architect.
8. **Conditional commitment (hard).** L243-L244 Dana: "if your legal countersigns the dpa amendment by this friday i'll have production credentials issued to you on monday... if it slips past friday... can't promise anything before the twenty first". Correct: Dana Reese issues prod credentials Mon Mar 16, 2026 if the DPA amendment is countersigned by Fri Mar 13, 2026. Related: Gloria chases legal (L157, L247), due by Fri Mar 13 (implied by L246-L247; "no date" is also acceptable).
9. **Implied action with no owner (hard).** L276-L283: Confluence integration diagram must be updated before Denver goes live (before Sat Mar 21). Everyone agrees; Dana only points to a February deck; nobody takes it. Must be listed as unowned.

## Decoys

- **D1 Joke (L52-L56).** Gloria: "shut the old system off tonight and we all go to the beach decision made"; laughter; Priya: "let's maybe not"; Gloria: "no obviously not". Not a decision.
- **D2 Already done (L142-L146).** Staging VPN tunnel for Ama's team: Tomas set it up Friday, Ama tested it yesterday. Not an open action.
- Minor non-actions (not graded): webhook payload v2 already built (L259-L263); Spokane sixth site is only "a maybe... radar" (L288-L294), not a decision.

## Full reference list (for grader context, not separately graded)

Decisions: Denver-first cutover Sat Mar 21 starting ~5 am Mountain (L48-L49, carried from the original window); others after one clean week, date not set; stay on API keys for now.
Actions:
- Dana Reese - send security packet - Tue Mar 10 (L101)
- Gloria Fenn - set up session with Hector and Dana - no date (L111-L113)
- Dana Reese - send production IP ranges in writing - Wed Mar 11 (L120)
- Dan Ruiz - take IP allow list through change board - Thu Mar 12 (L123-L124)
- Dan Ruiz - send peak volumes per site - Fri Mar 13 (L72)
- Gloria Fenn - chase legal on DPA amendment - by Fri Mar 13 (L157, L246-L247)
- Dana Reese - issue prod credentials Mon Mar 16 IF DPA countersigned by Fri Mar 13 (L243-L244)
- Marcus Lind - hand runbook notes to Tomas - Wed Mar 11 (L235)
- Tomas Herrera - Denver/per-site rollback runbook - Fri Mar 20 (L231-L234)
- Tomas Herrera and Dan Ruiz - staging dry run of Denver switch - Wed Mar 18 (L251-L256)
- UNOWNED - update Confluence integration diagram - before Denver go-live Sat Mar 21 (L276-L283)
- Dana Reese - admin console walkthrough, optional, after cutover, "just ping me" - no date (L271-L275)
Open questions: Okta vs keys long term (Hector); go-live date for the other four sites.
