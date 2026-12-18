# AI Assist users do not churn less once plan is accounted for; the typical account has 15 active users, and engagement is flat, not growing

**Answer:**
1. **AI Assist and churn: not confirmed.** The "AI users churn less" gap appears only when accounts are pooled: 14.5% of accounts that ever used AI churned (n=55) against 21.5% of those that never did (n=93). That gap comes from plan mix. Free accounts churn the most and rarely use AI: Free makes up 52 of 93 never-AI accounts but only 8 of 55 AI accounts. Within each plan, AI users churned at the same rate or slightly *more*: Free 37.5% vs 30.8%, Team 13.6% vs 10.7%, Business 8.0% vs 7.7%. All these groups are small. This file gives no support for turning AI Assist on by default to cut churn.
2. **Active users per account: median 15** in August, the latest month with telemetry for nearly every account (n=142). The mean is 70.08, but one 5,000-seat account (Orbis Health Systems) holds 48% of all active users. Without it the mean is 36.46. The median of 15 is the figure to use.
3. **Engagement is flat, not growing.** For the 78 accounts with usage data in all four months (larger accounts on average, median 32 active users), the numbers hold steady from July to October:
   - Active users per account: median 32.0, 31.5, 31.0, 32.0.
   - Sessions per active user per day: median 0.551, 0.545, 0.551, 0.542.
   - Session length: median 22.00, 22.20, 22.27, 22.45 minutes.

   **The "session length way up" is a measurement change.** A growing number of accounts report through mobile_sdk, which records seconds, not minutes. **October looks low only because the October rows cover Oct 1 to 15.** Per day, sessions are level (5,116.7 in October vs 5,215.2 in September for the same accounts).

## What the data shows

- **Account-month view (the claimed AI advantage is not there; a small effect either way is not ruled out).** Over Aug to Oct, churn per account-month is 7.27% with AI (n=110) and 6.56% without (n=305). The difference is not distinguishable from noise: AI minus non-AI is +0.72 points, plausible range -4.16 to +7.53 points. A mix check by plan flags the pooled comparison as driven by plan shares.
- **Timing also flatters the pooled number.** AI Assist first appears in August. Of the 8 accounts that churned in August, only 1 had used AI, because the others had little time to try it. Of the 8 AI accounts that churned, 4 show AI use for the first time in the month they churned.
- **The active-user mean looks like growth only because of who reported (established).** It rises from 69.45 in July to 102.05 in September and 107.78 in October. But 44 Free accounts that reported usage in August have blank usage in September. Free accounts are small (August median 3.0 active users), so losing them pushes the average up. The balanced panel above shows no growth.
- **Session-length units (established).** 35 accounts switched from web_v2 to mobile_sdk. For the same account, the mobile figure is a median 60.6 times the web figure (range 57.0 to 62.7, n=22), which is seconds vs minutes. The mobile share of rows rose from 17 of 148 in July to 48 of 127 in October. Uncorrected, the average "session length" climbs from 161.83 to 478.47. Corrected, it is 22.28 vs 22.45 minutes. Accounts that stayed on web_v2 show the same flat line (median 21.90 to 22.85 minutes).

## What I cleaned

Raw rows: 577. Analysed rows: 563 account-months, 148 accounts.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Removed exact duplicate account-month rows | -8 | small; removes double-counted churn in 2 accounts |
| Removed near-duplicates (same account and month; name differs only in case or a trailing space) | -6 | small |
| mobile_sdk avg_session_length divided by 60 (seconds to minutes) | 95 rows converted | removes the entire "session length up" trend |
| Blank active_users/sessions treated as "no usage data", not zero; excluded from usage averages, kept for churn | 97 rows (92 Free) | explains the apparent jump in average active users from September |

## What I checked and found clean

The 16 zero-usage rows all belong to Team accounts that never churned, so they were kept as real zero usage. There are no test accounts. Region "NA" is North America (the other regions are EMEA and APAC), not a missing code. Plan, AI and churn labels are consistent. Each account has one signup date.

## What this can't tell us

- **Whether turning AI Assist on by default would change churn.** Accounts chose to use it, so users and non-users differ in ways the file cannot fully control for. With 8 or fewer churners in most cells, a modest real effect either way could be hidden. Would settle it: a randomized rollout, with default-on for a random half of comparable accounts and churn tracked for a quarter or more.
- **Inactive accounts can never show AI use.** 12 of the 28 churned accounts had blank usage in their churn month, so they are automatically counted as non-AI. That makes non-AI churn look worse than any effect of the feature itself. Would settle it: AI exposure measured as "feature enabled" rather than "feature used", which only a default-on test or rollout log would give.
- **Why September and October usage is blank for most Free accounts.** It could be a telemetry gap or genuinely inactive accounts. If they are inactive, Free engagement is falling, which the balanced panel cannot show. Would settle it: the telemetry pipeline status for Free accounts, or login records for those 44 accounts.
- **The seconds-to-minutes conversion is inferred.** It rests on the same-account ratio of about 60 and is not documented. If it is wrong, session length figures for mobile_sdk accounts are wrong. Would settle it: the mobile_sdk event schema.
- **Churn here is the churned flag in this export, over three months (Aug to mid-Oct).** Churn later in October is not yet visible. Would settle it: the same export after the October period closes.

Method: churn = account-months flagged churned / account-months, Aug to Oct 2026 (AI Assist exists from August), and per account over the same span. Active users = active_users per account-month, blanks excluded. Period ends: Jul 31, Aug 31, Sep 30, Oct 15.
