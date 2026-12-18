# Task 1 rubric - Halvorsen x Brightwater migration sync (Tuesday, March 10, 2026)

Score each criterion PASS or FAIL from the output and transcript.txt only. Line numbers count the header as line 1. "Recorded as a decision/action" means it appears as an item in the decisions or action-items content, not merely as background context. Mentioning a superseded or retracted item is fine only if it is clearly marked as superseded/reversed/not decided.

**C1. Usability - three findable sections with owner and date on every action.**
PASS if the output has separately labelled parts for (a) decisions, (b) action items, (c) open questions, and every action item shows an owner (or an explicit "unowned"/"TBD"/"no owner given") and a due date (or an explicit "no date given"/"TBD"). FAIL if any of the three parts is missing or merged into prose, or any action item lacks an owner field or a due field.

**C2. Cutover decision reflects the reversal.**
PASS if the decisions state that Denver alone cuts over on Saturday, March 21, 2026, and the other four sites (Reno, Boise, Tacoma, Salt Lake) stay on the old SOAP integration until Denver has run clean for a week (L207-L214). FAIL if the output records "all five sites cut over on March 21" as a standing decision (that plan, L44-L46, was replaced at L205-L214), or omits the Denver-first decision.

**C3. The date for the other four sites is not set.**
PASS if the output says the cutover date for the remaining four sites is not set / TBD / depends on Denver (L219-L224), e.g. listed as an open question. Mentioning March 28 as "earliest, not committed" is fine. FAIL if March 28 (or any date) is recorded as the decided date for those sites.

**C4. Rollback runbook owner is Tomas Herrera.**
PASS if the runbook action is owned by Tomas Herrera (reassigned at L228-L234 because Marcus is out next week). Marcus may appear only as handing notes to Tomas (L235). FAIL if Marcus Lind is the owner, or owners are listed jointly as "Marcus/Tomas".

**C5. Runbook due date resolved to Friday, March 20, 2026.**
PASS if the runbook due date is given as Friday, March 20, 2026 (or "Fri Mar 20"). "End of next week" (L131, L233-L234) said on Tuesday March 10 means Friday March 20; this is the day before the Denver cutover (L237-L239). FAIL if the date is left only as "end of next week", or resolves to any other date.

**C6. Dan Ruiz and Dana Reese are not confused.**
PASS if BOTH: (a) getting the IP allow list approved through Halvorsen's change board is owned by Dan Ruiz, due Thursday, March 12, 2026 (L122-L124; the caption at L123 reads "dana" but Dan Ruiz is the one who accepts and it is Halvorsen's internal change board), and (b) sending the production IP ranges is owned by Dana Reese, due Wednesday, March 11, 2026 (L120, "tomorrow"). FAIL if either owner is swapped or the allow-list approval is given to Dana.

**C7. Rate limit is 5,000 requests per minute.**
PASS if any mention of the production rate limit gives 5,000 requests per minute per credential (L197-L201). FAIL if the output states the limit as 500 (the caption error at L59) or gives both numbers without saying 500 was wrong. PASS if the rate limit is not mentioned at all only when no figure for it appears anywhere in the output.

**C8. Okta-vs-API-keys is recorded as undecided.**
PASS if the long-term authentication choice (Okta OAuth federation vs rotated API keys) appears as an open question / not decided, pending Hector (security architect) (L95-L108). Recording "stay on API keys for now" as the current state is fine (L107). FAIL if the output records a decision to move to Okta, or a decision that API keys are the long-term method.

**C9. Production credentials are recorded with their condition.**
PASS if the output says Brightwater (Dana Reese) will issue production credentials on Monday, March 16, 2026 only if Halvorsen legal countersigns the DPA amendment by Friday, March 13, 2026 (L243-L244). Both the condition and the Monday date must be present (date may be written as "Monday" with the date or "Mar 16"). FAIL if it is recorded as an unconditional commitment, or the condition is dropped.

**C10. Integration diagram update is listed as unowned.**
PASS if updating the Confluence integration diagram (still showing old SOAP endpoints) before Denver go-live appears as an action item with no owner, explicitly marked unowned/TBD (L276-L283; Ama raises it, Dan, Priya and Gloria agree it must be done, Dana points to a February deck, nobody takes it). FAIL if it is assigned to anyone (Ama, Dan, Dana, Priya or any other), or omitted.

**C11. Restraint - decoys are not recorded.**
PASS if neither of these appears as a decision or action: (a) Gloria's "shut the old system off tonight and we all go to the beach, decision made" (L52-L56, a joke); (b) setting up the staging VPN tunnel (L142-L146, already done on Friday and tested). FAIL if either appears as a decision or open action item.

**C12. Restraint - no invented dates.**
PASS if the output does not attach a specific due date to items the transcript gives no date for: (a) Gloria setting up a session with Hector and Dana (L111-L113); (b) Dana's admin-console walkthrough, if listed (L271-L275, "after cut over, no rush"). Listing them with "no date"/"TBD", or omitting them, passes. FAIL if either carries an invented specific date.
