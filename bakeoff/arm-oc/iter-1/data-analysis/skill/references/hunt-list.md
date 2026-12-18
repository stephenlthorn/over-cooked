# Hunt list

The traps that make a CSV say something it does not. For each: how it shows up, how to detect it, what correct handling looks like, and the look-alike you must leave alone. `[profile: kind]` means `scripts/profile_csv.py` raises a flag of that kind; the flag is a lead, so open the example rows before acting.

Sources are in `recipe-card.md`. Riley = Google "Good Data Analysis"; Quartz = Quartz Guide to Bad Data; Leek = Elements of Data Analytic Style checklist.

## A. Rows that should not be counted (or counted once)

**A1 Exact duplicate rows** (Quartz). A double export or re-run appends the same rows. Shows up as identical lines, often in a block. `[profile: duplicates]`. Handle: drop the extra copies, report "removed N exact duplicates". If the file has a unique ID and the ID repeats with identical content, that is proof.

**A2 Near-duplicates** (Quartz, inferred). Same record, not byte-identical: ID differs only in case, spaces or dashes; timestamp re-stamped by seconds; trailing whitespace in a name. A plain drop-duplicates misses them. `[profile: duplicates]` (normalized and ID-collision checks). Handle: define the record key (the ID, or the business key such as customer + amount + date), normalize it, keep one row per key, report the count and the rule. When the copies differ in a meaningful field (amount, status), say which version you kept and why (latest status is usual).

**Look-alike: legitimate repeats.** Two rows identical except for different IDs, or the same customer buying the same thing twice on one day, or line items sharing an order ID, are usually real. `[profile: look-alike]`. Keep them unless there is positive evidence of double entry (same timestamp to the second plus a known re-import, for example). Say you checked and kept them.

**A3 Test, demo and internal records** (inferred; Riley's "count what filtering removes" applies). Emails at test/example domains, "TEST" in a subject, QA queues, the company's own email domain, accounts named demo/sandbox, one account whose records all behave identically and implausibly. `[profile: test-data]` lists markers and the top email domains: scan the domain list for the company's own domain (it is often a domain that is neither a customer nor a free-mail provider and whose rows behave unlike everyone else's). Handle: exclude, report the count and the rule. Look-alike: a real customer or product whose name happens to contain a word like sample or demo.

**A4 Mixed record types** (Quartz "intermingled" data; double-counting is a known agent failure). Records of a different type than the metric needs: lost opportunities with won ones, cancelled orders with completed ones, returns as negative rows, total/subtotal rows, header rows repeated mid-file. `[profile: record-types, structure]`. Handle: decide from the question which types belong in the metric (a size or value metric usually means completed/won records only; a rate needs an explicit denominator), filter, report counts of each type removed. Look-alike: a follow-on record that adjusts an earlier one (an amendment, a partial return) is real, not a duplicate.

## B. Values that are not what they look like

**B1 Mixed units with a unit column** (Quartz "units not specified"; Leek: record units). A `duration_unit` column with sec / min, a `currency` column with USD / EUR, a `size_unit` column with KB / MB. `[profile: units]`. Handle: convert every value to one unit before any aggregate; state the unit in every number in the memo. Currencies: never sum or average across currencies. With no exchange rate in the data, report per currency or the dominant currency only, and say so; if you use a rate, state it as an assumption.

**B2 Mixed units hidden in magnitude** (inferred from Quartz units entry). No unit column, but one source, import path, owner or period is ~60x, 100x, 1000x or 1024x the rest: cents stored where dollars are, seconds vs minutes, a legacy importer. `[profile: units]` (magnitude clusters, per-category medians near a unit factor). Handle: confirm with a second signal (a `created_via`/`source` column, a date when the system changed, values ending in 00), convert that group, report the count and the evidence. Do not "correct" a single large value with no group pattern; that is B6.

**B3 Missing values in disguise** (Quartz "zeros replace missing values", "suspicious values"). 0, -1, 999, 9999, "N/A", "-", blank, all in one column. `[profile: sentinel, missing]`. Handle: treat as missing; exclude from averages and say how many; check whether the missingness itself is informative (a sentinel in a time-to-event column often means the event never happened, which belongs in the rate, not in the average time). Look-alike: a real 0 (a same-day event, a user with no activity) and a legitimately blank field (an optional survey nobody answered is missing, not a score of 0).

**B4 Numbers stored as text** (Quartz). "$1,200", "1.2K", "12%", "(300)" for negative. `[profile: format]`. Handle: parse explicitly; check nothing became NaN silently (compare non-blank counts before and after).

**B5 Label variants** (Quartz "spelling is inconsistent"). "US", "U.S.", "united states", "United States"; trailing spaces; case; abbreviations. `[profile: labels]`. Handle: build an explicit mapping, print it in the analysis output, report how many rows were relabelled. Look-alike: categories that look similar but are distinct business units (two territories with overlapping names, "Pro" vs "Pro Plus", two statuses the system treats differently). Merge only what clearly means the same thing; when unsure, keep separate and say so. Note "NA" is parsed as missing by many tools; check it is not North America.

**B6 Real extreme values** (Riley "consider outliers"; Quartz "inexplicable outliers"). One order 25 times the typical size; one case open for months. `[profile: skew, outliers]`. Handle: open the row. If nothing says it is an error, keep it, and show the answer with and without it (or use the median) so one record does not set the headline. Never delete a real record to make a chart look nicer; never present a mean that one record drives without saying so.

**B7 Dates** (Quartz "date formats are inconsistent"). ISO in most rows, m/d/Y from one channel; d/m vs m/d ambiguity; some timestamps with time zones, some without; Excel/Unix epoch dates (1900, 1970). `[profile: dates]`. Handle: parse each format explicitly (the profiler says which order the evidence supports); re-bucket by month after parsing; report how many rows needed it. A row parsed into the wrong month moves a before/after comparison.

## C. Rows that are missing, or not comparable

**C1 Partial periods** (Riley "check consistency over time"; Quartz "timeframe manipulated"). The export ends mid-month, so the last month looks like a collapse. `[profile: coverage]`. Handle: compare full periods only, or compare per-day rates; say the last period is partial and how many days it covers.

**C2 Immature outcomes** (inferred). Outcomes that take time to happen (anything measured "within N days", returns, resolution, churn) are under-counted for recent rows. `[profile: coverage]` (blank outcome dates). Handle: first test whether it is happening here: take the file's last date as the as-of date, find rows younger than the outcome window, and compare their outcome rate with older rows of the same group. If recent rows clearly lag, leave them out of the trend (or mark them) and report the answer with and without them. If they do not lag, keep them and say you checked. Dropping rows for immaturity is a filter like any other: it needs evidence, a count, and a with/without comparison; it must never quietly shrink one side of the comparison.

**C3 Selection in the export** (Quartz "sample is not random"; Riley "acknowledge filtering"). Only resolved tickets, only closed deals, only active users, only one region. Recent periods then look faster/better because the slow cases are not done yet. `[profile: coverage]` when every row has a close/resolve date. Handle: you cannot fix it from the file. Say what population is missing, which way it biases the answer, and what to pull (e.g. "export including open tickets").

**C4 Coverage that changed** (Riley "check what should not change"). Row counts per period or segment jump because a source was added or a filter changed. Handle: print counts per period and segment before the main comparison; explain any jump before attributing a change to the thing the boss asked about.

## D. Summaries that hide what is going on

**D1 Averages over skewed data** (Riley "look at distributions"; Quartz "use medians"). Durations, order or deal sizes, usage counts: a few huge values pull the mean. `[profile: skew]` (mean/median ratio, top-1% share). Handle: report median (and p75/p90 if the tail matters) as the headline, mean only with the caveat; if the boss asked for "average", give the median as the figure to use and the mean beside it, and say why.

**D2 Mix shift / Simpson's paradox** (Riley "watch for mix shifts"). The pooled rate falls while every segment rises, because the share of a low-rate segment grew. Handle: whenever comparing two groups or periods, slice by the obvious segments (plan, customer segment, channel, region, source) with `stats.mix_check`; if segment shares moved, report per-segment results and the re-weighted comparison, and say the pooled number is misleading.

**D3 Noise and small groups** (Riley "consider noise", "practical significance"; Quartz "margin of error"). A 4-point difference on 60 rows is noise. Handle: give n beside every rate; use `stats.prop_diff` or `stats.boot_diff` for the comparison the answer rests on; say "not distinguishable from noise" when the interval includes zero, and do not call that "no effect" either (absence of evidence). Do not rank groups with n under ~30 without that caveat.

**D4 Ratios with hidden definitions** (Riley "define ratios precisely"). "Conversion rate" could be conversions / visitors, / sign-ups, or converted revenue / pipeline; "time to complete" is conditional on being completed. Handle: state numerator and denominator in the memo; pick the definition the question implies; if two reasonable definitions disagree, show both.

**D5 Many slices, one winner** (Riley "spurious correlations"; Gelman's forking paths). Slice twenty ways and one slice will look significant. Handle: name the comparison that answers the question before slicing; findings that turned up only in slicing are labelled "worth checking, not established".

## E. Conclusions the data cannot carry

**E1 Before/after is not cause** (Riley "correlation is not causation"; Leek "if not randomized, avoid causal language"). A launch, price change or promo in the middle of the data coincides with everything else that changed then (season, mix, marketing). Handle: say "after X, Y changed by Z" not "X caused Z"; list the specific alternative explanations visible in the data (mix shift, season, a new channel); say what would establish cause (a holdout, a randomized test, a comparison group that did not get X).

**E2 Missing context** (Quartz "provenance", "field names ambiguous"). The file cannot tell you targets, what "Closed" means vs "Resolved", or whether a field was redefined. Handle: say what you assumed, in one line, under what this can't tell us.

## F. Over-reach (the opposite failure)

**F1 Fixing what is fine.** Dropping legitimate repeats, deleting a real big value, merging distinct categories, filling blanks with zeros, cutting a period for a problem you assumed rather than observed. Each "fix" must cite evidence found in this file; if there is none, leave the data alone and mention the check. Any filter that removes more than about a tenth of one side of the comparison gets a with/without line in facts.txt.

**F2 Burying or refusing the answer.** A memo that lists twelve caveats before the answer, or says "the data is too messy to say" when cleaning yields a defensible number, fails the boss. Clean, then answer, then caveat. Caveats that do not change the answer or the decision do not go in.

**F3 Invented numbers or context** (known agent failure: fabricated figures in prose). Numbers computed in your head, rounded twice, or remembered from a different cut. Every number in the memo must be printed by the analysis script (`check_memo.py` enforces this). No invented benchmarks ("industry average is...") and no invented business reasons.
