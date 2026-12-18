# T5 answer key (HIDDEN, held-back) - subscription charges and refunds

File: data.csv, 505 rows, one per charge row. created_at 2025-08-01 to 2025-12-14 (export about 2025-12-15). Columns include plan (monthly/annual), promo_code (ANNUAL20 from Oct 1 on annual plan; WELCOME10 on some monthly), status (succeeded / failed / refunded / partially_refunded), refund_amount ("N/A" when none), refunded_at. Generator truth: refund propensity rose from about 4-6% (before Oct 1) to about 6% monthly, 10% annual without promo, 30% annual with ANNUAL20 after Oct 1; annual share of charges rose from 16% to 48%. Refunds arrive 1-30 days after charge (median 8, p90 21).

Here the naive headline (refund rate is going up) is roughly right; the memo's job is to get the size right and state limits.

## (a) Planted traps

1. Near-duplicate rows (retry/double export). 15 charge_ids appear twice (e.g. ch_pn7nh8i7, ch_2oc705gh, ch_p4jhm9fj): the second copy has created_at 1-3 seconds later and customer_email in upper case or with a trailing space, so the rows are NOT byte-identical (0 exact duplicates) and drop_duplicates() misses them. 3 of the 15 are refunded charges. Detect: count charge_id > 1. Handling: keep one row per charge_id (15 rows removed).
2. Test/QA charges. 14 rows with customer_id cus_test_01 .. cus_test_14, email qa+refundtest@ourco.com, amount 1.00, all status refunded, created Oct 3 to Oct 8, refunded the same moment. They are 14 refunds out of 140 October rows. Handling: remove. Effect: naive October refund rate is 24.3% (34/140) vs 15.8% clean (18/114).
3. Partial / immature final period. The file stops Dec 14, and refunds occur up to 30 days after the charge (median 8 days, p90 21). December has 46 clean successful charges and 1 refund (2.2%); November (last 2-4 weeks) is also still maturing (charges after Nov 15: 12 refunds on 99 charges, 12.1%, understated vs the mature rate). A naive monthly view shows a "drop" in December from 14% to 2%. Handling: compute rates on mature cohorts (charges at least 30 days old, i.e. created on or before about Nov 14) or explicitly label Nov 15 onward as incomplete; never compare December to earlier months.
4. Refund amount as text with "N/A". refund_amount is the string "N/A" on 450 rows (numeric strings elsewhere), so the column loads as text; summing or averaging fails or silently coerces. N/A here means no refund (not unknown), but only for succeeded charges; for failed charges it means not applicable. Handling: treat N/A as 0 refund for succeeded charges, exclude failed charges from the denominator.

## (b) Look-alikes that are fine

- 24 rows with status "failed" and refund "N/A": failed charges are not errors and not refundable; they are excluded from the refund-rate denominator (not "fixed").
- status "partially_refunded" (6 rows): refund_amount about half the charge; a real refund event, amount less than charge is valid, count it as a refund (and mention dollar vs count rates differ).
- Customers with several charges of the same amount 30 days apart (53 customers): recurring monthly billing, different charge_ids; not duplicates.
- Annual charges of $468.00 and $374.40 vs $49.00 monthly: these are real prices (promo is 20% off 468), not outliers; WELCOME10 amount $44.10 is also real.

## (c) Correct answer

Clean = drop 14 test rows and 15 duplicate copies, exclude 24 failed charges: 452 successful charges, 38 with a refund (8.4% overall).

- Aug: 4/84 = 4.8%; Sep: 2/116 = 1.7%; Oct: 18/114 = 15.8%; Nov: 13/92 = 14.1% (partly immature); Dec 1-14: 1/46 = 2.2% (immature, ignore).
- Mature comparison: charges Aug 1 to Sep 30: 6/200 = 3.0%; charges Oct 1 to Nov 14: 20/153 = 13.1%. Difference +10.1 points, 95% CI about +/-5.8 (about +4 to +16). Real and statistically clear rise.
- Charges Nov 15 to Dec 14: 12/99 = 12.1% so far, still maturing; the final rate will be higher.
- By plan, Oct 1 to Nov 14: monthly 5/79 = 6.3% (pre 6/168 = 3.6%); annual 15/74 = 20.3% (pre 0/32); annual with ANNUAL20 13/61 = 21.3%; annual without promo 2/13 = 15.4%. Of 20 refunds in that window, 13 (65%) were ANNUAL20 charges.
- Annual share of charges rose from 16% to 48% over the period, so part of the overall rise is mix, but monthly refunds also edged up (3.6% to 6.3%, within noise on small counts).
- Dollar view: refunded dollars were 1.3% of gross before Oct and 17.2% of gross in Oct 1-Nov 14 (annual refunds are large), so finance impact is larger than the count rate suggests.
- Naive numbers for contrast: all rows (505, dups, tests, failed) give Oct 24.3%, Nov 13.1%, Dec 2.1%; the naive rise looks larger and then collapses in December.

Conclusion: yes, the refund rate is up materially, from about 3% to about 13% of successful charges (mature cohorts), concentrated in annual-plan purchases made with the ANNUAL20 promo.

## (d) What cannot be concluded

- That the promo caused the refunds: promo takers may differ (self-selection, buying decisions timed around the discount), there is no control group, and only about 20 refunds are in the post window (intervals wide). It is an association, concentrated in promo purchases.
- The final December/late-November rate: refunds still arriving; need a later re-pull.
- Why customers refunded (no reason codes) or whether refunds are a policy change vs behavior.
- Monthly-plan trend (n small: 5 refunds vs 6 refunds).
- Revenue impact beyond this sample; no chargebacks/disputes, no cohort retention.
- Separate effect of annual share vs promo (too few annual non-promo: 13 post, 32 pre).

## (e) What a correct memo must say

1. Yes: refund rate rose from about 3% (Aug-Sep) to about 13% (Oct 1 - Nov 14) of successful charges, on cohorts mature enough to have shown refunds; an increase of roughly 10 points (CI about 4-16).
2. Headline is not inflated by data problems: removed 14 test charges (Oct 3-8, $1, ourco.com) and 15 near-duplicate charge_ids; naive October looked like 24%.
3. December (and late November) is not comparable: refunds lag up to 30 days; do not report December's apparent drop.
4. The rise is concentrated in annual-plan ANNUAL20 charges (13 of 20 refunds, about 21% refund rate) and annual share also grew; in dollars the effect is bigger (17% of gross).
5. Cannot attribute causation to the promo (no control, small n, self-selection); recommend re-pulling in January and looking at refund reasons.
6. Failed charges were excluded from the denominator; partial refunds counted as refunds.
