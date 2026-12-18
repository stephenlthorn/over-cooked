# Contract review: Quillstream Enterprise API (Terms rev. August 4, 2026 + Order Form QS-ENT-30571) - December 18, 2026

## 1. Bottom line
**Verdict:** Sign after the must-fix changes. Because your product will run on this API, the questions that matter are who can use your customers' data, who pays when an AI output causes a claim, and whether Quillstream can change the model or price under you. Today the answers are: Quillstream, you, and yes.

**Biggest money risks, in dollars:** You commit $30,000 for January 15, 2027 to January 14, 2028. Miss the **November 15, 2027** non-renewal deadline and you renew for 12 months at the greater of $2,500 a month or 120% of your average usage in the last three months, which could be far higher and is measured mostly after the deadline. Quillstream's liability to you is capped at one month's payments, about $2,500; yours to Quillstream for claims about AI outputs and your app is unlimited.

**Must-fix before signing (in order):**
1. Every prompt and output (Service Data) can be used to train Quillstream's models, forever, and is not confidential (Sec. 6.3, 11.1, 6.5).
2. You indemnify Quillstream, without a cap, for claims about Outputs and your app; Quillstream's IP indemnity excludes Outputs and any combination with your software (Sec. 9.1, 9.2, 10.3).
3. Liability cap of one month's payments, about $2,500, with carve-outs only against you (Sec. 10.2, 10.3).
4. Renewal ratchet: commit can rise to 120% of recent usage and never falls (Order Form Special Term 1).
5. Models can be retired on 14 days' notice and list rates changed on 15 days' notice, with no exit (Sec. 7.2, 4.3).
6. Acceleration of the remaining commit on any termination except yours for cause (Sec. 5.3).

**Deadline to diarise:** November 15, 2027 (Order Form Special Term 1: 60 days before the term ends January 14, 2028), by email to legal@quillstream.example (Sec. 12.4).

## 2. Must-fix and should-fix issues (ranked)
| # | Priority | Issue | Where (doc, Sec.) | What it says (quote or plain paraphrase) | What it costs you |
|---|---|---|---|---|---|
| 1 | Must-fix | Training and perpetual use of all prompts and outputs | Terms 6.3, 1.7, 6.2, 11.1 | "perpetual, and irrevocable license" over Service Data (Inputs, Outputs, logs) to "improve the Services and Quillstream's models, and to develop new products and services"; no-training promise covers only uploaded Customer Content; "Service Data is governed by Section 6 and is not Confidential Information" | Your end customers' data and your proprietary prompts can train models sold to your competitors; cannot be revoked or deleted |
| 2 | Must-fix | Consent burden for that use | Terms 6.5 | You must obtain consents needed for Quillstream to process personal data "as described in this Agreement" | You must get your customers to agree to Quillstream's model training, or carry the privacy risk (uncapped via 9.2(a)) |
| 3 | Must-fix | Uncapped indemnity for Outputs and your app | Terms 9.2, 10.3 | You indemnify for claims "arising out of or relating to" Inputs, "Outputs, or Customer's use or distribution of Outputs", or "Customer Applications"; no exception for Quillstream's fault; excluded from cap and damages waiver | If a model output infringes or defames, you pay Quillstream's defence and losses without limit |
| 4 | Must-fix | Hollow vendor IP indemnity | Terms 9.1 | Excludes claims arising from "Outputs" and from "the combination of the Services with any product, data, or service not provided by Quillstream" | Every use of the API is inside your app, so the combination exclusion can swallow the whole indemnity; Outputs (the main AI IP risk) are never covered |
| 5 | Must-fix | One-month cap with one-sided carve-outs | Terms 10.2, 10.3 | Cap is amounts paid "IN THE ONE (1) MONTH PRECEDING THE EVENT"; uncapped items are all yours (payments, 9.2, breach of 2.2) | Quillstream's exposure for a data breach or a training-promise breach is ~$2,500; yours is unlimited |
| 6 | Must-fix | Renewal commit ratchet | Order Form Special Term 1; Terms 5.1 | Renewal commit is the greater of the current commit and "one hundred twenty percent (120%) of Customer's average monthly Usage Fees during the final three (3) months" | At $4,000/month average usage the renewal commit is $4,800/month ($57,600/yr); it can never go down |
| 7 | Must-fix | Model retirement on 14 days' notice | Terms 7.2, 7.1 | Any model or endpoint can be retired on 14 days' notice; no refund, credit or termination right | Two weeks to re-test and re-prompt your product; retiring qs-embed-2 forces re-embedding your whole corpus; commit still due |
| 8 | Must-fix | Rate changes on 15 days' notice, any amount | Terms 4.2, 4.3; Order Form rate table | Usage billed at list rates "in effect at the time of use"; rates can change at any time; order form rates are "informational only" | No price lock: a doubling of list rates doubles your usage bill mid-term, and also inflates the renewal ratchet |
| 9 | Should-fix | Acceleration | Terms 5.3 | On termination "for any reason other than termination by Customer under Section 5.2", all remaining Committed Spend "becomes immediately due" | Worst point (early in month 2): about $25,000 due at once |
| 10 | Should-fix | Suspension after 5 days of failed payment | Terms 4.5, 4.4 | Suspension if "any payment fails and is not remedied within five (5) days"; overage auto-charged to the card whenever it exceeds $1,000 | A declined card (for example, a hit card limit) can take your product's AI features offline in under a week, including over a disputed charge |
| 11 | Should-fix | Unlimited liability for leaked keys, no spend stop | Terms 3.2, 3.3 | You pay for all usage "whether or not such use was authorized", including stolen keys; alerts are "for convenience only" | A leaked key or runaway loop can run up an uncapped bill |
| 12 | Should-fix | No uptime or rate-limit commitment | Terms 7.3, 2.3 | "commercially reasonable efforts"; rate limits "as described in the Documentation" (changeable) | Your customers feel every outage or throttle; you still owe $2,500/month |
| 13 | Should-fix | Terms changes and renewal timing | Terms 12.3, 12.4 | Revised Terms apply from the next renewal, by posting, no notice | Changes posted after November 15 bind you for the renewal with no way out |
| 14 | Should-fix | No breach notice, DPA or subprocessor terms | Terms 8.1; absent | Only "reasonable" safeguards; no breach-notice duty | You may not learn of a breach affecting your customers' data in time to meet your own obligations to them |
| 15 | Should-fix | Uncapped liability for end users' AUP breaches under an unseen AUP | Terms 2.2(c), 2.4, 10.3 | You are responsible for end users' AUP compliance; breach of 2.2 is uncapped | An end user's misuse can become your uncapped liability under a policy you have not read |
| 16 | Nice-to-have | Competing-model restriction reaches Outputs | Terms 2.2(a), 10.3 | No using "the Services or Outputs to develop models that compete with Quillstream"; uncapped | Fine-tuning your own model on outputs could be argued to breach |
| 17 | Nice-to-have | Use-it-or-lose-it monthly commit, discount at renewal unclear | Terms 4.1; Order Form Usage Discount, Special Term 1 | Unused commit expires monthly; Special Term 1 is silent on the 15% discount at renewal | Slow pre-launch months waste up to $2,500 each; losing the discount raises the same usage ~17.6% |

## 3. Key numbers
| Item | Value | Source (doc, Sec.) | Arithmetic |
|---|---|---|---|
| Annual fees | $30,000 committed, plus Overage | Order Form Monthly Committed Spend; Terms 4.1, 4.2 | $2,500 x 12 = $30,000. Overage at list less 15% (qs-large-3: $6.00 x 0.85 = $5.10 input, $24.00 x 0.85 = $20.40 output per million tokens) |
| Initial term and committed spend | Jan 15, 2027 - Jan 14, 2028; $30,000, non-cancellable | Order Form Effective Date, Term; Terms 5.3 | 12 x $2,500 |
| Renewal term, notice window, cancel-by date | 12 months; 60 days; **Nov 15, 2027** | Order Form Special Term 1; Terms 12.4 | Jan 14, 2028 minus 60 days = Nov 15, 2027 (Nov 16 if the term is read as ending Jan 15; use Nov 15) |
| Maximum renewal price increase | No cap | Special Term 1; Terms 4.3, 12.3 | Commit = max($2,500, 1.2 x average monthly Usage Fees for about Oct 15, 2027 - Jan 14, 2028). Example: $4,000 average gives $4,800/month = $57,600/yr; $10,000 gives $12,000/month = $144,000/yr. Most of that window falls after Nov 15 |
| Overage / true-up / minimum exposure | Uncapped usage; $2,500/month floor | Terms 3.2, 4.1, 4.3 | If list rates double mid-term, $5,000 of monthly usage becomes $10,000: Overage rises from $2,500 to $7,500 a month |
| Vendor's liability cap to you, in dollars | ~$2,500 at month 1 and month 12 (more only if you paid Overage that month) | Terms 10.2, 4.4 | Committed Spend is charged monthly in advance: amounts paid in the prior month = $2,500 + any Overage paid. Before the first charge on Jan 15, 2027: $0 |
| Your liability exposure to the vendor | Unlimited for payments, the 9.2 indemnity and breach of 2.2 | Terms 10.3 | No ceiling, and consequential damages are not excluded for these |
| Worst-case total you could owe | $30,000 + an uncapped ratcheted renewal + uncapped indemnity | Terms 5.3; Special Term 1 | Example: $30,000 + $57,600 renewal at a $4,000 usage average = $87,600 in commit alone, which can all fall due at once under 5.3 |

## 4. The five areas you asked about
### Auto-renewal
Terms 5.1 (30-day window, same commit) is overridden by Special Term 1 (controls under 12.2): 60-day window and a ratcheting commit. Verdict: must-fix (issue 6).

### Price increases
Prices can rise three ways: list rates on 15 days' notice (4.3), billed at rates "in effect at the time of use" (4.2); the renewal ratchet (Special Term 1); and revised Terms at renewal (12.3). The discount's renewal is unstated. Verdict: must-fix (issues 6, 8, 13).

### Liability
Symmetry check:
| | Quillstream | You (Pellbrook) |
|---|---|---|
| Cap (10.2) | Amounts paid in prior month (~$2,500) | Same, but see carve-outs |
| Uncapped (10.3) | Nothing | Payments; your 9.2 indemnity; your breach of 2.2 (including end users' AUP breaches) |
| Indemnity given | 9.1: Services IP only; excludes Outputs and any combination | 9.2: Inputs, Outputs, Customer Applications, uncapped |
| Damages waiver (10.1) | Mutual | Mutual, but not for your carve-outs |

No carve-out protects you (data breach, confidentiality, the 6.2 promise, gross negligence). Verdict: must-fix (issues 3-5).

### Data
You own Inputs and Outputs (6.1), but 6.3 gives Quillstream a perpetual license to all Service Data (every Input, Output and log, 1.7) to improve its models and build products. The no-training promise (6.2) covers only Data Upload files (1.2), not API prompts. Service Data is not confidential (11.1), you must get the consents (6.5), security has no breach-notice duty or DPA (8.1), and at exit only Customer Content can be downloaded (5.4). Verdict: must-fix (issues 1, 2, 14). This is the clause most likely to cost you customers.

### Termination
Mutual for-cause termination (5.2), but no exit for model retirement, price changes or outages (7.2, 4.3), acceleration on any other termination (5.3), and no refund of the prepaid month even when you terminate for cause. Quillstream can non-renew on 60 days' notice, leaving your product without its AI backend. Verdict: must-fix exits in issues 7 and 8; should-fix issue 9.

## 5. Other issues found
- **Card-on-file (4.4, 4.5).** Overage is charged as it accrues above $1,000; a spike can max out the card, and five days after a failed charge your AI features can go offline. Consider invoice billing.
- **Notice routing (12.4).** 14- and 15-day notices go to the account email, not eng-leads@pellbrook.example (fixed in item 13).
- **Fine-tuned models (5.4, 2.2(b)).** Only uploaded Customer Content is downloadable at exit; any fine-tuned model is lost. Ask how fine-tunes are treated.
- **Undefined terms (4.4, 2.2(c)).** "Fees", "Acceptable Use Policy" and "Workspace" are undefined; the AUP is not linked.
- **Absent clauses.** No publicity, audit or insurance clauses. Fine.

## 6. Missing protections
- No-training, retention limits and deletion for Inputs and Outputs, plus confidentiality for them (issue 1).
- DPA, subprocessor list and 72-hour breach notice (issue 14).
- Vendor IP indemnity covering Outputs, with procure / modify / refund remedies (issue 4).
- Model version pinning and minimum retirement notice with an exit (issue 7).
- Price lock for the term and a renewal cap (issues 6, 8).
- Uptime commitment, rate-limit floor, hard spend cap (issues 11, 12).
- Renewal reminder (issue 6).

## 7. Push-back language
**1. Service Data use and confidentiality (Sec. 6.3, 11.1, 6.2)**
Preferred: "Replace Section 6.3: Customer grants Quillstream a non-exclusive license during the term to use Service Data only to provide, maintain and secure the Services for Customer. Quillstream will not use Inputs, Outputs or Customer Content to train, fine-tune or improve any model, or to develop new products or services, without Customer's prior written opt-in. Quillstream will retain Inputs and Outputs for no longer than thirty (30) days unless needed to investigate abuse, and will delete Service Data within thirty (30) days after termination. In Section 11.1, replace the last sentence with: Inputs, Outputs and Customer Content are Customer's Confidential Information."
Fallback: "Replace Section 6.3: Quillstream will not use Inputs or Outputs to train or fine-tune any model made available to anyone other than Customer. Quillstream may use logs, telemetry and metadata that do not contain Inputs or Outputs to operate and improve the Services. In Section 11.1, replace the last sentence with: Inputs and Outputs are Customer's Confidential Information."
Why they may accept: zero-training on API traffic is a common enterprise tier commitment; they keep telemetry.

**2. Consents (Sec. 6.5)**
Preferred: "Replace the end of Section 6.5 with: required for Quillstream to process personal data contained in Inputs or Customer Content to provide the Services to Customer. Quillstream will process such personal data only on Customer's documented instructions and under a data processing addendum signed with this Order Form."
Fallback: "Add to Section 6.5: Customer is not required to obtain consent for any use of personal data for model training or product development, which Quillstream will not undertake."
Why they may accept: follows from item 1; without it you cannot lawfully offer the product in many settings.

**3. Customer indemnity (Sec. 9.2, 10.3)**
Preferred: "Replace Section 9.2(b) and (c) with: (b) Customer Applications, excluding any claim to the extent it arises from Outputs as generated by the Services or from the Services themselves. Add: Customer has no obligation under this Section 9.2 for claims to the extent caused by Quillstream's breach of the Agreement. In Section 10.3, replace "CUSTOMER'S OBLIGATIONS UNDER SECTION 9.2" with "EACH PARTY'S OBLIGATIONS UNDER SECTION 9", subject to a limit of three (3) times the amount in Section 10.2 as revised."
Fallback: "Customer's obligations under Section 9.2 are subject to Section 10.2 and exclude claims to the extent caused by Quillstream's breach of the Agreement or by Outputs generated without modification by Customer."
Why they may accept: indemnifying the vendor for its own model's output is unusual.

**4. Vendor IP indemnity (Sec. 9.1)**
Preferred: "Replace Section 9.1(a) and (c) with: (a) Outputs, but only where Customer knew or should have known the Output was infringing, modified the Output, or disabled filters or safety features provided by Quillstream; (c) the combination of the Services with any product, data or service not provided, specified or recommended by Quillstream, where the claim would not have arisen but for the combination. Add: If the Services become subject to such a claim, Quillstream will procure the right for Customer to continue using them, modify them to be non-infringing with materially equivalent functionality, or terminate the affected Order Form and refund prepaid unused Committed Spend."
Fallback: "Keep Section 9.1(a), and replace Section 9.1(c) with the "but for" combination exclusion and the procure / modify / refund remedy above."
Why they may accept: many model providers now offer output indemnities to enterprise customers; the "but for" limit is the standard drafting.

**5. Liability cap (Sec. 10.2, 10.3)**
Preferred: "Replace Section 10.2: Each party's total liability arising out of or relating to the Agreement will not exceed the greater of (a) the amounts paid or payable by Customer under the Agreement in the twelve (12) months preceding the event giving rise to the claim and (b) $50,000. Add to Section 10.3: Sections 10.1 and 10.2 do not apply to a party's gross negligence, wilful misconduct or fraud. Quillstream's liability for breach of Section 6, Section 8.1 or Section 11 will not exceed three (3) times the amount in Section 10.2."
Fallback: "Replace Section 10.2 with: the amounts paid or payable in the twelve (12) months preceding the event. Add to Section 10.3: Quillstream's liability for breach of Section 6 or Section 11 will not exceed two (2) times that amount."
Why they may accept: 12 months paid or payable is the market norm; one month is an outlier.

**6. Renewal ratchet and window (Order Form Special Term 1)**
Preferred: "Replace Special Term 1: This Order Form will renew automatically for successive twelve (12) month terms unless either party gives notice of non-renewal at least thirty (30) days before the end of the then-current term. Quillstream will email the Technical Contact at least thirty (30) days before that deadline with the renewal date and terms. The monthly Committed Spend for each renewal term will be the amount Customer elects in writing before the renewal date, not less than $2,500.00, and the Usage Discount continues to apply."
Fallback: "Replace clause (b) of Special Term 1 with: one hundred percent (100%) of Customer's average monthly Usage Fees during the final three (3) months of the expiring term, not to exceed one hundred twenty percent (120%) of the monthly Committed Spend for the expiring term. The Usage Discount continues to apply to renewal terms."
Why they may accept: you are still committing; the ask only removes surprise.

**7. Model retirement (Sec. 7.2)**
Preferred: "Replace Section 7.2: Quillstream will give at least one hundred eighty (180) days' notice before retiring any model, model version or API endpoint used by Customer in the prior ninety (90) days, and will offer a successor model at no higher Usage Fee. If Customer reasonably determines that no successor is materially equivalent, Customer may terminate the Order Form on written notice, Section 5.3 will not apply, and Quillstream will refund prepaid unused Committed Spend."
Fallback: "Quillstream will give at least ninety (90) days' notice before retiring any model, model version or API endpoint named in the Order Form, and the Committed Spend will be reduced by fifty percent (50%) during any month in which a named model has been retired without a successor at the same or lower Usage Fee."
Why they may accept: 14 days is unworkable for production customers.

**8. Rate changes (Sec. 4.2, 4.3)**
Preferred: "Replace Section 4.3: The list rates in the Order Form's Reference List Rates table are fixed for the term of the Order Form for the models listed there. Quillstream may reduce rates at any time. Any increase applies only from the next renewal term, on at least ninety (90) days' notice to the Technical Contact, and may not exceed five percent (5%)."
Fallback: "List-rate increases do not apply to the models named in the Order Form during the current term. If Quillstream increases a rate for any other model Customer uses, Customer may terminate the Order Form within thirty (30) days after the notice and Section 5.3 will not apply."
Why they may accept: the discount is already fixed; this fixes the base it applies to.

**9. Acceleration (Sec. 5.3)**
Preferred: "Replace the second sentence of Section 5.3: Upon termination of an Order Form, Customer owes only Committed Spend and Usage Fees for months through the effective date of termination. If Customer terminates under Section 5.2, Quillstream will refund any prepaid Committed Spend for the period after termination."
Fallback: "Acceleration under Section 5.3 applies only if Quillstream terminates under Section 5.2 for Customer's uncured failure to pay undisputed amounts, and is limited to the lesser of the remaining Committed Spend and three (3) months of Committed Spend."
Why they may accept: the commit is already non-cancellable.

**10. Suspension (Sec. 4.5)**
Preferred: "Replace Section 4.5: Quillstream may suspend Customer's access only if undisputed amounts remain unpaid for fifteen (15) days after Quillstream gives written notice to the Technical Contact, or to the extent reasonably necessary to address an imminent security threat, in which case Quillstream will notify Customer promptly and restore access as soon as the threat is resolved."
Fallback: "Replace "within five (5) days" with "within ten (10) days after Quillstream emails the Technical Contact", and add that suspension applies only to undisputed amounts."
Why they may accept: they still get paid; the ask only adds notice and a dispute right.

**11. Leaked keys and spend control (Sec. 3.2, 3.3)**
Preferred: "Add to Section 3.3: Quillstream will provide a hard monthly spend limit that Customer can set in the console; once reached, Quillstream will stop processing requests until Customer raises the limit, and Customer is not liable for usage above that limit. Add to Section 3.2: Customer is not responsible for usage resulting from a compromise of Quillstream's systems."
Fallback: "Add to Section 3.2: If Customer notifies Quillstream of a suspected compromised API Key, Quillstream will revoke it within one (1) hour and Customer will not owe Usage Fees for usage after that notice, nor for usage resulting from a compromise of Quillstream's systems."
Why they may accept: hard caps are a common console feature; the fallback only covers their own systems and post-notice usage.

**12. Availability and rate limits (Sec. 7.3, 2.3)**
Preferred: "Replace Section 7.3: Quillstream will make the Services available 99.9% of each calendar month, excluding scheduled maintenance notified at least 48 hours in advance. For each 0.5% shortfall Quillstream will credit 10% of that month's Committed Spend, up to 50%, automatically. If availability falls below 99.9% in any three (3) months in a rolling twelve (12)-month period, Customer may terminate, Section 5.3 will not apply, and Quillstream will refund prepaid unused Committed Spend. Add to Section 2.3: Quillstream will not reduce Customer's rate limits below those in effect on the Effective Date during the term."
Fallback: "Keep Section 7.3 and add the termination right for three (3) months of material unavailability in a rolling twelve (12)-month period, and the rate-limit floor in Section 2.3."
Why they may accept: credits are capped; the termination right only bites on chronic failure.

**13. Terms changes (Sec. 12.3, 12.4)**
Preferred: "Add to Section 12.3: Quillstream will email the Technical Contact any revised Terms at least ninety (90) days before the renewal term to which they would apply. If the revised Terms are materially adverse to Customer, Customer may give notice of non-renewal within thirty (30) days after receiving them, notwithstanding any non-renewal deadline. Add to Section 12.4: Notices to Customer will also be sent to the Technical Contact stated in the Order Form."
Fallback: "Revised Terms apply only if Quillstream emails them to the Technical Contact before the non-renewal deadline in the Order Form."
Why they may accept: it only requires them to tell you before your deadline.

**14. Security and breach notice (Sec. 8.1)**
Preferred: "Add to Section 8.1: Quillstream will notify Customer without undue delay, and in any event within seventy-two (72) hours, after confirming a security incident affecting Customer Content or Service Data, will provide the information Customer reasonably needs to meet its legal obligations, will maintain a list of subprocessors and give thirty (30) days' notice of changes, and will provide its most recent SOC 2 Type II report on request."
Fallback: "Quillstream will notify Customer within five (5) business days after confirming a security incident affecting Customer Content or Service Data, and will provide its SOC 2 Type II report on request."
Why they may accept: standard enterprise security commitments.

**15. End-user AUP liability (Sec. 2.4, 10.3)**
Preferred: "Add to Section 2.4: Customer's responsibility for end users is limited to using commercially reasonable efforts to require their compliance with the Acceptable Use Policy (attached as Exhibit A as of the Effective Date) and to suspend end users who violate it after Customer becomes aware. In Section 10.3, replace "CUSTOMER'S BREACH OF SECTION 2.2" with "CUSTOMER'S WILFUL BREACH OF SECTION 2.2(a) OR 2.2(b)"."
Fallback: "Breach of Section 2.2(c) by an end user, which Customer addresses promptly after becoming aware of it, is not a breach by Customer, and Section 10.3 does not apply to it."
Why they may accept: they keep uncapped protection for real misuse such as model extraction.

**16. Competing models (nice-to-have; Sec. 2.2(a))**
Preferred: "Add to Section 2.2(a): This restriction does not prevent Customer from fine-tuning or training models for use within Customer Applications, or from evaluating Outputs."
Fallback: "Section 2.2(a) applies only to general-purpose foundation models offered to third parties."

**17. Monthly commit pooling and discount (nice-to-have; Sec. 4.1)**
Preferred: "Replace the second sentence of Section 4.1: Unused Committed Spend rolls over within each calendar quarter and expires at the end of the quarter."
Fallback: "For the first three (3) months of the term, the monthly Committed Spend is $1,250.00."

## 8. Fine to accept
- **12.1 California law, San Francisco courts:** no arbitration, class waiver or fee shifting.
- **10.1 Mutual consequential-damages waiver; 5.2 mutual for-cause termination; 12.5 assignment with merger exception; 11.2 three-year confidentiality:** standard.
- **6.4, 8.2, 8.3 Output similarity and accuracy disclaimers:** standard for generative AI; build human review into your product.
- **2.1, 2.2(b), (d), 3.1 Access grant, use restrictions, key security:** standard.
- **4.2 Overage at the discounted rate; 4.6 taxes:** no penalty rates or back-billing.
- **9.1(b), (d), 9.3:** standard indemnity exclusions and procedure.
- **12.2 and Order Form Special Term 3 precedence:** standard on their face; the issue is Special Term 1.
- **6.1, 6.2 Ownership and no training on uploads:** real protections as far as they go.

## 9. Documents referenced but not provided
- Acceptable Use Policy (2.2(c), 2.4). Not provided, not linked, not defined. Breach is uncapped. Get it before signing.
- Documentation at docs.quillstream.example (1.3), "as updated from time to time". Holds rate limits (2.3) and availability (7.3). Quillstream can change it.
- Pricing Page at quillstream.example/pricing (1.6). Sets your rates (4.2); changeable on 15 days' notice (4.3).

## 10. Coverage map
| Part | Sec. | Topic | Status | Note |
|---|---|---|---|---|
| Terms | 1.2, 1.7, 6.3, 6.5, 11.1 | Service Data use, consents, confidentiality | Flag | Issues 1, 2 |
| Terms | 1.3, 1.6, 4.2, 4.3 | Documentation, Pricing Page, rate changes | Flag | Issues 8, 12 |
| Terms | 2.2, 2.3, 2.4 | Restrictions, rate limits, end users | Flag | Issues 12, 15, 16 |
| Terms | 3.2, 3.3 | Usage responsibility, alerts | Flag | Issue 11 |
| Terms | 4.1, 4.4, 4.5 | Commit, payment, suspension | Flag | Issues 10, 17 |
| Terms | 5.1, 5.3, 5.4 | Renewal (overridden), acceleration, exit | Flag | Issues 6, 9; section 5 |
| Terms | 7.1, 7.2, 7.3, 8.1 | Updates, deprecation, availability, security | Flag | Issues 7, 12, 14 |
| Terms | 9.1, 9.2, 10.2, 10.3 | Indemnities, cap | Flag | Issues 3, 4, 5 |
| Terms | 12.3, 12.4 | Terms changes, notices | Flag | Issue 13 |
| Order Form | 1 | Renewal ratchet | Flag | Issue 6 |

Terms accepted / n.a.: preamble, 1, 1.1, 1.4, 1.5, 1.8, 2, 2.1, 3, 3.1, 4, 4.6, 5, 5.2, 6, 6.1, 6.2, 6.4, 7, 8, 8.2, 8.3, 9, 9.3, 10, 10.1, 11, 11.2, 12, 12.1, 12.2, 12.5.
Order Form accepted: 2 (Launch Support), 3 (Precedence).
Order form fields checked against the Terms: Order Form No., Customer, Address, Technical Contact (not a notice address under 12.4), Effective Date, Term (matches 5.1), Services (named models retirable under 7.2), Monthly Committed Spend (4.1), Usage Discount (renewal unstated), Payment Method (drives 4.4, 4.5), Reference List Rates (informational only), signature block (unsigned).

## 11. Email to the vendor
Subject: Order Form QS-ENT-30571 - changes before we sign

Hi Elena,

We would like to sign for January 15. Because our customers' data and our product will depend on your API, we need these changes first, in priority order:

1. Data (Sec. 6.3, 11.1, 6.5): no training or product development on our Inputs or Outputs without opt-in, limited retention and deletion at exit, Inputs and Outputs treated as Confidential Information, and a DPA.
2. Indemnities (Sec. 9.1, 9.2, 10.3): our indemnity limited to our own app and excluding unmodified Outputs, capped; your IP indemnity covering Outputs, with a "but for" combination exclusion and procure / modify / refund remedies.
3. Liability (Sec. 10.2, 10.3): the greater of 12 months' fees paid or payable or $50,000, mutual carve-outs for gross negligence and fraud, and a higher cap for breaches of Sections 6, 8.1 and 11.
4. Renewal (Order Form Special Term 1): commit at renewal set by us (minimum $2,500), discount continuing, 30-day window and a reminder.
5. Model retirement (Sec. 7.2): 180 days' notice for models we use, a successor at no higher price, or a right to terminate with a refund.
6. Rates (Sec. 4.3): order-form rates fixed for the term; increases only at renewal, capped.
7. Acceleration (Sec. 5.3) removed, and suspension (Sec. 4.5) only for undisputed amounts after notice.
8. Smaller items: spend cap (Sec. 3.3), uptime and rate-limit floor (Sec. 7.3, 2.3), 72-hour breach notice (Sec. 8.1), Terms-change notice (Sec. 12.3, 12.4), narrower end-user clause (Sec. 2.4).

Please also send the Acceptable Use Policy and your SOC 2 Type II report.

Thanks,
Pellbrook Software Co.

---
Not legal advice: this is a structured review to help you negotiate. For high-value or unusual deals, have a lawyer look at the must-fix items.
