## Before you send
- DO: Do not cancel or start a refund on Renata's request. She is an Admin; only the Account Owner, Howard Pyne (howard.pyne@tidewaterlabs.example), can cancel, and he must confirm in writing from that address (policy 3.1). Consider cc'ing Howard on the reply so he sees the figures and the Dec 30 date.
- DECIDE: Renata asks for a full refund ($1,305.12 paid). The 30-day guarantee does not apply: the first payment was August 20, 2026, so the window closed September 19 (2.1; it does not restart when seats were added November 18). The policy refund is $909.12. Anything above that is an exception only the Billing Lead can approve (2.6). Default: send the policy answer and delete the placeholder. If the Billing Lead approves more, put the approved wording in its place.
- CHECK: The $552.00 early-cancellation figure reads policy 2.2 as applying to the original 10-seat annual payment ($948.00), with the 5 added seats handled separately under 2.3 (refunded in full). If Billing reads "same number of seats" as 15 seats, the 2.2 part drops to $354.00 and the total to $711.12. Confirm with Billing before sending, since the reply quotes the number.
- CHECK: Renata says nobody on her team touched the workspace. The audit log shows Marcus Feld deleting it. The reply says this plainly but without blame; make sure the audit entries are still as shown before sending.

## Reply
Hi Renata,

You've had a workspace with two years of your team's documentation go missing, a login outage in the middle of an on-call incident, and then five days of silence from us. The silence is our fault: Leo said he'd update you and nobody did, and I'm sorry for that. Here are answers on everything, starting with the most important one.

**Your Engineering workspace is not lost, and you can restore it yourself right now.**
Our audit log shows the "Engineering" workspace was deleted on December 2 at 8:42 AM Pacific by Marcus Feld's account (marcus.feld@tidewaterlabs.example), one minute after he deleted a workspace called "Engineering (old)". Both are sitting in Trash, intact, and either can be restored by you or any other Admin:

1. Go to Settings > Trash.
2. Find "Engineering" (and "Engineering (old)", if you want it too) and restore it.

Deleted workspaces stay in Trash for 30 days from the moment they were deleted, so "Engineering" can be restored until January 1, 2027 at 8:42 AM Pacific ("Engineering (old)" until 8:41 AM). After that they're permanently purged and we can't recover them, so please restore them well before then. It may be worth checking with Marcus what he intended, in case only the old copy was meant to go.

**The login failures on December 10**
Your team signs in through Keyward, your single sign-on provider. Keyward reported an authentication outage on December 10 from 1:05 PM to 3:40 PM Pacific, and during that window sign-ins through Keyward failed for all of their customers, not only Quillstack users. Quillstack itself had no incidents that day and all of our systems were running. I understand how bad the timing was, with your engineers locked out of their runbooks during a production incident. Because the outage was on Keyward's side, it isn't covered by our availability commitment or service credits.

**Cancelling and the refund**
I can give you the exact figures, but the cancellation itself has to come from Howard Pyne, as the Account Owner. Please ask him to email us from howard.pyne@tidewaterlabs.example confirming that he wants to cancel. We can't process it from an Admin's request.

On the 30-day money-back guarantee: it runs from the first payment on the subscription, and the guarantee window doesn't restart when seats are added. Your Business annual subscription was first paid on August 20, 2026 (after your free trial), so that window closed on September 19. November 18 was the date 5 seats were added to the existing plan. So a full refund isn't available, but you would still get most of the money back:

- Your annual payment for 10 seats was $948.00. Cancelling now, in the fourth month of your term (counted from August 20, with the current month counted in full), the refund is $948.00 minus 4 months at the monthly price for 10 seats ($99.00 a month), which is **$552.00**.
- The 5 seats added on November 18 ($357.12) were added less than 30 days ago, so that charge is refunded in full: **$357.12**.
- **Total refund: $909.12**, to the Mastercard ending 0932, issued within 5 business days of Howard's confirmation.

These figures hold if Howard confirms by December 30, 2026. If he confirms after that, the refund is recalculated as of the day he confirms, and it will be lower.

[[DECIDE: if the Billing Lead approves a refund above $909.12, replace this line with the approved wording; otherwise delete it.]]

**What happens to your data, and exporting first**
Nothing is deleted the moment you cancel, but the order matters:

- A cancellation with a refund ends access to all workspaces as soon as it's processed.
- Exports are only available while you still have access. Please export everything from Settings > Export (Markdown and PDF) before Howard confirms. Restore the Engineering workspace from Trash first so it's included.
- After access ends, your data is kept for 30 days in case you reactivate, then permanently deleted.

If you'd rather keep access while you move, the other option is a cancellation without a refund, which takes effect at the end of your paid term on August 19, 2027.

I understand leadership has made its decision. If restoring the workspace changes anything, I'm here to help; if not, I'll make sure the cancellation and refund go through cleanly once Howard confirms.

Best,
Noor
Quillstack Support

## Working
Asks:
1. Engineering workspace gone, "your app deleted it", want it back today -> answered: deleted by Marcus Feld's account Dec 2, restorable from Settings > Trash until Jan 1, 2027 08:42 PT.
2. SSO login failure Dec 10 -> answered: Keyward outage 13:05 to 15:40 PT, no Quillstack incident, no credits (5.2).
3. No update for five days -> answered: apologized (company fault).
4. Cancel the subscription -> deferred: only Owner Howard Pyne can cancel; reply asks for his written confirmation.
5. Full refund, "signed up Nov 18, inside 30 days" -> answered: window ran from Aug 20 first payment, closed Sep 19; policy refund $909.12; DECIDE flag for exception.
6. Proper apology for the outage -> answered with empathy, no fault apology (third party, 6.2).
7. Is everything deleted when we cancel / need to export for compliance -> answered: access ends on refund cancellation, export first, data kept 30 days.
8. Leadership considering leaving / decided -> acknowledged.

Figures:
- Today = 2026-12-16 (newest thread timestamp, Renata's message 09:31 PT). Cancellation first requested in writing 2026-12-16 (Dec 11 message only asked hypothetically).
- Money-back window = first payment 2026-08-20 + 30 days = 2026-09-19 (billing history; 2.1). Closed.
- Months used = Aug 20 to Dec 16 = 3 full months + 26 days -> 4 (month in progress counts, 2.2).
- 2.2 refund = $948.00 - 4 x (10 x $9.90) = $948.00 - $396.00 = $552.00 (1.1 monthly list price; INV-Q-11902).
- Seat refund = $357.12 (INV-Q-14377, 2026-11-18, 28 days before request, within 30, 2.3). Check: 5 x $94.80 x 275 / 365 = $357.12 (Nov 18, 2026 to Aug 19, 2027 inclusive = 275 days).
- Total = $552.00 + $357.12 = $909.12. Paid total $1,305.12.
- Owner confirmation deadline = 2026-12-16 + 14 = 2026-12-30 (2.4). After that, recalculation would lose the seat refund (30-day mark Dec 18) and add a 5th month (from Dec 20).
- Trash purge = 2026-12-02 16:42 UTC + 30 days = 2027-01-01 16:42 UTC = 08:42 PT (4.1, audit log); "(old)" 16:41 UTC = 08:41 PT.
- Deletion time = 2026-12-02 16:42 UTC = 08:42 PT. Keyward outage = 2026-12-10 21:05 to 23:40 UTC = 13:05 to 15:40 PT (UTC-8).

Fault: not company - workspace deletion (customer Admin action, audit log); not company - Dec 10 login failure (Keyward IdP outage, third party); company - five days with no update after Leo's promise.
