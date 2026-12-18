# Hunt list - detail

Each entry: how it shows up in raw captions, how to detect it, correct handling, and the over-correction to avoid. Source tags: [CSLI] Purver et al. 2007 / Fernandez et al. 2008; [ICSA] ICSA/CGI Minute Taking guidance 2017; [CS] civilservant.org.uk notes-of-meetings guidance; [WW] Kirstein et al. "What's Wrong?" (COLING 2025) error taxonomy; [CoVe] Dhuliawala et al. 2024; [inf] inferred from the order and the above.

## Decisions

**Decision structure [CSLI].** A decision sub-dialogue has an issue, one or more proposals, and agreement; sometimes a restatement ("ok, so X then"). In the CSLI corpus every annotated decision had all three of issue, proposal and agreement. Use that as the test: no agreement, no decision.

**Minimal agreement [CSLI].** Agreement is often one word ("yeah", "good", "ok"), and it was the hardest class for human annotators to agree on. Detection needs wider context than the proposal line (the CSLI classifiers did best with about five utterances either side for agreement). Read the lines after a proposal before deciding it was or was not accepted.

**Stale state / structure error [WW + inf].** The "What's Wrong" taxonomy calls misrepresenting the order or logic of the discussion a structure error, and statements attributed to the wrong person a coreference error. In minutes, the structure error looks like reporting the first version of a decision the meeting later changed. Detection: for each decision topic, list every mention in order (`transcript_index.py grep`) and read the last one first.

**Quiet reversals [inf].** Reversals in real calls are often not announced: a new constraint mentioned in passing silently removes an option; someone says they would "rather" do the other thing to save time and nobody objects; "go back to what we said at the start" restores an earlier option; a reversal is then partly restored. Handling: final state is the last agreed version; the path goes in "Changed during the meeting".

**Recaps [ICSA + inf].** ICSA recommends the chair summarise the outcome at the end of each item so the minute taker can confirm it; a recap is strong evidence. But a recap can repeat a superseded version, and the correction often comes seconds later. A correction after a recap beats the recap.

**Unagreed proposals [CSLI + inf].** "What if we went with the bigger package?" followed by "hm, I'd need to run that past my boss" is a proposal, not a decision. If it was parked for a named forum, it is Deferred; otherwise it can be an Open question or simply omitted. Do not record it as decided.

**Deferred decisions [ICSA + inf].** "Let's pick that up at the planning session" is a decision not to decide now. Record under Deferred with the forum or date. It is not open in the sense of nobody knowing what happens next.

**When the final decision is unclear [ICSA].** ICSA tells the minute taker to ask for clarification whenever it is not clear what the final decision is. With no one to ask, the equivalent is the "Needs confirmation" section with both readings and timestamps.

## Action items

**Four parts [CSLI].** An action item is a public commitment with a task description, a timeframe, an owner, and agreement or commitment. The parts are usually spread over several utterances; no single line holds them all.

**Ownership is interactional [CSLI].** Ownership is more often set by the exchange than by a name: the speaker volunteers ("I guess I'll...") or someone asks the addressee ("could you maybe...") who then accepts. So getting the owner right is a speaker and addressee identification problem. This is exactly where caption tools fail: if the speaker label is wrong, the owner is wrong.

**Label tests [inf, built on CSLI].** Self-identification; who was addressed just before; who answers or is thanked just after; whether the content fits the person's access, role or organisation; whether the line continues a thread one voice was carrying through crosstalk. Two or more tests against the label means the label is wrong.

**Handoff [inf].** "I can draft that" / "actually X has done this before, X can you take it?" / "yep" - owner X. The first volunteer is not the owner.

**Unassigned [inf + order].** "Someone should look into the logs", "we need to sort that out" with nobody taking it: UNASSIGNED. Inventing an owner is the over-correction notes tools make to look complete.

**Not present [inf].** Work given to a team or a person not on the call ("finance will have to approve it", "our partner can handle that"): name them as owner with "(not on call)", and record any on-call person who agreed to pass it on as a separate action only if they committed to that.

**Names and dates attached [CS, ICSA].** The civil service guidance stresses attaching names and time scales to action points; ICSA says minutes should make clear who is responsible and the date by which it should be completed "where a deadline has been agreed". So: owner always (or UNASSIGNED), date only if one was stated.

**Do not soften [CS].** If someone said a thing should be done, do not record it as "to be considered". Equally, a "let me think about it" is not a commitment to deliver.

**Ideas and blame are not actions [inf; added after taste test].** "We should look at reordering that after launch" with no endorsement is an idea, not an action, even an unassigned one. "That one's on me, I'll own it" about a past failure accepts blame; it is an action only if a concrete future task comes with it. The test is the CSLI four parts: is there a task, and did someone (or the meeting) accept it?

**False doubt [inf; added after taste test].** "Needs confirmation" is for points where specific lines point two ways. If no line contradicts the caption label or the plain reading, state the item plainly.

**Conditional actions [inf].** "If the first option falls through, then Kim will..." - keep the trigger verbatim with `IF ...:`.

**Cancelled or parked actions [inf].** A later decision can kill an earlier action (switching approach makes the prep work for the old approach unnecessary). It belongs in "Changed during the meeting", not in Action items.

## Dates

**Relative dates [inf].** "Tomorrow", "end of next week", "the Monday after the launch": resolve with `calendar_anchor.py` and keep the phrase in quotes. "Next Friday" is ambiguous; resolve only if the transcript pins it.

**Dependent dates [inf].** "The day before we ship" follows the ship date; if the ship date moved, so does this.

**Moved deadlines and self-corrections [inf].** The latest stated date wins; a speaker correcting themselves mid-sentence ("the eighth, sorry, the first") means the corrected value.

**Invented deadlines [inf; reported as a common notes-tool failure].** Never add a date for "soon", "ASAP" or no date at all. Write `none stated`.

## Questions

**Answered later [inf].** A question parked early ("good question, let me come back to that") and answered thirty minutes later is not open. Grep the topic before listing it.

**Vague non-answers [inf].** "Good question, I think there's something in the contract about that" without an owner or a date is still open.

## Content discipline

**Record what was done, not what was said [ICSA; Robert's Rules].** No narrative of the discussion. Enough context that someone absent understands each decision.

**Non-items [inf].** Jokes (an obviously unserious promise), hypotheticals ("if we ever expand overseas we'd need..."), thinking out loud ("ignore me"), "not today". Leave them out.

**Hallucination and omission [WW].** The two error types an LLM checker finds hardest are hallucination (detected about 72% of the time by GPT-4 in the What's Wrong study) and partial omission; it also tends to over-flag omissions, expecting content-richer summaries. So the verifier pass checks every row against cited lines, and the sweep questions look for omissions, but nothing is added without a transcript line behind it.

**Self-review repeats errors [CoVe].** Verification answers conditioned on the draft repeat the draft's hallucinations; factored, draft-blind answers do better. Hence the separate verifier in step 6.

**Over-correction [inf + WW].** Hedging clear items, padding Needs confirmation, or adding marginal items "for completeness" are defects too. The civil service guidance also warns against hedges like "probably" or "seemed to be" that dilute what was said.
