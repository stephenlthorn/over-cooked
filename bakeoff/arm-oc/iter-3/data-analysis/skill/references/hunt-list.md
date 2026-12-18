# Hunt list

The ways a CSV makes an analysis say something false. For each: how it shows up, how to detect it, the correct handling, and the look-alike to leave alone. `[profile: x]` means `scripts/profile_csv.py` prints a `[FLAG x]` or `[LEAD x]` line for it. A flag is a lead: open the rows it names before you act, and act only on evidence from this file.

Every item you act on goes in the memo's "What I cleaned" table with a row count. Every class you checked and found clean goes in "What I checked". The reader was burned before; they need to see both.

## A. Rows counted wrongly

**A1 Exact duplicates.** A re-export or double import appends the same rows. `[profile: duplicates]`. Drop extra copies; report the count.

**A2 Near-duplicates.** Same record, not byte-identical: ID differs only in case, spaces or dashes; trailing spaces; a timestamp re-stamped by seconds. Plain drop-duplicates misses them. `[profile: duplicates]` (normalized-cell and normalized-ID checks). Build a normalized key (strip, lowercase, remove separators) and dedupe on it. If copies differ in a meaningful field (status, amount), keep one by a stated rule (usually the latest) and say so.
Look-alike: rows that match on everything except the ID (same customer buying the same item twice, two tickets with the same subject, line items of one order). `[profile: look-alike]`. Keep them unless there is positive evidence of double entry. Say you checked.

**A3 Test, demo, QA and internal records.** Test emails or domains, "test"/"QA"/"bot"/"demo" in names or subjects, the company's own domain, accounts whose rows all behave identically. `[profile: test-data]`. Run the regex on every text column, not just one; markers hide in different columns (email, name, subject, account, agent). Exclude all of them; report the count and the rule.
Look-alike: a real customer whose name contains such a word ("Demo Dynamics Ltd", "Test Kitchen Co") or whose rows behave normally. Exclude on a marker plus behaviour, not on a substring alone.

**A4 Mixed record types.** Refunds, credits, cancellations, lost deals, subtotal rows, header rows repeated mid-file. `[profile: record-types, structure]`. From the question, decide which types belong in the metric (revenue usually nets refunds; a count of orders usually excludes cancelled; a win rate needs won plus lost in the denominator). State the rule and the count of each type.
Look-alike: an amendment or partial return that adjusts an earlier record is real, not a duplicate.

## B. Values that are not what they look like

**B1 Unit or currency column.** `duration_unit` = sec/min, `currency` = USD/EUR. `[profile: units]`. Convert to one unit before any aggregate. Never sum or average across currencies; if the file has no rate, report per currency (or the dominant one) and say so; if you use a rate, state it as an assumption.

**B2 Units hidden in magnitude.** No unit column, but one source, channel, importer or period is ~60x, 100x, 1000x the rest (cents in a dollars column, seconds in a minutes column). `[profile: units]` (magnitude by category, decimal-place mix). Confirm with a second signal (a source column, a change date, all whole numbers) before converting the group; report count and evidence.
Look-alike: a segment that is genuinely bigger (enterprise vs SMB deal sizes run 10-50x apart with a smooth spread, not a clean factor). Do not convert a group without a second signal, and never "fix" a single large value: that is B6.

**B3 Missing values in disguise.** 0, -1, 999, "N/A", "-", blank. `[profile: sentinel, missing]`. Treat as missing; exclude from averages and say how many. Ask whether missingness carries meaning: a blank resolution date usually means not resolved yet (see C2), a blank satisfaction score means no response (self-selected; do not average it as if everyone answered).
Look-alike: a real 0 (same-day resolution, a user with no activity, a free plan's price). "NA" may be North America.

**B4 Numbers stored as text.** "$1,200", "1.2K", "(300)", "12%". `[profile: format]`. Parse explicitly; compare non-blank counts before and after so nothing silently became missing.

**B5 Label variants.** "US", "U.S.", "us "; "Enterprise" vs "enterprise". `[profile: labels]`. Map explicitly, print the mapping, count relabelled rows.
Look-alike: labels that look alike but are different things ("Pro" vs "Pro Plus", two regions with similar names). Merge only what clearly means the same; when unsure, keep separate and say so.

**B6 Real extreme values.** One order 30x typical; one ticket open for months. `[profile: outliers, skew]`. Open the row. If nothing shows it is an error, keep it and show the answer with and without it (or lead with the median). Never delete a real record to tidy a result.

**B7 Dates.** Mixed formats, d/m vs m/d, time zones, epoch dates. `[profile: dates]`. Parse each format explicitly using the order the evidence supports; re-bucket after parsing. A row in the wrong month moves a before/after comparison.

**B8 Impossible combinations.** End before start, resolved without a resolution date, negative durations, ages of 200. `[profile: logic]`. Count them; exclude from that calculation (not from the whole file) and say so.

## C. Rows missing, or periods not comparable

**C1 Partial periods.** The export ends mid-month, so the last month looks like a drop. `[profile: coverage]`. Compare full periods, or per-day rates; name the partial period and its days.

**C2 Immature outcomes (censoring).** Outcomes that take time (resolution, conversion within N days, churn, delivery, returns) are under-counted or look faster for recent rows, because the slow cases have not finished. `[profile: coverage]` (blank outcome by month; the typical outcome lag). Test it: with the file's last date as as-of date, compare recent rows' outcome rate and timing with older rows. If recent rows lag, restrict the comparison to rows old enough to have had the full window (cohorts created at least the p90 lag before the as-of date), and show the answer with and without the restriction. Averaging only the finished cases of a recent period makes it look better than it is.

**C3 Selection in the export.** Only closed tickets, only won deals, only active users, only one region. `[profile: coverage]` when every row has an outcome. You cannot fix it from the file: say which population is missing, which way it biases the answer, and what export would fix it.

**C4 Coverage changed.** Row counts per period or segment jump because a source was added or a filter changed. Print counts per period and per segment before the main comparison; explain any jump before attributing a change to the thing the boss asked about.

## D. Summaries that hide what is going on

**D1 Averages over skew.** Durations, order values, usage counts. `[profile: skew]`. Lead with the median (and p90 if the tail matters); give the mean beside it with the reason. If the boss asked for "the average", give both and say which to use.

**D2 Mix shift (Simpson's paradox).** The pooled number moves because the share of segments moved, while within segments it did the opposite or nothing. Whenever comparing two groups or periods, slice by the obvious segments (plan, tier, priority, channel, region, product) with `stats.mix_check`. If shares moved, report per segment and the re-weighted figure, and say the pooled number misleads.

**D3 Noise and small groups.** A few points on a few dozen rows is noise. Give n beside every rate; use `stats.prop_diff` / `stats.boot_diff` on the comparison the answer rests on and `stats.verdict` to word it. "Not distinguishable from noise" is not "no effect". Do not rank groups under ~30 rows without that caveat.

**D4 Wrong metric for the question.** The question asks customer wait time and the code measures shipped-to-delivered; it asks revenue and the code counts orders; a rate with an unstated denominator. Before computing, write the metric as numerator / denominator over which rows and which time interval, and check each column used matches the words of the question. If two reasonable definitions disagree, show both.

**D5 Silent row loss in the calculation.** Group-bys and means that skip blanks, joins that drop rows, filters applied in one place and not another. Print n for every figure in facts.txt, and reconcile: raw rows - each exclusion = analysed rows.

**D6 Many slices, one winner.** Slice twenty ways and something will look significant. Name the comparison that answers the question before slicing; anything found only by slicing is "worth checking, not established".

## E. Conclusions the file cannot carry

**E1 Before/after is not cause.** A launch, price change or process change mid-file coincides with season, mix and everything else. Write "after X, Y changed by Z", not "X caused Z"; name the alternatives visible in the data; say what would establish cause (a holdout, a comparison group that did not get X, a randomized test). The same holds between groups: a channel, plan or team that scores better may simply attract different customers. Unless the comparison is randomized, say the difference describes who came through each group, not what the group does, and keep that limit on page one when the question is "which one should we invest in or cut".

**E2 Question the file cannot answer.** No comparison group, no cost or margin data, no history before the export (a single period cannot show a trend), no data on the people who left. Say so up front in the answer, give the part that can be answered, and say what data would answer the rest.

**E3 Proxy metrics.** Time spent, clicks or tickets as stand-ins for value, satisfaction or quality: more time in a feature can mean value or friction. Recorded is not realized: invoiced is not collected, ordered is not delivered, signed up is not active. Say what the metric measures and what it does not.

## F. Over-reach (the opposite failure)

**F1 Fixing what is fine.** Dropping legitimate repeats, deleting a real big value, merging distinct categories, filling blanks with zeros, cutting a period for a problem you assumed. Each fix cites evidence from this file. Generic routines that drop rows without naming the issue are a known agent failure: never drop rows you cannot describe.

**F2 Burying or refusing the answer.** Twelve caveats before the answer, or "the data is too messy" when cleaning yields a defensible number. Answer, then support, then limits. A limit goes in the memo only if it could change the answer or the decision.

**F3 Invented numbers or context.** Numbers computed in your head, remembered from another cut, or rounded twice; industry benchmarks; business reasons the file does not show. Every number comes from facts.txt (`check_memo.py` enforces it).
