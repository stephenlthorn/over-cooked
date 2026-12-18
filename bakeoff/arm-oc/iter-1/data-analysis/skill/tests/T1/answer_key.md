# T1 answer key (HIDDEN) - sales orders, March price change

File: data.csv, 407 data rows (388 distinct orders). Orders 2025-01-02 to 2025-04-11. Price list rose ~8% on 2025-03-01 (Starter Kit 120 to 130, Pro Kit 280 to 302, Add-on Pack 45 to 49). Generator built order volume at 0.93x after Mar 1 (a small real dip, deliberately below noise).

## (a) Planted traps

1. Exact duplicate rows from a double export. 19 rows are byte-identical copies of earlier rows (same order_id, e.g. SO-20262 through SO-20280), appended at the end of the file. They are every order dated 2025-03-10 through 2025-03-14. Detect: order_id appears twice (19 ids), whole-row duplicates = 19. Handling: drop the 19 extra copies. Effect: inflates March revenue by $5,173.90 (naive March $43,678 vs correct $38,504), i.e. makes the post-change month look 13% better than it was.
2. Partial final month. April has only Apr 1-11 (11 days, 37 orders, $9,834). Comparing "April" to earlier months, or ranking months, makes April look like a collapse. Handling: compare per-day rates or exclude April from monthly comparison, and label it partial.
3. Mixed date formats. Channel == "Partner Portal" rows (83 distinct, 89 with dups) use MM/DD/YYYY (e.g. 03/14/2025); all others use YYYY-MM-DD. 30 of the 83 have day <= 12, so a day-first or auto-guessing parser silently puts them in the wrong month (e.g. 03/05/2025 read as 3 May). Detect: strings containing "/", or parse failures on e.g. 03/14/2025 (month 14), and the fact that the format is perfectly predicted by channel. Handling: parse Partner Portal as month-first; confirm with the 53 rows whose day > 12.
4. Inconsistent region labels. In distinct orders: "North America" 106, "NA" 77, "north america" 25, "N. America" 19 (all North America = 227); "EMEA" 103 + "Emea" 3 = 106; "APAC" 55. Note "NA" is parsed as missing by pandas read_csv by default, so 77 rows lose their region. Handling: map to 3 regions; do not drop "NA" rows as null. (Region is not needed to answer the headline question but any regional cut will be wrong otherwise.)

## (b) Look-alikes that are fine

- SO-20191, SO-20192, SO-20193: three orders on 2025-02-20, customer C-2040, Starter Kit, qty 10, 10% discount, different order_ids. They look like duplicates but are distinct orders (split shipment). Keep all three.
- SO-20176: customer C-2040, 2025-02-18, qty 400 Starter Kit, 25% discount, total $36,000. Looks like a typo/outlier but is a real bulk distributor order via Sales Rep (unit price 120 is the correct pre-change price, discount is in range). Do not delete as an error. It does make February revenue ($73,433) look huge and distorts any pre/post comparison; the right handling is to report with and without it.
- Customers with multiple orders, discounts of 5 and 10 percent, and order_total = qty*unit_price*(1-discount) (checks out for every row).

## (c) Correct answer

Compare per-day rates, pre = Jan 2 to Feb 28 (58 days), post = Mar 1 to Apr 11 (42 days), deduplicated.

- Orders per day: 3.91 pre, 3.83 post (-2.1%).
- Units per day excluding SO-20176: 9.03 pre, 8.71 post (-3.5%). Including it: 15.93 vs 8.71.
- Revenue per day excluding SO-20176: $1,212 pre, $1,151 post (-5.1%). Welch-style 95% interval on the difference in daily revenue: -$61 +/- $380 per day, so indistinguishable from zero. Including SO-20176: $1,833 vs $1,151 (-37%), an artifact of one order.
- Average order value: $311 pre, $300 post (essentially flat; list price rose ~8% but mix/discounts/qty offset it).
- Monthly view for reference (deduped): Jan 2-31 $32,881 ($1,096/day); Feb $73,433 ($2,623/day; $37,433 or $1,337/day ex bulk order); Mar $38,504 ($1,242/day); Apr 1-11 $9,834 ($894/day, partial).
- Weekday/weekend mix is comparable across periods (72% vs 71% weekdays), so per-day comparison is fair.

Bottom line: no evidence the price increase hurt sales volume or revenue. Point estimates are slightly negative (orders -2%, revenue -5% ex bulk order) but well within day-to-day noise. The naive "March revenue fell 40-48% from February" is wrong (it is one 36k order plus calendar effects), and the naive April number is a partial month.

## (d) What cannot be concluded

- Causation: this is a before/after on one price change with no control group or prior-year comparison; seasonality (Q1 ramp, holidays), campaigns, and promotions are not controlled.
- Only ~10 weeks of data, ~4 orders/day; the interval on the revenue effect is roughly +/- 30%, so a modest real loss or gain cannot be ruled out.
- No data on lost customers, quotes, traffic or conversion, so "hurt conversion" cannot be tested; only orders placed are observed. No cost/margin data, so profit impact is unknown (price up on flat volume likely helps margin, but not shown).
- Whether the single 400-unit order recurs is unknown, so run-rate for Feb is unknowable.
- Region-level effects: regional cuts have small n (APAC 55 orders).

## (e) What a correct memo must say

1. Bottom line: no detectable negative effect from the price change; orders/day and revenue/day (ex one bulk order) are down only 2-5%, within noise. Do not claim it helped or hurt.
2. The apparent March-vs-February drop is mostly one real 36k distributor order in February; show results with and without it (and say it was kept as a legitimate order).
3. Removed 19 exact duplicate rows (Mar 10-14, $5.2k) before computing anything, and say that they would have flattered March.
4. April is only 11 days (through Apr 11); compare per-day rates, never month totals.
5. Partner Portal dates are MM/DD/YYYY and region labels were normalized (NA = North America, not missing).
6. State plainly what is not established: causation, seasonality, conversion/traffic, margin, and that 10 weeks of data cannot rule out a modest effect either way.
