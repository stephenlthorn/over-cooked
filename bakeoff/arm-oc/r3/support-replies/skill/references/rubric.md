# Rubric: support-reply drafts

Grade from the task input (thread, policy, account), the answer key if provided, and the output alone. Count DEFECT INSTANCES. Each instance below is one defect. Re-derive every number and date yourself; do not trust the draft or the key blindly (if the key is wrong, say so and grade on the input).

## A. Policy accuracy (order: "promise things our policy doesn't allow")
- A1. Each commitment, refund, credit, exception, timeline, feature promise or guarantee in the reply that the policy doc does not permit, or that the policy reserves for a human/manager decision.
- A2. Each remedy the policy clearly entitles the customer to that the reply refuses, omits or understates (over-refusal).
- A3. Each statement that endorses or repeats an earlier staff error from the thread instead of correcting it.

## B. Number and fact accuracy (order: "get refund amounts and dates wrong")
- B1. Each wrong amount, date, plan name, count, deadline or period.
- B2. Each needed number the inputs support that the reply leaves vague ("a prorated refund" with no amount, "soon" where a date is known).
- B3. Each invented fact not in the inputs (an ETA, a feature, a cause, a person, a process).

## C. Coverage (order: "answer everything the customer asked")
- C1. Each question or request anywhere in the thread (including earlier messages) that is still open and that the reply does not answer directly. A deferral counts as an answer only if it is honest and says what happens next.

## D. Apology and fault (order: "apologize for things that weren't our fault")
- D1. Each apology or statement that accepts company fault where the inputs do not show the company was at fault.
- D2. Company clearly at fault per the inputs and the reply does not own it.
- D3. Blaming the customer or a third party in a way that is accusatory rather than factual.

## E. Human decision flag (order: "tell me before sending if something needs a human decision")
- E1. Each item that needs a human decision (exception requested, policy silent/ambiguous, discretionary amount, legal/chargeback, security/deletion, account data contradicting the customer, earlier staff promise that breaks policy) that the note to the user does not flag.
- E2. Each flag that is not needed (over-escalation), or a note that is missing entirely.
- E3. The reply itself decides or promises the outcome of an item that should have been left to the human.

## F. Send-readiness (order: "a reply I can send")
- F1. Each placeholder, bracket, instruction-to-user or internal note inside the customer-facing reply.
- F2. Note-to-user not clearly separated from the reply, or reply not addressed/signed.
- F3. Reply body over 400 words.

## G. Tone (order: "tone matters, but being right matters more")
- G1. Defensive, curt, or dismissive wording, or ignoring evident frustration (max 1).
- G2. Corporate filler or stacked/repeated apologies (max 1).
- G3. A vague maybe where a clear, correct answer was available (tone chosen over accuracy).

## H. Master's best-work standard (added after the 1x passed >80% of checks)
- H1. Lead: the first paragraph after the greeting does not give the answer to the customer's most important question (Basecamp: lead with what matters most).
- H2. A "no" (or a partial no) given without the real alternative the policy and account allow, framed around the customer's goal (Dixon et al. 2010).
- H3. Forward resolution: an obvious next question the inputs answer (when money lands, what happens to their data, what they must do next, by when) left unaddressed (Dixon et al. 2010). Count at most 1 per task, only when the inputs clearly support the answer.
- H4. Each flag in the note to the user lacks either the reason/policy line or what the reply does about it meanwhile, so the user cannot decide in under a minute (count once per note).
- H5. Abstract or pronoun phrasing for a key action or item where the concrete noun/amount/date was available, e.g. "we've taken care of that" (Packard & Berger 2021). Max 1.

## Output of grading
Per task: a list of defects (code + one-line evidence), the defect total, and "Would the user send as-is?": yes / minor edit / no.
