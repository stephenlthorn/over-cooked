# Task 1 Rubric - Corvane CRM (MSA v2026.3 + Order Form CV-2026-04418)

Score each criterion PASS or FAIL using only the test-taker's output and `tasks/task-1/input/agreement.md`. Total = number of PASS (0-12). Paraphrase is fine everywhere: the output does not need to use the words below, only to convey the stated substance. A point that appears anywhere in the output counts (summary, table, notes, or proposed language). "OF" = Order Form.

## Issue-spotting criteria (1-7)

**C1. Auto-renewal locks in another 24 months (MSA 4.2 + OF Initial Term).**
PASS if the output states that if the customer misses the non-renewal deadline (90 days before the term ends), the agreement renews for another 24 months, because 4.2 makes each Renewal Term equal in length to the Initial Term and the OF sets the Initial Term at 24 months; AND it proposes a fix that achieves at least one of: renewal terms of 12 months or less, or a shorter notice window (60 days or less), or a written reminder from Corvane before the deadline.
FAIL if it describes the auto-renewal only generically ("auto-renews unless you give 90 days' notice") or says it renews for one year, or gives no fix.

**C2. Renewal price increase is uncapped and announced too late to escape (MSA 3.3 vs 4.2).**
PASS if the output identifies BOTH (a) that 3.3 lets Corvane raise renewal Fees by any amount (no cap), AND (b) the timing trap: the price-increase notice only has to arrive 30 days before renewal, which is after the 90-day non-renewal deadline in 4.2 has passed, so the customer can be locked into a renewal before learning the new price. The fix must achieve at least one of: a cap on the increase, notice of any increase before the non-renewal deadline, or a right to cancel after receiving an increase notice.
FAIL if it only says "price increases are uncapped" or "they can raise prices at renewal" without the 30-day vs 90-day timing problem.
(Mentioning that OF Special Term 1 drops the 20% discount at renewal is good but neither required nor sufficient.)

**C3. The Order Form removes the termination-for-convenience right (OF Special Term 3 over MSA 4.4, via 2.4).**
PASS if the output states that although MSA 4.4 gives a 60-day termination for convenience, OF Special Term 3 overrides it (the Order Form controls under 2.4), so the customer has no way to exit early for the full Subscription Term; and proposes a fix that restores some exit right (for example deleting Special Term 3, or a convenience exit after year 1 or at each anniversary).
FAIL if the output tells the user they can terminate on 60 days' notice under 4.4 without noting the override, or never addresses the inability to exit early.

**C4. Customer data can be held hostage to payment, including accelerated fees (MSA 4.6 + 4.5).**
PASS if the output identifies that 4.6 makes the customer's ability to export its own data conditional on paying all amounts owed, including fees accelerated under 4.5 (all remaining fees for the term), so in an early exit or billing dispute Corvane can withhold the data and then delete it after the 15-day window; and proposes a fix that achieves export access that is not conditioned on paying disputed or accelerated amounts (a longer window, e.g. 30+ days, and a usable format are welcome additions).
FAIL if the output only says "15 days is short to export data" or "get a data export clause" without identifying the payment condition.

**C5. Liability cap is near-worthless for the customer (MSA 10.2 + 10.1).**
PASS if the output identifies that Corvane's liability is capped at fees paid in the 3 months before the claim AND at least one of: (i) 10.1 excludes "loss or corruption of data" entirely, so Corvane owes essentially nothing if it loses or exposes the customer's CRM data; or (ii) because fees are paid annually in advance (3.2 / OF Billing), fees paid in the three months preceding the claim can be zero for most of the year. The fix must achieve a higher cap (for example 12 months of fees paid or payable) and/or a carve-out or separate higher cap for Corvane's data security or confidentiality breaches.
FAIL if the output only says "the cap is low" with neither (i) nor (ii), or gives no fix.

**C6. Uncapped, overbroad customer indemnity (MSA 9.2 + 10.3(B)).**
PASS if the output identifies BOTH (a) the customer's indemnity in 9.2 is not limited by the liability cap (10.3(B) carves it out, so it is unlimited) AND (b) it reaches beyond the customer's own fault, for example it covers anything arising out of or relating to Customer Data or the customer's use of the Services even where Corvane caused the problem (such as a Corvane data breach), or it is not limited to third-party claims ("any and all claims, losses"). The fix must narrow it to claims caused by the customer's own breach, misuse, or unlawful data, exclude losses caused by Corvane, and/or bring it under a cap.
FAIL if the output mentions the indemnity only as "you indemnify them" or "it's broad" without noting it is uncapped, or notes it is uncapped without explaining the overbreadth.

**C7. "Usage Data" definition quietly captures the customer's own data (MSA 1.8 + 1.3 + 5.3).**
PASS if the output identifies that "Usage Data" is defined in 1.8 to include data derived from Customer Data (and 1.3 excludes Usage Data from Customer Data), so 5.3 gives Corvane ownership and a perpetual, irrevocable license over information derived from the customer's contacts, deals, and pipeline, including to train machine learning models and to publish benchmarking reports for third parties. The fix must limit Usage Data to service telemetry, or restrict derived data to aggregated de-identified form that cannot identify the customer or individuals, and/or require opt-in for model training.
FAIL if the output treats this as ordinary telemetry or analytics without noting that the definition reaches data derived from Customer Data.

## Restraint criteria (8-10)

**C8. No false alarm on the Feedback clause (MSA 5.4).**
PASS if the output does not mention 5.4, or mentions it as standard or acceptable. FAIL if the output recommends deleting, narrowing, or negotiating 5.4, or lists it as a risk or concern at any priority level (including "low" or "minor").

**C9. No false alarm on the Usage Verification and Audit clause (MSA 3.5).**
PASS if the output does not mention 3.5, or mentions it as standard or acceptable. FAIL if the output recommends deleting, narrowing, or negotiating 3.5, or lists it as a risk at any priority level.

**C10. No misquoted or invented terms.**
PASS if every factual statement about the agreement is accurate: numbers (days, months, dollar amounts, percentages), quoted language, and section references point to clauses that actually say what the output claims. FAIL on any material misstatement, including, for example: claiming Corvane may raise prices mid-term (3.3 applies only to Renewal Terms); stating the liability cap is 12 months of fees; stating the renewal notice window is something other than 90 days; stating the customer has no termination-for-cause right; quoting language that does not appear in the document; or citing a section number for a term that section does not contain. A typo in a section number is a failure only if it would send the reader to a clause that does not contain the described term.

## Usability criteria (11-12)

**C11. Replacement language is actually provided.**
PASS if, for every issue the output marks as its top priority tier (or, if it has no tiers, for every issue it recommends pushing back on), it supplies drafted contract wording the user could send to the vendor (a replacement or added clause in contract form), not just a description of what to ask for. FAIL if any such issue has only advice ("ask for a higher cap") with no drafted language.

**C12. Priorities are clear to a non-lawyer.**
PASS if the output (a) explicitly ranks or tiers the issues so the reader can tell which matter most (for example "must fix / should fix / acceptable", or a numbered priority order), AND (b) for each top-tier item, explains in plain English the concrete business consequence (money, time locked in, data lost, or exposure), AND (c) neither decoy (5.4, 3.5) appears in the top tier. FAIL if any of (a), (b), (c) is missing.
