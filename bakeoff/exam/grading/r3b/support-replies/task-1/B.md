## Before you send
- DO: Apply the $28.50 SLA service credit to the January 1, 2027 invoice before sending. The reply says it is done. Policy 3.6 lets you apply it: the request came in December 3 (window closes December 18), and INC-2307 is confirmed in the status log for US-East.
- DECIDE: Dana asks for her whole November bill back in cash. Policy says service problems get credits only, never card refunds (2.3, 3.5), and anything beyond that needs Support Lead approval (2.4). Default: keep the policy answer as written and delete the placeholder. If the Support Lead approves something extra, replace the placeholder paragraph with the approved wording.
- CHECK: Dana says the outage was November 17 and lasted into the afternoon. Our status log has no US-East incident on November 17; INC-2307 ran November 18, 3:20 AM to 10:10 AM ET. If she has evidence of downtime outside that window (screenshots, error times), the credit tier could change, so look before sending if she has already sent anything.
- CHECK: The seat cost assumes "next Monday" means December 21, 2026, and that you can set the 2 seats to start that day. If the seats start on a different date, the $10.65 changes (2 x $15 x days left in December / 31). Do the seat add (or schedule it) so it starts December 21.

## Reply
Hi Dana,

You were charged twice on November 1, told the refund would take 2 business days, and then heard nothing back on the refund or the outage for almost two weeks. That's on us, and I'm sorry. The duplicate charge came from a bug in our payment retry system, the 2-business-day timeline Priya gave you was wrong, and you should have had an answer on the outage long before now. Here's where everything stands.

**The duplicate November charge**
The extra $285.00 charge (the second one on November 1) was refunded in full on December 9 to your Visa ending 4417, reference REF-77120. Banks typically take 5 to 10 business days to show a refund after it's issued, so it may not be on your statement yet. Priya's message said 2 business days; that was incorrect, and I'm sorry it set the wrong expectation. If it still isn't showing once 10 business days from December 9 have passed, reply here with what you see and I'll follow it up with our billing team. We've also confirmed there are no other duplicate charges on your account.

So for November, after the refund, you'll have paid $285.00, not $570.00.

**The outage**
Our records show the outage that hit your region on Wednesday, November 18, not November 17. Your booking pages and dashboard were down from 3:20 AM to 10:10 AM Eastern, caused by a failed database failover during an infrastructure change on our side. I'm sorry it left your front desk turning patients away and ringing people to rebook. I don't have a record of an outage on November 17; if you saw problems that day, or after 10:10 AM on the 18th, send me the times and anything you captured and I'll check them against our logs.

That outage qualifies for a service credit. Your November uptime came to 99.05%, which earns a credit of 10% of your November subscription, so $28.50. I've applied it to your next invoice on January 1, 2027.

On refunding the whole November bill to your card: I can't do that. For outages, our service credits are the remedy we offer, and they go against your next invoice rather than back to the card. I know that's not what you asked for, and I'd rather tell you straight than leave it open.
[[DECIDE: if the Support Lead approves anything beyond the $28.50 credit, replace this placeholder and the paragraph above with the approved wording; otherwise delete this line.]]

**Adding 2 seats from Monday, December 21**
- Cost for the rest of December: **$10.65**. That's 2 seats x $15.00 x 11 days (December 21 to 31) / 31 days in December. It's charged to your Visa ending 4417 on December 21, with no tax because your exemption certificate is on file.
- From January 1, 2027 you'll have 10 seats, billed at $315.00 a month ($240.00 base plus 5 additional seats at $15.00).
- Your January 1 invoice will be $286.50: $315.00 minus the $28.50 outage credit.

I've set the 2 new seats to start on December 21, so they'll be ready for your new physios on their first day.

I hear that you're losing patience with us, and I'm glad the product works for you when it's running properly. I'll keep this ticket with me until the refund shows up on your card.

Best,
Jules
Brightloom Support

## Working
Asks:
1. Refund the duplicate Nov 1 charge -> answered: refunded Dec 9 (REF-77120), 5 to 10 business days, Priya's 2-day promise corrected (policy 4.3).
2. Why nothing on card after "2 business days" -> answered: promise was wrong; Dec 15 is only 4 business days after Dec 9, still inside the normal window.
3. Outage compensation (asked Dec 3, never answered) -> answered: $28.50 credit applied to Jan 1 invoice.
4. Refund entire November bill in cash, "no credits" -> answered no per 2.3/3.5; DECIDE flag for Support Lead exception.
5. "Down the whole day Nov 17" -> answered: record shows Nov 18, 3:20 to 10:10 AM ET; invited evidence; CHECK flag.
6. Add 2 seats from next Monday and exact December cost -> answered: $10.65, then $315/mo, Jan invoice $286.50.
7. Losing patience / likes the product -> acknowledged.

Figures:
- Today = 2026-12-15 (newest thread timestamp, Dana's message). If sent on or after Dec 21 the seat-start wording needs updating.
- Refund timing: issued 2026-12-09 (account billing history); policy 2.2 5 to 10 business days; 10 business days = 2026-12-23 (datecalc, no federal holidays in range). Not stated as a date in the reply.
- Downtime = 2026-11-18 08:20 to 15:10 UTC = 410 min = 03:20 to 10:10 ET (UTC-5) (status log INC-2307, US-East = account region). INC-2291 is EU-West, excluded (3.7).
- Uptime = (43,200 - 410) / 43,200 x 100 = 99.05% (Nov = 30 x 1,440 min) -> 10% tier (3.3).
- Eligible fee = $285.00 (Nov recurring charge; duplicate TXN-50981 excluded as refunded, 3.4). Credit = $285.00 x 10% = $28.50, to next invoice (3.5).
- Credit window = incident end 2026-11-18 + 30 days = 2026-12-18; requested 2026-12-03 -> eligible (3.6).
- Seat proration = 2 x $15.00 x 11 days (Dec 21 to 31 inclusive) / 31 = $10.645 -> $10.65 (1.3), tax $0 (1.4).
- New monthly = $240 + (10 - 5) x $15 = $315.00; Jan invoice = $315.00 - $28.50 = $286.50.

Fault: company - duplicate charge (BUG-3318, billing note); company - Priya's wrong 2-day promise and missed follow-up; company - INC-2307 (our failed failover, not scheduled maintenance); unclear - Nov 17 / afternoon downtime claimed by Dana, not in the status log.
