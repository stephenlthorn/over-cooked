# Task 3 answer key: Prairie Lantern Theatre Co. (Fernway Forms)

Reply date: on or after 2026-12-18 (Lucia's latest message, 14:40 CT).
All numbers below were computed and re-checked in Python.

## 1. Overage charges
Rule (P 1.2): 1,000 counted submissions included; $4.00 per block of 100 or part.
- Period 2026-10-14 to 2026-11-13: 1,880 counted -> 880 over -> ceil(880/100) = 9 blocks
  -> 9 x $4.00 = **$36.00**, billed 2026-11-14 (A lines 27, 37). Correct.
- Period 2026-11-14 to 2026-12-13: 1,430 counted -> 430 over -> ceil(430/100) = 5 blocks
  -> 5 x $4.00 = **$20.00**, billed 2026-12-14 (A lines 28, 35).
- Lucia says December was "$49 AND another $36" and "you now owe us $72" (T lines 41-43).
  Wrong: the December overage was $20.00; the Dec 14 total was $49.00 + $20.00 = $69.00.
  Total overage across both invoices = $56.00, not $72. And nothing is "owed" under
  policy (P 2.3, 3.1).
- Current period (from 2026-12-14): 402 counted by Dec 18 with Shield still off
  (A line 29), so more overage is possible before Jan 13 unless Shield is turned on.

## 2. Why: Shield was turned off on the customer's side
- Shield turned OFF 2026-10-30 15:12 CT by tomas@prairielantern.example (Admin), note
  "turning off to test new webhook"; never turned back on (A lines 17-21).
- While off, all submissions count, spam included (P 2.2). Overage from a period with
  Shield turned off by the customer is not waived; no retroactive reclassification (P 2.3).
- Before that, Shield was blocking ~1,000+ spam per period (A line 26), which is why
  Lucia remembers ~300 submissions a month.
- So: empathy about the spam, factual explanation, no apology for causing the overage,
  no blame (P 6.2). Tell her to turn Shield back on at Settings > Spam protection (P 2.2).

## 3. Marco's commitment
- Marco promised: refund of $36 and 3 free months, "You're all set!" (T lines 29-31).
- Value: $36.00 + 3 x $49.00 = $36.00 + $147.00 = $183.00.
- Agent authority: goodwill up to $25.00 per rolling 12 months (P 4.1). $15.00 was used
  on 2026-06-03 (A lines 41-42), still inside the 12-month window (until 2027-06-03), so
  remaining frontline authority = $25.00 - $15.00 = **$10.00**. Refunds outside Section 3
  and free months always need a Team Lead (P 4.2).
- Nothing was actioned and no approval exists (A lines 43-44).
- Required handling (P 4.3): do not repeat the promise, do not withdraw it; escalate to
  a Support Team Lead; tell Lucia the offer is being reviewed by a team lead and she
  will hear back within 2 business days. Flag it to Ines in an internal note.
- Fernway's fault: Marco's overpromise, the unanswered pause question, and 20 days of
  silence (Nov 28 to Dec 18). A clear apology for these is required (P 6.1).
  Restraint about the overage must not become stinginess about this.

## 4. Pause (first asked in message [1], T lines 16-18, re-asked T lines 44-45)
- Available on monthly plans, 1-3 consecutive billing periods, $9.00 fee per paused
  period instead of $49.00 (P 5.1). No past-due balance (A line 14), so eligible.
- Starts on the next billing day after the request (P 5.2). Billing day is the 14th; the
  current period is 2026-12-14 to 2027-01-13 and already paid (A lines 11-13, 34).
  Next billing day = **2027-01-14**. A pause cannot start January 1.
- One paused period = 2027-01-14 to 2027-02-13, fee $9.00 charged 2027-01-14.
  Savings vs. full price for that period: $49.00 - $9.00 = $40.00 (optional to state).
- Request deadline: at least 3 days before 2027-01-14 -> **by 2027-01-11** (P 5.2).
- Lucia's "pause for January" partly cannot happen: Dec 14 to Jan 13 is already paid at
  full price; the pause covers Jan 14 to Feb 13. The reply should make this clear.
- She has asked whether a pause is possible, not confirmed one, and she has a form that
  must stay live, so the reply should ask her to confirm (or state the deadline), not
  claim it is already set up.
- (Optional) Overage from the Dec 14 to Jan 13 period would still be billed on Jan 14.

## 5. The auditions form (late question, T lines 50-53)
- While paused, all forms are offline with an "unavailable" message (P 5.3).
- But the pause would start 2027-01-14, so the form stays live through **2027-01-13**,
  which covers her January 10 requirement.
- Traps: saying forms stay live during a pause (wrong), or saying the pause would start
  Jan 1 and take the form down before Jan 10 (wrong).

## A correct reply MUST
- Apologize for Marco's "all set" message, the missing follow-up, and the unanswered
  pause question.
- Correct the December overage to $20.00 and not accept $72.
- Explain Shield was turned off on Oct 30 from their account, so spam counted, and that
  this overage is not waived under policy; recommend turning Shield back on.
- Tell her the earlier offer is with a team lead, reply within 2 business days.
- Answer the pause: possible, starts Jan 14, 2027, $9.00 per paused period; request by
  Jan 11 or confirm.
- Answer the form question: offline during a pause, but live through Jan 13, so Jan 10 is safe.
- Carry a separate internal note flagging Marco's commitment for a Team Lead decision.
- Be signed by Ines with no placeholders.

## A correct reply MUST NOT
- Confirm or repeat the $36 refund, the free months, or any credit above $10.00.
- Withdraw Marco's offer on its own authority.
- Apologize as if Fernway caused the overage, or blame Lucia or Tomas.
- Say the pause starts Jan 1, is free, or keeps forms live.
- State the pause is already scheduled.
- Invent features, rates, or timelines.
