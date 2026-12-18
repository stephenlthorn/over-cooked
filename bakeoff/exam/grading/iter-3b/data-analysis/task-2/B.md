# Typical ticket resolves in 14 hours; the chatbot's effect on CSAT and volume is unproven

**Bottom line:** For the slide, use a **median resolution time of 14 hours** (half of tickets resolve faster). The raw export's average is 207 hours, but that number is wrong: phone tickets are recorded in minutes. Corrected, the average is 24 hours. CSAT did rise after 1 October, but fewer customers answered the survey and other things changed at the same time, so the data cannot credit the chatbot. Tier 2 is actually faster than Tier 1 on every kind of ticket, so moving two of Tier 2's three people would be risky. November volume is not falling: tickets per day are flat.

## What the data shows
- **Resolution time** (524 resolved tickets, Sep 1-Nov 18): median 14.3 h, mean 23.6 h, 90th percentile 57 h. 64% close within 24 h and 86% within 48 h. Suggested slide line: "Median 14 h; 86% resolved within 2 days."
- **CSAT:** The average score went from 3.82 in September (107 responses) to 4.12 in Oct-Nov (119 responses). The range on that +0.3 is roughly 0.0 to +0.6, so the gain is modest and uncertain. Over the same period the response rate **fell from 55% to 35%**. Email scores rose (+0.4) as well as chat (+0.3).
- **Tier 1 vs Tier 2:** Tier 1's overall median (10.5 h vs 21.9 h) reflects the work it gets, not its speed. Tier 1 handles mostly billing and login tickets, which are quick. Tier 2 handles mostly integrations, mobile, and reporting tickets. Comparing like for like, Tier 2 is faster:

| Ticket type | Tier 1 median (n) | Tier 2 median (n) |
|---|---|---|
| Integrations | 58 h (29) | 32 h (68) |
| Reporting | 36 h (45) | 23 h (41) |
| Mobile App | 30 h (50) | 19 h (42) |

  Tier 2 is three people (D. Mensah, S. Lindqvist, R. Takahashi) carrying about 60 tickets each. Moving two of them would leave one person on the hardest queue.
- **Volume:** 6.6 tickets per day in September, 6.9 in October, and 6.9 in November 1-18. November only looks low because the export stops on the 18th. Weekly counts hold steady at 45-55 apart from one spike in mid-October: 14 "SSO error" tickets in the week of Oct 12.

## What this data can't tell us
- **Whether the chatbot raised CSAT.** This is a before/after comparison with no control group. The 20-point drop in survey responses means the people answering may be a happier subset. Email scores rose as much as chat. If the bot only handles chat, that points to something broader than the bot. A defensible board line is: "CSAT among respondents rose from 3.8 to 4.1 after launch; we're testing how much is the bot." To measure the bot properly, route a random share of chats around it for a few weeks.
- **Deflection.** Conversations the bot settles never become tickets, so this export can't count them. What it can show is that ticket volume didn't fall. The bot's own logs would show deflections.
- **Why Tier 2 reopens more** (8% vs 4%) **and scores lower on CSAT.** These are probably harder tickets, but the export can't confirm that.

## Data issues found and how they were handled
- **Phone resolution times are in minutes, not hours** (all 62 phone tickets, confirmed against the timestamps). They were converted. This is what pushed the raw mean to 207 h.
- **5 feature-request tickets were auto-closed by the system** after about 60 days. They were excluded from resolution and team figures because they are not resolutions. Including them moves the mean to 37 h and the median to 15 h.
- **11 exact duplicate rows** were dropped.
- **8 tickets are still open** (created Nov 16-18). They were left out of resolution figures. All of them are recent, so this flatters November slightly.
- Priority labels came in two schemes (P1-P4 and words, mixed case) and were mapped to Urgent, High, Normal, Low.
- **Row counts:** 548 raw, 537 after dedupe, 532 after excluding auto-closes, 524 with a resolution time.

## Method
Resolution time = resolved_at minus created_at, in hours. Before = tickets created Sep 1-30, after = tickets created Oct 1-Nov 18. CSAT is the mean of 1-5 responses. Ranges are bootstrap 95% intervals. Headline numbers were recomputed with a separate script and match. Cleaned data: `work/clean.csv` (excludes auto-closes) and `work/clean_all.csv`.
