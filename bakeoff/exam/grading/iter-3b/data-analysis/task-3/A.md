# AI Assist users do not churn less once plan is accounted for, and paid-account engagement is flat: the session-length jump is a measurement change

**Answer:**
1. **AI Assist and churn: cannot confirm.** Accounts that ever used AI Assist churned 14.5% (8 of 55) vs 21.5% (20 of 93) for the rest, but that gap is mostly plan: AI users are mainly Business and Team accounts, and Free accounts churn most. Within each plan, AI users churned at the same rate or slightly more. This file gives no sign that turning it on by default would cut churn.
2. **Active users per account: typical (median) 18, average 36.4** in July, the last month nearly every account reported usage (n=145), leaving out one 5,000-seat account (Orbis Health Systems); with it the average is 69.4. The single average hides three different businesses: typical Free account 3 active users, Team 21, Business 109.
3. **Engagement is flat, not growing, for paid accounts.** On the 78 Team and Business accounts reporting every month, active users went 9,204 in July to 9,242 in October. Session length is steady at about 22 minutes; the apparent jump is because the mobile app reports in seconds and more accounts moved to it. October looks low only because the export ends Oct 15.

## What the data shows

- **Churn by plan, AI users vs others** (account level): Free 37.5% (n=8) vs 30.8% (n=52); Team 13.6% (n=22) vs 10.7% (n=28); Business 8.0% (n=25) vs 7.7% (n=13). Month by month (Aug to Oct), AI users churned 7.3% a month vs 6.6% for the rest. No gap is bigger than normal variation, so a small benefit is not ruled out, but nothing here shows one. The "ever used" comparison also flatters AI: it only appeared in August, so accounts that churned early had little chance to use it. Suggestive.
- **Session length:** accounts that moved to the mobile app show a jump of 60.4 times in the same month, the seconds-to-minutes factor. Converted, the typical session is 22.1 minutes in July and 22.6 in October, while the mobile app's share of accounts rose from 11.5% to 37.8%. Established.
- **The all-account average active users rose (69.4 in July to 107.8 in October) only because 40 still-active accounts in September and 36 in October, nearly all Free, stopped reporting usage.** Small accounts dropping out raises the average.

## What this can't tell us

- **What default-on would do.** Accounts chose to use AI Assist, so this says nothing about forcing it on. Would settle it: turn it on by default for a random half of new or renewing accounts and compare churn after 3-6 months.
- **Longer-run churn.** AI Assist only appears from August, there are 28 churns in total, and October covers 15 days; a real effect of a few points would not show yet. Would settle it: the same comparison with 6-12 months of history.
- **Free account engagement.** Most Free accounts have no usage data from September on, so no Free account is in the trend; if they went quiet, Free engagement is falling. Would settle it: the telemetry gap explained by engineering, or login data for those accounts.
- **Whether Orbis Health Systems is real.** It moves only the average. Would settle it: the billing record for NG-1103.

---

## Appendix: how the numbers were checked

### What I cleaned
Raw rows: 577. Analysed rows: 563 (148 accounts).

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Exact duplicate account-months removed | -8 | small |
| Near-duplicates (same account-month, name differs in case or trailing space) removed | -6 | small |
| Mobile app session length divided by 60 (seconds to minutes) | 95 fixed | removes the whole "session length up" story (raw average 161.8 in July to 478.5 in October) |
| Blank usage treated as missing, not zero | 97 | averages use 466 account-months |

### What I checked and found clean
Region "NA" is North America (kept); 4 Team accounts with zero users all four months kept as real inactivity; no test records; one date format; Business seat counts are a real plan difference.

### Method
Churn: account level (ever used AI) and monthly (churned that month / accounts that month, by AI use that month, Aug to Oct, since no account used AI in July). Newcombe 95% intervals for rate gaps; mix check by plan and by plan and month. Engagement trend on the 78 accounts with usage data every month (44 Team, 34 Business; 4,377 to 4,402 active users without Orbis); sessions per day for October's 15 days. October check: sessions per day on the 78 accounts were 5,117 in October vs 5,215 in September. Cross-check: all-account sessions per day 5,288 in September vs 5,225 in October.
