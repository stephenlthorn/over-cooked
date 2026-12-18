# Q3 vs Q2 revenue, the discount program, and Q3's top rep (orders 1 Apr to 12 Sep 2026)

**Bottom line:** Q3 isn't finished in this export, which ends 12 Sep. Per day it is running about level with Q2: $819/day vs $887/day (-7.7%, not distinguishable from noise), leaving out one $27,830 order. September isn't soft. It has only 12 days of data, at $851/day. Discounting doesn't show bigger baskets, and there's no clear top rep yet.

## What we found
- **Revenue:** Q2 $80,754 (277 orders). Q3 to date $88,417 (213 orders), of which $27,830 is one 2,300-unit order booked to "Key Accounts" on 21 Jul. Without it, Jul-Aug averaged $812/day vs Q2's $887 (95% CI for the difference -$432 to +$277).
- **Discounts:** pooled, discounted orders look bigger (median $234.52, n=136, vs $60.00, n=354). That's channel mix. 60% of discounted orders are Wholesale, against 8% of full-price ones. Within a channel, discounted orders aren't bigger. In Wholesale they're smaller: median 47 vs 63 units (p=0.001, n=82 vs 29).
- **Top rep:** Q3 to date, Priya Nair has $17,765 and Marcus Lee $16,755. Over the complete months (Jul-Aug), Marcus leads with $14,406, then Tom Becker $14,290 and Priya $12,516. The leader flips by window; gaps are one wholesale order.

## Data issues fixed
Started with 510 rows; analysed 490.
- Duplicates: 14 exact and 6 near (region case or a SKU trailing space). 16 were Marcus Lee's, and they inflated his Q3 figure to $31,151.
- Late-August Marketplace totals stored in cents: 8 orders recomputed, which removed $28,314 of phantom revenue.
- 112 Wholesale dates in d/m format parsed day-first; region capitalisation merged.
- Checked and kept: the Key Accounts order, repeat customers, Wholesale's lower prices.

## What this can't tell us
- Final Q3: re-pull the export after 30 Sep.
- Whether discounts cause anything: they weren't randomly assigned. A Wholesale holdout test would settle it.
- Bonus: "House - Marketplace" and "Key Accounts" are excluded as not reps. Ask Finance who gets credit for the $27,830 order, whether the bonus is on revenue or margin, and whether returns are missing from this export.

## Method
`analysis.py`, with output in `facts.txt`. Revenue = sum of order_total (net of discount) after the fixes. Daily comparisons include zero-order days; 95% CI by bootstrap. Discount comparison: bootstrap medians within each channel, plus a mix re-weighting.
