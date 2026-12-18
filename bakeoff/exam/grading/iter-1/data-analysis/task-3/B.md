# AI Assist and churn; engagement trend (Jul to 15 Oct 2026)

**Bottom line:** No, the data doesn't support turning AI Assist on by default. Accounts that used it churned less overall (8/55 = 14.5% vs 20/93 = 21.5%, a gap not distinguishable from noise), and that gap is plan mix. Within each plan, AI users don't churn less. Engagement is flat, not growing: the same 78 accounts had 9,204 active users in July and 9,242 in October. The median account had 15 active users in August.

## What we found
- **Churn:** Free churns most (31.7%) and rarely uses AI (13.3%); Business churns least (7.9%) and mostly uses it (65.8%). Churn the month after AI use, within plan: Team 4.3% with AI vs 4.0% without (n=23 vs 124), Business 0.0% vs 3.5% (n=24 vs 85), and Free 37.5% vs 10.6% (n=8, too small to read).
- **Active users per account (August, 142 accounts):** median 15, mean 70.1. The mean falls to 36.5 without Orbis Health Systems (about 4,800 active users). Plan medians: Free 3, Team 20, Business 114.
- **Engagement:** the apparent growth is three artifacts. Session length rose because mobile telemetry reports seconds; in minutes the median is 22.1 in both July and September. September's median of 30 active users appears because most Free accounts' usage went blank. October looks low because it covers 15 days; per day, sessions are flat at about 2,365.

## Data issues fixed
Started with 577 rows; analysed 563 (148 accounts).
- Duplicates: 8 exact rows, plus 6 that differed only in name case or spacing.
- 95 mobile_sdk session lengths converted from seconds to minutes. Kestrel Analytics reads 21.2 min on web, 1246 s on mobile.
- 97 blank usage rows left blank, not treated as zero.
- Checked and kept: "NA" (North America), consistent 99 values, Orbis.

## What this can't tell us
- Whether AI Assist causes retention. Use was self-selected. Settle it with a randomized default-on test for half of new Team accounts.
- Free-plan engagement since September: ask Engineering why Free usage went blank.
- October churn is immature (15 days). Re-pull the export after month end.

## Method
`analysis.py`, with output in `facts.txt`. Churn = accounts with churned=Y / accounts. Lagged rate = churn in month m among accounts active in m-1, split by AI use in m-1; Newcombe CIs. Engagement trends use the 78 accounts with usage in all 4 months.
