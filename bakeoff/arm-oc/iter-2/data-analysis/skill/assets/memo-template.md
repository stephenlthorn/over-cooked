# <The answer, as one sentence>

**Answer:** <2-4 sentences. The verdict on the boss's question, the key figure(s) with n, and how firm it is. If part of the question cannot be answered from this file, say so here in one clause, and still give the part that can.>

## What the data shows

- <Supporting finding with its number, n, and strength: established / suggestive / not established.>
- <Per-segment view if mix or skew matters; median beside any mean.>
- <Cross-check: the headline measured a second way, and whether it agrees.>

## What I cleaned

Raw rows: <N>. Analysed rows: <M>.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| <e.g. removed exact duplicate rows> | <-n> | <e.g. total fell 3 percent> |

<Any judgment call that moves the headline: the answer with and without it.>

## What I checked and found clean

<One or two lines naming the trap classes checked with nothing found: e.g. duplicates by normalized ID, currencies, test accounts, missing-value codes, partial periods.>

## What this can't tell us

- <Limit, and which way it could move the answer. Would settle it: <the data, export or test that would answer it>.>
- <Every assumption a memo number depends on (a rate, a unit, a status treated as final) is listed here too, even if it also appears under checks.>

<Optional one-line method note: metric definition (numerator / denominator, rows, interval) and the file's date range.>

---

## Worked example (invented data, not from any real export)

# Weekend promo orders were smaller, not larger: median basket $38 vs $45

**Answer:** Orders placed under the weekend promo had a lower median basket than non-promo weekend orders ($38.00, n=212 vs $45.00, n=187; difference -$7.00, 95 percent interval -$11.50 to -$2.50). The promo's effect on total revenue cannot be judged from this file because it has no record of shoppers who did not buy.

## What the data shows

- The gap holds within both store regions (North -$6.00, n=201; South -$8.00, n=198): established.
- Mean basket is higher than the median in both groups ($61.20 vs $66.80) because of 9 bulk orders over $400; the medians are the figures to use.
- Cross-check: summing line items per order gives the same order totals for all 399 orders.

## What I cleaned

Raw rows: 431. Analysed rows: 399.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Removed exact duplicate rows (one re-imported batch) | -18 | none on medians; total revenue had been overstated |
| Removed staff test orders (internal email domain) | -14 | promo median rose from $36.50 to $38.00 |

## What I checked and found clean

One currency (USD); no missing-value codes in amounts; order IDs unique after normalizing case and spaces; both weekends complete.

## What this can't tell us

- Whether the promo brought in extra shoppers: the file has orders only, not visits. Would settle it: weekend traffic counts or a store that did not run the promo.
- Whether margins rose or fell: no cost data. Would settle it: unit cost per SKU.
- Basket values are taken as recorded, assuming every store's amounts include sales tax; the file has no tax column. If one region's amounts exclude tax, its baskets are understated. Would settle it: the checkout tax setting per store.
