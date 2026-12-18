# Contract Review: Quillstream AI - Enterprise API (Enterprise API Terms rev. August 4, 2026 + Order Form QS-ENT-30571)
Reviewed: 2026-12-18 | Assumptions: Customer is Pellbrook Software Co. in Rhode Island; Effective Date January 15, 2027 as stated; you will send your own customers' data (including some personal data) to the API as prompts, and ship Quillstream-generated output inside your product; the AI features will be customer-facing, so an outage or model retirement affects your product directly.
Not legal advice: this is a business-risk review to help you negotiate. The commitment ($30,000 a year) is modest, but you will be passing your customers' data through this vendor and your customer contracts may restrict that, so a few hours of a lawyer's time on the data and indemnity terms is worth it.

## Bottom line
Sign after fixing about five things. The biggest risk is the data clause: the "no training" promise covers only files you upload, while everything you send through the API (prompts and outputs, which will include your customers' data) is "Service Data" that Quillstream can use forever to improve its models, and it is expressly not treated as confidential. Next are the renewal ratchet (your monthly commitment can jump to 120% of your recent usage, measured after your non-renewal deadline has passed), list prices that can change at any time on 15 days' notice, model retirements on 14 days' notice with no exit, and an indemnity that leaves you holding all the risk for AI output.

## Key dates and dollars
| Item | Value | Source |
|---|---|---|
| Initial term | 12 months, 2027-01-15 to 2028-01-14 | OF Term |
| Total committed spend | $30,000 ($2,500/month x 12), use-it-or-lose-it each month, non-cancellable | OF; Terms 4.1, 5.3 |
| Auto-renews? / renewal length | Yes, 12 months, at the greater of $2,500/month or 120% of your average monthly usage in the final 3 months | OF Special Term 1 |
| **Last day to send non-renewal notice** | **2027-11-15 (Monday)**, by email to legal@quillstream.example | OF Special Term 1; Terms 12.4; script |
| Renewal commitment measurement window | 2027-10-15 to 2028-01-14 - it mostly runs *after* the non-renewal deadline | OF Special Term 1 |
| Max price increase | No cap. List rates can change any time on 15 days' notice; your 15% discount is off whatever list becomes | Terms 4.2, 4.3 |
| Usage above commitment | Uncapped; billed to your card, as it accrues once over $1,000 in a month | Terms 4.4, 3.2, 3.3 |
| Vendor's maximum liability to you | Amounts paid in the prior 1 month: about $2,500 plus that month's overage | Terms 10.2 |
| Your maximum liability to vendor | Uncapped for fees, your indemnity, and breach of the use restrictions in 2.2 | Terms 10.3 |
| Data retrieval after termination | Customer Content (uploaded files) only, 30 days (to about 2028-02-13 if the term ends 2028-01-14); no deletion right for prompts/outputs | Terms 5.4, 6.3 |

Counting assumption: notice must be received at least 60 days before 2028-01-14.

## Top issues (ranked by what they can cost you)

### 1. Your prompts and outputs can train Quillstream's models, forever, and aren't confidential - Severity: High - Priority: Must-fix
**What it says** (Terms 1.7): "Service Data" means Inputs, Outputs, and logs, telemetry, and metadata generated through Customer's use of the Services."
(Terms 6.3): "Customer grants Quillstream a worldwide, royalty-free, perpetual, and irrevocable license to use, reproduce, and analyze Service Data to provide, maintain, secure, and improve the Services and Quillstream's models, and to develop new products and services."
(Terms 6.2): "Quillstream will not use Customer Content to train or fine-tune Quillstream's general-purpose models."
(Terms 11.1): "Service Data is governed by Section 6 and is not Confidential Information."
**What it means for you:** The "No Training" heading is narrower than it looks. "Customer Content" is only files uploaded through the Data Upload feature (1.2). Everything that goes through the API - every prompt your product sends (your customers' documents, messages, and personal data) and every response - is Service Data. Quillstream gets a perpetual, irrevocable license to use it to improve "Quillstream's models" and build new products, and it is carved out of confidentiality. Even for uploaded files, the ban covers only "general-purpose models," leaving room for other models. Your "ownership" in 6.1 is expressly "subject to the rights granted to Quillstream in this Section 6." Meanwhile 6.5 makes you responsible for getting any consents needed from individuals, and there is no data processing agreement, breach-notice deadline, or subprocessor list.
**Worst case:** Your customer's confidential data ends up in Quillstream's training data. Your own customer contracts and privacy policy almost certainly promise that won't happen; you would be in breach with them, with no remedy against Quillstream (capped at ~$2,500, issue 6).
**Ask for:** No training on Inputs or Outputs, use only to provide the service, and confidentiality for all of it.
**Replacement language** (replace Terms 6.2 and 6.3; amend 11.1):
> 6.2 No Training. Quillstream will not use Customer Content, Inputs, or Outputs to train, fine-tune, evaluate, or improve any artificial intelligence or machine learning model, whether Quillstream's or a third party's, without Customer's prior written opt-in consent.
> 6.3 Service Data. Customer grants Quillstream a non-exclusive, royalty-free license during the term of each Order Form to use Inputs and Outputs solely to provide the Services to Customer, to prevent abuse and address security or technical issues, and as required by law. Quillstream may use logs, telemetry, and metadata that do not include the content of Inputs or Outputs and do not identify Customer, its end users, or any individual, to operate, secure, and improve the Services. Quillstream will retain Inputs and Outputs for no more than thirty (30) days unless needed to investigate abuse, and will delete them on Customer's request or termination.
> 11.1 (replace last sentence) Customer Content, Inputs, and Outputs are Customer's Confidential Information.

Also ask for a data processing addendum covering personal data in Inputs, a subprocessor list, and breach notice within 72 hours (see issue 9).
**Fallback:** No training on Inputs or Outputs (opt-out on request effective within 30 days at minimum), Inputs and Outputs treated as Confidential Information, and a retention limit.
**Likelihood vendor agrees:** Common. Enterprise API providers routinely agree not to train on API inputs and outputs; this is a standard enterprise ask.

### 2. Renewal ratchet: your commitment can jump to 120% of recent usage, measured after you can no longer leave - Severity: High - Priority: Must-fix
**What it says** (OF Special Term 1): "this Order Form will renew automatically for successive twelve (12) month terms unless either party gives notice of non-renewal at least sixty (60) days before the end of the then-current term. The monthly Committed Spend for each renewal term will equal the greater of (a) the monthly Committed Spend for the expiring term or (b) one hundred twenty percent (120%) of Customer's average monthly Usage Fees during the final three (3) months of the expiring term."
**What it means for you:** Success, a launch spike, a load test, or a leaked API key (which you pay for under 3.2) in October-January automatically raises next year's non-cancellable commitment, and it can never go down. The timing makes it worse: the measurement window is 2027-10-15 to 2028-01-14, but your non-renewal deadline is 2027-11-15. Two of the three measured months happen after you've lost the right to walk away, so you can't know the renewal number when you decide. This also overrides the Terms' 30-day notice (5.1) with 60 days.
**Worst case:** If usage averages $4,000/month in the final quarter (perhaps one heavy month), the renewal commitment becomes $4,800/month = **$57,600** for 2028, non-cancellable ($27,600 more than this year), even if usage then falls back.
**Ask for:** Renewal at the same commitment unless you agree in writing to a change, with 30-day notice.
**Replacement language** (replace OF Special Term 1):
> 1. Renewal. This Order Form will renew automatically for successive twelve (12) month terms unless either party gives notice of non-renewal at least thirty (30) days before the end of the then-current term. The monthly Committed Spend for each renewal term will equal the monthly Committed Spend for the expiring term unless the parties agree otherwise in writing. Quillstream will send Customer written notice of the upcoming renewal, including the renewal Committed Spend and the non-renewal deadline, at least thirty (30) days before that deadline. Customer may reduce the monthly Committed Spend for any renewal term by written notice given before the non-renewal deadline.

**Fallback:** Keep a usage-based reset but measure it over the full 12 months (not the last 3), at 80-100% rather than 120%, with a ceiling of 125% of the expiring commitment, and only usage from months that end before the non-renewal deadline.
**Likelihood vendor agrees:** Sometimes for removing the ratchet; common for measuring over a longer window or capping it.

### 3. Prices can change any time on 15 days' notice - Severity: High - Priority: Must-fix
**What it says** (Terms 4.2): "Use of the Services is charged at the list rates on the Pricing Page in effect at the time of use, less any discount stated in the Order Form ("Usage Fees")."
(Terms 4.3): "Quillstream may change the list rates on the Pricing Page at any time upon fifteen (15) days' notice by email or by posting in the console."
**What it means for you:** The rate table in the Order Form is "informational only." Your 15% discount is off whatever list price is in effect, and list price can rise mid-term with 15 days' notice (possibly only a console post), while your $2,500/month commitment stays non-cancellable. For a product whose unit economics depend on token prices, this is a real margin risk.
**Worst case (illustrative):** A 25% increase in qs-large-3 output pricing ($24.00 to $30.00 list) raises your discounted rate from $20.40 to $25.50 per million tokens. Your $2,500 commitment buys 20% fewer tokens, and overage costs 25% more, mid-term, with no exit.
**Ask for:** Lock the reference rates for the term.
**Replacement language** (add OF Special Term 4):
> 4. Price Protection. Notwithstanding Sections 4.2 and 4.3 of the Terms, the list rates for the models listed in this Order Form will not exceed the Reference List Rates stated in this Order Form during the term, and Customer will receive the benefit of any reduction in list rates. For any renewal term, list rates for those models (or their successors under Special Term 5) will not increase by more than five percent (5%) over the rates in effect for the expiring term, and Quillstream will give written notice of any increase at least thirty (30) days before the non-renewal deadline.

**Fallback:** Rates locked for the initial term only; mid-term increases allowed only with 60 days' notice and a right to terminate without paying the remaining Committed Spend.
**Likelihood vendor agrees:** Common for locking rates during a committed term.

### 4. Models can be retired on 14 days' notice, with no refund or exit - Severity: High - Priority: Must-fix
**What it says** (Terms 7.2): "Quillstream may deprecate or retire any model, model version, or API endpoint upon fourteen (14) days' notice. Deprecation or retirement does not reduce Committed Spend or entitle Customer to any refund, credit, or termination right."
(Terms 7.1): "Quillstream may update the Services and its models from time to time."
**What it means for you:** Your product will be built and tested against specific models (the Order Form names qs-large-3, qs-swift-3, and qs-embed-2). Quillstream can retire any of them in two weeks, and can change model behavior at any time, while you keep paying. Retiring qs-embed-2 is especially painful, because a new embedding model usually means re-embedding all your stored data. Two weeks isn't enough to re-test prompts and ship a release.
**Worst case:** Quillstream retires the model your feature depends on with 14 days' notice; your AI features break or degrade for your customers while you scramble, and you still owe the full Committed Spend.
**Ask for** (add OF Special Term 5):
> 5. Model Continuity. Quillstream will not retire or materially change the behavior of any model or model version listed in this Order Form, or any API endpoint Customer is using, on less than one hundred eighty (180) days' written notice, and will make available before retirement a successor model with substantially similar or better capabilities at the same or lower rates. Pinned model versions will not change behavior during their supported life. If Quillstream retires a listed model without such a successor, Customer may terminate this Order Form on written notice without liability for the remaining Committed Spend.

**Fallback:** 90 days' notice for generally available models, and Committed Spend usable on the successor model at the same discount.
**Likelihood vendor agrees:** Common for longer notice (many providers already publish 3-12 month deprecation schedules); sometimes for the termination right.

### 5. You carry all the IP risk for AI output, uncapped - Severity: High - Priority: Must-fix
**What it says** (Terms 9.1): "Quillstream has no obligation under this Section 9.1 for any claim arising from (a) Outputs; (b) Inputs or Customer Content; (c) the combination of the Services with any product, data, or service not provided by Quillstream; or (d) modification of the Services by anyone other than Quillstream."
(Terms 9.2): "Customer will defend, indemnify, and hold harmless Quillstream and its affiliates from and against any third-party claim, and all resulting losses, damages, and expenses (including reasonable attorneys' fees), arising out of or relating to (a) Inputs or Customer Content; (b) Outputs, or Customer's use or distribution of Outputs; or (c) Customer Applications."
**What it means for you:** "Indemnify" means paying the other side's legal costs and damages. The main legal risk with generative AI is a claim that a model or its output infringes someone's copyright. Quillstream's IP indemnity excludes Outputs entirely, and it also excludes any "combination" with things it didn't provide - which describes every use of an API inside your product. So in practice it covers very little. Your indemnity runs the other way and covers any claim about Outputs or your application, including claims that really arise from how Quillstream trained its models. 10.3 makes yours uncapped; Quillstream's is under the ~$2,500 cap.
**Worst case:** A rights-holder sues both companies claiming Quillstream's model reproduces copyrighted material in your product's output. Quillstream can tender its defense to you under 9.2(b), and you pay both sides' lawyers.
**Ask for:** An output indemnity, a narrower customer indemnity, and indemnities outside the cap.
**Replacement language** (replace the last sentence of 9.1; add to the end of 9.2):
> 9.1 (replacement exclusions) Quillstream's obligations under this Section 9.1 include claims alleging that Outputs, as generated by the Services, infringe or misappropriate a third party's intellectual property rights, except to the extent the claim arises from (a) Inputs or Customer Content, (b) Customer's modification of Outputs, (c) Customer's use of Outputs after Quillstream has notified Customer of the claim, or (d) Customer's intentional attempt to generate infringing content. Exclusion for combinations applies only where the claim would not have arisen but for the combination.
> 9.2 (add) Customer has no obligation under this Section 9.2 for any claim covered by Section 9.1 or to the extent arising from the Services, Quillstream's models or their training data, or Quillstream's breach of the Agreement.

**Fallback:** Get the carve-out sentence in 9.2 and an output indemnity limited to claims about model training data, subject to a separate cap (e.g., $250,000).
**Likelihood vendor agrees:** Sometimes. Several large AI providers now offer output IP indemnities to enterprise customers, which gives you a reasonable basis to ask.

### 6. Liability cap of one month's fees, and only you have carve-outs - Severity: Medium - Priority: Should ask
**What it says** (Terms 10.2): "EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE AMOUNTS PAID BY CUSTOMER TO QUILLSTREAM UNDER THE AGREEMENT IN THE ONE (1) MONTH PRECEDING THE EVENT GIVING RISE TO THE CLAIM."
(Terms 10.3): "SECTIONS 10.1 AND 10.2 DO NOT APPLY TO CUSTOMER'S PAYMENT OBLIGATIONS, CUSTOMER'S OBLIGATIONS UNDER SECTION 9.2, OR CUSTOMER'S BREACH OF SECTION 2.2."
**What it means for you:** Quillstream's liability is about $2,500 (one month of commitment plus any overage that month), versus a market baseline of 12 months. Every carve-out in 10.3 protects Quillstream. Breaching the use restrictions in 2.2 exposes you without limit, and 2.2(a) ("use the Services or Outputs to develop models that compete with Quillstream") is vague enough to cover, for example, fine-tuning a small in-house model on Quillstream outputs. There is no higher cap for a data breach or confidentiality failure.
**Worst case:** Quillstream leaks your customers' prompts; your recovery is about $2,500.
**Ask for** (replace Terms 10.2 and 10.3):
> 10.2 EXCEPT FOR EXCLUDED CLAIMS, EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE AMOUNTS PAID OR PAYABLE BY CUSTOMER UNDER THE AGREEMENT IN THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM. QUILLSTREAM'S TOTAL LIABILITY FOR BREACH OF SECTION 8.1, SECTION 11, OR ITS DATA PROTECTION OBLIGATIONS WILL NOT EXCEED THE GREATER OF THREE (3) TIMES THAT AMOUNT OR $250,000.
> 10.3 "EXCLUDED CLAIMS" MEANS EACH PARTY'S OBLIGATIONS UNDER SECTION 9, A PARTY'S GROSS NEGLIGENCE, FRAUD, OR WILLFUL MISCONDUCT, AND CUSTOMER'S OBLIGATION TO PAY FEES DUE. SECTIONS 10.1 AND 10.2 DO NOT APPLY TO EXCLUDED CLAIMS.

Also ask to clarify 2.2(a): "Fine-tuning or operating models for use within Customer Applications, and not offered as a general-purpose model or API to third parties, does not breach this Section 2.2(a)."
**Fallback:** 12 months paid or payable, mutual treatment of indemnities, and a 2x data-breach super cap.
**Likelihood vendor agrees:** Common for 12 months and mutuality; sometimes for the super cap.

### 7. No spending ceiling, and you pay for stolen-key usage - Severity: Medium - Priority: Should ask
**What it says** (Terms 3.2): "Customer is responsible for all use of the Services and all Fees incurred under its account or API Keys, whether or not such use was authorized by Customer, including use resulting from the loss, theft, or compromise of an API Key."
(Terms 3.3): "Quillstream does not guarantee that any alert will be delivered or that usage will be stopped at any threshold, and has no liability for usage exceeding any threshold."
**What it means for you:** A leaked key or a runaway loop in your code can run up overage with no ceiling, charged to your corporate card as it accrues (4.4). The spend cap in the console is not a promise. And that usage feeds the renewal ratchet (issue 2).
**Worst case:** A key leaked on a Friday is abused over a weekend; you owe the whole bill, and if it happens in the final quarter it also inflates next year's commitment.
**Ask for** (add to Terms 3.3):
> Quillstream will honor any hard spend limit Customer sets in the console by suspending API usage once the limit is reached. Customer is not responsible for Fees incurred after Customer notifies Quillstream that an API Key is compromised, or for Fees incurred above a hard spend limit that Quillstream failed to enforce. Usage resulting from a compromised API Key is excluded from any renewal Committed Spend calculation.

**Fallback:** A one-time credit for fraudulent usage reported within 7 days, and exclusion of that usage from the renewal calculation.
**Likelihood vendor agrees:** Sometimes.

### 8. Suspension 5 days after a failed card charge, no SLA - Severity: Medium - Priority: Should ask
**What it says** (Terms 4.5): "Quillstream may suspend Customer's access to the Services if any payment fails and is not remedied within five (5) days."
(Terms 7.3): "Quillstream will use commercially reasonable efforts to keep the Services available, as further described in the Documentation."
**What it means for you:** An expired corporate card can take your product's AI features offline in under a week, with no requirement that Quillstream warn you first. There is no uptime commitment, no service credits, and rate limits can be set in the Documentation (2.3), which Quillstream can change.
**Ask for** (replace Terms 4.5; add to 7.3):
> 4.5 Suspension. Quillstream may suspend Customer's access to the Services if an undisputed payment is more than fifteen (15) days overdue and remains unpaid ten (10) days after Quillstream's written notice to Customer's technical and billing contacts of the intended suspension.
> 7.3 (add) Quillstream will make the Services available at least 99.5% of each calendar month, excluding scheduled maintenance announced at least 48 hours in advance. If availability falls below that level in any three (3) months within a twelve (12) month period, Customer may terminate this Order Form without liability for the remaining Committed Spend. Quillstream will not reduce Customer's rate limits below those in effect on the Effective Date during the term.

**Fallback:** The suspension notice and cure period alone, plus a chronic-outage exit at a lower threshold.
**Likelihood vendor agrees:** Common for suspension notice; sometimes for an SLA.

### 9. No breach notice, subprocessor list, or DPA - Severity: Medium - Priority: Should ask
**What it says:** 8.1 says Quillstream will "maintain reasonable administrative, technical, and physical safeguards designed to protect Customer Content and Service Data, and will not materially decrease the overall security of the Services during the term of an Order Form." Nothing else: I searched for breach, notif, subprocess, DPA, insurance, delete, and retention and found no breach-notice deadline, subprocessor terms, data processing addendum, or insurance commitment.
**What it means for you:** You are pushing your customers' data through this service, and 6.5 puts the consent burden on you, but you'd have no contractual right to learn of a breach in time to tell your own customers.
**Ask for** (new Section 8.4):
> 8.4 Security Incidents and Subprocessors. Quillstream will notify Customer in writing within seventy-two (72) hours after becoming aware of any unauthorized access to Customer Content, Inputs, or Outputs, and will cooperate with Customer's investigation and remediation. Quillstream will maintain a current list of subprocessors, give at least thirty (30) days' notice before adding one, and remain liable for its subprocessors. The parties will execute Quillstream's data processing addendum for personal data in Inputs and Customer Content. Quillstream will maintain cyber liability insurance of at least $2,000,000 per claim.

**Fallback:** Breach notice within 72 hours and the DPA; skip insurance.
**Likelihood vendor agrees:** Common.

## Conflicts between documents
- **Renewal notice period:** Terms 5.1 says notice of non-renewal "at least thirty (30) days before the end of the then-current term"; OF Special Term 1 says "at least sixty (60) days before the end of the then-current term." The Order Form controls (Terms 12.2, OF Special Term 3), so the deadline is 60 days: 2027-11-15.
- **Renewal commitment:** Terms 5.1 renews "at the same monthly Committed Spend"; OF Special Term 1 renews at the greater of current commitment or 120% of recent usage. The Order Form controls. See issue 2.
- **Named models vs. deprecation:** the OF lists qs-large-3, qs-swift-3, and qs-embed-2 as the Services, while Terms 7.2 lets Quillstream retire any model on 14 days' notice. Not a direct conflict (the OF doesn't promise the models stay available), so 7.2 likely applies. See issue 4.
- **Prices:** the OF rate table is "informational only," so it does not override Terms 4.2/4.3. See issue 3.

## Documents referenced but not provided
1. **Acceptable Use Policy** (Terms 2.2(c), 2.4) - binding through the use restrictions; you are also responsible for your end users' compliance. No URL or version is given. Breach of 2.2 carries uncapped liability (10.3). Request a dated copy and review it against your product's use cases.
2. **Documentation** at docs.quillstream.example, "as updated from time to time" (1.3) - governs rate limits (2.3) and the availability description (7.3). Quillstream can change it.
3. **Pricing Page** at quillstream.example/pricing (1.6) - sets every price you pay (4.2) and can change on 15 days' notice (4.3).
Request dated copies of all three as of the Effective Date, and attach the AUP.

## Low-priority notes
- **Terms changes (12.3)** apply only at your next renewal, which is fair, but watch for a new version before each renewal deadline. The Documentation and Pricing Page can change mid-term (see issues 3, 8).
- **Output similarity (6.4)** - standard for AI services; other customers may get similar output. Don't count on exclusivity in generated content.
- **Fine-tuned models:** ownership and deletion of any model Quillstream fine-tunes on your datasets aren't addressed. If you plan to fine-tune, ask that fine-tuned models are for your exclusive use and deleted at termination.
- **Exit (5.4):** only uploaded Customer Content is downloadable for 30 days; covered by the retention/deletion language in issue 1.
- **Committed Spend acceleration (5.3):** remaining commitment is due if the Order Form ends other than by your termination for cause. Normal for committed-spend deals; the issue 3, 4, and 8 language gives you exits that avoid it.
- **Governing law California, San Francisco courts (12.1)** - inconvenient for a Rhode Island company but common for AI vendors; not worth leverage.
- **Confidentiality lasts 3 years after termination (11.2).** Ask that Customer Content, Inputs, and Outputs stay confidential as long as Quillstream holds them.
- **No force majeure clause, no publicity clause, no audit right** (scanner zero hits for force majeure and audit) - neutral to favorable.
- **Rhode Island law** offers no automatic-renewal protection for business buyers that I'd rely on; calendar the deadline.

## What's fine or favorable
- You own Customer Content, Inputs, and Outputs (6.1) - once issue 1 removes the Service Data license, this becomes meaningful.
- Security warranty with a no-material-decrease promise (8.1).
- Mutual termination for cause with a 30-day cure, and no acceleration if you terminate for Quillstream's breach (5.2, 5.3).
- No vendor termination for convenience.
- Revised Terms bind you only from the next renewal (12.3).
- Notices both ways by email (12.4) - easy non-renewal.
- Mutual assignment with a merger exception (12.5).
- 15% usage discount and four hours of launch support (OF).
- No arbitration, jury waiver, or one-way attorneys' fees outside the indemnity.
- Order Form arithmetic: $2,500 x 12 = $30,000.

## Full checklist
| # | Item | Status | Where | Note |
|---|---|---|---|---|
| 1.1 | Initial term / start | Found | OF | 12 months from 2027-01-15 - fine |
| 1.2 | Auto-renewal | Found | Terms 5.1; OF ST1 | 12-month renewals |
| 1.3 | Notice window | Found | OF ST1; Terms 12.4 | 60 days, email - OK |
| 1.4 | Renewal reminder | Silent | - | Hurts given the ratchet (issue 2) |
| 1.5 | Renewal pricing | Found | OF ST1 | 120% usage ratchet (issue 2) |
| 1.6 | OF term overrides | Found | OF ST1 | Overrides 5.1 notice and commitment |
| 2.1 | Renewal increase cap | Silent | - | No cap on rates or commitment (issues 2, 3) |
| 2.2 | Mid-term price changes | Found | Terms 4.3 | 15 days' notice (issue 3) |
| 2.3 | Expiring discounts | Found | OF | 15% discount; renewal status unstated - ask that it continue |
| 2.4 | Minimum commitment | Found | Terms 4.1; OF | $2,500/month, no rollover |
| 2.5 | Overages | Found | Terms 4.2, 4.4 | At discounted list; charged as accrued |
| 2.6 | Usage / credits expire | Found | Terms 4.1 | Unused commitment expires monthly |
| 2.7 | Payment terms | Found | Terms 4.4; OF | Card on file, in advance - normal for API |
| 2.8 | Late fees / collections | Found | Terms 4.5 | Suspension after 5 days (issue 8) |
| 2.9 | Non-cancellable | Found | Terms 5.3, 7.2 | Even after model retirement (issue 4) |
| 2.10 | Other fees | Found | Terms 4.6 | Taxes only - fine |
| 2.11 | Total commitment | Found | OF | $30,000; up to $57,600+ at renewal (issue 2) |
| 3.1 | Customer termination for cause | Found | Terms 5.2 | 30-day cure - fine |
| 3.2 | Termination for convenience | Silent | - | Normal; ask targeted exits (issues 3, 4, 8) |
| 3.3 | Vendor termination | Found | Terms 5.2, 7.2 | For cause only, but can retire models |
| 3.4 | Insolvency | Silent | - | Low |
| 3.5 | Fee acceleration | Found | Terms 5.3 | Normal for commit deals (Low) |
| 3.6 | Transition assistance | Silent | - | Low |
| 4.1 | Suspension triggers | Found | Terms 4.5 | Failed payment, 5 days, no notice (issue 8) |
| 4.2 | Fees during suspension | Silent | - | Commitment continues; Low |
| 5.1 | Vendor cap amount | Found | Terms 10.2 | 1 month paid (issue 6) |
| 5.2 | Mutuality | Found | Terms 10.3 | Carve-outs only against you (issue 6) |
| 5.3 | Super cap | Silent | - | Issue 6 |
| 5.4 | Consequential waiver | Found | Terms 10.1 | Standard; doesn't mention data |
| 5.5 | Vendor IP indemnity | Found | Terms 9.1 | Excludes Outputs and combinations (issue 5) |
| 5.6 | Customer indemnity | Found | Terms 9.2 | Broad, uncapped (issue 5) |
| 5.7 | Data-breach indemnity | Silent | - | Issue 9 |
| 5.8 | Insurance | Silent | - | Scanner zero hits (issue 9) |
| 6.1 | Ownership | Found | Terms 6.1 | You own, subject to 6.3 (issue 1) |
| 6.2 | Vendor license | Found | Terms 6.3 | Perpetual, irrevocable (issue 1) |
| 6.3 | Aggregated data | Found | Terms 6.3 | Logs/telemetry included in Service Data |
| 6.4 | AI training | Found | Terms 6.2, 6.3 | Allowed on Inputs/Outputs (issue 1) |
| 6.5 | Security standard | Found | Terms 8.1 | "Reasonable" safeguards; no named standard |
| 6.6 | Breach notification | Silent | - | Issue 9 |
| 6.7 | Subprocessors | Silent | - | Issue 9 |
| 6.8 | DPA / privacy | Found | Terms 6.5 | Consent burden on you, no DPA (issues 1, 9) |
| 6.9 | Data export | Found | Terms 5.4 | Customer Content only, 30 days |
| 6.10 | Retention / deletion | Found | Terms 5.4, 6.3 | Content deleted after 30 days; Service Data kept forever (issue 1) |
| 6.11 | Confidentiality | Found | Terms 11.1 | Service Data excluded (issue 1) |
| 7.1 | Uptime SLA | Found | Terms 7.3 | Commercially reasonable efforts only (issue 8) |
| 7.2 | SLA credits | Silent | - | Issue 8 |
| 7.3 | Support | Found | OF ST2 | 4 hours launch support; nothing ongoing - Low |
| 7.4 | Warranties | Found | Terms 8.1-8.3 | Security only; Outputs disclaimed (normal) |
| 8.1 | Right to change terms | Found | Terms 12.3, 7.1 | Terms at renewal (fine); models any time (issue 4) |
| 8.2 | Docs by URL | Found | Terms 1.3, 1.6, 2.2 | AUP, Documentation, Pricing Page |
| 8.3 | Order of precedence | Found | Terms 12.2; OF ST3 | OF controls |
| 8.4 | Click-through | Silent | - | Low |
| 9.1 | Governing law / venue | Found | Terms 12.1 | California - Low |
| 9.2 | Arbitration / jury | Silent | - | Helps |
| 9.3 | Attorneys' fees | Found | Terms 9.2 | Only via your indemnity (issue 5) |
| 9.4 | Shortened claim period | Silent | - | Helps |
| 9.5 | Assignment | Found | Terms 12.5 | Mutual - fine |
| 9.6 | Publicity | Silent | - | Fine |
| 9.7 | Audit of your usage | Silent | - | Scanner zero hits; N/A (metered usage) |
| 9.8 | Restrictions on you | Found | Terms 2.2 | Vague "compete" clause, uncapped (issue 6) |
| 9.9 | Force majeure | Silent | - | Scanner zero hits; neutral |
| 9.10 | Entire agreement | Silent | - | No integration clause; still write promises into the OF |

## Pushback email (ready to send)
Subject: Quillstream Order Form QS-ENT-30571 - requested changes before signature

Hi Elena,

Thanks for the order form. We're excited to build on Quillstream for a January 15 start. Because we'll be sending our customers' data through the API and shipping the output in our product, we need a few changes before we sign, in priority order:

1. **Data use (Sections 6.2, 6.3, 11.1):** no training or model improvement on our Inputs or Outputs, use limited to providing the service, a short retention period, and Inputs and Outputs treated as our Confidential Information.
2. **Renewal (Order Form Special Term 1):** renewal at the same Committed Spend unless we agree otherwise, 30-day notice, and a renewal reminder.
3. **Pricing (Sections 4.2, 4.3):** the reference rates in the Order Form locked for the term, with any renewal increase capped at 5%.
4. **Model retirement (Section 7.2):** 180 days' notice before retiring a model we use, a comparable successor at the same or lower price, and a right to exit if none is offered.
5. **Indemnity (Sections 9.1, 9.2):** IP indemnity that covers Outputs, and no indemnity from us for claims arising from Quillstream's models or training data.

We'd also ask for: a 12-month liability cap with a higher cap for data incidents (Section 10); a hard spend limit you'll enforce and relief for usage after we report a compromised key (Section 3); written notice and 10 days to cure before any suspension, plus an availability commitment (Sections 4.5, 7.3); a 72-hour breach notice, subprocessor list, and DPA; and a clarification that fine-tuning models for use inside our own product doesn't breach Section 2.2(a). Please also send dated copies of the Acceptable Use Policy and current Pricing Page.

Proposed wording for each is attached. Happy to walk through it on a call.

Best,
[Name]
Pellbrook Software Co.

## Before you sign, and after
- **Before signing:** check your own customer contracts and privacy policy for limits on sending customer data to third-party AI providers; get the AUP and a dated Pricing Page; set a hard spend limit in the console and keep API keys server-side only (3.1 requires it anyway).
- **Calendar:** 2027-03-16 - last day of the 60-day launch-support window, so use the four hours before then; 2027-10-01 - decide on renewal and review usage (the measurement window opens 2027-10-15); 2027-10-25 - final reminder; **2027-11-15 - last day for non-renewal notice by email to legal@quillstream.example** (if the ratchet stays, decide with only one measured month in hand).
- Watch the console and your account email for rate-change and deprecation notices (15 and 14 days respectively, as written), and assign an engineering owner to them.
- Download any uploaded Customer Content within 30 days of termination.
- Keep the signed Order Form and dated copies of the Terms, AUP, Documentation, and Pricing Page.
