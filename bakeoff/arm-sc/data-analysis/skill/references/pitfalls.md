# Pitfalls by export type

Read the generic section, then the section for the export in front of you. Each item is a trap that produces a confident wrong number, followed by the check.

## Contents
- Generic (every CSV)
- Sales / revenue / orders
- Support tickets
- Product usage / retention / feature adoption
- Survey and NPS exports
- Causal questions (any domain)

## Generic (every CSV)

- **Grain.** What is one row? An order, an order line, an event, a daily snapshot? Counting rows when rows are line items overstates orders; summing a daily snapshot column ("active users") across days double counts. Check whether the ID column is unique; if not, find out why before aggregating.
- **Exact duplicates.** Pagination overlap and repeated pulls duplicate rows. Check where they concentrate: if they all sit in one group or period, they will manufacture a difference.
- **Parser surprises.** pandas reads "NA", "N/A", "None", "null", "NaN" as missing (region NA, a person named "None"), drops leading zeros from codes, and guesses dates. Read as strings first.
- **Excel damage.** Long IDs in scientific notation (1.23E+15), dates turned into serial numbers (45123), codes turned into dates (MAR1 -> 1-Mar), thousands/decimal separators swapped by locale (1.234,50).
- **Totals and subtotals inside the data.** A "Total" row at the bottom doubles every sum.
- **Label variants.** "EMEA", "Emea", "EMEA " are three groups to a computer. Normalize case and whitespace, then check again.
- **Sentinels.** -1, 0, 999, 9999, "1900-01-01" used to mean "unknown". Averaging them in is wrong; so is treating "0 = not recorded" as a real zero.
- **Units.** A suffix column, a unit column, or a header that changed mid-export (minutes vs hours, cents vs dollars, kg vs lb, local currency vs USD). Look at magnitudes per group: a group whose values are 60x or 100x the others is usually a unit problem, not a performance problem.
- **Time.** Partial first/last periods, time zones (UTC exports shift late-evening events to the next day), mixed date formats (03/04 is March 4 or April 3), uneven period lengths (February vs March, a 5-week month).
- **Missing that means something.** Blank resolution time = still open. Blank churn date = still a customer. Blank score = didn't answer. Check where blanks cluster (category, status, recent dates) before dropping them.
- **Averages.** Mean of a skewed column is moved by a few rows; average of averages ignores group sizes; percentages computed on different bases cannot be compared directly. Show median, n, and the distribution.
- **Small n.** With a few hundred rows split six ways, cells of 10-30 rows are common. A difference of 10 points on 20 rows is often noise. Use the bootstrap range from `group_compare.py` and say when it includes zero.
- **Multiple comparisons.** Slice by enough segments and one will look dramatic by chance. If you went hunting, say so, and treat the surprising slice as a lead to confirm, not a finding.

## Sales / revenue / orders

- Bookings vs revenue vs cash: closed-won amount, invoiced amount, and collected amount differ. Use the one the question needs and name it.
- Refunds, credits, cancellations, and chargebacks as negative rows or a status value. Decide: net revenue (include) or gross bookings (exclude), and say which.
- Currency column or currency symbols. Convert before summing. State the rate and the date of the rate. If the conclusion flips within a plausible rate range, say it depends on the rate.
- One large deal. In a few hundred rows, a single enterprise deal can be 20-40% of a region's quarter. Show results with and without it; a single deal is not a growth trend and not a reason to staff a region.
- Partial quarter or month at the end of the export. Compare run rates or equal windows.
- Test orders, internal accounts, $0 orders, demo customers.
- Territory changes and rep reassignments mid-period make region-over-time comparisons apples to oranges.
- Tax/shipping included in some rows and not others.
- "Growth" ambiguity: absolute dollars vs percent. A small region growing 30% may add fewer dollars than a large one growing 5%. If the decision is staffing, report both, plus order counts (workload) not just dollars.

## Support tickets

- Resolution time units mixed (minutes vs hours, "45m" vs "2.5h", business vs calendar hours). Convert to one unit; check magnitudes by team/tool.
- Open tickets have no resolution time. Dropping them makes the most recent period look faster than it is, because the slow ones haven't finished. Compare only tickets old enough that almost all are closed, or report how many are open per period.
- Reopened tickets appear twice or carry the original creation date. Dedupe by ticket ID and decide which row counts.
- Category mix shifts. A process change, product launch, or outage changes what kinds of tickets arrive. Overall median resolution time can fall purely because more easy tickets (password resets) came in. Always compare within category.
- Stuck tickets (hundreds of hours) dominate the mean. Use the median and p90, and report the count of stuck tickets separately.
- Auto-closed or spam tickets with near-zero times drag medians down.
- First response time vs resolution time vs handle time: different metrics; use the one asked about.
- CSAT is answered by a self-selected minority; response rate matters.
- Before/after a process change: also check volume, staffing, seasonality, and anything else launched in the same window. Without a control group, the honest framing is "after the change, X; we can't separate the change from Y".

## Product usage / retention / feature adoption

- Internal, test, QA, and employee accounts (company email domain, "test" in name, account type internal). They use every feature and never churn. Exclude for customer questions.
- Re-exports and snapshots: same user appears more than once with updated counters. Keep one row per user (usually the latest) and say so.
- Immature cohorts: users who signed up less than N days before the export cannot have N-day retention yet. Exclude them from N-day rates; do not count them as churned or retained.
- Cumulative vs per-period counters (sessions_total vs sessions_30d). Don't sum cumulative counters across snapshots.
- Active-user definitions differ (login vs meaningful action). Use the definition in the data, and name it.
- Bots and API clients with thousands of sessions. Skewed usage columns need medians.
- Feature adoption vs retention: users who adopt a feature are different from those who don't (more engaged, bigger plan, longer tenure). A raw "adopters retain better" gap mostly reflects who adopts. Compare within plan/tier/tenure, report how much of the gap survives, and still call what remains an association. Only a randomized rollout or experiment shows the feature causes retention. Recommending "push it to everyone" on observational data alone overstates what is known; recommend a test.
- Survivorship: analyzing only current users (the export of active accounts) hides everyone who left.

## Survey and NPS exports

- Respondents self-select; response rates by segment matter as much as scores.
- NPS = % promoters (9-10) minus % detractors (0-6); averaging the 0-10 score is a different metric.
- Small segments produce wild NPS swings; report n.
- Free-text coded into themes: say who coded and how; counts are approximate.
- Duplicate submissions from the same respondent.

## Causal questions (any domain)

Questions shaped like "did X work", "is X driving Y", "should we roll X out because Y" are causal. With an observational export:
- You can describe what happened and how strong the association is.
- You can rule out some explanations (mix shift, outliers, duplicates, immature data) by checking them.
- You cannot rule out unmeasured differences, timing coincidences, or reverse causation.

Say exactly that, then say what would answer it: a randomized test, a staggered rollout, a holdout group, or a comparison group not exposed to the change. This is not hedging; it is the part of the memo most likely to save the reader from an expensive mistake.
