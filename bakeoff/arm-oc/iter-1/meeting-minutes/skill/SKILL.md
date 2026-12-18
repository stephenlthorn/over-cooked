---
name: meeting-minutes
description: Turn a raw meeting transcript into accurate minutes - final-state decisions, action items with the right owners and dates, deferred items and open questions - from messy auto-captions with crosstalk, wrong or generic speaker labels, and people changing their minds mid-meeting. Use when given a transcript, captions, or call recording text (customer or internal call) and asked for minutes, a recap, decisions, action items, next steps, follow-ups, or "who owes what". Accuracy over polish.
---

# Meeting minutes

Adapted from the published decision and action-item model of the Stanford CSLI meeting-assistant research (Purver et al. 2007; Fernandez et al. 2008) and the ICSA / Chartered Governance Institute minute-taking guidance (2017), with a factored verification pass borrowed from Chain-of-Verification (Dhuliawala et al. 2024). Provenance and evidence: `references/recipe-card.md`.

Minutes record what was done, not what was said. Two errors matter most, because they are the ones people act on: a decision reported in a state the meeting later abandoned, and an action given to the wrong person. Everything below is built to stop those two.

## The bar

Read this before starting and check it at the end.

- **Target:** zero defects. A defect is anything the grading rubric (`references/rubric.md`) counts: a missed decision, action, deferred item or open question; a decision in a stale or wrong state; a non-decision (unagreed proposal, joke, hypothetical) recorded as a decision or action; a wrong or invented owner; a wrong, stale or invented date; a cancelled action shown as live; an answered question listed as open; any other invented fact; or a failed must-pass check (reversal not shown, no timestamps, relative date unresolved, wrong caption label repeated, false doubt). Measured: the plain 1x version made 4.8 per transcript; this version made 0 on the working set and 1.0 on the held-back task. Target: 0.48 or fewer.
- **Guard rails:** every row cites timestamps; output stays readable (roughly 1,000-1,800 words for a 45-60 minute call); no polish at the cost of accuracy; uncertainty goes to "Needs confirmation", never smoothed over and never guessed.
- **Order checklist (the user's own requirements, all must pass):**
  1. Decisions, in their end-of-meeting state.
  2. Action items, each with an owner (or UNASSIGNED).
  3. Each action has a date, or says "none stated".
  4. Open questions.
  5. Works on raw auto-captions: garbled names and terms unified, generic and wrong speaker labels resolved.
  6. Crosstalk untangled: interleaved fragments attributed to the right speaker.
  7. Decisions reversed later appear in their final state, and the change is visible.
  8. Owners are the right person.
  9. Accuracy over polish: nothing invented; doubt is stated.
- **End-of-run check:** run `scripts/check_minutes.py` (must print clean), then answer the seven questions in step 8 in writing to yourself. Any "no" means fix and re-check.

## Files

- `scripts/calendar_anchor.py` - resolves relative dates against the meeting date. Never do date arithmetic in your head.
- `scripts/transcript_index.py` - `speakers` (roster, label oddities, self-identification lines), `grep` (every mention of a topic, in order, with the last one flagged), `tail` (the closing minutes, where recaps and late corrections live).
- `scripts/check_minutes.py` - structural check of the finished minutes: sections, owner/due cells, cited timestamps exist, weekday-date agreement, no em dashes.
- `assets/minutes-template.md` - the output format. Use it exactly.
- `references/verifier-prompt.md` - the factored second pass (step 6).
- `references/hunt-list.md` - the failure catalogue with detection and correct handling, in more detail than below.
- `references/rubric.md`, `references/recipe-card.md`, `tests/` - how this skill was measured and where it came from. Not needed during a normal run; do not read `tests/` while making minutes.

## Process

Work in a scratch file (`ledger.md` next to the output) so nothing depends on memory across a long transcript.

### 1. Anchor (2 minutes)

- `python3 scripts/calendar_anchor.py --from-transcript <t>` (or pass the date). No date anywhere? Keep every relative date as stated.
- `python3 scripts/transcript_index.py speakers <t>`. Build the roster: each real person, their caption variants (one name captioned two or three ways), organisation or side, role if stated, and who each generic label ("Speaker 3", "Unknown") is, with the line that proves it. Note who joins late, drops off, or is mentioned but absent.
- Note garbled product, company and place terms and their correct form once you are sure (context, repeated use, a correct spelling elsewhere). For people, a self-introduction or explicit spelling beats the caption label's spelling.

### 2. Ledger pass (the main read)

Read the whole transcript in order, in chunks of about ten minutes. For every line that does work, add a ledger row: `timestamp | real speaker (label if different) | type | topic-key | what, in a few words`.

Decisions are not only "what" but also "how": an agreed approach, policy, fallback or rule ("we keep the old system running in parallel for a month", "anything over X needs a second approver") is a decision even when it is stated in passing and agreed with a nod. Log it.

Types: ISSUE, PROPOSE, AGREE, OBJECT, DECIDE (restated resolution), CHANGE (reverse, modify, cancel, restore), COMMIT (volunteer), REQUEST (asks someone), ACCEPT, HANDOFF, DATE (set or moved), CONDITION, QUESTION, ANSWER, DEFER, RECAP, NONITEM (joke, hypothetical, "not today", thinking out loud).

Why a ledger: in meeting speech a decision or commitment is almost never in one sentence. It is spread over an issue, a proposal and an agreement, often minutes apart, and the owner is usually established by the exchange (one person volunteers, or is asked and accepts) rather than by a name (Purver et al. 2007; Fernandez et al. 2008). Extracting from memory of the gist is how tools miss reversals and swap owners.

### 3. Decide who really spoke

For every COMMIT, ACCEPT, AGREE and CHANGE row, test the caption label before trusting it:
- Does the speaker self-identify, or is the label generic?
- Who was addressed in the line just before ("Alex, can you...", "can you take that?")? The addressee who answers "yeah I'll..." is the owner.
- Who is thanked or answers right after ("great, thanks Alex")?
- Does the content fit the labelled person (access, knowledge, role: "I'm the only one with access to that", "I'll get it from our side")?
- In crosstalk or interleaved lines, split the fragments by meaning and match each to the voice whose thread it continues.

If two or more tests contradict the label, the label is wrong: use the real speaker and record the correction in the header with the evidence. If no test contradicts the label, trust it: a vague feeling that the content "might fit someone else" is not evidence. Only when specific lines point to two different people does it go to "Needs confirmation".

### 4. Collapse each topic to its final state

For each topic-key with a PROPOSE, DECIDE, COMMIT, DATE or CHANGE row:
1. `transcript_index.py grep <t> "<term>|<variant>|<garble>" --context 2` to see every mention in order. Search on the thing, not the word "decide": dates, numbers, names, product terms.
2. Read from the LAST mention backwards. The final state is the last version that was agreed (or the last commitment accepted), not the first and not the most emphatic.
3. Classify: DECIDED (issue, proposal, and explicit agreement by the people with authority over it; on a customer call, a decision binding the customer needs the customer's agreement); PROPOSED, NOT AGREED; DEFERRED (to a named meeting or date if one is given); CHANGED (record start and end versions); CANCELLED.
4. A recap is evidence, not authority. If a recap conflicts with what was agreed, check what happens next: a correction after a recap wins; an uncorrected recap that changes an earlier agreement is a CHANGE only if people assent to it, otherwise it goes to "Needs confirmation".
5. For dates: run every stated date or relative phrase through the calendar output. Keep the stated phrase in quotes next to the resolved date. A dependent date moves with its anchor only when the transcript ties it to that anchor in words ("the day before we ship" moves when the ship date moves). A bare "Thursday" said while an old plan was in force keeps its original resolution; if a later change might affect it, keep the stated date and add a Needs confirmation line rather than moving it yourself.

### 5. Draft

Fill `assets/minutes-template.md`. Rules:
- Evidence rule: every row cites the timestamp(s) that support it: for a decision, the agreement and the last line touching it; for an action, the commitment (and any change). If you cannot point to a line, the row does not go in.
- One decision or action per row, specific enough that someone absent can act on it.
- Owners: the real person, with side (customer / vendor, or team) and "(not on call)" if absent. "My lawyers / our finance team / my manager will do it" makes that party the owner (not on call); the speaker owns only what they personally committed to, such as passing it on or chasing it. If nobody took it: UNASSIGNED. Never promote "someone should", "we need to" or a pronoun with no clear referent to an owner.
- What counts as an action: a future task that someone accepted, or that the meeting accepted needs doing (then UNASSIGNED if nobody took it). An idea floated for "later" or "after launch" that nobody endorsed is not an action. Accepting blame ("that's on us", "I'll own that") is not an action unless a concrete future task is named with it.
- Due: resolved date plus stated phrase, or `as stated: "..."` if it cannot be resolved, or `none stated`. Never supply a date nobody said.
- Conditional actions start with `IF <condition>:` and keep the trigger exactly.
- Cancelled, parked and handed-off items appear only in "Changed during the meeting", never as live actions under the old owner.
- Open questions exclude anything answered later in the call. Deferred decisions go under Deferred, not Decisions and not Open questions.
- Do not narrate the discussion, add advice, or fill gaps from general knowledge.

### 6. Factored verification (do not skip)

Follow `references/verifier-prompt.md`: turn each draft row into a neutral question that does not reveal your answer, add the four sweep questions (every commitment; every change or reversal; every unanswered or deferred item; every agreed approach or rule), and give questions plus transcript, without the draft, to a fresh subagent. If you cannot spawn one, close the draft and answer the questions yourself from `transcript_index.py grep` output before comparing.

Why separate: re-reading your own draft mostly confirms it. A checker that never saw the draft finds the reversal you missed and the owner you took from a wrong label.

### 7. Reconcile

For each disagreement, read the transcript lines both sides cite and decide from them. Add anything the sweeps found that the draft lacks (after checking it is real and not a NONITEM). Unsettled points go to "Needs confirmation" with both readings and timestamps, and the row itself says "(see Needs confirmation)".

### 8. Check against the bar

Run `python3 scripts/check_minutes.py <minutes> <t>` and fix every problem it lists. Then answer, in writing to yourself:
1. For each decision: is this the state after the LAST line that touches it?
2. For each action: did I test the label of the committing line, and is the owner the person who accepted (not the one who volunteered before a handoff, not the one who asked)?
3. Is every date one someone actually said, resolved by the script, and the latest version?
4. Is every UNASSIGNED item truly unowned, and every owned item truly accepted?
5. Is every open question still open at the end, and nothing answered listed?
6. Did I record anything that was a joke, a hypothetical, "not today", an idea nobody endorsed, or a proposal nobody agreed to?
7. Does every "Needs confirmation" item rest on specific lines pointing two different ways? If not, decide it and remove it: false doubt is a defect too.

Deliver the minutes to the requested path (default: next to the transcript, `<name>-minutes.md`) and say in one line how many items are in "Needs confirmation".

## Hunt list

The mistakes ordinary notes make on raw meeting captions, and the over-corrections to avoid. Full detection notes: `references/hunt-list.md`.

| # | Look for | Correct handling | Do not |
|---|---|---|---|
| 1 | Explicit reversal ("let's move it to...", "scratch that") | Final version in Decisions; both in Changed | List both as current |
| 2 | Quiet reversal: an aside, a constraint mentioned later that drops an option, "actually, go back to the first option", a partial restore | Trace the topic to its last mention; final version wins | Keep the early version because nobody said "reverse" |
| 3 | Recap that restates an old version | Check the lines after it for a correction | Treat the recap as final because it is late |
| 4 | Proposal with no agreement (silence, "interesting", "I'd have to run it past my boss", an objection left hanging) | Not a decision; Open question or Deferred if it was parked | Record it because it sounded confident |
| 5 | Agreement that is only "yeah", "ok", "good" | Counts as agreement if it answers the proposal | Miss the decision because no one said "agreed" |
| 6 | Volunteer then handoff ("I can do it" / "actually X has done this before, X can you take it" / "sure") | Owner is the one who accepted last | Owner = first volunteer |
| 7 | Wrong caption label on a commitment | Owner by context tests (step 3); note the correction | Copy the label |
| 8 | Generic label ("Speaker 3", "Unknown") | Identify from self-ID or context; else UNASSIGNED plus Needs confirmation | Drop the item or guess |
| 9 | Pronoun ownership ("can you take that?", "you two sort it out") | Resolve "you" to the addressee from the turn before/after | Assign to the speaker |
| 10 | "Someone should...", "we need to..." with no taker | UNASSIGNED | Give it to whoever spoke next or seems obvious |
| 11 | Owner who is a team or not on the call | Name them, mark "(not on call)"; note who on the call will pass it on, if stated | Assign to the person who mentioned them |
| 12 | Deadline moved later in the call | Latest date; old one in Changed | Keep the first date |
| 13 | Relative or dependent dates | Script-resolved date plus stated phrase; dependent dates follow their anchor | Mental arithmetic; inventing a date for "soon" |
| 14 | Action cancelled or parked by a later decision | Changed section only | Leave it live |
| 15 | Conditional action ("if X falls through, Sam will...") | IF condition: kept verbatim | Drop the condition |
| 16 | Question answered later in the call | Not open | List it as open |
| 17 | Question nobody answered, or answered vaguely ("good question, we'll look into it" with no owner) | Open question; owner only if someone took it | Invent an answer or owner |
| 18 | Decision explicitly put off ("let's take that to the review", "next call") | Deferred, with the forum/date | Record as decided or drop |
| 19 | Jokes, sarcasm, hypotheticals, thinking out loud, "not today" | Leave out | Record as commitment |
| 20 | Self-corrected numbers or dates mid-sentence | The corrected value | The first value |
| 21 | Name and term variants, garbles | One correct form throughout | Treat variants as different people |
| 22 | [inaudible] / garbled stretch around a commitment | Record what is clear, flag the gap in Needs confirmation | Fill in the missing words |
| 23 | Late joiner given a recap | Check the recap against the record; their new input can change things | Treat the recap as new decisions |
| 24 | Customer vs vendor commitments | Side in the owner cell | Swap sides because the vendor "usually" does it |
| 25 | Ideas for later, and blame-taking ("we should revisit that after launch", "that one's on me") | Leave out unless the meeting endorsed a task or someone took a concrete future task | Turn them into actions |
| 26 | Over-correction | Clear items stated plainly, without hedging | Flag things that are clear; pad Needs confirmation; add items for completeness |
