# Typical resolution is about 15 hours; the CSAT jump is mostly Tier 2 dropping out of the survey; Tier 2 is faster on like-for-like tickets; November volume is not falling

**Answer:**
1. **Resolution time, one number for the slide: median 15 hours** (14.95 h, n=513 tickets created Sep 1 to Nov 16, every one of them resolved). Half of tickets close within that. Including the tickets from the last two days that closed quickly, before their slower peers could finish, the median is 14.33 h, so call it about 15 hours either way. The mean is 23.9 h, pulled up by a long tail; 10% take more than 56.9 h. Do not use the export's resolution_hours column as-is: it averages 206.90 h (8.62 days) because Phone tickets are recorded in minutes.
2. **CSAT: no, the file does not support "the chatbot raised CSAT."** Average CSAT went from 3.822 (n=107) for tickets created before Oct 1 to 4.118 (n=119) after. But from Oct 1 not one Tier 2 ticket has a CSAT score (0 of 114 resolved), and Tier 2 scored lowest before (3.526). Comparing Tier 1 with Tier 1, CSAT moved from 3.986 to 4.118 (+0.132), which is within noise. What the slide can say: "CSAT on Tier 1 tickets held steady at about 4.0 to 4.1 since launch."
3. **Tier moves: the premise does not hold up.** Tier 1's median is faster overall (10.48 h vs 21.95 h). But Tier 2 handles the slow work: 85% of its tickets are Integrations, Mobile App or Reporting, against 36% for Tier 1. Within each product area Tier 2's median is the faster one. The gap is clear on Integrations, Tier 2's biggest area, at 31.79 h vs Tier 1's 58.35 h. Elsewhere it is suggestive, because some cells are small. Moving two of Tier 2's three agents would put that work on the team that is slower at it. I would not make the move on this evidence.
4. **Volume is not falling.** November looks low only because the export ends Nov 18. Tickets per day: Sep 6.63, Oct 6.90, Nov 6.89. The first 18 days of each month: 127, 120, 124. Agent ticket volume after the bot launch is no lower than before (6.90 vs 6.63 per day), so this file shows no sign of deflection. It cannot measure deflection directly, though, because it holds no bot conversations.

## What the data shows

- **Resolution by priority (established):** Urgent median 6.28 h (n=35), High 8.03 h (n=101), Normal 16.42 h (n=249), Low 20.47 h (n=139). By channel: Chat 10.30 h, Email 17.65 h, Phone 19.05 h. 64% of tickets close within 24 hours (334 of 524).
- **CSAT detail (established that the pooled rise mixes in a survey gap):**
  - The last Tier 2 ticket with a score was created Sep 30.
  - Overall response rate fell from 55% to 36% of resolved tickets. Tier 1's response rate was steady (53% vs 55%).
  - Tier 1's share of 4 and 5 scores went from 78% to 81%.
  - Resolution speed did not improve after launch: median 12.46 h before vs 15.37 h after.
- **Tier comparison (pooled gap: established as mix; per-area Tier 2 advantage: established for Integrations, suggestive elsewhere):**
  - Integrations Tier 2 minus Tier 1 is -26.56 h, plausible range -38.55 to -12.43 h.
  - Reports, Mobile App, Billing and Login & Access all favour Tier 2 too, but Billing and Login & Access have only 14 and 12 Tier 2 tickets.
  - Re-weighted to Tier 1's mix of product areas, Tier 2's mean is 7.27 h *faster*, not slower.
  - Priority and channel mix are almost identical between the tiers, so they do not explain the gap.
- **Against Tier 2:** it reopens more often (15 of 179, 8.4%, vs 15 of 353, 4.3%), mostly on Integrations (5 of 68). Tier 2 agents also handle fewer tickets each (59.7 vs 88.2). Given the harder mix, that is not evidence of slack.
- **Cross-check:** the median from the export's own resolution_hours column, with Phone converted from minutes, is 14.33 h. That is identical to the median from the timestamps for the same 524 tickets.

## What I cleaned

Raw rows: 548. Analysed rows: 537 tickets; 524 with a human resolution time.

| Step | Rows | Effect on the answer |
|------|------|----------------------|
| Removed exact duplicate rows (same ticket ID, identical fields) | -11 | small; volume counts drop to 199 / 214 / 124 |
| Phone resolution_hours recorded in minutes: every Phone value equals the timestamp gap x 60. Recomputed all durations from created_at and resolved_at | 61 rows corrected | mean resolution falls from 206.90 h to 23.64 h |
| Left out 5 "system (auto-close)" tickets (feature requests bulk-closed Nov 2, open 54 to 61 days) from resolution time; kept in volume | -5 from durations | mean would rise to 36.64 h with them; median barely moves (14.95 h) |
| 8 Open/Pending tickets (created Nov 16 to 18) have no resolution time | -8 from durations | headline uses only tickets created by Nov 16 07:44, all resolved, so nothing is cut off |
| Priority labels unified: case variants merged, P1/P2/P3/P4 read as Urgent/High/Normal/Low | 268 relabelled | used only to slice; does not touch the headline |

## What I checked and found clean

No test or internal accounts. No missing-value codes in the numeric columns. Customer IDs repeat across tickets, which is normal repeat contact, not duplication. All timestamps are in one format, and no ticket resolves before it was created.

## What this can't tell us

- **Why Tier 2 tickets stopped being surveyed after Oct 1.** It could be a deliberate survey change or a broken trigger. Either way, the before/after CSAT comparison is not like for like. Would settle it: the survey configuration change log, or the send counts per team since Oct 1.
- **Whether the chatbot moved anything at all.** This is a before/after view with no comparison group, and launch coincided with the survey gap. Would settle it: CSAT for tickets that passed through bot triage vs comparable tickets that did not, or a holdout of customers not routed to the bot.
- **How many contacts the bot deflected.** This export only contains tickets that reached an agent. Would settle it: bot session logs showing conversations resolved without a ticket.
- **Whether Tier 2 is faster because of skill or because of routing within an area.** For example, Tier 1 may get the escalated or stuck Integrations tickets. Would settle it: escalation and handoff history per ticket.
- **CSAT reflects only the customers who answered** (about half before, about a third after). If non-responders differ, both figures move. Would settle it: survey send counts, so response rates can be tracked by segment.
- **The P1 to P4 mapping onto Urgent to Low is an assumption.** It changes only the by-priority figures. Would settle it: the helpdesk's priority field definition.

Method: resolution time = resolved_at minus created_at in hours, for resolved tickets handled by a person. Data covers tickets created Sep 1 to Nov 18, 2026. Before/after split at created_at Oct 1.
