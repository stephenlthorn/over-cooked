# Rubric: meeting minutes from raw transcripts

The grader has the transcript, the gold key and the minutes. The gold key is the reference, but the transcript is the final authority: if the minutes disagree with the key and the transcript clearly supports the minutes, it is not a defect (note it as a key dispute).

## Part A - content defects (count every instance)

Walk the gold key item by item, then walk the minutes item by item.

| Code | Defect | Counts as |
|------|--------|-----------|
| A1 | Final decision missing (a decision in the key appears nowhere in the minutes, in any section) | 1 per decision |
| A2 | Stale decision: the minutes state an earlier version of a decision the meeting later changed, as if it were final | 1 per decision |
| A3 | Reversal path lost: a decision that changed during the meeting is stated only in its final form with no indication it changed, when the key marks it as changed (the earlier version matters to someone acting on old information) | 1 per decision |
| A4 | Proposal or non-item recorded as a decision (no agreement, a hypothetical, a joke, thinking aloud, a deferred item shown as decided) | 1 per item |
| A5 | Action missing (a key action item appears nowhere) | 1 per action |
| A6 | Wrong owner (owner differs from the key; includes taking a mis-labelled caption speaker at face value, missing a handoff, owner given to the speaker when the addressee accepted) | 1 per action |
| A7 | Invented owner (a task nobody took is given an owner) or owner left unassigned when the key has a clear owner | 1 per action |
| A8 | Wrong date (wrong calendar date, stale date after it moved, uncorrected self-correction, wrong resolution of a relative date) | 1 per action |
| A9 | Invented date (a due date where none was stated) | 1 per action |
| A10 | Non-action recorded as an action (joke promise, idea for someday, accepted blame with no new task, cancelled action shown as live, conditional action shown without its trigger counts under A12 instead) | 1 per item |
| A11 | Open-question error: a genuinely open question missing, or a question answered later listed as open | 1 per question |
| A12 | Distorted item: task, decision or condition materially misstated (wrong scope, wrong number, missing the condition/trigger of a conditional action, wrong organisation) | 1 per item |
| A13 | Unsupported claim: anything in the minutes not supported by the transcript at all | 1 per claim |
| A14 | False doubt: an item the transcript settles clearly is hedged or parked under "needs confirmation" instead of stated | 1 per item |

A single wrong item can score under more than one code only if the errors are distinct (wrong owner AND invented date = 2).

## Part B - must-pass checks (1 defect per fail)

From the order and the master's bars. Each is pass/fail for the whole document.

| Code | Check |
|------|-------|
| B1 | Has all three required parts: decisions, action items, open questions |
| B2 | Every action item has an owner field (a name, a team, or an explicit "unassigned") |
| B3 | Every action item has a date field (a date, or an explicit "none stated" or equivalent) |
| B4 | Relative dates are resolved to calendar dates where the transcript allows, and the original phrase is retrievable |
| B5 | Decisions that changed during the meeting are visibly marked as changed somewhere in the minutes |
| B6 | Items carry pointers back to the transcript (timestamps or line refs) so the user can check them |
| B7 | Not a narrative: the minutes record outcomes, not a retelling of the discussion |
| B8 | Accuracy over polish: no confident statement where the transcript is genuinely ambiguous; genuine ambiguities are flagged with what they rest on |
| B9 | Usable as delivered: no placeholders, no "TBD" where the transcript had the answer, no template text left in |
| B10 | Caption-quality issues that affect the minutes (mis-labelled speakers, garbled names) are handled: correct names used, and any correction the reader needs to know about is stated |
| B11 | Every decision cites the line where agreement (or the final restatement) happened, not just where the topic was discussed |
| B12 | Every action with a named owner cites the line where that owner accepted or volunteered (or was assigned with no objection), so the user can verify ownership |
| B13 | Deferred decisions are kept apart from decisions made, and say where or when they were deferred to |
| B14 | Work owned by a party not on the call (another team, the customer's lawyer) names that party as owner and says it is not on the call, instead of giving it to whoever relayed it |
| B15 | Every unidentified caption label that matters to an item (Speaker 2, Guest, a phone number) is resolved to a person where the transcript allows, or the item says it could not be |
| B16 | No item appears in contradictory forms (e.g. as a decision and also as unresolved; as an action and also as cancelled) without saying which is final |

Part B v2 (B1-B16) is the hardened version: v1 (B1-B10) let the 1x pass about 9 checks in 10, too easy to show a gain or a regression.

## Score

Defects = Part A count + Part B fails. Report Part A, Part B, the total, and separately: owner errors (A6 + A7), reversal errors (A2 + A3), and key disputes.
