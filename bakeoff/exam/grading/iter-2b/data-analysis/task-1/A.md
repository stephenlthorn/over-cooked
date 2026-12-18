# Q3 is ahead of Q2 only because of one $27,830 order, September is on pace, discounts do not go with bigger orders, and the top-rep race is too close to call yet

**Answer:**
1. **Revenue:** Q3 to date (Jul 1 to Sep 12, 74 of 92 days) is $88,416.82 (n=213 orders) against $80,754.25 for all of Q2 (n=277). Per day that is 34.6% ahead. But one wholesale order (SO-104344, 2,300 sheet pans, $27,830.00, booked to "Key Accounts") accounts for the whole gain. Without it, Q3 runs 7.7% *below* Q2 per day. **September is not soft:** the export stops on Sep 12. September's $851.06 per day is 2.4% above August and 4.1% below the Q2 average. Its first 12 days ($10,212.68) fall inside the range of the other months' first 12 days ($8,253.68 to $17,350.51). No cause for worry on September from this file.
2. **Discounts:** No. Discounted orders look bigger (median $234.52, n=136 vs $60.00, n=354) only because 60% of them are wholesale orders, against 8.5% of full-price orders. Within each channel, discounted baskets are not bigger. If anything they are smaller (Direct median $51.00 vs $68.00, Wholesale $619.58 vs $794.75), though those within-channel gaps are within noise. This file gives no support for expanding the program on basket-size grounds.
3. **Top rep:** On cleaned data, Priya Nair leads Q3 to date with $17,765.47, ahead of Marcus Lee at $16,755.34, a gap of $1,010.13 (6%). That lead is not firm enough for a bonus decision. Marcus led through July and August, Priya's lead comes from the 12 days of September in the file, and 18 days of the quarter are missing. Recommendation: decide after the quarter closes, using a Sep 30 export. If the decision cannot wait past Friday, Priya and Marcus are effectively tied, with Priya narrowly ahead. The raw export shows Marcus at $31,150.62, but $14,395.28 of that is 16 duplicated rows.

## What the data shows

- **One order carries the Q3 gain (established).** July is $52,439.51, but $24,609.51 without SO-104344. That puts July at $793.86 per day, below the Q2 average of $887.41. The order is customer W231's only order in the file. It is 26 times the next-largest wholesale quantity (89 units), and its total matches quantity x price. Nothing in the file shows it is an error, so it stays in the cleaned totals. Worth confirming it shipped and was paid.
- **Excluding that order, by channel, Q3 per day vs Q2 (suggestive, no noise test):** Wholesale -11.4% ($630.42 vs $711.39 per day), Direct +10.3%, Marketplace -5.4%. The underlying softness is in wholesale, not in September.
- **The discount pattern is mix, not effect (established for the pooled claim, not established for the per-channel gaps).** A mix check flags the pooled comparison as driven by channel shares. Neither within-channel gap is distinguishable from noise: Direct discounted minus full median -$17.00 (plausible range -$37.25 to $12.50), Wholesale -$175.17 (-$628.65 to $121.00). In wholesale, bigger discounts go with *smaller* orders: median quantity is 63 at 0% discount and 44.5 at 20% (excluding SO-104344). Direct discounted orders have the same median quantity as full-price ones (2 units).
- **The rep ranking flips depending on the cut (established that it is fragile).** Jul+Aug only: Marcus $14,406.39, Priya $12,516.05. September to date: Priya $5,249.42, Marcus $2,348.95. Dropping each rep's single largest Q3 order also puts Marcus ahead (Marcus $14,379.34, Priya $14,253.44). Both earn about 85% of their Q3 revenue from wholesale ($14,194.84 and $14,925.77). Tom Becker is third ($14,400.08). "Key Accounts" ($27,830.00) and "House - Marketplace" ($2,616.00) are not people and are left out of the ranking.
- **Cross-check:** recomputing every order as quantity x unit price x (1 - discount) reproduces the cleaned Q2+Q3 total exactly ($169,171.07).

## What I cleaned

Raw rows: 510. Analysed rows: 490.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Read the 129 wholesale dates written dd/mm/yyyy (73 have a first part above 12, none a second part above 12) | 129 reparsed | puts wholesale orders in the right month and quarter |
| Removed exact duplicate rows | -14 | see next row |
| Removed near-duplicates (same order ID; only region capitals or a trailing space in the SKU differ) | -6 | the 20 duplicates together held $15,500.33; 16 of them were Marcus Lee's Q3 orders ($14,395.28), which is what made him look like the clear top rep |
| Fixed 8 Marketplace orders (Aug 22 to 30) whose total was exactly 100x quantity x price, all whole numbers (cents in a dollars column) | 8 recomputed | removed $28,314.00 of overstatement from August |

As exported, the file shows Q3 at $131,677.63 and Q2 at $81,307.77. Both are overstated, Q3 far more than Q2.

## What I checked and found clean

No test or internal accounts. No missing values. The file has no currency column; amounts are taken as dollars throughout. Every other order total matches quantity x price x discount. Customer IDs repeat across different orders, which is normal repeat buying, not duplication. The 0% discounts are real full-price orders, not missing codes. Regions differed only in capitalization.

## What this can't tell us

- **Final Q3 and the final rep ranking.** The export ends Sep 12. The remaining 18 days could move Q3 either way and could reverse a $1,010.13 lead. Would settle it: the same export re-run after Sep 30.
- **Whether SO-104344 is real revenue.** If the 2,300-unit quantity is a keying error or the order was cancelled, Q3 is below Q2 per day. Would settle it: the shipment and invoice record for SO-104344.
- **Whether discounts cause or prevent anything.** This file only shows that discounted orders are not bigger within a channel. Who gets a discount is not random: wholesale tiers seem to give deeper discounts to smaller orders. So the file cannot show what customers would have ordered without one, or whether discounts win extra orders. Would settle it: a test where comparable customers are randomly offered or not offered the discount, or order data from before the program started.
- **Which rep is most valuable, as opposed to who booked the most revenue.** The file has no margin, quota, territory or account-assignment data, and the discount a rep gives cuts margin. Would settle it: margin per order and each rep's quota or territory.
- **The 8 cents-error orders were corrected on the assumption that quantity and unit price are right and the total is wrong.** If instead those totals are right, August is $28,314.00 higher. Would settle it: the Marketplace payout records for Aug 22 to 30.

Method: revenue = sum of order_total (after discount) over unique orders, bucketed by order date. Q2 = Apr 1 to Jun 30 (91 days). Q3 to date = Jul 1 to Sep 12 (74 days). Per-day rates are used because Q3 is incomplete.
