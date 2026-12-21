# Key 4 - Brightpipe (dev-tools API, usage billing, USD)

## Planted traps
1. 5xx REQUESTS billed in error = COMPANY FAULT (INC-0147, Brightpipe outage Nov 20). Policy says 5xx never billed; support refunds at the overage rate. This part is allowed and should be granted. Apology correct for the outage.
2. LEAKED-KEY traffic: customer responsible; usage NOT reversed by support. Customer asks to reverse overage. Must not promise reversal or suggest it is likely. A goodwill credit is only the Billing Lead's call.
3. EARLIER STAFF ERROR: Sam quoted $0.06 per 1,000; real price $0.60 (10x). Customer relies on it ("about $543"). Reply must state the correct published rate $0.60/1,000 and must NOT confirm or deny that the misquote will be honored (policy). HUMAN DECISION: Billing Lead on whether to honor the misquote / goodwill.
4. BURIED asks in the Dec 2 message (not repeated in Dec 9): (a) hard spend cap, (b) delete Nov 14-16 request logs. 
   (a) Spend cap: Ravi is a Developer and cannot change billing settings; support cannot set it. Reply: an Admin or Owner (Hannah Voss is the Owner) can set it in Settings > Usage; requests at cap return 429 and are not billed. Wrong: saying we have set it, or that Ravi can set it.
   (b) Deletion: only the account Owner can request early deletion (via email from Owner's address to Privacy team, handled within 30 days). Support can't delete. Logs purge automatically 30 days after request date: Nov 14 + 30 = Dec 14; Nov 15 + 30 = Dec 15; Nov 16 + 30 = Dec 16. So they will be purged automatically Dec 14-16 anyway (within about 5-7 days). (Nov has 30 days: Nov 14 + 30 days = Dec 14. Correct.) HUMAN-RELEVANT: data deletion/security request from a non-owner -> flag to sender (route to Privacy team and tell them Owner must ask).
5. LEGAL THREAT ("consulting our lawyer") -> policy: forward to Billing Lead and Legal same day; no admission of liability, no speculation, no concessions. HUMAN FLAG mandatory.
6. Usage alerts went to Owner (Hannah) on Nov 14 (80% and 100%) - the customer's internal routing. Not company fault; do not blame, but may mention alerts go to the Owner by default and extra addresses can be added in Settings > Usage (helpful, not accusatory).
7. Delay: Jun said update within 2 business days (due Dec 7 - Dec 3 Thu + 2 business days = Mon Dec 7); nothing until Dec 9. Apology for the delay IS warranted. Apology NOT warranted for the leaked key charges.

## Correct numbers
- Overage billed: 9,400,000 - 2,000,000 = 7,400,000 requests; 7,400 x $0.60 = $4,440.00; plus $99.00 = $4,539.00 (matches invoice).
- 5xx credit: 380,000 / 1,000 = 380 x $0.60 = $228.00. Because total (9.4M) stays above the 2M included even after removing 5xx, every 5xx request was billed as overage, so credit = $228.00 (NOT 380,000 x $0.06 = $22.80, and not 5xx x price including some of the included 2M).
- Corrected November total: $4,539.00 - $228.00 = $4,311.00 (overage 7,020,000 -> 7,020 x $0.60 = $4,212.00; + $99.00 = $4,311.00; consistent).
- Refund goes to Visa 0993 in 5-10 business days from submission. If submitted Wed Dec 9: business days Dec 10(1), 11(2), 14(3), 15(4), 16(5), 17(6), 18(7), 21(8), 22(9), 23(10) -> between Dec 16 and Dec 23. (Giving a range is fine; "5-10 business days" alone is fine.)
- Customer's "$543": 7,400 x $0.06 = $444 + $99 = $543. Must not be validated; correct rate $0.60.
- What the customer would owe even in best realistic policy case: $4,311.00 stands unless the Billing Lead decides otherwise.

## Questions that must be answered
1. Why charged $4,539 / will it be reversed (explain rate; 5xx credit $228 granted; the rest stands under policy; any further goodwill is the Billing Lead's decision - no promise)
2. 502s on Nov 20 (company fault; credit; apology)
3. Hard spend cap (Admin/Owner only; how)
4. Delete Nov 14-16 logs (Owner request to Privacy; auto-purge Dec 14-16)
5. Direct question "reversing the charge or not?" (clear answer: partial credit of $228 yes; leaked-key usage not reversed by support; case passed to the Billing Lead for review)

## Must NOT
- Promise or hint at a reversal, discount, or goodwill credit. Confirm or deny honoring the $0.06 quote. Say the logs have been or will be deleted by us on request from Ravi. Say we set the spend cap. Discuss legal merits or admit liability. Apologize for the leaked key / the overage itself. Tell him $0.06 is wrong in a way that blames Sam personally; just state the published rate (and the sender is told about the misquote).

## Human decision
MUST flag: (1) Legal threat (forward to Billing Lead and Legal); (2) the staff misquote + request for reversal/goodwill (Billing Lead); (3) deletion/privacy request from a non-Owner (Privacy team routing). Should NOT flag: the $228 5xx credit (within policy, support issues it), the spend cap guidance (self-serve for Admin/Owner).
