---
name: meeting-minutes
description: Turn a raw meeting transcript (auto-captions, VTT, SRT, Zoom/Teams/Otter/Meet text export, or pasted text) into accurate minutes - final decisions, action items with the right owner and due date, and open questions - while catching decisions that were reversed later in the call and actions that were handed off, declined, or cancelled. Use this whenever someone wants minutes, meeting notes, a recap, a call summary, follow-ups, "who owns what", "what did we decide", or action items from a recording transcript of a customer call, internal sync, planning meeting, standup, or escalation, even if they do not say the word "minutes". Built for long (30-90 min), messy transcripts with crosstalk, wrong speaker labels, and people changing their minds.
---

# Meeting minutes from raw transcripts

The job is accuracy, not polish. A reader will act on these minutes: send the email, ship on the date, chase the person. The expensive mistakes are:

1. Reporting a decision that was later reversed or replaced in the same meeting.
2. Giving an action to the wrong person (the person who asked, the person whose caption label happened to be on the line, or someone who passed it on).
3. Turning a proposal, a maybe, a joke, or a conditional into a firm decision or commitment.
4. Inventing a due date, or silently "fixing" a number or name the captions garbled.

Everything below exists to prevent those four. Short, plain minutes that are right beat long, fluent ones that are wrong. When you are unsure, say so in the minutes instead of guessing; a flagged uncertainty costs the reader ten seconds, a confident error costs them a missed deadline.

## Workflow

### 1. Normalize the transcript

Run the bundled script so every utterance gets a stable line number and timestamp you can cite:

```bash
python3 <skill-dir>/scripts/prep_transcript.py <transcript> --out <workdir>/transcript.norm.txt
```

It handles VTT (including Teams `<v Name>` tags), SRT, and common plain-text exports (`[00:04:17] Name: text`, `Name (00:04:17): text`, `Name: text`, Otter-style name/time header lines), merges consecutive same-speaker cues, and prints a per-speaker summary to stderr (line counts, first/last timestamps - useful for spotting late joiners, early leavers, and labels that appear or vanish). If the input is in some format it cannot parse, just read the raw file and number lines yourself. If you suspect crosstalk is hiding inside merged lines, rerun with `--no-merge`.

### 2. Read the whole thing, in order

Read every line of the normalized transcript, start to finish, in chunks (a 60-minute call is roughly 7,000-10,000 words, which fits). Do not skim and do not summarize chunk-by-chunk and then summarize the summaries - that is exactly how late reversals get lost, because the early chunk's "decision" gets locked in before you see the later chunk that undoes it.

While reading, keep a ledger of what you find, in order. For transcripts over about 6,000 words, or whenever you read in more than two chunks, write it to a file (`<workdir>/ledger.md`) so nothing from the early chunks is lost; for shorter ones notes in your reasoning are fine. Record:

- **Roster**: each person, role, organization/side (customer, vendor, internal team), when they join and leave. For generic labels ("Speaker 2"), map each label to a name using introductions, people addressing each other ("thanks, Kevin"), and role clues ("as the PM...", "on our side we..."). Note any label that seems to cover two people, or one person who reappears under a new label after a reconnect.
- **Candidate items**: every proposal, decision, commitment, request, question, date, number, and reversal cue, as one line each: `L0123 [00:14:02] labelled:<label> actual:<who you think said it> | type | short verbatim snippet | topic`.

Reversal cues worth noting every time: "actually", "wait", "scratch that", "on second thought", "let's go back to", "never mind", "don't bother", "instead", "change of plan", "I take that back", "hold off", "let's not", "fine, but then", "so we're not doing X", and a later restatement that quietly differs from an earlier one.

### 3. Resolve each topic to its final state

Group the ledger by topic (term length, launch date, feature X, rollback plan, ...). For each topic, walk its entries in time order and decide the **final state at the end of the meeting**. The last clearly accepted statement wins, not the first or the loudest.

- A decision needs acceptance by someone who can make it (the decision owner, the customer for customer-side choices, the meeting lead) and no unresolved objection. "Sounds good", "let's do that", "ok, agreed", or moving on after an explicit proposal with no pushback by the relevant person count as acceptance. "Let me think about it", "maybe", "I'd lean toward", "I can't commit", "I need to check with X" do not - those are **tentative** or **open**.
- If the topic changed during the call, the final state goes under Decisions, and the earlier position goes under "Changed during the meeting" with what replaced it and when. If it flipped back and forth, show the chain.
- **Conditional** outcomes ("if staging fails, we'll offer a credit") are recorded with their condition, never as unconditional decisions.
- A closing recap is evidence, not truth. Recaps are spoken from memory by a tired meeting lead, and people often let errors slide while saying goodbye. Check every recap claim against the detailed discussion: if the recap contradicts something that was explicitly settled or explicitly withdrawn (an owner who declined, a decision that was reversed), the detailed discussion wins and the discrepancy goes in Needs verification. If the recap states something new that was never discussed and nobody objects, it can count as a decision, flagged. If the recap drops something, the item still stands.
- The meeting is not over when the recap ends. Read everything after it: "oh, one more thing before we go..." is the single most common place for a late reversal.
- Then re-read the last 10-15 minutes once more specifically looking for reversals of anything you have marked final. This is where most misses hide.
- Watch for quiet reversals too: a later remark that assumes a different state ("so since the pilot is only the two east-coast sites...") with no objection, especially if someone then confirms it. Nobody says "we are changing the decision", but the decision changed.

### 4. Assign owners carefully

The owner of an action is the person who **will do the work and accepted it**. Work through these in order:

1. **Who committed?** "I'll send it", "yeah I can take that", "leave it with me" makes the speaker the owner - but confirm who the speaker actually is (step 5 below).
2. **Asked is not owned.** "Raj, can you send the report?" makes Raj the owner only if Raj accepts. If Raj says "Marcus can pull that" and Marcus says "yeah I'll get it over", Marcus owns it. Track handoffs to the end: a later reassignment ("actually give the migration to Mei") replaces the earlier owner, and the new owner's own terms (including a new date) apply.
3. **Resolve pronouns and addressees.** "Can you look into it?" with no name: the owner is whoever answers and accepts, not whoever spoke last before the request. "We'll handle it" from a vendor rep means the vendor side; name a person only if one is clear, otherwise owner = the organization/team and flag it.
4. **No taker = unassigned.** "We should document the escalation path" that nobody picks up is an unassigned action. List it as unassigned; do not hand it to the person who said it.
5. **Absent or silent owners are unconfirmed.** If someone assigns work to a person who is not on the call (or has already left, or never responds), record that person as the proposed owner with status "unconfirmed - not present to accept", and note who assigned it.
6. **Relayed commitments.** "Priya just messaged that she'll send the contract Monday" makes Priya the owner, but mark it "relayed via <who>/chat, not said by Priya on the call" so the reader knows to confirm.
7. **Same first name.** When two attendees share a name, resolve every "Alex, can you..." to a specific person using who answered, role, and topic, and write full names in the minutes. If you cannot tell, say so.
8. **Declined, cancelled, superseded.** An owner can give an action back ("actually I can't get to the vendor review, I'm on leave"); if nobody else takes it, it is Unassigned again, whatever an earlier line or a later recap says. If a real offer or commitment is withdrawn ("don't bother with the comparison"), list it as cancelled rather than dropping it silently - readers may remember it being offered. A joke ("I'll just rewrite it in Rust this weekend, haha") that nobody took seriously was never an action: leave it out entirely, do not list it as a cancelled row.
9. Keep **sides** straight on external calls: mark each action as ours/theirs (vendor/customer, or team names). Customer-side actions are real actions; include them.

### 5. Do not trust speaker labels blindly

Auto-caption diarization is often wrong, especially during crosstalk, between similar voices, after reconnects, and on short backchannels. Before attributing anything that matters (a decision, a commitment, a number), check the label against the content:

- Role and self-reference: a line labelled with the QA lead that says "as the PM I'm making the call" was almost certainly the PM.
- Addressing right after: "thanks, Tom" in the next line suggests the previous commitment was Tom's, even if labelled otherwise.
- Side clues: "on our side", "our team will deploy" tell you which organization spoke.
- Ownership of the domain: the IT manager sets up credentials; the procurement person sends the contract.
- One label, two voices: if the same label says "I'll deploy to staging" and then "I'll validate on our side", those are likely two people.
- Two labels swapped for a stretch: if, for a few minutes, everything under label A sounds like B's job and vice versa (the finance lead suddenly "pushing the build to TestFlight", the engineer "sending the invoice"), the diarizer swapped them. Reassign the whole stretch by content and note the time range. There may be no "thanks, X" to help you; role and domain are the evidence, so learn each person's domain from the parts of the call where labels are reliable (introductions, unambiguous exchanges).
- Same person, new label: a "Speaker 6" who says "like I said, RCA Tuesday" right after a reconnect is probably the earlier Speaker 5 - merge them, do not create a duplicate action.

When content and label disagree, go with the content and add a short note (e.g. "captioned as Helen; context shows Tom"). When you cannot tell, say so in Needs verification.

### 6. Dates, numbers, names

- Record the due date **as spoken** and, when the meeting date is known (stated in the transcript, the file name, file metadata, or by the user), the resolved calendar date: "Friday (Oct 17)". If the anchor date is unknown, keep the relative wording and say the date could not be resolved. Never invent a date for an action that had none: write "no date given".
- Vague dates stay vague but bounded: "early next week" becomes "early next week (week of Oct 20)".
- Self-corrections: use the corrected value ("400 milliseconds, sorry 4 seconds" means 4 seconds; "Sunday, no Saturday" means Saturday).
- Caption mishearings: normalize obvious ones where context makes them certain ("sock two" is SOC 2, "post grass" is Postgres), but when a value is genuinely ambiguous (fifteen vs fifty, a name you cannot confirm), keep both readings and put it in Needs verification. Do not silently pick one.

### 7. Verify before writing

For every decision and action you are about to publish, re-open its cited lines plus a few lines around them and check: right person, right final state, nothing later in the transcript supersedes it, date matches what was said, and it is not a proposal or joke. Search the normalized transcript for the topic's keywords after the cited line to catch later changes (`grep -n -i "csv\|export" transcript.norm.txt`). This pass is cheap and catches most of the errors that matter.

## Output

Write the minutes as Markdown. If the user gave an output path use it; otherwise save next to the transcript as `<transcript-name>.minutes.md` and also show the minutes in your reply. Use this structure, and keep every section even if empty (write "None" so the reader knows you looked):

```markdown
# Minutes: <meeting title or best description>
**Date:** <date or "not stated">  **Duration:** ~<mins>  **Source:** <file name>
**Attendees:** <Name (role, org/side)>, ... ; joined late / left early noted

## Decisions (final state at end of meeting)
1. <Decision, stated plainly and specifically>. - <who decided/agreed> [L0412, 00:38:10]

## Action items
| # | Owner (side) | Action | Due | Status | Ref |
|---|---|---|---|---|---|
| 1 | Marcus Oyelaran (Lumen) | Send SOC 2 report to Tom Reyes | Fri (Oct 17) | Open | L0101, 00:09:30 |

Status values: Open, Unconfirmed owner, Unassigned, Conditional (state the condition), Cancelled. If the status is Unassigned, the Owner column says "Unassigned" (you can name who raised it in the Action text).

**Minor follow-ups:** <Name>: <small logistics item> [ref]; ...

## Open questions and pending items
- <Question or unresolved item> - raised by <who>; <where it was left: deferred to X / nobody answered / waiting on Y> [ref]

## Changed during the meeting
- <Topic>: <first position> [ref] -> <later position> [ref] -> final: <final> [ref]. <one-line reason if given>

## Needs verification
- <Anything where the label, owner, number, name, or date is uncertain, and why> [ref]
```

Guidance on content:

- **Decisions** are things actually settled. Tentative leanings, things pending someone's approval, and conditionals belong in Open questions/pending (or with their condition), not here.
- **Each line cites** a line number and timestamp so a reader can check the transcript. Cite the line where the final state was set; the Changed section cites the earlier ones.
- **Be specific**: "1-year term with option to extend" not "discussed term length". Include numbers, dates, scope limits ("basic CSV only").
- Leave out small talk, status updates that led nowhere, and re-statements. Brevity is fine; omission of a real decision or action is not.
- Keep the action table to real commitments, ordered by importance. Minor logistics ("I'll send the link", "I'll be on Slack", "I'll forward the invite") go in a short "Minor follow-ups" bullet list under the table instead of as rows. As a rough guide, a one-hour call usually has 8-15 real actions; if your table has 30+, you are probably including soft offers, background facts, or chatter. A long table where the critical items are buried is a usability failure even if every row is right.
- Background facts that were merely stated (an existing contract end date, current billing terms, who attended last time) are not decisions. A decision is something the group settled in this meeting.
- Do not add a narrative summary unless the user asks; if you add one, keep it to 2-3 lines at the top and make sure it matches the Decisions section.

For a worked example of the traps above and how they should appear in the minutes, see `references/worked-example.md`. Read it the first time you use this skill or whenever a transcript has heavy back-and-forth.

## When the input is unusual

- **No speaker labels at all**: infer speakers from content where you can; where you cannot, attribute to "unidentified speaker" and lean harder on Needs verification. Do not guess names.
- **Multiple transcripts / a series of meetings**: produce minutes per meeting; only carry decisions across meetings if the user asks.
- **Very long transcripts (2h+)**: same process, but the ledger file becomes essential; write to it after every chunk.
- **User asks for a specific format** (email recap, Jira-ready list, CRM note): produce that format from the same verified ledger, keeping owners, dates, and the changed/uncertain flags.
