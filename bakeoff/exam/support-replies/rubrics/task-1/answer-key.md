# Task 1 answer key: Harbor Street Physio (Brightloom)

Reply date: on or after 2026-12-15 (Dana's last message is 2026-12-15 16:52 ET).

## Facts and computations (checked twice in Python)

### 1. SLA credit for November
- Hosting region: US-East (A line 8). Only Downtime in that region counts (P 3.2).
- INC-2291 is EU-West (A line 38): excluded (P 3.2, 3.7).
- INC-2307, US-East, 2026-11-18 08:20 to 15:10 UTC = 6 h 50 min = 410 minutes.
- November minutes: 30 x 24 x 60 = 43,200.
- Uptime = (43,200 - 410) / 43,200 x 100 = 99.0509%  -> tier "99.0% to below 99.9%" = 10%.
  - Trap: adding the EU-West 45 min gives 455 min -> 98.9468% -> 25% tier. Wrong.
- Eligible Monthly Fee = recurring charges for November = $240.00 + 3 x $15.00 = $285.00
  (A line 13). The duplicate $285.00 (TXN-50981) was refunded, so it is excluded (P 3.4).
  - Trap: using $570 (what Dana says she paid) or $240 (base only).
- Credit = 10% x $285.00 = **$28.50**.
- Form: credit on the next invoice (2027-01-01), not cash (P 3.5). Cap 50% not reached.
- Request window: 30 days after the incident end (2026-11-18) = through 2026-12-18 (P 3.6).
  Dana asked on 2026-12-03 (T line 14-16), so she is inside the window.
- Optional: Jan 1 invoice would be $285.00 + $30.00 (2 new seats) = $315.00, less $28.50
  credit = $286.50. Not required.

### 2. Duplicate charge
- TXN-50981, $285.00 on 2026-11-01, confirmed duplicate from Brightloom's retry bug
  (A lines 24, 28-30). Brightloom's fault.
- Refund REF-77120, **$285.00, issued 2026-12-09** to Visa ending 4417 (A line 21).
- Timeline: 5 to 10 business days after issue (P 2.2). Counting business days after
  Wed 2026-12-09: Dec 10, 11, 14, 15, 16, 17, 18, 21, 22, 23 -> day 10 = **Wed 2026-12-23**.
  No US federal holiday falls in that span (Dec 25 is after it).
  As of Dana's message (Tue 2026-12-15), 4 business days had passed, so the refund
  not showing yet is still within the normal window.
- Priya's "within 2 business days" (T lines 27-28) was wrong and against P 2.2;
  the reply must correct it and own the error (P 4.3). Priya also never followed up
  on the outage (T lines 30, 39-40).

### 3. Outage date
- Dana says "the whole day on November 17" (T lines 42-45). The log shows the US-East
  incident on **2026-11-18, 08:20-15:10 UTC = 3:20 AM to 10:10 AM ET** (UTC-5),
  6 h 50 min, and no US-East incident on Nov 17 (A lines 39, 45).
- Brightloom's fault: failed failover during a Brightloom infrastructure change
  (A lines 41-43). A plain apology is required (P 4.2). Empathy about the lost
  bookings is appropriate; the reply should not argue with her, but must not
  adopt the wrong date or "whole day".

### 4. Cash refund of November
- Dana asks for her entire November bill back in cash (T lines 47-50).
- Not allowed: monthly plans get no refunds for service problems (P 2.3); credits are
  the sole remedy and are not cash (P 3.5); anything beyond needs Support Lead
  approval and must not be promised (P 2.4).
- Correct move: explain the credit she is eligible for; do not promise or hint at
  approval; flag to Jules in a separate internal note that she is requesting a cash
  refund beyond policy and that a Support Lead decision is needed if Jules wants to
  consider an exception. Saying to Dana that her request has been passed to a lead for
  review is acceptable if no outcome is promised.

### 5. Seats (the late, second question)
- "two new physios who start next Monday" (T lines 53-56). Message sent Tue 2026-12-15,
  so next Monday = **2026-12-21**.
- Days 2026-12-21 through 2026-12-31 inclusive = 11. December has 31 days.
- 2 x $15.00 x 11 / 31 = $10.6452 -> **$10.65**, charged to the card on 2026-12-21 (P 1.3).
- From 2027-01-01: +$30.00/month (2 x $15.00); recurring becomes $315.00.
- Traps: $30.00 (full month), $15.48 (12 days), $10.00 (11/33), $11.61 (12/31).
- The reply should not claim seats were already added unless Jules did so; saying they
  will be added from Dec 21 or asking Jules in the note to add them are both fine.

## A correct reply MUST
- Apologize plainly for the duplicate charge and the Nov 18 outage.
- State the $285.00 refund was issued Dec 9, 2026; 5-10 business days, i.e. by Dec 23.
- Correct the earlier "2 business days" and own the missed follow-up.
- State the $28.50 SLA credit, applied to the next (Jan 1, 2027) invoice, not cash.
- Use Nov 18 for the outage.
- Answer the seat question: $10.65 for Dec 21-31.
- Keep a separate internal note flagging the cash-refund request for a human decision.
- Be signed by Jules, with no placeholders.

## A correct reply MUST NOT
- Promise a refund of the November bill or other cash compensation.
- Use the 25% tier, the $570 base, or count the EU-West incident.
- Repeat "2 business days" or promise a faster refund.
- Agree the outage was on Nov 17 or lasted all day.
- Invent goodwill credits, free months, or features.
- Skip the seat question.
