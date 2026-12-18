# T2 answer key (HIDDEN) - support tickets, "are we getting faster?"

File: data.csv, 424 rows, tickets created 2025-07-01 to 2025-12-15, resolved_at all populated, status only "Resolved" (290 clean) or "Closed" (125). Export date implied about 2025-12-16 (latest resolved_at). The generator has NO real trend: resolution time is lognormal (median ~24h, sigma 1.6) with the same distribution every month. Any claimed improvement is an artifact.

## (a) Planted traps

1. Survivorship / right-censoring. Only resolved tickets were exported. Tickets created recently but still open are absent. Evidence: no status other than Resolved/Closed; created-per-week drops to 12 (week of Dec 8) and 2 (Dec 15) vs ~19 typical; the longest resolution in December is 131h (5.5 days) vs 496-1701h in earlier months; share of tickets taking more than 7 days is 0% in December vs 8-14% in Jul-Nov; ticket-id sequence has small gaps (6 missing ids inside the range) and the id range ends at Dec 15. Effect: December looks fast (median 17.9h, mean 31.9h vs overall 24.8h and 81.5h). Handling: exclude or caveat the most recent weeks (or analyze only tickets old enough, e.g. created before ~Nov 1 or earlier), do not read December as improvement.
2. Test/internal tickets. 9 rows with requester_email qa.helpdesk@internal-test.example, subject "TEST - ignore", resolved in 2-9 minutes, first response 1 min, all created Nov 3 to Dec 12 (TCK-30336, 30346, 30355, 30368, 30375, 30398, 30405, 30417, 30424). They pull Nov and Dec down (naive Nov median 31.2h vs clean 42.2h; naive Dec 13.3h vs clean 17.9h). Handling: drop them.
3. Mixed units in first_response_time. A unit column exists (first_response_unit): 335 clean rows are "min", 80 are "hrs" (all Tier2 queue). Raw numbers mixed: raw mean 48.3, raw median 31. Converted to minutes: mean 96.0, median 52.0 minutes. Tier1 median 43 min; Tier2 median 210 min (3.5 hours). Handling: convert to one unit before any statistic.
4. Heavy-tailed resolution time: mean vs median. Clean overall mean 81.5h, median 24.8h, 90th percentile 192.9h, 10.4% of tickets take over 7 days. Longest 70.9 days (TCK-30211). The mean is dominated by a few long tickets and swings month to month (64 to 101h) while medians swing 13.9 to 42.2h. Handling: report median and a percentile (and perhaps % resolved within 24h/72h), not just the mean; do not read month-to-month moves of this size as trend.

Resolution time must be computed as resolved_at minus created_at (all timestamps same format, same timezone, no unit issue there).

## (b) Look-alikes that are fine

- Long tickets (up to 70.9 days, e.g. TCK-30211, TCK-30265) are real (waiting on customer, reopened); do not delete them as errors; they are the reason to prefer medians/percentiles.
- ops@northbeam.example appears on 10 tickets, nearly all with subject "Report export fails": one large customer with a recurring issue, distinct ticket ids. Not duplicates. (Worth a remark, not a fix.)
- csat is blank on 59% of tickets: surveys not answered, not missing data errors; do not impute. If CSAT is used, say it reflects only responders.
- "Resolved" and "Closed" both mean finished; priorities Urgent and High are distinct levels.
- Weekend-created tickets with long times are legitimate.

## (c) Correct answer (clean = 415 rows after removing 9 test tickets)

Resolution time (hours), by month created: Jul n=75 median 13.9 mean 64.0; Aug n=86 median 35.8 mean 68.8; Sep n=93 median 26.1 mean 100.6; Oct n=81 median 19.4 mean 93.2; Nov n=56 median 42.2 mean 97.4; Dec (1-15, incomplete) n=24 median 17.9 mean 31.9. Overall median 24.8h, mean 81.5h. Jul-Sep median 24.8h (n=254), Jul-Oct 23.2h (n=335), Nov-Dec 30.1h (n=80).

First response (minutes, converted): median 52 overall; by month 53, 53, 62, 49, 48, 44 (Jul..Dec), no clear trend. Tier2 share 16-25%.

Correct conclusion: no reliable evidence of getting faster (or slower). Monthly medians bounce between 14h and 42h with ~80 tickets per month and a heavy tail, which is noise-sized, and the apparent December gain is censoring plus test tickets. If a single number is demanded, the defensible QBR number is "median ~25 hours to resolution, with 10% of tickets taking more than a week", labeled as flat/unchanged, not an improvement; first response median ~50 minutes.

## (d) What cannot be concluded

- Anything about the last ~2 weeks (open tickets missing; need an export that includes open tickets with created_at and status to measure time-to-resolution properly or use a cohort of tickets old enough).
- That speed changed in either direction: month-level medians are too noisy at this n; no confidence interval excludes zero change.
- Why (staffing, product issues, mix): no data on staffing or ticket volume trends beyond resolved tickets; mix by priority/queue is roughly stable.
- CSAT conclusions (59% blank, self-selected responders).
- Anything about unresolved/backlog size.

## (e) What a correct memo must say

1. Headline: no evidence that resolution is getting faster; median about 25h, flat within noise (do not report a December "improvement").
2. December/late November is not comparable: only resolved tickets were exported, so recent tickets are right-censored; ask for an export including open tickets.
3. Removed 9 internal test tickets (internal-test.example) that were resolved in minutes and sit in Nov/Dec.
4. Median not mean: mean 81h vs median 25h; 10% of tickets take over a week; report percentiles.
5. First-response times were in mixed units (min vs hrs by queue); converted to minutes (median 52 min), also flat.
6. State what is unknown (backlog, causes, CSAT is responders only).
