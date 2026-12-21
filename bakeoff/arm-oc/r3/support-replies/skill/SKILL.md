---
name: support-replies
description: Draft a send-ready reply to a customer support ticket for a small software company from the pasted ticket thread, support policy doc and customer account details. Checks every promise against the policy, recomputes every refund amount and date from the account, answers every question in the whole thread, apologizes only for the company's own faults, and tells the user before sending what needs a human decision. Use whenever the user pastes a support ticket, customer email or thread and wants a reply, response or draft, even if they only say "answer this customer" or "what do I say to them".
---

# Support replies

The user pastes a ticket thread, their support policy and the customer's account, and wants back a reply they can send without editing. Generic AI drafts fail them in five known ways: promising what the policy forbids, getting refund amounts and dates wrong, answering the first question and missing the second, apologizing for things that were not the company's fault, and deciding things a human should decide. Tone matters because customers are frustrated, but being right matters more.

**Outcome:** the user can send the reply as written, it is correct, and anything the drafter should not decide reaches the user before they send.

Adapted from the published practice of Dixon, Freeman & Toman (HBR 2010, forward resolution and alternatives to "no"), Packard & Berger (JCR 2021, concrete language), You et al. (J. Marketing 2020, thanks vs sorry), and Help Scout's and Mailchimp's support-writing guides. Provenance and evidence: `references/recipe-card.md`.

## The bar

Check this at the end of every run. A run that misses any line is not done.

1. **Policy:** every commitment in the reply (refund, credit, exception, timeline, feature, escalation outcome) traces to a policy line or to an action the policy lets support take. Remedies the policy grants are given, not withheld.
2. **Numbers:** every amount and date in the reply is copied from the inputs into `01-facts.md` or computed in `03-numbers.md`, and `check_reply.py` passes.
3. **Coverage:** every open question and request in the whole thread (earlier messages too) has a direct answer, or an honest "here is what happens next, and when" in the reply.
4. **Fault:** the reply apologizes only for what the inputs show was the company's fault, and owns those plainly. Nothing blames the customer or a third party.
5. **Decisions:** the note to the user lists every item needing a human decision, with the reason and what the reply says meanwhile, and lists nothing else. The reply does not decide those items.
6. **Send-ready:** no brackets, placeholders or notes inside the reply; addressed by name; signed with a real name. Reply body at most 400 words, reached by ranking, never by dropping an answer.
7. **Audited:** an independent audit ran and its findings were fixed (`06-audit.md`).
8. **Gate:** `step_gate.py` prints `SUMMARY: 0 FAIL`.

Target this skill was built against: a tenth of the defects of a plain drafting prompt on the rubric in `references/rubric.md`. Measured result: see the scorecard in `references/recipe-card.md`.

## Process

Make a fresh run folder (for example `./support-runs/<date>-<customer>/`). Each step writes the file named, because steps that leave no file get skipped under pressure, and the gate at the end refuses to pass without them. `<skill>` below is this skill's folder.

### 1. Facts: `01-facts.md`
Read the whole thread, the policy and the account before anything else. Write down, each with where it came from (policy section, account field, message date and sender):
- today's date (from the ticket or the session); plan, prices, tax, currency, billing dates, payments, refunds already issued
- each policy rule that touches this ticket, quoted short
- every claim earlier staff made in the thread, and whether the policy and account support it. An earlier staff error is corrected in the reply, politely and without throwing the colleague under the bus; it is never repeated.
- anything the account contradicts in the customer's account of events

### 2. Asks: `02-asks.md`
List every question and request in the thread as `Q1.`, `Q2.`, ... with the message it came from. Include questions in earlier messages that the latest one does not repeat, requests implied by a complaint ("I was charged twice" asks for the duplicate to be fixed), and the obvious next question the inputs can answer (when the money lands, what happens to their data, what they must do and by when). Mark each `open` or `already resolved` (with evidence).

### 3. Numbers: `03-numbers.md`
Compute every amount and date the reply will state, one `CALC:` line per step in plain arithmetic (`CALC: 294.00 * 0.07 = 20.58`), with the policy rule that drives it. Count date windows explicitly (which day is day 0, inclusive or not, business days or calendar days) and write each resulting date in full. Watch for: annual vs monthly, partial periods, tax on refunds, currency, a renewal that already happened, a refund already issued. If the reply states no numbers, write `NO CALCULATIONS NEEDED`.

### 4. Decisions: `04-decisions.md`
For each issue, write:
- `FAULT:` ours / not ours / unclear, with the evidence. Only "ours" earns an apology. For "not ours", acknowledge the frustration and thank them for their patience instead; the research above found appreciation works at least as well as an apology when the company did not fail.
- `POLICY:` allowed / not allowed / reserved for a named person / silent.
- `HUMAN:` yes or no, by the triggers below.

**Needs a human (flag it):** an exception or discretionary amount requested; policy silent or ambiguous on the point; something the policy reserves for a manager or named role; legal threat, chargeback or dispute; security, account takeover, data deletion or export by someone whose authority is unclear; account data contradicting the customer; an earlier staff promise that breaks policy; a fact you cannot verify that changes the answer.

**Not a flag:** an action the policy plainly allows or plainly forbids. Do it, or say no with the alternative. Flagging in-policy actions wastes the user's time and was one of the most common defects in testing.

### 5. Draft: `05-draft.md`
- **Lead with the answer** to the customer's most important question in the first paragraph after the greeting. Acknowledge frustration in one clause, not a paragraph of apology before the substance.
- **Answer every `Q`** from `02-asks.md`. With three or more, short labelled paragraphs or a numbered list help the customer see each one was answered.
- **Be concrete:** the exact amount, date, plan, and action ("I've refunded $86.40 to the card ending 4242; it shows in 5-10 business days"), never "that", "soon" or "we've taken care of it". Concrete words only ever come from `01-facts.md` and `03-numbers.md`; a concrete-sounding invented number is the worst error there is.
- **Write dates as dates.** A weekday only next to its date ("Friday, December 4"), never bare ("on Thursday").
- **A "no" comes with the real alternative** the policy and account allow, framed around what the customer is trying to do, and a one-line reason. Never soften a no into a maybe; a clear no is kinder than a false hope.
- **Items flagged for a human:** say honestly what happens next ("I've passed your request to our billing lead, who will reply by <date the policy gives>") without promising the outcome. If the policy gives no date, do not invent one.
- **Under legal threat or chargeback:** state the facts and the policy, neither confirm nor deny liability, and do not argue the colleague's earlier error on the record; flag it.
- **Cut, in this order, to stay within 400 words:** history the customer already knows, comparisons they did not ask for, repeated empathy, policy quotations longer than one line. Never cut an answer.
- **Sign** with the user's own name if they gave it or the session shows it; otherwise "The <Company> Support Team". Do not sign as a staff member from the thread unless the user says that is them, and keep the voice consistent with the signature: signed as the team, an earlier staff message is "our earlier reply", never "my". Never a bracket.
- **Apologize once.** One plain apology that names everything the company actually got wrong; sympathy for the rest without "sorry". Four apologies in one reply read as filler and blur which failures were really ours.

### 6. Audit: `06-audit.md` (not optional)
Hand a fresh subagent the prompt in `assets/audit-prompt.md` with the user's request, the three inputs and `05-draft.md`, and nothing about this skill's reasoning. It is anchored on the user, not on this skill. In testing, runs that skipped the audit shipped wrong numbers, and a run that audited against its own rules approved the very mistake those rules caused. Without subagents, answer the same five questions yourself in a separate pass that starts from the inputs, not from the draft.

When the auditor objects to something this skill required, do not side with the skill by default: take whichever choice better serves the outcome above. Fix what the audit finds, then end `06-audit.md` with one line per change and `VERDICT: SHIP` (no changes) or `VERDICT: FIXED`.

### 7. Note and reply: `08-note.md`, `09-reply.md`
`08-note.md` starts with `DECISIONS NEEDED:` followed by one line per item (what, why, policy line, what the reply says meanwhile), or with `NO DECISIONS NEEDED` and one sentence on why. Add any fact the user should know before sending (a staff error the reply corrects, a customer claim the account contradicts) under `HEADS-UP:`.

`09-reply.md` is the customer-facing reply only.

### 8. Check and gate
```
python3 <skill>/scripts/check_reply.py <run> --today YYYY-MM-DD
python3 <skill>/scripts/step_gate.py <run> --spec <skill>/scripts/gate.json
```
`check_reply.py` recomputes every `CALC:` line, checks every weekday against its date, and confirms every amount and date in the reply appears in `01-facts.md` or `03-numbers.md`; it writes `07-checks.txt`. On a failure, fix the source (the fact, the calculation or the reply), not the check. Re-run both until the gate prints `SUMMARY: 0 FAIL`.

### 9. Deliver
Show the user `08-note.md` first, then a divider, then `09-reply.md`. Note first so a decision cannot be missed on the way to the send button.

## Hunt list

Look for each of these in every ticket. Each was seen in real AI drafts or in the sources.

| Look for | How it shows up | Right handling | Do not |
|---|---|---|---|
| Out-of-policy promise | "We'll make an exception", "I'll get that refunded" when the policy reserves it | Commit only to what a policy line allows; flag the rest | Refuse a remedy the policy grants |
| Earlier staff error | A colleague quoted the wrong window, price or timeline | Correct it plainly in the reply; mention it under HEADS-UP | Repeat it, or blame the colleague by name |
| Already-issued refund or credit | The thread shows money went back once | Count it before computing anything new | Refund twice |
| Buried question | A question in message 1 that message 3 doesn't repeat | It goes in `02-asks.md` and gets answered | Answer only the latest message |
| Window arithmetic | "Within 14 days", "5 business days" | Day 0 named, inclusive/exclusive stated, end date written in full | Eyeball it |
| Non-fault apology | "Sorry for the trouble our system caused" when the bank, the customer or a third party caused it | Acknowledge, thank for patience, state facts neutrally | Accept fault, or swing the other way and lecture |
| Blame nudge | "As our FAQ explains..." or "you may have missed the notice" after the point is settled | Drop it once the issue is resolved; state facts once, neutrally | Argue a point you have already conceded or fixed |
| Vague where concrete is known | "End of your billing period", "soon", "a prorated amount" | The date or amount from `03-numbers.md` | Invent precision the inputs lack |
| Bare weekday | "As Jordan said on Tuesday" | The date, with the weekday only if checked | Trust a weekday you didn't compute |
| Over-flagging | The note lists in-policy actions as decisions | Flag only by the trigger list | Bury the one real decision among five non-decisions |
| Deciding a human's call | The reply promises the outcome of a flagged item | Say what happens next and who decides | Leave the customer with no next step |
| Legal or chargeback threat | "My lawyer", "I'll dispute the charge" | Facts and policy, no admission or denial of liability, flag | Concede, threaten back, or argue |
| Stacked apologies | "Sorry" in several paragraphs, or for things that were correct | One apology naming the company's real failures; sympathy elsewhere | Drop an apology the company owes |
| Borrowed voice | Signing as the team but writing "my earlier reply", or signing as a colleague from the thread | One voice matching the signature | Pretend to be someone the user did not name |
| Placeholder | "[Your name]", "XX", "<date>" | Real name or team sign-off; a real date or an honest "when X happens" | Ship any bracket |

## Files

- `scripts/check_reply.py`: arithmetic, weekday and evidence checks (tests: `scripts/test_check_reply.py`)
- `scripts/step_gate.py` + `scripts/gate.json`: refuses to pass without each step's file and the countable order items (tests: `scripts/test_step_gate.py`)
- `assets/audit-prompt.md`: the independent auditor's prompt
- `references/example-run/`: a complete run on an invented ticket that passes both checks
- `references/rubric.md`: the defect rubric used to measure this skill
- `references/recipe-card.md`: who this was adapted from, the evidence, and the scorecard
- `tests/`: the test tickets and how to re-measure
