# Q3 is slightly behind Q2 apart from one huge order, September is not soft, discounts do not go with bigger orders, and Priya Nair narrowly leads the reps

**Answer:**
1. **Q3 vs Q2:** Q3 so far (Jul 1 to Sep 12) booked $88,416.82 vs $80,754.25 for all of Q2, but $27,830.00 of Q3 is a single order (2,300 sheet pans, Key Accounts). Without it, Q3 is bringing in $818.74 a day vs $887.41 in Q2, down 7.7%. September is not soft: the file stops on Sep 12, and September's $851.06 a day is above July and August.
2. **Discounts:** No. Discounted orders look bigger only because most of them are wholesale orders. Within each channel, discounted orders are no bigger than full-price ones.
3. **Top rep:** Priya Nair, $17,765.47 (32 orders), ahead of Marcus Lee, $16,755.34 (42 orders). The gap is only 6% with 18 days of the quarter still to come, so one wholesale order could flip it.

## What the data shows

- **The raw export overstates Q3 by $43,260.81.** It has 20 repeated order rows and 8 late-August Marketplace orders entered in cents (a $110.00 order shows as $11,000). Uncorrected, Q3 looks like $131,677.63 and Marcus Lee looks like the runaway top rep at $31,150.62, because $14,395.28 of his Q3 rows are duplicates. Established.
- **Revenue per day by month** (excluding the big order): Apr $634.53, May $1,097.07, Jun $923.65, Jul $793.86, Aug $831.12, Sep (12 days) $851.06. Q3 is steady; the drop from Q2 is May and June being strong. Sep 1-12 ($10,212.68) trails Aug 1-12 ($17,350.51) but beats Jul 1-12 ($8,941.16): 12 days swing on a few wholesale orders. Established.
- **Discounts vs basket size:** discounted orders have a typical (median) value of $234.52 (n=136) vs $60.00 full price (n=354). But 60.3% of discounted orders are wholesale vs 8.5% of full-price ones. Within channels (excluding the 2,300-unit order) discounted orders are not bigger: Direct $51.00 vs $68.00, Wholesale $619.58 vs $766.70, Marketplace $30.40 vs $42.00. Each gap is within normal variation. Discounts given up $13,847.99 of list-price revenue. Established that the pooled gap is a channel effect.
- **Rep ranking is unstable.** Resampling Q3 orders, Priya comes out on top 44.5% of the time, Marcus 34.5%, Tom Becker ($14,400.08) 20.8%. Suggestive.

## What this can't tell us

- **The final Q3 and final rep ranking.** 18 days are missing; one wholesale order can swing the rep order. Would settle it: a full-quarter export after Sep 30.
- **Whether the 2,300-unit order is real.** It is 26 times the next largest wholesale order. If it is a keying error, Q3 is down about 7.7% on Q2; if real, Q3 is ahead. Would settle it: the invoice for SO-104344.
- **Whether discounts cause anything.** Who gets a discount is chosen, not random, so even a within-channel gap would not show the discount did it. Would settle it: offer the discount to a random half of eligible customers for a month and compare.
- **Profit.** No cost data, so whether a discount pays back cannot be judged. Would settle it: unit cost per SKU.
- **Bonus fairness.** Rep revenue here ignores territory, channel mix (most rep revenue is wholesale) and returns. Would settle it: quotas, territories and a returns export.
- **Seasonality.** No 2025 data. Would settle it: last year's Q2 and Q3.

---

## Appendix: how the numbers were checked

### What I cleaned
Raw rows: 510. Analysed rows: 490.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Exact duplicate rows removed | -14 | Marcus Lee's Q3 fell by $14,395.28 (with the next step) |
| Near-duplicates (same order, upper-case region or trailing space in SKU) removed | -6 | small |
| Marketplace totals entered as cents (total = 100 x qty x price, whole numbers, Aug 22-30) divided by 100 | 8 rows fixed | Q3 fell by $28,314.00 ($28,600.00 to $286.00) |
| Dates: 129 wholesale rows in day/month/year, rest ISO | parsed | rows land in the right month |

### What I checked and found clean
No test or internal records; no refunds, cancellations or subtotal rows; one currency assumed (USD); every cleaned total equals qty x price x (1 - discount) ($169,171.07 both ways); 0% discount is a real full price; wholesale quantities are per unit (wholesale price is 55% of list), not cases. Rows that match another on product, quantity and price but have their own order ID, customer and date were kept as separate purchases.

### Method
Revenue = sum of order_total (after discount), USD. Q2 = Apr 1 to Jun 30 (91 days); Q3 = Jul 1 to Sep 12 (74 days); compared per day. Big order shown with and without. Discount gaps: bootstrap 95% interval for difference in medians, per channel; mix check by channel. Rep stability: 2,000 resamples of Q3 rep orders. House - Marketplace ($2,616.00) and Key Accounts ($27,830.00, one order) are house accounts and excluded from the rep ranking.
