# Resolution time, chatbot CSAT, tiers and November volume (1 Sep to 18 Nov 2026)

**Bottom line:** Use **14.3 hours median resolution time** (n=524 resolved tickets, 1 Sep to 18 Nov). The mean, 23.6 h, is tail-driven. Don't credit the chatbot with the CSAT jump: Tier 2 tickets stopped getting CSAT scores on 1 Oct, and on Tier 1 alone the change is not distinguishable from noise. November volume isn't falling.

## What we found
- **CSAT:** it rose from 3.82 (n=107) to 4.12 (n=119). But on 1 Oct, Tier 2 tickets (avg 3.53) stopped collecting CSAT: 0 of 116 after, against 38 of 63 before. On Tier 1 alone, CSAT moved from 3.99 to 4.12 (+0.13, 95% CI -0.18 to +0.45).
- **Tiers:** pooled, Tier 1 is faster (median 10.5 h, n=347, vs 22.0 h, n=177). But Tier 1 mostly gets quick billing/login tickets. On like work, Tier 2 is faster in all 5 product areas (Integrations 31.8 h vs 58.4 h) and in 13 of 16 shared subjects. Tier 2 has only 3 agents and handles 68 of the 97 Integrations tickets. Moving two is risky.
- **Volume:** November covers only 18 days. Its 6.89 tickets/day is in line with Sep-Oct's 6.69 (difference +0.20/day, 95% CI -1.89 to +2.35).

## Data issues fixed
Started with 548 rows; analysed 537 (524 resolved for timing).
- 11 exact duplicate rows removed.
- All 61 resolved Phone tickets had resolution_hours stored in minutes (60x the timestamp gap) and were converted. Unconverted, the mean reads 206.9 h.
- 5 auto-closed feature requests (agent "system", 1,305-1,474 h) were excluded from timing. 8 open/pending tickets have no resolution time.
- Priority case variants merged; P1-P4 kept separate (mapping unknown).

## What this can't tell us
- Chatbot effect: to establish it, ask why Tier 2 surveys stopped, and run a holdout with the bot off for a random share of tickets.
- Deflection: no bot conversations are in this export. Pull the bot's logs (sessions vs tickets).
- The CSAT response rate fell from 55.2% to 35.2%. Compare responders with non-responders before relying on the score.

## Method
`analysis.py`, with output in `facts.txt`. Resolution = resolved_at minus created_at in hours, for resolved, non-system tickets. CSAT before/after split on created_at 1 Oct; mean difference with bootstrap CI. Tier comparison: medians within product area and within subject. Volume: tickets per calendar day.
