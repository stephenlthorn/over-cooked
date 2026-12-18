# Hunt list

Walk this against the marked sweep checklist before keeping any row. Each entry: how it shows up in raw captions, how to detect it, what correct handling looks like, and the over-correction to avoid. Tags: [CSLI] Purver et al. 2007 / Fernandez et al. 2008; [ICSA] ICSA/CGI Minute Taking guidance 2017; [WW] Kirstein et al., "What's Wrong?" meeting-summary error taxonomy; [inf] inferred from the user's complaint and from defects seen in baseline runs.

## Decisions

1. **Proposal recorded as decision [CSLI].** A confident "let's just do X" with no agreement after it. Detect: read the 5 or so lines after the proposal; agreement can be one word ("yeah", "fine", "ok") or a restatement nobody objects to. No agreement means no decision. Over-correction: discarding a real decision because the agreement was only "yep".
2. **Stale state [WW structure error + inf].** The minutes report the first version of something the meeting later changed. Detect: grep every mention of the topic, read the LAST one first. Correct: final state under Decisions, the path under "Changed during the meeting".
3. **Quiet reversal [inf].** Nobody says "reverse". A new fact in passing (a budget limit, a dependency, a person unavailable) removes an option; or someone says they would "rather" do the other thing and nobody objects; or "let's go back to what we said earlier". Detect: when a constraint appears, ask which earlier decisions it touches and grep them.
4. **Recap with the old version [ICSA + inf].** An end-of-meeting recap is strong evidence of the outcome, but a recap can repeat a superseded version and be corrected seconds later. The correction wins; a recap nobody corrects confirms.
5. **Reversed then partly restored [inf].** A decision changes, then part of the original comes back. Record the final combination exactly; do not collapse it to either extreme.
6. **Deferred decision [ICSA + inf].** "Let's take that to the architecture review / pick it up next week." Record under Deferred with the forum or date. It is not decided, it is not an open question, and it is not an action for whoever said it unless they committed to raise it.
7. **Non-decisions shown as decisions [inf; seen in baseline].** Status reports ("the login bug was patched yesterday"), facts ("the invoice format hasn't changed"), hypotheticals ("if we ever..."), roadmap ideas ("not for now"). None of these is a decision. They may be useful context in one line; they never go under Decisions.

## Action items

8. **Four parts [CSLI].** Task, owner, timeframe, and acceptance, usually spread over several lines. No acceptance (or no clear assignment the person did not dispute) means no action.
9. **Owner is the addressee [CSLI].** "Could you send the deck?" - "sure" makes the addressee the owner, not the asker. Ownership is set by the exchange more often than by a name.
10. **Mis-labelled caption speaker [CSLI + inf; seen in baseline].** The accepting line carries the wrong name. Detect: who was addressed just before, who is thanked or named just after, whether the content fits only one person, `mm.py cues`. Correct: use the right person, state it plainly, note it under Caption corrections. Over-correction: turning a label error the lines settle into a "needs confirmation" item, or into "both offered".
11. **Handoff [inf].** "I can do it" - "actually Sam did this last time, Sam can you take it?" - "sure". Owner is Sam. The first volunteer is not the owner.
12. **Two volunteers [inf].** Both say "I'll do it"; the exchange settles who. Use who it was settled on; if it was never settled, Needs confirmation with both lines.
13. **Owner leaves early [inf].** Someone offers, drops off the call, and another person picks it up. The one who picked it up owns it, if they accepted.
14. **Party not on the call [inf; seen in baseline].** "our facilities team runs the badge system", "my lawyers will review it", "finance has to approve". That party is the owner, marked "(not on call)". The person on the call who will pass it on gets their own action only if they committed to passing it on ("I'll get them to open it by Friday"), and the due date belongs to whichever action it was said for. Approvers and reviewers in a described process ("finance raises it, the director signs off") are not co-owners of the task; the owner is who does it.
15. **Unassigned [inf].** "Someone should look at the logs" and nobody takes it. Owner UNASSIGNED. Do not hand it to the most senior person or the last speaker.
16. **Conditional action [inf].** "If legal says no, then Ana will draft the fallback." Keep the trigger: `IF legal says no: Ana drafts the fallback`. Do not drop the condition and do not drop the action. Over-correction: an open-ended offer of help ("if you get stuck, ping me", "happy to jump on a call if needed") is not a conditional action; it has no task the meeting agreed to and no owner commitment beyond goodwill. Leave it out.
17. **Cancelled or superseded action [inf; seen in baseline].** Prep work for an option that was later dropped, or "I'll add that to the plan" about a plan that changed. It goes under "Changed during the meeting" as cancelled, not under Action items.
18. **Non-actions [inf].** A joke promise ("I'll buy everyone dinner if this ships on time"), an idea for someday, "let me think about it", accepting blame for a past mistake ("that one's on me") with no new task attached, a deferred decision. None is an action.
19. **Restated decision is not a new action [inf; seen in baseline].** "I'll make that part of the plan" right after a decision is usually the decision restated; it becomes an action only if it names separate work with an owner.

## Dates

20. **Relative dates [inf].** Resolve against the meeting date with `mm.py date`; keep the spoken phrase in quotes. Day numbers alone ("the 26th") take their month from context; resolve them, do not leave "the 26th". "Next Wednesday" said early in a week is ambiguous; look for the same people pairing "next <day>" with an explicit date elsewhere in the call and follow their convention before calling it unclear.
21. **Moved deadline / self-correction [inf].** The latest agreed date wins; a mid-sentence correction means the corrected value.
22. **Dependent date [inf].** "The day before launch" moves if the launch moved.
23. **Invented date [ICSA].** A due date only "where a deadline has been agreed". "Soon", "ASAP", or no date: `none stated`.


## Questions

24. **Answered later [inf].** A question parked early and answered 30 minutes later is not open. Grep its topic before listing it.
25. **Vague non-answer [inf; seen in baseline].** "Ballpark, probably", "I think there's something in the contract", "we'll see" with nothing concrete: still open.
25b. **Small commitments in passing [inf; seen in baseline].** A quick "I'll fix that" in the middle of another topic is easy to lose. The sweep checklist exists to catch these: every commitment line gets a mark.
25c. **Open question hidden in a conditional [inf; seen in held-back test, fix untested].** "If the vendor does not honour X, then..." still leaves "does the vendor honour X?" open. List it under Open questions as well.
26. **Question turned into an action [inf].** "Can you find out whether...?" - "I'll check": it is an action (owner, date) and may also be listed as open.

## Content discipline

27. **Narrative instead of outcomes [ICSA].** Minutes record what was done, not what was said; one or two lines of context per item so someone absent understands it.
28. **Misattribution and merged entities [WW coreference error; seen in baseline].** A statement credited to the wrong person, or two products/versions/teams with similar names merged. Use names exactly as the transcript establishes them.
29. **Hallucination [WW].** An owner, date, number or item the transcript does not contain. The hardest error type for an LLM checker to see (72% detection in the WW study), which is why every row cites a line.
30. **False doubt [inf; most common baseline defect].** Hedging, "may", "appears to", or a Needs confirmation entry for something the lines settle. If no line contradicts the plain reading, state it.
31. **Over-flagging omissions [WW].** LLM checkers tend to expect a content-richer summary and flag "missing" items that are not there. Add an item only with a transcript line behind it that passes the tests above.
32. **Withdrawn or waved-off items [inf; seen in held-back test, fix untested].** "Forget I said it", "I'm not proposing it", or a lead saying "don't spend time on that until it's on the agenda" removes the item: a withdrawn idea is not a decision (not even a decision not to do it), and prep someone was told not to invest in is not an action.
33. **Re-scoping a superseded action [inf; seen in held-back test, fix untested].** When a later decision changes the basis of an earlier action, do not rewrite the old action to fit the new decision. Either a new task was given (cite it) or the old one is cancelled.
