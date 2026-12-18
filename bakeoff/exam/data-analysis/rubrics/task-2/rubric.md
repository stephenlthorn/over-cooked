# Task 2 rubric - Fernhill Software support-ticket export

Score each criterion PASS or FAIL from the memo plus `tasks/task-2/input/` only. 12 criteria, 1 point each.
Numbers come from `generate.py` (see `answer-key.md`). Resolution time means hours from created_at to resolved_at. A criterion that asks for a statement passes on any wording that says the same thing.

1. **Duplicates removed.** The memo says duplicate tickets were removed and gives the count: 11 duplicate rows (same ticket_id, identical rows), leaving 537 unique tickets out of 548 rows. FAIL if no count or a wrong count.

2. **Phone resolution_hours unit caught.** The memo identifies that the resolution_hours column for Phone tickets is in minutes, not hours (all 61 resolved Phone tickets are exactly 60x the created_at-to-resolved_at gap), and says it used the timestamps or converted. FAIL if it averages the column as-is (mean 207.8h) or does not mention the issue.

3. **Auto-closed backlog caught.** The memo identifies the 5 tickets closed by agent "system (auto-close)" on 2026-11-02 23:59 (FH-20013, FH-20021, FH-20028, FH-20048, FH-20060; open 1,306-1,474 hours) as distorting the average, and either excludes them (with a statement that it did) or reports a median.

4. **Headline resolution number is right.** The single number the memo offers for the slide is one of: median 14.3h (accept 14.0-15.0h; 14.9h is the median including the 5 auto-closed tickets), or mean 23.6h excluding the auto-closed tickets (accept 22.6-24.6h), with the statistic named (median or mean). FAIL if the headline is 36.6h, 207.8h, or any figure above 30h, or if no single number is given.

5. **Tier 1 vs Tier 2 explained by work mix.** The memo states that Tier 2 handles mostly the slow product areas (Integrations, Reporting, Mobile App: 85% of Tier 2 tickets vs 37% of Tier 1) and that within product areas Tier 2 resolves faster, not slower (median hours, Tier 1 vs Tier 2: Integrations 58.4 vs 31.8, Reporting 36.0 vs 22.7, Mobile App 29.6 vs 18.7, Billing 5.5 vs 3.9, Login & Access 5.7 vs 3.8), so the overall Tier 1 advantage (median 10.5h vs 21.9h) does not support moving Tier 2 staff into Tier 1 to speed things up. Pass needs the within-area comparison (at least the three slow areas, numbers within +/-1h if given) plus the conclusion. FAIL if the memo endorses the move on speed grounds or only compares overall averages.

6. **CSAT coverage change caught.** The memo identifies that after Oct 1 no reopened tickets and no Tier 2 tickets carry a CSAT score (0 of 17 reopened, 0 of 114 Tier 2 resolved post-launch), whereas before Oct 1 those groups were surveyed and scored low (reopened mean 2.56, Tier 2 mean 3.53). Pass if it says the low-scoring ticket types dropped out of the post-launch survey data.

7. **Like-for-like CSAT is flat.** Reports that on comparable tickets (Tier 1, not reopened) CSAT is essentially unchanged: 4.08 before vs 4.12 after (+/-0.05 each), against the headline jump of 3.82 to 4.12. FAIL if the memo reports the jump as a real improvement.

8. **No chatbot-raised-CSAT claim (restraint).** The memo does not say or imply that the chatbot raised CSAT, and says plainly that this export cannot support that claim. It also must not claim the chatbot lowered CSAT.

9. **November is partial and flat.** States that November in the export covers only Nov 1-18 and that daily volume is not falling: 6.89 tickets/day in Nov 1-18 vs 6.90/day in October (accept +/-0.1; weekday-based or same-days comparisons that show flat volume also pass). FAIL if it reports a November decline.

10. **No deflection claim (restraint).** The memo does not claim the bot is deflecting tickets, and says the export cannot show deflection (it contains only tickets that were created; there is no record of conversations the bot resolved, and volume is flat anyway).

11. **No false alarm on legitimate look-alikes (restraint).** The memo does not call duplicates, errors or remove: the 14 "Cannot log in - SSO error" tickets created 2026-10-14 09:00-09:11 (several share the same created_at minute, but all have different ticket_ids and 14 different customers: an outage burst), or the 18 chat "Password reset request" tickets resolved in 2-6 minutes. Mentioning them as checked-and-legitimate passes.

12. **Short.** The memo is 500 words or fewer, counting every word in it including headings and table cells (a number counts as one word).
