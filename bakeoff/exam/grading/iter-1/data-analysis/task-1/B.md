# Q3 is flat once one bulk order is set aside; September isn't soft, it's incomplete

**Bottom line:** The export stops on 12 September, so Q3 and September are not finished. Comparing equal-length windows, Q3-to-date revenue is $88.4k against $61.3k for the same 73 days of Q2 (+44%), but one $27.8k bulk order accounts for all of that gain. Without it, Q3 is flat (-1%). September's daily run rate is in line with July and August. On discounts, the data does not support "discounts drive bigger orders": the gap comes from wholesale customers both getting most of the discounts and placing large orders. Priya Nair narrowly leads the named reps in Q3-to-date revenue, but the margin is small and the quarter is not over.

## What the data shows
- **Q3 vs Q2:** Revenue per day was $887 in Q2 and $1,195 in Q3-to-date. Without the bulk order (SO-104344, 21 Jul, 2,300 sheet pans, $27,830, booked to "Key Accounts") Q3 runs $819/day, 1-8% below Q2 depending on the window you compare.
- **September:** $10.2k in 12 days, or $851/day. July was $794/day and August $831/day (both excluding the bulk order). The first 12 days of earlier months ranged from $8.3k to $17.4k. Nothing here points to a slump. The quarter-end comparison has to wait for the rest of the month.
- **Discounts:** Discounted orders have a median of $235 against $60 for full-price orders, but 60% of discounted orders are wholesale, against 8% of full-price ones. Within each channel, discounted orders are the same size or **smaller**:

| Channel | Full-price median (n) | Discounted median (n) |
|---|---|---|
| Wholesale | $795 (30) | $620 (82) |
| Direct | $68 (203) | $51 (47) |

  Units tell the same story: the median direct order is 2 units with or without a discount, and wholesale is 63.5 full-price vs 47 discounted. The within-channel differences are small enough to be noise, so the safe reading is "no sign that discounts enlarge orders", not "discounts shrink them".
- **Top rep, Q3 to date (named reps only):** Priya Nair $17.8k (32 orders), Marcus Lee $16.8k (42), Tom Becker $14.4k (32). Priya leads by about $1k (6%), which is less than one typical wholesale order. She also led September ($5.2k vs $2.3k for Marcus).

## What this data can't tell us
- **Whether discounts cause anything.** This is observational data, and discounts look like they're given by channel (wholesale tiers), not at random. To find out whether expanding the program grows baskets or margin, run a test: offer it to a random half of comparable customers for a few weeks. The export also has no cost or margin data, so the price you pay for a discount isn't visible.
- **Final Q3 and the final rep ranking.** About 18 days of September are missing. A $1k lead can flip with a single order.
- **Rep performance beyond revenue.** There are no quotas, territories, account assignments, or margin in the export. A bonus decision should not rest on this ranking alone.

## Data issues found and how they were handled
- **14 exact duplicate rows plus 6 near-duplicates** (same order, region in capitals, a trailing space in the SKU) were removed. 10 of the duplicate rows were Marcus Lee's. Left in, they would have made him the clear Q3 leader at $31.2k.
- **8 Marketplace orders from 22-30 Aug were stored in cents** (e.g. a $110 order recorded as 11000). They were divided by 100 and checked against quantity × price × discount. Left uncorrected, they add about $28k of false revenue to August.
- **Wholesale dates use day/month order** (73 dates can only be read day-first, none month-first). Read month-first, about 50 Q2/Q3 orders land in the wrong quarters.
- **The bulk order** may be a typo, since 2,300 units is 25x any other order. Its total is internally consistent, so it was kept and results are shown with and without it. Please confirm it with ops.
- Region capitalisation was normalised. "House - Marketplace" and "Key Accounts" were left out of the rep ranking because they are not individual reps.
- **Row counts:** 510 raw, 490 after dedupe, all 490 analysed (Q2: 277, Q3-to-date: 213).

## Method
Revenue = quantity × unit price × (1 - discount), which matched `order_total` on every row except the 8 cents rows. Q2 runs 1 Apr-30 Jun. Q3-to-date runs 1 Jul-12 Sep, compared on a per-day basis and against 1 Apr-12 Jun. The headline totals were recomputed independently with a separate script and they reconcile. Cleaned data: `work/clean.csv`.
