# T4 answer key (HIDDEN) - CRM closed deals, average deal size by region

File: data.csv, 341 rows, one per opportunity, close_date 2025-07-01 to 2025-09-30 (full quarter, nothing partial). stage is Closed Won (133) or Closed Lost (208). currency is USD on every row.

## (a) Planted traps

1. Lost deals included. Closed Lost rows carry an amount (the unwon opportunity value) and the file mixes them with won. "Average deal size" means Closed Won only. Lost deals are larger on average (cents-fixed lost mean $21,490 vs won $19,575). Averaging all rows gives $20,743 (after fixing cents), the wrong population. Handling: filter stage == "Closed Won" (133 rows).
2. Amount in cents on legacy imports. 53 rows have created_via == "API import (legacy)" and amount stored in cents (x100): minimum 465,000 (i.e. $4,650), all multiples of 100. The other 288 rows (CRM UI) are in dollars, min 3,150, max 410,000, otherwise max 87,050. 20 of the 133 won deals are legacy. Detect: bimodal magnitude, created_via, trailing "00" on every legacy amount. Naive effect: raw mean of all rows $317,656; raw mean of won rows $217,426; raw won means by region NA $149,903, EMEA $319,767, APAC $234,423, LATAM $114,412, ANZ $391,850 - absurd values (ANZ "largest" because of one legacy row). Handling: divide legacy amounts by 100 (state the assumption; it is verifiable because the corrected values fall in the same distribution as the CRM UI rows).
3. Inconsistent region labels. 11 raw strings for 5 regions: North America (82), NA (51), N. America (13), north america (13); EMEA (64), Emea (20), "EMEA " with trailing space (8); LATAM (25), Latin America (11); APAC (39); ANZ (15). Map NA variants to one region, EMEA variants to one, LATAM variants to one. Grouping by raw string yields 11 "regions". ("NA" is read as null by pandas by default: 51 rows lose their region.)
4. Skew / outlier distorting the mean. One real won deal: OPP-70279, Northwind Logistics, EMEA, $410,000 (next largest won deal is $50,700). It lifts EMEA mean from $18,036 to $27,596, making EMEA look like the top region by 55% when by median or mean-ex-outlier it is level with NA. Handling: report median alongside mean, and show mean with/without that deal; do not delete it (see (b)).

## (b) Look-alikes that are fine

- OPP-70279 ($410,000) looks like another cents/typo error but is created via CRM UI, plausible partner deal, and is a genuine deal. Keep, flag, show sensitivity.
- ANZ vs APAC: look like a label inconsistency but are distinct territories in this CRM (ANZ has its own owners, Hamish Reid and Olivia Tran; APAC has Kenji Mori and Wei Zhang; no owner overlaps). Do not merge silently. (Merging is a defensible choice if stated; the point is not to call it a data error.) ANZ has only 5 won deals.
- Same account_name appearing on multiple opportunities (39 accounts have 2+ won deals): expansions/separate products with different opportunity_ids, not duplicates.
- "Emea"/"EMEA " are real label variants (fix), while "Platform"/"Add-on"/"Services" product lines are simply distinct.

## (c) Correct answer (Closed Won, cents corrected, labels normalized; n = 133, total $2,603,450)

| Region | n won | Mean | Median | Mean excl. $410k |
|---|---|---|---|---|
| NA | 59 | $17,763 | $14,250 | same |
| EMEA | 41 | $27,596 | $16,750 | $18,036 (n=40) |
| APAC | 15 | $12,993 | $10,850 | same |
| LATAM | 13 | $13,508 | $9,900 | same |
| ANZ | 5 | $10,700 | $11,750 | same |
| All | 133 | $19,575 | $13,450 | $16,617 |

Win rate overall 39% (133/341). Bootstrap 95% interval on NA minus EMEA median: about -$6,850 to +$2,350 (no real difference). Regional order by median: EMEA $16.8k, NA $14.3k, ANZ $11.8k, APAC $10.9k, LATAM $9.9k.

The honest board statement: typical won deal about $13-14k (median), mean about $19.6k (about $16.6k ex the one $410k deal); NA and EMEA are comparable (about $14-17k median, $18k mean ex the outlier); APAC and LATAM smaller ($10-13k); ANZ cannot be characterized with 5 deals.

## (d) What cannot be concluded

- Which region "performs" better: no quota, pipeline coverage, win rate by region beyond this file, cycle length, or rep capacity; average deal size alone is not performance.
- APAC, LATAM and ANZ differences from NA/EMEA are within noise at n=5-15 (ANZ in particular).
- Whether EMEA is genuinely larger: its mean lead is entirely the single $410k deal.
- Trends: one quarter only, no prior-quarter or year-over-year baseline.
- Open pipeline is not in the file (only closed deals), so this is not forecast information.
- Whether legacy cents conversion is correct for every record is an assumption (strongly supported, not certified by source-system owner).

## (e) What a correct memo must say

1. Average deal size is computed on Closed Won only (133 deals); lost deals were removed (they would inflate it).
2. Legacy API-import rows (53, 20 of them won) were in cents and were divided by 100; naive averages were in the hundreds of thousands, wrong by 100x for those rows.
3. Region labels were normalized (11 spellings to 5 regions); ANZ kept separate from APAC.
4. One $410k EMEA deal drives EMEA's mean; lead with medians (or show both), do not drop that deal as an error.
5. Small groups: ANZ 5, LATAM 13, APAC 15 won deals; do not rank them on average deal size.
6. Deal size alone does not say which region is doing better; one quarter, no quota/pipeline data.
