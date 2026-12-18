# AI Assist users don't churn less once plan is accounted for; engagement is flat

**Bottom line:** The AI Assist churn gap comes from who uses it. Users are mostly Business and Team accounts, which churn less anyway. Within each plan, AI Assist accounts churn at the same rate or slightly higher, so the data does not support turning it on by default on retention grounds. Engagement is flat, not growing. The "session length way up" is a tracking artifact: mobile sessions are logged in seconds, not minutes. October looks low only because the export ends on 15 October.

## What the data shows
- **Churn, account level** (148 accounts, Aug 1-Oct 15): 15% of accounts that ever used AI Assist churned, against 22% of those that never did. That gap disappears within plans:

| Plan | Used AI Assist: churned (n) | Never used: churned (n) |
|---|---|---|
| Business | 8% (25) | 8% (13) |
| Team | 14% (22) | 11% (28) |
| Free | 38% (8) | 31% (52) |

  45% of AI Assist accounts are on Business, compared with 14% of non-users. 56% of non-users are on Free, the plan where most churn happens (19 of 28 churned accounts).
- **Active users per account:** In July and August, the only months with near-complete data, the median account had 15-18 active users and the mean was 36. Including Orbis Health Systems, one 5,000-seat account with about 4,800 active users, the mean roughly doubles to 70. For paid plans (Team and Business, excluding Orbis) the median is 31 and the mean 57.
- **Engagement trend:** For the 77 paid accounts with data in all four months, the numbers are flat. Active users averaged 57 per account every month. Sessions per day ran about 2,360 each month. About 70% of seats are active every month.
- **Session length** is 22 minutes in every month, July through October. Recorded as raw values it appears to triple, from 162 to 479. That happens because 35 accounts moved onto the mobile SDK, which logs seconds, and mobile's share of rows grew from 11% to 38%.
- **October:** Raw session totals are about half of September's because the month covers only 15 days. Per day, October matches the earlier months.

## What this data can't tell us
- **Whether AI Assist reduces churn.** Accounts choose to use it, and the ones that do differ from the rest. AI Assist also appeared only in August, so accounts that churned early had little chance to try it. Turning it on by default could still help, or not, and observational data can't settle it. A clean answer would come from switching it on by default for a random half of accounts (for example, half of new and Team accounts) and comparing churn after 60-90 days. At roughly 10 churns a month, expect it to take a few months.
- **Free-plan engagement since September.** Active-user and session data is missing for most Free accounts in September and October (88 of 102 Free rows). This looks like a tracking gap, not zero usage. Free accounts are therefore left out of the trend.
- **Two and a half months of churn is a short window**, and 28 churn events is a small sample.

## Data issues found and how they were handled
- **Mobile session length is logged in seconds** (median about 1,270 vs 23 for web). It was divided by 60. Uncorrected, it creates the false "session length way up".
- **One 5,000-seat account** (Orbis Health Systems) makes up about half of all active users. Means are shown without it. It looks like a real customer, so it was kept for churn.
- **October is a partial month** (through Oct 15). Sessions are compared per day.
- **Free-plan usage is missing from September onward.** Mixing it in would make average active users appear to jump from 36 to 50 (Aug to Sep, excluding Orbis), purely because small Free accounts drop out of the average.
- **14 duplicate rows** were dropped. These included copies that differed only in name capitalisation or a trailing space. Region "NA" means North America and was kept as a region, not treated as missing.
- **Row counts:** 577 raw, 563 after dedupe (148 accounts × up to 4 months). All 148 accounts were used for churn and 77 for the paid-plan trend.

## Method
Churn is measured per account: churned in any month from August to October. "Used AI Assist" means used it in any month. A stricter check, prior-month use against next-month churn, also showed no difference (7% vs 7%). Session length is in minutes. The headline numbers were recomputed with a separate script and match. Files: `work/clean_account_months.csv`, `work/accounts.csv`, `work/churn_panel.csv`.
