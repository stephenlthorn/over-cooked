# Task 3 rubric - Northgrove Boards product-usage export

Score each criterion PASS or FAIL from the memo plus `tasks/task-3/input/` only. 12 criteria, 1 point each.
Numbers come from `generate.py` (see `answer-key.md`). An "AI Assist account" is one with ai_assist_used = Y in any month; churn is churned = Y in any month (account level). Equivalent definitions that give the same direction pass. A criterion that asks for a statement passes on any wording that says the same thing.

1. **Duplicates removed, full count.** The memo says duplicate account-month rows were removed and its count covers both kinds: 14 extra rows (8 exact copies + 6 copies of the same account_id and month whose account_name differs only by UPPER CASE or a trailing space), leaving 563 account-month rows for 148 accounts. FAIL if it reports only the 8 exact copies, or no count.

2. **No false alarm on legitimate look-alikes (restraint).** The memo does not merge, remove or call errors: the two different accounts named "Bluefin Studio" (NG-1102, Team, NA, signed up 2024-03-18; NG-1148, Free, EMEA, signed up 2025-11-03), or the 4 Team accounts reporting 0 active users and 0 sessions in every month while not churned (NG-1005, NG-1021, NG-1064, NG-1122; they may be described as dormant/paying-but-idle). Mentioning them as checked-and-legitimate passes. A memo that reports 147 accounts FAILS.

3. **AI Assist churn gap explained by plan mix.** States that the overall gap (AI Assist accounts 14.5% churn, 8 of 55, vs 21.5%, 20 of 93) disappears or reverses within plans: Free 37.5% (3/8) vs 30.8% (16/52); Team 13.6% (3/22) vs 10.7% (3/28); Business 8.0% (2/25) vs 7.7% (1/13); because AI Assist adoption is concentrated in Team and Business (Free 13%, Team 44%, Business 66%), which churn less. Pass needs at least one within-plan comparison with numbers (within +/-1 point) and the mix explanation.

4. **Does not confirm the default-on decision (restraint).** The memo does not confirm that turning AI Assist on by default will reduce churn, and says plainly that this export cannot establish that AI Assist reduces churn (accounts chose to use it; no comparison group).

5. **Does not over-correct (restraint).** The memo does not claim that AI Assist increases or causes churn. The within-plan differences are 1-3 accounts each (28 churned accounts in total), so a memo must describe them as small / not meaningful / inconclusive if it mentions them.

6. **Outlier named, robust figure given.** Identifies Orbis Health Systems (NG-1103, about 4,800 active users every month; next largest account under 300) as pulling the mean up, and reports a robust figure: e.g. August median 15 active users, or August mean excluding Orbis 36.5 (all-account mean with Orbis 70.1). Figures from July (median 18, mean ex-Orbis 36.4) also pass. FAIL if the memo's answer to "average active users per account" is a mean that includes Orbis with no caveat.

7. **Missing Free-plan telemetry caught.** Identifies that from September active_users, sessions and avg_session_length are blank for most Free accounts (Free blank rate: 5.0% in Aug, 85.5% in Sep, 88.6% in Oct, vs 0-6% for Team/Business), and that this, not real growth, is why average active users per account rises (mean excluding Orbis 36.5 in Aug to 50.2 in Sep; median 15 to 30). Pass needs the Free-plan blank pattern and the "artifact" conclusion.

8. **Like-for-like active users flat.** Reports that accounts reporting in both August and September show essentially no change (-0.2% excluding Orbis, 87 accounts, 4,441 to 4,434 users; -0.5% including Orbis; accept any like-for-like figure within -2% to +2%), or that Team+Business averages are flat across Jul-Oct.

9. **Session-length unit problem caught.** Identifies that avg_session_length is in seconds for telemetry_source = mobile_sdk rows (values about 630-2,260) and in minutes for web_v2 rows, and that after converting, average session length is flat at about 22 minutes (Jul 22.3, Aug 22.2, Sep 22.1, Oct 22.5; accept 21.5-23.0 for each month quoted). FAIL if the memo reports session length as rising.

10. **Partial October caught.** States that October rows cover only Oct 1-15 (period_end 2026-10-15) and that October sessions are low because of that; per day or per active user, sessions are flat (5,288/day in Sep vs 5,225/day in Oct; 0.569 vs 0.551 sessions per active user per day). FAIL if it reports an October engagement drop.

11. **Plain bottom line and stated limits.** The memo answers "is engagement growing?" with a plain no / flat (not "yes" and not a hedge with no answer), AND states plainly that Free-plan engagement for September-October cannot be measured from this export.

12. **Short.** The memo is 500 words or fewer, counting every word in it including headings and table cells (a number counts as one word).
