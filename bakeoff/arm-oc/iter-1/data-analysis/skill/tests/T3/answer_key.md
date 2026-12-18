# T3 answer key (HIDDEN) - product usage, onboarding v2 and activation

File: data.csv, 525 rows, one per signup, signup_date 2025-09-01 to 2025-11-10. onboarding_version v1 before 2025-10-15, v2 from 2025-10-15 (date-based rollout, not randomized). activated_14d = Y/N. days_to_activate is 999 when not activated. Segments: "Enterprise Trial" and "Self-Serve".

## (a) Planted traps

1. Simpson's paradox / composition shift. Segment mix changed at launch: Enterprise Trial share of signups was 57.2% under v1 and 20.6% under v2 (clean), because the v2 period had a self-serve-heavy signup wave. Enterprise activates at ~75%, self-serve at ~30%, so pooled rates reverse. Detect: group by segment, compare segment shares by version.
   - Pooled, naive (all 525 rows): v1 54.6% (185/339), v2 48.4% (90/186): v2 looks 6.2 points worse.
   - Pooled, after removing internal rows: v2 45.1% (79/175), 9.5 points worse.
   - Within Enterprise Trial: v1 73.2% (142/194), v2 80.6% (29/36), +7.4 pts (95% CI about +/-14).
   - Within Self-Serve: v1 29.7% (43/145), v2 36.0% (50/139), +6.3 pts (about +/-11).
   - Segment-standardized difference (clean): +6.8 pts, 95% CI about +/-8.8 (i.e. -2 to +16). Direction positive in both segments, but not statistically distinguishable from zero.
2. Missing values coded as 999. days_to_activate is 999 for all 250 non-activators. Naive mean: v1 455.5 days, v2 516.5 days (nonsense, and "worse"). Correct: among activated (clean), v1 mean 3.0 days, median 2 (n=185); v2 mean 2.0, median 1 (n=79). Handling: treat 999 as missing/censored; do not average it. Also note this comparison conditions on activation, so it is not clean either (v2 activates a larger share in each segment).
3. Internal/test accounts. 11 rows with email_domain "ourco.com" (the company itself, e.g. U40344, U40350, U40352), all v2, all Self-Serve, signup Oct 15-25, all activated Y in 0-1 days with 20-40 sessions in week 1. Detect: unfamiliar-looking domain that is the company's own, 100% activation, session counts far above everyone else. Handling: exclude.
   - Raw (internal included): v2 pooled 90/186 = 48.4%; v2 Self-Serve 61/150 = 40.7%; v2 Enterprise 29/36 = 80.6%.
   - Clean: v2 pooled 79/175 = 45.1%; v2 Self-Serve 50/139 = 36.0%; v2 Enterprise 29/36 = 80.6%.
   - Removing them lowers v2 self-serve by 4.7 points and shrinks the apparent within-segment self-serve gain from +11.0 to +6.3 points.

## (b) Look-alikes that are fine

- days_to_activate = 0 (71 users, 13%): same-day activation is real, not a missing value (unlike 999).
- Many users share an email_domain (gmail.com 108, outlook.com 35, soylent.org 21, wonka.biz 21 ...): teammates at the same company or personal webmail, distinct user_ids, not duplicates. user_id is unique (no duplicate rows in this file).
- Low enterprise n in v2 (36) is a precision issue, not an error.
- sessions_first_7d of 0-1 for non-activators is real.

## (c) Correct answer

Pooled activation fell (about 55% to 45%) but that is composition; within each segment activation is higher under v2 by about 6-7 points, and standardized across segments about +6.8 points (95% CI roughly -2 to +16). So: the data are consistent with a modest improvement but cannot confirm it. Time-to-activate among those who activate is shorter under v2 (median 1 vs 2 days) but is conditional on activating. Time to activate must exclude the 999 sentinel.

## (d) What cannot be concluded

- Causation: v2 was rolled out by date, not randomized. Anything else that changed Oct 15 (the marketing wave that brought self-serve users, seasonality, pricing, product changes) is confounded. Segment mix changed at the same time.
- Statistical significance of any version effect; every interval includes zero.
- Anything about enterprise v2 with confidence (n=36).
- Long-run retention or revenue; only 14-day activation is measured.
- Unobserved within-segment differences in user quality (traffic source).

## (e) What a correct memo must say

1. Naive pooled result (v2 worse, 48% vs 55% or 45% vs 55%) is a composition artifact; show per-segment rates and the segment mix shift (Enterprise 57% to 21%).
2. Within segments v2 is higher by about 6-7 points in both, standardized +6.8 (CI about -2 to +16): promising, not proven.
3. Removed 11 internal ourco.com accounts that were all v2, all activated; and treated 999 as "not activated/missing", not a number.
4. No randomization: before/after by date, with a simultaneous change in who signs up; cannot attribute to the flow.
5. Recommend an A/B split or holding segment mix constant to confirm; say what the sample can and cannot establish (enterprise n=36).
