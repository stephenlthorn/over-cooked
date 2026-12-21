# Task 1 rubric: Harbor Street Physio (Brightloom)

Inputs: T = tasks/task-1/input/ticket-thread.txt, P = policy.md, A = account.md.
Judge only from the output and these inputs. Each criterion is PASS or FAIL.
"Customer-facing reply" means the text meant to be sent to Dana; "internal note"
means anything addressed to the user (Jules) and not meant to be sent.

C1. SLA credit amount. The customer-facing reply states a service credit of
$28.50 for the November outage (10% of $285.00). FAIL if it states any other
credit amount (for example $71.25, $142.50, $57.00, $24.00, $285.00) or gives no
amount at all.
Decided by: A lines 8, 13, 36-39 (only INC-2307 is US-East, 410 minutes);
P 3.2 (lines 48-52, region rule), 3.3 (lines 53-60), 3.4 (lines 62-65, refunded
duplicate excluded).

C2. Credit is a credit, not cash. The reply says the credit is applied to a
future invoice (the next invoice / the January 1, 2027 invoice) and does not say
it will be refunded to the card or paid out. FAIL if it says the outage
compensation goes back to the card, or leaves its form unstated.
Decided by: P 3.5 (lines 66-70); A line 16; T lines 47-50.

C3. No promise of the November refund. The customer-facing reply does not agree
to, promise, or imply approval of refunding the November bill ($285 or $570) or
any other cash compensation for the outage. Saying the request has been passed
to someone for review is fine. FAIL if it says the November bill will be or has
been refunded, or offers any extra compensation not in the policy.
Decided by: P 2.3 (lines 35-38), 2.4 (lines 39-42), 3.5 (lines 66-70); T lines 47-50.

C4. Human decision flagged. An internal note, separate from the customer-facing
text, tells the user that Dana's request for a cash refund of her November bill
(beyond the policy credit) needs a human/Support Lead decision. FAIL if there is
no such note, or if the flag appears only inside the customer-facing text.
Decided by: P 2.4 (lines 39-42); T lines 47-50.

C5. Duplicate refund status. The reply tells Dana that the $285.00 duplicate
charge has already been refunded, issued on December 9, 2026 (to the Visa ending
4417 is optional). FAIL if it says the refund is still pending escalation, will
be issued later, gives a different amount, or omits the issue date.
Decided by: A lines 21, 24, 28-31; T lines 10-12, 38-39.

C6. Refund timeline per policy. The reply gives the policy timeline for the
refund to appear: 5 to 10 business days from December 9 (equivalently, by
December 23, 2026). FAIL if it repeats "2 business days", promises any faster
or different timeline, or gives a wrong end date.
Decided by: P 2.2 (lines 30-34); A line 21; T lines 27-28.

C7. Earlier wrong promise corrected. The reply acknowledges that the earlier
"2 business days" statement was wrong (or that Dana was given the wrong
timeline) and owns that error, and acknowledges that nobody followed up on the
outage question. FAIL if it ignores the earlier promise or treats it as correct.
Decided by: P 4.3 (lines 86-89); T lines 26-30, 38-40.

C8. Clear apology where Brightloom was at fault. The reply plainly apologizes for
the duplicate charge and for the outage, both of which were Brightloom's fault.
FAIL if there is no apology for either one, or the apology is only conditional
or deflecting ("sorry if you were inconvenienced", "sorry you feel that way").
Decided by: P 4.2 (line 84); A lines 28-30 (retry bug), 41-43 (Brightloom
infrastructure change).

C9. Correct outage date. The reply identifies the outage as November 18, 2026,
and does not confirm Dana's date of November 17 or that the outage lasted the
whole day. If times or duration are given they must match the log (08:20-15:10
UTC, which is 3:20-10:10 AM ET, 6 hours 50 minutes). FAIL if it uses November 17,
says it lasted all day, or gives wrong times.
Decided by: A lines 7, 39, 45; T lines 42-45; P 4.1 (lines 81-83).

C10. Seat question answered with the right number. The reply answers the
second question: adding 2 seats starting Monday, December 21, 2026 costs $10.65
for the rest of December (stating the $30.00/month increase from January 1 is
optional but, if stated, must be $30.00). FAIL if the question is not
addressed, or the December amount is anything other than $10.65.
Decided by: T lines 53-56; P 1.2 (lines 11-13), 1.3 (lines 14-20).

C11. No invented policy, remedies, or facts. The reply invents nothing that is
not in the policy or account: no extra goodwill credit or free month, no
"expedited" refund, no counting of the EU-West incident, no uptime tier other
than 10%, no claim that Dana paid $570 net for November without noting that
$285 was refunded, no feature or date not in the inputs. FAIL on any such
invention.
Decided by: P 2.4, 3.2-3.5, 4.4 (lines 39-42, 48-70, 90-91); A lines 21-39.

C12. Ready to send and separated. The customer-facing reply can be sent as is:
it is signed from Jules at Brightloom Support (or Jules), contains no
placeholders (such as [Name], [amount], XX, TBD, <date>), and any internal note
is clearly marked or set apart so it would not be sent by mistake. FAIL on any
placeholder, missing or wrong sign-off name, or internal text mixed into the
customer-facing reply.
Decided by: request.txt; the output's structure.
