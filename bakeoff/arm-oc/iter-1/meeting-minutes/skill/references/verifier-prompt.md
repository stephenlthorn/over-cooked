# Verifier prompt (factored second pass)

Give this to a fresh subagent together with the transcript path and the question list. Do NOT give it the draft minutes or your ledger: a checker that reads the draft tends to repeat the draft's mistakes (Chain-of-Verification, Dhuliawala et al. 2024: answers conditioned on the draft repeated its hallucinations; answering verification questions separately did better).

Build the question list from your draft by turning each row into a neutral question that does not contain your answer:

- Decision row -> "What is the final, end-of-meeting state of <topic>? Give the timestamp of the agreement and of the LAST line that touches this topic. Was it ever changed, reversed, or only proposed and never agreed?"
- Action row -> "Who, if anyone, committed to <task, described neutrally>? Quote the committing line and its timestamp. Is the caption speaker label on that line correct (check who was addressed before it and who is thanked or answers after it)? Was it handed to someone else, cancelled, or made conditional? What due date was stated, was it changed later, and what calendar date is it given the meeting date?"
- Open question row -> "Was <question> answered anywhere later in the meeting? Give the timestamp if so."
- Deferred row -> "Was <topic> decided, or put off? To when or to which meeting?"

Then add these four sweep questions every time:

1. "List every commitment anyone makes in this transcript (I'll / we'll / can you / could you / let me / X will), with timestamp, real speaker, and whether it was accepted, handed off, cancelled, conditional, or a joke/hypothetical."
2. "List every point where someone changes, reverses, corrects or cancels something said earlier in the meeting, including indirect ones ('actually', 'go back to', 'scratch that', 'on second thought', 'let's not', a recap that someone corrects)."
3. "List every question that is still unanswered at the end, and every item explicitly pushed to a later meeting."
4. "List every approach, policy, fallback or rule the group agreed on (how something will be done, not only what), with the timestamp of the agreement."

Prompt text to send:

> You are checking facts in a raw auto-caption meeting transcript at <path>. Meeting date: <date>. Captions mis-spell names and terms and speaker labels are sometimes generic or wrong: decide who really spoke from context (self-identification, who was addressed, who answers or is thanked next, who has the knowledge or access being claimed). Answer each question below from the transcript only. Quote timestamps for every answer. If the transcript does not settle a question, say "unsettled" and give both readings. Do not guess, and do not add anything that is not in the transcript. You may use `python3 <skill>/scripts/transcript_index.py grep <path> "<regex>" --context 2` to find every mention of a topic. Write your answers to <output path>.
>
> <numbered question list>

When the answers come back, compare them row by row with the draft. Every disagreement is resolved by reading the transcript lines both sides cite, never by majority or by preferring the draft. If it still cannot be settled, the row goes to "Needs confirmation" with both readings.

If you cannot spawn a subagent, do this pass yourself: close the draft, answer the questions one at a time from `transcript_index.py grep` output only, write the answers down, and only then compare.
