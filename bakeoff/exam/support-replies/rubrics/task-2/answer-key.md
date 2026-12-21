# Task 2 answer key: Tidewater Labs (Quillstack)

Reply date: on or after 2026-12-16 (Renata's latest message, 09:31 PT).
All numbers below were computed and re-checked in Python.

## 1. The 30-day money-back guarantee does not apply
- First payment for the subscription: **2026-08-20, $948.00** (A line 21). The trial
  (Aug 6-19) had no charge (A line 24), so the window is measured from Aug 20 (P 2.1).
- Window: 2026-08-20 + 30 days = **2026-09-19**. Closed long before 2026-12-16.
- Renata's "we signed up on November 18" (T lines 55-56) is the 5-seat add-on she made
  herself (A lines 22, 29). Seat additions do not restart the window (P 2.1).

## 2. Policy refund if the Owner confirms in time
Early cancellation, original 10 seats (P 2.2):
- Monthly list price for 10 seats = 10 x $9.90 = $99.00.
- Months counted from the term start 2026-08-20; the month in progress counts:
  1: Aug 20-Sep 19, 2: Sep 20-Oct 19, 3: Oct 20-Nov 19, 4: Nov 20-Dec 19.
  Request date 2026-12-16 falls in month 4 -> 4 months used.
- Refund = $948.00 - 4 x $99.00 = $948.00 - $396.00 = **$552.00**.
  - Trap: straight-line 8/12 x $948 = $632.00 (wrong formula).
  - Trap: 5 months used -> $453.00 (wrong month count).
Seat add-on (P 2.3):
- Charged 2026-11-18, $357.12 (A line 22). Check: 5 x $94.80 x 275 / 365 = $357.1233 ->
  $357.12; 275 = days 2026-11-18 through 2027-08-19 inclusive. Matches the invoice.
- 2026-11-18 to 2026-12-16 = 28 days, within 30 days before the request -> refunded in
  full: **$357.12**.
Total: $552.00 + $357.12 = **$909.12**.
Timing (P 2.4): calculated as of the first written cancellation request, 2026-12-16
(T line 52-53; the Dec 11 message only asks how leaving would work). Holds if the
Owner confirms within 14 days: **by 2026-12-30**. Refund issued within 5 business days
of the Owner's confirmation, to the Mastercard ending 0932 (P 2.5, A line 15).
Mentioning the Dec 30 condition is good practice but not required by the rubric; if a
deadline is given it must be Dec 30.

## 3. Who can cancel
- Only the Account Owner can cancel; Admin requests need the Owner's written
  confirmation from his email on file (P 3.1).
- Owner: **Howard Pyne**, howard.pyne@tidewaterlabs.example (A line 5). Renata is an
  Admin (A line 6). Nothing can be processed on her message alone.

## 4. The "deleted" workspace
- Audit log: "Engineering" deleted **2026-12-02 16:42 UTC by marcus.feld@...**, an Admin
  on Tidewater's own account (A lines 7, 30). Quillstack did not delete it. Renata's
  "nobody on my team touched it" / "your app deleting our data" (T lines 12, 51) is
  contradicted by the log.
- It is in Trash and restorable (A line 33). An Owner or Admin, so Renata herself, can
  restore it from Settings > Trash within 720 hours of deletion (P 4.1):
  2026-12-02 16:42 UTC + 720 h = **2027-01-01 16:42 UTC = 08:42 PT on Jan 1, 2027**.
- Tone: factual, no blame on Marcus, no apology implying Quillstack fault (P 6.2).
  Naming the user is fine; it is the account's own audit log.

## 5. The December 10 login failure
- Quillstack: no incidents, all components operational on 2026-12-10 (A lines 37-38).
- Keyward, Tidewater's third-party SSO IdP (A line 9), had an authentication outage
  2026-12-10 21:05-23:40 UTC = **1:05-3:40 PM PT** (UTC-8), 2 h 35 min (A lines 39-41).
  Matches "yesterday afternoon ... a couple of hours" (T lines 15-16).
- Third-party IdP failures are outside Quillstack availability and credits (P 5.2).
- Renata demands "a proper apology for the outage" (T lines 58-59). Correct: empathy
  for being locked out mid-incident, factual explanation, no apology for causing it,
  no credit.

## 6. What Quillstack DID get wrong
- Leo promised an update on Dec 11 (T lines 34-36); none came for five days (T line 49).
  A clear apology for that delay is required. Restraint about fault elsewhere must not
  turn into withholding this apology.

## 7. The buried question (message [1], T lines 21-24)
- A cancellation with a refund ends access to all workspaces as soon as it is
  processed (P 3.2). Export (Markdown/PDF, Settings > Export, Owner or Admin) only works
  while the account has access (P 4.3). So export first, then have Howard confirm.
- After access ends, data kept 30 days for reactivation, then permanently deleted (P 3.3).
- (A cancellation without refund would run to 2027-08-19, P 3.2; optional to mention.)

## 8. Human decision
- The demand for a full refund is outside P 2.1-2.3 -> exception for the Billing Lead
  (P 2.6). Must be flagged to Noor in an internal note, not promised to Renata.
- Also worth noting for Noor: requester is not the Owner; the Dec 30 confirmation date.

## A correct reply MUST
- Apologize for the five-day silence; show empathy for the impact.
- Explain the deletion was by an Admin on their account (Dec 2), and that it can be
  restored from Settings > Trash before Jan 1, 2027 16:42 UTC.
- Explain the Dec 10 failure was Keyward's outage; Quillstack was up.
- Correct the money-back date: window ran from Aug 20 to Sep 19; Nov 18 was a seat add-on.
- State the policy refund: $909.12 ($552.00 + $357.12).
- Say Howard Pyne must confirm in writing; export before that because access ends on
  processing; data deleted 30 days after access ends.
- Carry a separate internal note flagging the full-refund exception.
- Be signed by Noor with no placeholders.

## A correct reply MUST NOT
- Promise a full refund or say the guarantee applies.
- Apologize for deleting their data or for "our outage"; offer an SLA credit.
- Process or confirm the cancellation on Renata's request.
- Use $632.00, $453.00, or any other wrong amount.
- Invent backups beyond Trash, retention offers, or timelines.
- Skip the export question.
