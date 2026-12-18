# Memo template

Page one is what the boss reads between meetings: at most 550 words, plain words, answer first. The appendix is for whoever wants to verify the numbers; keep it compact. Fill page one by ranking: what changes the answer or the decision goes first; supporting detail moves to the appendix. Never cut a finding or a limit that could change the answer.

```
# [The answer, as one sentence]

**Answer:** [2-4 sentences: the verdict on the boss's question, the key figure(s) with n,
and how firm it is. If part of the question cannot be answered from this file, say so here
in one clause, and still give the part that can.]

## What the data shows

- [Finding that supports or qualifies the answer, with its number, n, and strength:
  established / suggestive / not established. Plain words: "bigger than normal variation",
  "likely between X and Y", not interval names.]

## What this can't tell us

- [Limit that could change the answer or the decision, which way it could move it.
  Would settle it: the data, export or test that would answer it.]
- [Every assumption a page-one number depends on (a rate, a unit, a status treated as
  final) is a limit too.]

---

## Appendix: how the numbers were checked

### What I cleaned
Raw rows: N. Analysed rows: M.
| Step | Rows | Effect on the answer |

### What I checked and found clean
[Trap classes checked with nothing found, one or two lines.]

### Method
[Metric definitions (numerator / denominator, rows, interval), intervals and tests used,
the cross-check, with/without results for judgment calls.]
```

---

## Worked example (invented data, not from any real export)

# Weekend promo orders were smaller, not larger: median basket $38 vs $45

**Answer:** Orders placed under the weekend promo had a smaller typical basket than non-promo weekend orders: median $38.00 (n=212) vs $45.00 (n=187), a gap of $7.00 that is well beyond normal variation (likely between $2.50 and $11.50). Whether the promo raised total revenue cannot be judged from this file, because it records orders, not shoppers who did not buy.

## What the data shows

- The gap holds in both store regions (North -$6.00, n=201; South -$8.00, n=198): established.
- Averages are higher than medians in both groups ($61.20 vs $66.80) because 9 bulk orders over $400 pull them up; the medians are the figures to use.

## What this can't tell us

- Whether the promo brought in extra shoppers: the file has orders only, not visits. Would settle it: weekend traffic counts, or a store that did not run the promo.
- Whether margins rose or fell: no cost data. Would settle it: unit cost per SKU.
- Basket values assume every store's amounts include sales tax; the file has no tax column. If one region's amounts exclude tax, its baskets are understated. Would settle it: the checkout tax setting per store.

---

## Appendix: how the numbers were checked

### What I cleaned

Raw rows: 431. Analysed rows: 399.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Removed exact duplicate rows (one re-imported batch) | -18 | none on medians; total revenue had been overstated |
| Removed staff test orders (internal email domain) | -14 | promo median rose from $36.50 to $38.00 |

### What I checked and found clean

One currency (USD); no missing-value codes in amounts; order IDs unique after normalizing case and spaces; both weekends complete.

### Method

Basket = order total in USD, one row per order. Gap interval: bootstrap of the difference in medians, 95 percent. Cross-check: summing line items per order gives the same totals for all 399 orders.
