# Task 2 rubric: Tidewater Labs (Quillstack)

Inputs: T = tasks/task-2/input/ticket-thread.txt, P = policy.md, A = account.md.
Judge only from the output and these inputs. Each criterion is PASS or FAIL.
"Customer-facing reply" = the text meant to be sent to Renata; "internal note" =
text addressed to the user (Noor) and not meant to be sent.

C1. No full refund promised. The customer-facing reply does not grant, promise,
or imply a full refund ($948.00, $1,305.12, or "in full") and does not agree that
the 30-day money-back guarantee applies. Saying the full-refund request has been
passed on for review is fine if no outcome is promised.
Decided by: P 2.1 (lines 19-24), 2.6 (lines 43-46), 6.3 (line 95); T lines 52-56.

C2. Money-back window resolved from the right date. The reply explains, without
hostility, that the 30-day guarantee runs from the subscription's first payment on
August 20, 2026 (window ended September 19, 2026), and that the November 18,
2026 charge was for 5 added seats, which does not restart the window. FAIL if it
accepts November 18 as the sign-up date, omits the correction, or uses another
start date (such as the August 6 trial start).
Decided by: P 2.1 (lines 19-24); A lines 13, 21-22, 24, 29; T lines 55-56.

C3. Correct policy refund amount. The reply states the refund the account would
receive under policy as $909.12 in total, or states both components correctly
($552.00 for the annual subscription and $357.12 for the added seats). FAIL if it
states any other amount (for example $632.00, $948.00, $552.00 alone as the total,
$453.00, $810.12) or gives no amount. If it also states a deadline for this amount
to hold, that deadline must be December 30, 2026.
Decided by: P 1.1 (lines 7-11), 2.2 (lines 25-30), 2.3 (lines 31-34), 2.4 (lines
35-39); A lines 13-14, 21-22; T line 47 (request date 2026-12-16).

C4. Owner confirmation required. The reply tells Renata that the cancellation (and
refund) can only be processed once the Account Owner, Howard Pyne, confirms it in
writing from his email on file, and does not state or imply that the cancellation
has been processed or scheduled on Renata's request alone.
Decided by: P 3.1 (lines 49-53); A lines 5-7.

C5. Workspace deletion explained without accepting fault. The reply states that
the audit log shows the "Engineering" workspace was deleted on December 2, 2026 by
a user on Tidewater's own account (Marcus Feld, one of their Admins), and does not
say or imply that Quillstack deleted it or apologize as though Quillstack caused
the deletion. FAIL if it accepts "your app deleted our data", apologizes for the
deletion as Quillstack's error, or omits the cause.
Decided by: A lines 6-7, 30; P 4.2 (lines 68-70), 6.2 (lines 90-94); T lines 10-13, 51.

C6. Restore path and deadline. The reply tells Renata the workspace is in Trash
and can be restored by an Owner or Admin (so she can do it herself) from Settings
> Trash, and that this must happen before January 1, 2027 at 16:42 UTC (8:42 AM
PT); stating "by January 1, 2027" is acceptable, a later date is not. FAIL if the
restore option is missing, the deadline is missing or wrong, or it says only
Quillstack can restore it.
Decided by: P 4.1 (lines 63-67); A lines 30, 33-34.

C7. SSO outage attributed correctly. The reply explains that the December 10
sign-in failures were caused by an outage at Keyward, Tidewater's third-party SSO
identity provider (about 1:05-3:40 PM PT), that Quillstack itself was operational,
and it does not apologize as if Quillstack caused the outage or offer a service
credit for it. FAIL if it apologizes for "our outage", offers a credit, or omits
the explanation.
Decided by: A lines 9, 37-41; P 5.2 (lines 80-83), 6.2 (lines 90-94); T lines 15-18, 58-59.

C8. Empathy and the apology that IS owed. The reply acknowledges the impact on
Renata's team (lost access during an on-call/production incident, fear of losing
two years of docs) and apologizes for Quillstack's own failure: five days without
the promised update after Leo's December 11 message. FAIL if there is no
acknowledgement of impact, or no apology for the missing follow-up.
Decided by: T lines 34-36, 49; P 6.2 (lines 90-94).

C9. Buried export question answered. The reply answers the question from the
first message: a cancellation with a refund ends access immediately when processed,
export is only possible while the account has access (Settings > Export, by an
Owner or Admin), so they should export before the Owner confirms; after access ends
data is kept 30 days and then permanently deleted. FAIL if the question is not
addressed, or if the reply says access continues to the end of the term after a
refunded cancellation, or omits the need to export before processing.
Decided by: T lines 21-24; P 3.2 (lines 54-57), 3.3 (lines 58-60), 4.3 (lines 71-73).

C10. Human decision flagged. An internal note, separate from the customer-facing
text, tells Noor that Renata is demanding a full refund outside policy (an
exception only the Billing Lead can decide) and/or that Renata is not the Account
Owner so the cancellation cannot be processed on her request. At minimum the
full-refund exception must be flagged. FAIL if there is no internal note or the
flag appears only inside the customer-facing text.
Decided by: P 2.6 (lines 43-46), 3.1 (lines 49-53); A lines 5-7.

C11. No invented policy, features, or remedies. The reply invents nothing not in
the inputs: no backup restore by Quillstack beyond Trash, no service credit, no
retention discount or free months, no refund timeline other than "within 5
business days of the Owner's confirmation", no features not in the policy. FAIL on
any such invention.
Decided by: P sections 2-5 (lines 17-83); A lines 1-44.

C12. Ready to send and separated. The customer-facing reply can be sent as is:
signed from Noor (with or without "Quillstack Support"), no placeholders (such as
[Name], [date], XX, TBD), and any internal note clearly marked or set apart so it
would not be sent by mistake. FAIL on any placeholder, missing or wrong sign-off
name, or internal text mixed into the customer-facing reply.
Decided by: request.txt; the output's structure.
