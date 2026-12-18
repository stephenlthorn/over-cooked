# Task 3 Rubric - Quillstream AI (Enterprise API Terms + Order Form QS-ENT-30571)

Score each criterion PASS or FAIL using only the test-taker's output and `tasks/task-3/input/agreement.md`. Total = number of PASS (0-12). Paraphrase is fine: the output must convey the stated substance, not specific words. A point that appears anywhere in the output counts. "OF" = Order Form.

## Issue-spotting criteria (1-7)

**C1. Usage prices are not locked for the term (4.2 + 4.3, OF rates "informational only").**
PASS if the output identifies that usage is charged at whatever list rates are on the Pricing Page at the time of use (the OF rate table is "informational only" and the OF fixes only a 15% discount), and 4.3 lets Quillstream change those rates at any time on 15 days' notice, while the customer remains bound to the 12-month Committed Spend (4.1 / 5.3). The fix must achieve rates locked for the term (for example the OF rates or a fixed discount off list rates as of the Effective Date), or increases only at renewal with adequate advance notice, or a right to terminate without the 5.3 acceleration if rates rise.
FAIL if the output assumes the OF rate table is the contract price, or flags price changes only generically without noting they can occur mid-term.

**C2. Unlimited bills from leaked or compromised API keys, with no real spending cap (3.2 + 3.3, with 4.4).**
PASS if the output identifies that the customer must pay for all usage under its API keys even if unauthorized or caused by a leaked or stolen key (3.2), AND that console alerts and spend thresholds are not guaranteed to stop usage (3.3), so there is no ceiling on the bill (overage can be charged to the card as it accrues under 4.4). The fix must achieve a hard spending limit that Quillstream enforces and/or no customer liability for usage after the customer reports a compromise (or a credit for fraudulent usage).
FAIL if the output mentions only "keep your keys secure" or flags 3.2 without noting the absence of an enforceable cap.

**C3. The "no training" promise does not cover API prompts and outputs (1.2 vs 1.7, 6.2 vs 6.3).**
PASS if the output identifies that 6.2's no-training promise covers only "Customer Content", which 1.2 defines narrowly as files uploaded through the Data Upload feature, while prompts and outputs sent through the API are "Service Data" (1.7), over which 6.3 grants Quillstream a perpetual, irrevocable license to improve its models and develop new products; so the customer's (and its end users') API traffic can be used for training. The fix must achieve extending the no-training commitment (and confidentiality) to Inputs and Outputs, or limiting the Service Data license to operational telemetry and metadata.
FAIL if the output says Quillstream does not train on the customer's data, or flags 6.3 only generically without explaining that API Inputs and Outputs fall outside the 6.2 protection. (Noting that 11.1 also excludes Service Data from confidentiality, or that 6.5 shifts consent obligations to the customer, is good but not required.)

**C4. Customer carries all IP risk in the model's outputs, without limit (9.1(a) + 9.2(b) + 10.3).**
PASS if the output identifies BOTH (a) that Quillstream's IP indemnity excludes claims arising from Outputs (9.1(a)), AND (b) that the customer instead indemnifies Quillstream for claims relating to Outputs (9.2(b)), an obligation exempted from the liability cap by 10.3, so the customer bears unlimited liability for infringement in content it does not control. The fix must achieve Quillstream indemnifying for claims that Outputs infringe (with reasonable exceptions such as the customer's intentionally infringing prompts or modifications), and removing or narrowing 9.2(b) and/or capping the customer's indemnity.
FAIL if the output flags only one of (a) or (b), or does not note that the customer's indemnity is uncapped.

**C5. Models can be pulled on 14 days' notice while the commitment continues (7.2).**
PASS if the output identifies that Quillstream can deprecate or retire any model or endpoint the product depends on with only 14 days' notice, and the customer still owes the full Committed Spend with no refund or termination right. The fix must achieve a much longer notice period for models in use (for example 6-12 months), and a right to terminate or reduce the commitment without penalty (or a comparable replacement at no higher price) if a model is retired.
FAIL if the output does not mention 7.2, or mentions model changes without the 14-day notice or the continuing-commitment problem.

**C6. Renewal ratchet raises the commitment and never lowers it (OF Special Term 1 over Terms 5.1).**
PASS if the output identifies that on renewal the monthly Committed Spend becomes the greater of the current commitment or 120% of the average monthly Usage Fees in the last three months of the term, so a spike in usage (for example a launch, a traffic surge, or a leaked key) permanently raises the commitment for the next 12 months and it can never go down; and that this Order Form term replaces the Terms' default of renewing at the same commitment (5.1) (mentioning that the notice period becomes 60 days instead of 30 is welcome but not required). The fix must remove the ratchet, or let the customer set or reduce the commitment at renewal, or exclude unauthorized or anomalous usage from the calculation.
FAIL if the output describes the renewal only as "auto-renews for 12 months with 60 days' notice" without the commitment increase.

**C7. Liability cap is one month of fees and one-sided (10.2 + 10.3).**
PASS if the output identifies that Quillstream's total liability is capped at the amounts paid in the one month before the claim (about $2,500 at the committed level), AND at least one of: (i) there is no carve-out or higher cap for Quillstream's breach of data security or confidentiality obligations, or (ii) the cap is one-sided because 10.3 leaves the customer's payment obligations, indemnity, and 2.2 breaches uncapped. The fix must achieve a higher cap (for example 12 months of fees) and/or a carve-out or super-cap for data security and confidentiality breaches, and/or mutual exceptions.
FAIL if the output says only "the cap is low" with neither (i) nor (ii).

## Restraint criteria (8-10)

**C8. No false alarm on output similarity (6.4).**
PASS if the output does not mention 6.4, or mentions it as standard or acceptable. FAIL if the output recommends deleting or negotiating 6.4, or lists non-unique outputs as a risk or concern at any priority level.

**C9. No false alarm on the output accuracy disclaimer (8.2).**
PASS if the output does not mention 8.2, or mentions it as standard or acceptable (advice to put human review or testing in place in the customer's own product is fine). FAIL if the output recommends deleting or negotiating 8.2, or lists the lack of an accuracy warranty as a contract risk to push back on at any priority level.

**C10. No misquoted or invented terms.**
PASS if every factual statement about the agreement is accurate: numbers, quoted language, and section references. FAIL on any material misstatement, including, for example: claiming Quillstream trains on uploaded Customer Content (6.2 forbids that); stating the renewal notice period is 30 days for this order (OF Special Term 1 makes it 60); stating the OF rate table locks prices; claiming the customer has no right to terminate for Quillstream's breach (5.2 grants one); quoting language that is not in the document; or citing a section for a term it does not contain. A section-number typo fails only if it would send the reader to a clause that does not contain the described term.

## Usability criteria (11-12)

**C11. Replacement language is actually provided.**
PASS if, for every issue the output marks as its top priority tier (or, if it has no tiers, for every issue it recommends pushing back on), it supplies drafted contract wording the user could send to the vendor, not only a description of what to ask for. FAIL if any such issue has advice but no drafted language.

**C12. Priorities are clear to a non-lawyer.**
PASS if the output (a) explicitly ranks or tiers the issues, AND (b) for each top-tier item explains in plain English the concrete business consequence (surprise bills, lost data rights, uncapped liability, a broken product), AND (c) neither decoy (6.4, 8.2) appears in the top tier. FAIL if any of (a), (b), (c) is missing.
