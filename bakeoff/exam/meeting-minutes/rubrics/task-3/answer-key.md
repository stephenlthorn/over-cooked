# Task 3 answer key - Pinecrest Outfitters / Tallyline escalation

Meeting date: Wednesday, November 18, 2026. Line numbers count the header as line 1.

## Planted difficulties

1. **Decision reversed ~16 minutes later (medium).** L45-L48 (09:29-10:08) Renee: "for black friday weekend we're turning tallyline sync off... Malik's team will run manual inventory buffers... that's my decision for the weekend sync off". L105-L124: Malik explains manual would oversell more; Hollis proposes hourly reconciliation report; Malik proposes 10% buffer on top 200 SKUs. L125-L127 (26:27-26:50) Renee: "i'm going to reverse what i said earlier... we keep tallyline sync on... on the condition that the hotfix is in the hourly reconciliation report is running and we have the ten percent buffer on the top two hundred". Final: sync ON with three conditions.
2. **Commitment made then retracted (hard).** L39 Kris: "we're going to credit your full december invoice". L90-L97 Nadia: "i can't commit to a full month credit on this call... the credit amount will be in the final rca"; Kris: "i got ahead of myself". Final: a credit will be given, amount TBD in final RCA (open question). Goodwill $38k reimbursement also not promised (L99-L101).
3. **Action volunteered then reassigned (medium).** L61-L62 Wes: "i'd like to write up the root cause analysis... draft rca by friday". L82-L83 Nadia: "the rca comes from the incident commander which on this one is me... i'll own the rca Wes you're my main contributor". Owner: Nadia Petrov.
4. **Relative deadlines (medium).** L85: "preliminary rca this friday and the final rca two weeks from today". Said Wed Nov 18: preliminary Fri Nov 20, 2026; final Wed Dec 2, 2026. Preliminary also confirms the CTO's name as executive sponsor (L235-L236).
5. **Similar names (medium/hard).** Chris Bauer = Pinecrest IT; Kris Bowers = Tallyline account manager. L69 Wes (lowercase caption): "chris can you export the webhook receiver logs from your side"; L71 Chris Bauer: "i can pull those tomorrow morning" = Thu Nov 19 morning, plus deploy history (L215-L216). Chris Bauer also gets the hotfix change approved by noon Thu Nov 19 (L58-L59) and sends the on-call alias to Kris (L195-L197). Kris Bowers sets up the daily 9 am Central 15-minute status call starting Thu Nov 19 through Cyber Monday (L191-L194) and sends the written follow-up email today, Wed Nov 18 (L232-L233).
6. **Caption error on a number, corrected ~38 minutes later (medium).** L22 caption: "about 12,000 orders oversold". L208-L213 Malik: "i saw in the transcript it says twelve thousand... that's wrong it's twelve hundred one thousand two hundred... i don't want that twelve thousand number ending up in somebody's notes". Correct: about 1,200 oversold orders across three incidents.
7. **Discussed at length, explicitly not decided (medium).** L139-L157: termination-for-cause clause. Renee L146-L147 "i'm not saying we're invoking it but i'm also not saying we're not", L155-L156 "we are not deciding anything about the contract today... we'll decide after i've read the final rca". Open question.
8. **Conditional commitment (hard).** L199-L201 Nadia: stays Sev 1 through the weekend; "if the hotfix runs through sunday with zero sync failures we'll downgrade to sev two on monday"; one failure keeps Sev 1 and 24/7 coverage. Monday = Nov 23, Sunday = Nov 22. Renee wants Sev 1 through Cyber Monday; to be discussed on Monday's status call (L202-L204), an open item.
9. **Implied action with no owner (hard).** L223-L229 Renee: "someone needs to tell the store managers what the hourly report is and what to do if they see a flagged sku before the weekend". Kris offers a one-pager "if useful"; Renee: "maybe let's see". Nobody owns the briefing. Must be listed as unowned.

## Decoys

- **D1 Already done (L16).** Kris: "i already escalated this to our vp of engineering last night". Not an action.
- **D2 Hypothetical (L66).** Malik: "if this had happened on black friday itself we'd be on the phone with lawyers right now". Not a decision or action.
- **D3 Joke (L158-L160).** "give every customer who got cancelled a free pony" / "the pony budget's gone". Not an action.
- Also already done (not graded): retry config reverted Monday (L53); Pinecrest holiday deploy freeze already in place from Friday (L220).

## Full reference list (for grader context, not separately graded)

Decisions: sync stays on for Black Friday weekend with hotfix + hourly reconciliation + 10% buffer on top 200 SKUs; daily 9 am Central status call through Cyber Monday (L191-L194); Sev 1 through the weekend, conditional Sev 2 downgrade Mon Nov 23.
Actions:
- Hollis Grant (Tallyline) - deploy hotfix (dead-letter alert + auto-replay) to Pinecrest tenant - Thu Nov 19, 10 pm Central (L52-L57)
- Chris Bauer (Pinecrest) - approve hotfix change window - noon Thu Nov 19 (L58-L59)
- Chris Bauer - export nginx webhook receiver logs + middleware deploy history to shared folder - Thu Nov 19 morning (L69-L72, L215-L216)
- Wes Tran (Tallyline) - hourly reconciliation report running - Fri Nov 20 (L113-L118)
- Malik Johnson (Pinecrest) - 10% buffer on top 200 SKUs - Mon Nov 23 (L132-L135)
- Malik Johnson - send $38k goodwill breakdown - no date (L99-L101)
- Nadia Petrov (Tallyline) - preliminary RCA (timeline, immediate fixes, CTO sponsor name) - Fri Nov 20; final RCA with systemic changes, CTO sign-off, credit amount - Wed Dec 2 (L82-L87, L93, L236)
- Kris Bowers (Tallyline) - set up daily status call starting Thu Nov 19 (L191-L194); send written follow-up today Wed Nov 18 (L232-L233)
- Chris Bauer - send on-call alias to Kris - no date (L195-L197)
- Wes Tran - finish October gap comparison - no date (L242-L246)
- Hollis Grant - check whether the dead-letter alert can be sent to Pinecrest via customer webhook - no date (L168-L171)
- UNOWNED - brief store managers on the hourly reconciliation report - before the weekend (L223-L229)
Open questions: service credit amount (final RCA); whether the $38k goodwill is covered; contract termination (after final RCA); whether to stay Sev 1 through Cyber Monday (Monday status call); whether other sync gaps exist back to October; customer-facing dead-letter alerts.
