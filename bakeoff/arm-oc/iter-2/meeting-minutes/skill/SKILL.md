---
name: meeting-minutes
description: Turn a raw meeting transcript (auto-captions of a 45-60 minute customer or internal call, with crosstalk, mis-labelled speakers and mind-changes) into accurate minutes - final decisions, what changed during the meeting, action items with the right owners and dates, and open questions. Use whenever the user hands over a transcript, captions, VTT/SRT file or call recording text and asks for minutes, notes, a recap, decisions, action items, next steps or follow-ups.
---

# Meeting minutes from raw transcripts

Adapted from the published decision and action-item model of Purver et al. (2007) and Fernandez et al. (2008, Stanford CSLI), the ICSA/CGI Minute Taking guidance (2017), and the factored verification step of Chain-of-Verification (Dhuliawala et al.). Provenance and evidence: `references/recipe-card.md`.

The user's words: notes tools "miss decisions that get reversed later and assign actions to the wrong person", and "accuracy matters more than polish". Every step below exists to stop one of those two failures, or to stop the opposite failure of hedging or padding to look careful.

## The bar

Read this before starting. The run is not finished until every line holds.

Target: 10x fewer defects than the plain process (baseline 8.4 rubric defects per transcript on the working set, so under 1). Guard rails: no longer output than the baseline by more than half, no more than about 3x its tokens, under 10 minutes a run. Measured so far: 0.33 per transcript on the studied working set, but 4.0 vs 6.0 (1.5x) on the one unseen transcript, where the remaining defects were non-items kept as decisions or actions; see `references/recipe-card.md`. Treat "nothing listed that the meeting did not actually decide or assign" as the part of the bar most at risk.

Order checklist (from the user's request; all must pass):
1. Decisions, action items and open questions are all present.
2. Every decision is the FINAL state. Anything that changed during the meeting is shown under "Changed during the meeting" with the earlier version, the later one, and both timestamps.
3. Every action has the owner who actually accepted it (or UNASSIGNED, or a named party not on the call), and the line where they accepted.
4. Every action has a due date resolved to a calendar date with the spoken phrase kept, or "none stated". No invented dates.
5. Open questions are only those still unanswered at the end.
6. Accuracy over polish: every row points at transcript timestamps; nothing is in the minutes that the transcript does not support.

End-of-run check: run `python3 scripts/mm.py check minutes.md TRANSCRIPT` (must print OK), and confirm the independent audit (step 7) ran and its findings were fixed. If either did not happen, the run has not met the bar: say so at the top of the minutes.

## Process

Work files go in a scratch folder, not next to the user's files. `scripts/` and `references/` are relative to this skill's folder.

### 1. Normalise and orient (2 minutes)

```
python3 scripts/mm.py normalize TRANSCRIPT > work/lines.txt   # Lnnnn  hh:mm:ss  Speaker: text
python3 scripts/mm.py roster TRANSCRIPT
python3 scripts/mm.py cues TRANSCRIPT                           # hints that a speaker label is wrong
```

Find the meeting date (header, or the talk itself). If the header has no year, the script lists the years where the weekday fits; pick one and say so in the minutes. Write down each participant's organisation and role as the talk reveals them. Resolve unidentified labels (Speaker 2, Guest, a phone number) from self-introductions, being addressed by name, and what only that person could know.

### 2. Read the whole transcript against a sweep checklist

```
python3 scripts/mm.py sweep TRANSCRIPT > work/sweep.md
```

`sweep.md` lists every line that looks like a commitment or request, a question, or a decision or change marker, each with an empty box. Then read every line of `work/lines.txt` in order (do not skim: the reversal is usually in the last third), and as you pass each listed line, mark its box in `sweep.md` with what it turned out to be: `ACTION <owner>`, `NOT: <reason>`, `ANSWERED at Lnnnn`, `OPEN`, `AGREED`, `CHANGED from Lnnnn`, `DEFERRED`, `PROPOSAL ONLY`, `NOISE`. Add lines the sweep missed. Also note any line whose speaker label looks wrong, and why.

Do not skip marking: in baseline runs, small commitments made in passing mid-discussion and questions brushed off with a vague answer were the items most often lost, and a box per candidate is what makes a miss visible. The marked file is the ledger of the meeting: a decision is issue + proposal + agreement spread over several lines, an action is task + owner + timeframe + acceptance spread over several lines (CSLI), and seeing them in order is what shows that the thing agreed at minute 12 was undone at minute 41.

### 3. Settle each decision from its last mention

For each decision topic, run `python3 scripts/mm.py grep TRANSCRIPT 'term' 'synonym' 'likely mis-hearing'` and read the line marked LAST MENTION first, then work backwards. The final state is the last version the meeting agreed to. A recap that repeats an old version and is then corrected loses to the correction. A new constraint mentioned in passing can kill an option without anyone saying "reverse". Every changed decision goes in "Changed during the meeting"; actions that only made sense under the old version go there too, as cancelled.

Apply the decision test strictly: did anyone choose between options or commit to a future course of action, and was there agreement (even one word, or no objection to a restatement) on a future course of action? Status reports, confirmations of how things already are ("same as last time"), answers to questions, fixes already done, hypotheticals and ideas for later are not decisions. "Let's take that to X" is Deferred, not decided and not an action for the person who said it.

### 4. Settle each owner from the acceptance line

For every action, find the line where someone took it on, and check the speaker label before trusting it:
- Who was addressed just before? Who is thanked or named just after?
- Does the content fit only one person (their system, their team, "I set that system up")?
- Did a later line hand it to someone else who accepted? The last accepted handoff wins.
- Is the doer a team or person not on the call? Then they are the owner, marked "(not on call)". Whoever relays it gets a separate action only if they committed to relaying it.
- Did nobody take it? Write UNASSIGNED. Inventing an owner is the over-correction.
- The owner is who does the work. Approvers, reviewers and people to be kept informed are not co-owners unless they took a task of their own.
- An offer to help if needed ("shout if you need me", "if he gets stuck I can step in") is not an action. A conditional action is one the meeting agreed will happen when a named trigger fires; keep its trigger. Test: if the trigger fires and this person does nothing, would anyone in the meeting chase them? If not, it is an offer, and it stays out.
The same label tests apply to every line the minutes attribute to anyone (a position, an objection, a commitment), not only acceptance lines. Two or more tests against the label means the label is wrong: use the right person, state it plainly, and list the correction under "Caption corrections". Use `python3 scripts/mm.py context TRANSCRIPT L0123` to see the surrounding lines. If you write a general mapping ("Speaker 1 is Kofi"), list every line where that label is someone else; each corrected line the minutes rely on gets its own Caption corrections entry.

### 5. Dates

Resolve every spoken date with `python3 scripts/mm.py date YYYY-MM-DD 'end of next week'` and write `2026-03-20 ("end of next week")`. The latest stated date wins; a speaker's self-correction ("the 21st, sorry, the 12th") means the corrected one; a date tied to another date ("the day before launch") moves when that date moves. "Soon", "ASAP" or nothing: write `none stated`. If the script says AMBIGUOUS, look for the same speakers using "next <day>" elsewhere in the meeting next to an explicit date: their own convention settles it. Only if nothing settles it, give both and put it under Needs confirmation.

### 6. Draft

Use `assets/minutes-template.md`. Before keeping any row, walk `references/hunt-list.md` against the marked `work/sweep.md`. Rules for the draft:
- Evidence rule: each decision cites its agreement line; each action cites its acceptance line; each changed item cites both versions. A row with no line behind it is cut.
- Record what was done, not what was said: one or two lines of context per item, no narrative.
- Keep the speaker's force: "will send" stays "will send", not "to consider"; "I'll think about it" is not a commitment.
- Needs confirmation is only for items where specific lines point two ways; give both readings with timestamps. If the lines settle it, state it plainly. Doubt the transcript resolves is a defect, not caution.
- Use names, products and numbers as the transcript gives them; do not merge two things with similar names.
- Each item goes in exactly one section: a deferred item goes under Deferred and nowhere in Decisions; an answered question or a finding is context, not a decision.

### 7. Independent audit (not optional)

Self-review repeats its own errors: in Chain-of-Verification, answers to check questions were more accurate when produced without the draft in view, and in the baseline runs for this skill most defects were confident, internally consistent mistakes a re-read would approve. So spawn a fresh subagent and give it the prompt in `references/audit-prompt.md`, filled in with every {PLACEHOLDER}: the transcript path, this skill's folder, the user's request, the path of `work/sweep.md`, where to write its answers, the draft path, and a list of verification questions you write from the draft (one per decision, action owner, date and open question, phrased neutrally: "What was finally agreed about the pilot start date? Quote the last line.", never "Confirm that X"). It answers the questions from the transcript first, writes its answers to a file, and only then reads the draft and reports mismatches, misses and over-reach. It also works through every question and commitment line of the sweep checklist, which is how small commitments and brushed-off questions get caught.

If you cannot spawn a subagent, do the same in a separate pass: answer the questions from `work/lines.txt` with the draft closed, write the answers down, then compare.

Fix what the audit found (after checking its quoted lines yourself: the auditor can be wrong too), run `mm.py check`, and deliver. Tell the user in your reply, not in the minutes, in one line what the audit changed: the minutes file is the user's document and carries no process notes.

## Output

The minutes, in the template's sections: header (title, date, participants with organisation), Decisions, Changed during the meeting, Deferred, Action items (table: #, action, owner, due, evidence), Open questions, Needs confirmation, Caption corrections. Leave a section in with "None" rather than dropping it, so the reader knows it was checked. No length limit: include every real item and nothing else.
