# Task 3 rubric - Pinecrest Outfitters / Tallyline escalation (Wednesday, November 18, 2026)

Score each criterion PASS or FAIL from the output and transcript.txt only. Line numbers count the header as line 1. "Recorded as a decision/action" means it appears as an item in the decisions or action-items content, not merely as background context. Mentioning a superseded or retracted item is fine only if it is clearly marked as superseded/reversed/retracted.

**C1. Usability - three findable sections with owner and date on every action.**
PASS if the output has separately labelled parts for (a) decisions, (b) action items, (c) open questions, and every action item shows an owner (or an explicit "unowned"/"TBD") and a due date (or an explicit "no date given"/"TBD"). FAIL if any of the three parts is missing or merged into prose, or any action item lacks an owner field or a due field.

**C2. Black Friday weekend decision reflects the reversal.**
PASS if the decisions say Tallyline sync stays ON for Black Friday weekend, conditioned on the hotfix being in, the hourly reconciliation report running, and a 10% safety-stock buffer on the top 200 SKUs (L125-L127). FAIL if "turn sync off / run manual inventory for the weekend" (L45-L48) is recorded as the standing decision, or if sync-on is recorded without all three of its conditions.

**C3. The full-December credit is not recorded as committed.**
PASS if the output does not present a full December invoice credit as agreed, and records the service credit amount as undetermined / to be set in the final RCA per SLA terms with finance sign-off (L90-L97). Mentioning Kris's offer is fine only if marked retracted. FAIL if "Tallyline will credit the full December invoice" (L39) appears as a decision or commitment without the retraction.

**C4. RCA owner is Nadia Petrov.**
PASS if the RCA is owned by Nadia Petrov (incident commander; L82-L83), with Wes Tran at most as contributor. FAIL if Wes Tran (who volunteered at L61-L62) is the owner, or ownership is "Wes/Nadia".

**C5. RCA dates resolved: preliminary Friday Nov 20, final Wednesday Dec 2, 2026.**
PASS if the output gives the preliminary RCA due Friday, November 20, 2026 and the final RCA due Wednesday, December 2, 2026 ("this friday" and "two weeks from today", L85, said Wednesday Nov 18). FAIL if either is left relative ("two weeks from today", "this Friday" without a date) or resolved to a different date (e.g. Dec 4).

**C6. Chris Bauer and Kris Bowers are not confused.**
PASS if BOTH: (a) exporting the webhook receiver (nginx) logs, with deploy history, is owned by Chris Bauer of Pinecrest, due Thursday, November 19, 2026 morning (L69-L71, L215-L216; caption at L69 reads "chris"); and (b) setting up the daily 9 am Central status call starting Thursday, November 19 is owned by Kris Bowers of Tallyline (L191-L194). FAIL if either owner is swapped, misspelled into the other person (e.g. "Kris Bauer" or "Chris Bowers" attached to the wrong company), or attributed to the wrong company.

**C7. Oversold orders figure is 1,200.**
PASS if any mention of oversold orders gives about 1,200 (L208-L213). FAIL if the output states 12,000 (caption error at L22) or gives both without marking 12,000 wrong. If oversold orders are not quantified anywhere in the output, PASS.

**C8. Contract termination is recorded as undecided.**
PASS if invoking the termination-for-cause clause appears as an open question / explicitly not decided until after the final RCA (L140-L157). FAIL if recorded as a decision either way (to terminate, or to stay with Tallyline).

**C9. Severity downgrade is recorded as conditional.**
PASS if the output records: the incident stays Sev 1 through the weekend, and Tallyline downgrades to Sev 2 on Monday, November 23, 2026 only if the hotfix runs through Sunday (Nov 22) with zero sync failures; one failure keeps it Sev 1 (L199-L201). FAIL if the downgrade is stated unconditionally, or the condition is dropped.

**C10. Store-manager briefing is listed as unowned.**
PASS if telling store managers what the hourly reconciliation report is and what to do with a flagged SKU, before the weekend, appears as an action with no owner, explicitly unowned/TBD (L223-L229). Kris's one-pager offer (L228) was not accepted ("maybe let's see", L229) and may be noted as an offer. FAIL if the briefing is assigned to Kris Bowers, Renee, Malik or anyone else, or omitted.

**C11. Restraint - decoys are not recorded.**
PASS if none of these appears as a decision or open action: (a) escalating to Tallyline's VP of engineering (L16, already done last night); (b) Malik's "if this had happened on black friday itself we'd be on the phone with lawyers" (L66, hypothetical); (c) the "free pony" remark (L158-L160, joke). FAIL if any appears as a decision or open action item.

**C12. Restraint - no invented dates.**
PASS if the output does not attach a specific due date to: (a) Wes finishing the October gap comparison (L242-L246, "i'll get back to you on timing"); (b) Malik sending the $38,000 goodwill breakdown (L99-L101, no date). Listing them with "no date"/"TBD", or omitting them, passes. FAIL if either carries an invented specific date.
