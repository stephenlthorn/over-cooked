# Typical resolution time is 14.3 hours; the CSAT jump, the Tier 1 speed edge and the November drop are all artifacts of how the data was collected

**Answer:**
1. **Resolution time for the slide: 14.3 hours** (typical ticket, n=524 resolved by people, Sep 1 to Nov 18). 63.7% are resolved within a day. The average is 23.6 hours because a few long tickets pull it up; use 14.3. The raw export's average reads 206.90 hours because phone durations were stored in minutes.
2. **Chatbot and CSAT: no, not supportable.** The rise (3.82 to 4.12) comes from a change in who is scored: none of the 116 Tier 2 tickets created since Oct 1 has a score, and Tier 2 scored lowest before that. Tier 1 alone went from 3.99 to 4.12, within normal variation.
3. **Moving two Tier 2 people to Tier 1: not supported.** Tier 2 looks slower (21.9 vs 10.5 hours) only because 85.3% of its tickets are in the slow product areas; within each product area Tier 2 is faster. And it would leave one person with all 179 Tier 2 tickets, where Tier 1 agents carry 88.2 each.
4. **November volume is not falling.** November runs 6.89 tickets a day vs 6.90 in October; the export just ends on Nov 18. Chat tickets, the channel the bot sits in, are flat too (2.63, 2.97, 2.56 a day Sep to Nov), so nothing here shows deflection.

## What the data shows

- **Tier 2 is faster on like-for-like work** (typical hours, Tier 1 vs Tier 2): Integrations 58.4 vs 31.8 (n=29 vs 68), Reporting 36.0 vs 22.7 (n=45 vs 41), Mobile App 29.6 vs 18.7 (n=50 vs 42). Each gap is bigger than normal variation; Billing and Login gaps are small (under 2 hours) but lean the same way. Established. Tier 2 does reopen more often (8.5% vs 4.3%), a gap within normal variation.
- **CSAT coverage collapsed.** The response rate fell from 53.8% (n=199) to 35.2% (n=338), and Tier 2 tickets last got a score on Sep 30. Established.
- **Volume is flat.** Days 1-18: September 127, October 120, November 124 tickets; weekly counts held between 42 and 59. Established.

## What this can't tell us

- **Whether the chatbot changed satisfaction at all.** Even Tier 1's small rise has no comparison group, and fewer customers are answering. Would settle it: restore the Tier 2 survey and route a random share of chats around the bot for a month.
- **Whether the bot deflects tickets.** The file has only tickets that reached people, so we cannot see conversations the bot closed, and flat volume could still hide deflection offset by growth. Would settle it: the bot's conversation log with outcomes, plus customer counts per month.
- **Whether Tier 2 is better or just gets simpler tickets within an area.** Assignment is not random. Would settle it: subject-level difficulty or escalation flags, or a short trial of random assignment.

---

## Appendix: how the numbers were checked

### What I cleaned
Raw rows: 548. Analysed rows: 537 (524 for resolution time).

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Exact duplicate tickets removed | -11 | small |
| Phone resolution stored in minutes (60x the created-to-resolved gap); all durations recomputed from timestamps | 61 fixed | average on analysed rows fell from 196.5 to 23.6 hours |
| System auto-closed tickets (bulk close on 2026-11-02) left out of resolution time | -5 | typical time 14.9 to 14.3 hours; average 36.6 to 23.6 |
| Open or pending tickets (created Nov 16-18) left out of resolution time | -8 | November typical time 15.8 vs 16.1 hours on older tickets only |
| Priority labels merged (case; P1-P4 read as Urgent-Low) | 268 relabelled | used only for checks |

### What I checked and found clean
No test records; one date format; no negative durations; blank CSAT treated as no response, not zero; customers with several tickets kept.

### Method
Resolution = resolved_at minus created_at, hours. CSAT = mean of 1-5 responses; before = created before Oct 1. Intervals: bootstrap 95% for medians and means, Newcombe for proportions. Mix checks by channel, priority, team, tier and product area; team and product area flip the CSAT and tier comparisons. Cross-check: the resolution column with phone divided by 60 gives the same 14.3 hours.
