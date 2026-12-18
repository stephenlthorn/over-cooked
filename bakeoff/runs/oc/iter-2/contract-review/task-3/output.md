# Contract review: Quillstream API - Order Form QS-ENT-30571

Reviewed: Quillstream Enterprise API Terms (last revised August 4, 2026) and Order Form QS-ENT-30571, both in input/agreement.md. Not provided and not reviewed: the Pricing Page (quillstream.example/pricing), the Documentation (docs.quillstream.example) and the Acceptable Use Policy. There is no SLA or data processing addendum. Not a substitute for a lawyer; where a call depends on law in your state, this says so.

## Bottom line
Do not sign as-is. You are building your product on an API where Quillstream controls the price, the models and the renewal number, and you carry almost all the risk. What will actually hurt: (1) the renewal commitment **ratchets up to 120% of your usage in the last three months of the term, two of which fall after your November 15, 2027 cancel-by date** - a launch spike can turn $30,000 a year into **$64,800** you cannot back out of (Issue 1); (2) list prices can change **on 15 days' notice** and any model you built on can be **retired on 14 days' notice** while the $2,500 monthly commitment keeps running (Issues 2, 6); (3) **your customers' prompts and the outputs are licensed to Quillstream forever** to train its models, and are expressly not confidential (Issue 5); (4) a leaked API key makes you liable for **unlimited usage**, charged straight to your card (Issue 4); and (5) Quillstream's total liability is about **one month's payment ($2,500)** while you indemnify it, without limit, for claims about the outputs its own models produce (Issues 7-8). The committed-spend structure and 15% discount are normal; the terms around them are not.

## Key dates
Term runs January 15, 2027 to January 14, 2028 (12 months from the Effective Date).

| Date | What happens | Source |
|------|--------------|--------|
| 2027-01-15 | Expected first $2,500 monthly Committed Spend charge ("monthly in advance"; the exact charge day is not stated) | Order Form; Terms 4.4 |
| 2027-03-15 | Last day of the 4 hours of launch support (first 60 days, counting January 15 as day 1) | Order Form Special Term 2 |
| Any rate notice + 15 days | New list rates take effect (notice may only be a console posting) | Terms 4.3 |
| Any retirement notice + 14 days | A model or endpoint you use can be switched off | Terms 7.2 |
| Failed card payment + 5 days | Quillstream may suspend your access; the clause does not require notice | Terms 4.5 |
| 2027-10-15 to 2028-01-14 | The three months whose usage sets the renewal commitment (120% of the average) | Order Form Special Term 1 |
| **2027-11-15 (Mon)** | **Last day to give non-renewal notice by email to legal@quillstream.example.** Miss it and you renew for 12 months at the ratcheted commitment | Order Form Special Term 1; Terms 12.4 |
| 2028-01-14 | Term ends | Order Form Term |
| 2028-02-13 | If the contract ends January 14, 2028 and the window applies, last day to download uploaded Customer Content (30 days); it is then deleted. As written the window applies only to "termination", not expiry (Issue 10) | Terms 5.4 |
| 2028-11-15 (Wed) | Non-renewal deadline for the first renewal term | Order Form Special Term 1 |

## Money at stake
| Scenario | Cost | Arithmetic | Source |
|----------|------|------------|--------|
| Minimum spend as signed | $30,000 | $2,500 x 12 months | Order Form; Terms 4.1 |
| Slow pre-launch months forfeit commitment | $7,600 lost | 4 months using $600 each: ($2,500 - $600) x 4 | Terms 4.1 |
| Renewal after a launch-quarter spike | $64,800/year | average Usage Fees of $4,500 in the last 3 months x 120% = $5,400/month x 12 | Order Form Special Term 1 |
| List price doubles mid-term | usage cost doubles | e.g. 100M input + 100M output tokens on qs-large-3: $510 + $2,040 = $2,550/month at today's net rates ($6.00 and $24.00 less 15%), $5,100 at double | Terms 4.2, 4.3; Order Form rate table |
| Leaked API key (illustrative) | $20,400 per billion output tokens | 1,000M x $24.00 x 0.85 = $20,400 on qs-large-3, no ceiling | Terms 3.2, 3.3 |
| Quillstream terminates for your breach after the first monthly charge | $27,500 due at once | 11 remaining months x $2,500 | Terms 5.3 |
| Quillstream's liability cap, month 1 | $2,500 ($0 for an event before the first charge clears) | amounts paid in the preceding one month | Terms 10.2 |
| Quillstream's liability cap, month 12 and the last month | about $2,500 | one month's Committed Spend, plus any Overage paid that month | Terms 10.2 |
| Your liability for your indemnity, fees and breach of the use restrictions | unlimited | carved out of the cap | Terms 10.3 |

## Must-fix (push back before signing)

### 1. Renewal commitment ratchets up, and is set after you can no longer leave
- **Where:** Order Form Special Term 1 (overrides Terms 5.1 under 12.2 and Special Term 3); Terms 4.2 ("Usage Fees")
- **What it says:** renewal Committed Spend is "the greater of (a) the monthly Committed Spend for the expiring term or (b) one hundred twenty percent (120%) of Customer's average monthly Usage Fees during the final three (3) months of the expiring term", with non-renewal notice "at least sixty (60) days before the end".
- **What it means for you:** the Terms said renewals stay at the same commitment with a 30-day window; the Order Form doubles the window and adds a ratchet that only goes up. "Usage Fees" means all your usage, not just overage, so a successful launch, a load test or a leaked key in October-January resets your floor for every later year. The cancel-by date (November 15, 2027) comes before two of the three measuring months, and Quillstream controls the input by changing list prices (Issue 2). Nothing requires Quillstream to tell you the renewal number. This is the normal case, not a rare spike: (b) beats (a) once average usage passes $2,083.33 a month ($2,500 / 1.2), so simply using your full commitment ($2,500) renews you at $3,000 a month, $36,000 a year. Quillstream can also decline to renew on the same 60 days' notice, leaving your product 60 days to move providers, and revised Terms posted after your deadline bind the renewal year (Issue 14).
- **Worst case:** average usage of $4,500 a month in the window gives $5,400 a month, $64,800 for the renewal year ($34,800 more than year 1), owed whether you use it or not.
- **Ask for:** renewal at the same commitment, a 30-day window, and the renewal number in writing before the deadline.
> Replace Order Form Special Term 1 with: "1. Renewal. This Order Form will renew automatically for successive twelve (12) month terms at the same monthly Committed Spend unless either party gives notice of non-renewal at least thirty (30) days before the end of the then-current term. Quillstream will email Customer's Technical Contact a renewal reminder stating the renewal date and monthly Committed Spend at least thirty (30) days before the non-renewal deadline; if it does not, Customer may give notice of non-renewal at any time before the renewal date. Quillstream may give notice of non-renewal only at least one hundred eighty (180) days before the end of the then-current term." (180 days is my suggested opening.)
- **Fallback:** keep the ratchet, but measured over months 1-9 of the term, excluding Overage from compromised keys, and capped at 110% of the expiring commitment.

### 2. Quillstream can raise prices at any time on 15 days' notice
- **Where:** Terms 4.2, 4.3; Order Form "Reference List Rates ... (informational only)" and Usage Discount
- **What it says:** usage is charged "at the list rates on the Pricing Page in effect at the time of use"; Quillstream "may change the list rates on the Pricing Page at any time upon fifteen (15) days' notice by email or by posting in the console."
- **What it means for you:** your 15% is off a list Quillstream can move whenever it likes, and nothing defines a "token" or how Quillstream counts them, so the bill can also grow through a metering change; and the rate table in your Order Form is expressly only informational. A console posting counts as notice. You cannot leave mid-term (Issue 3), so you absorb any increase, and it also feeds the renewal ratchet (Issue 1).
- **Worst case:** if list doubles, the same traffic costs twice as much: $2,550 a month becomes $5,100 for 100M input and 100M output tokens on qs-large-3.
- **Ask for:** the Order Form rates frozen for the term.
> Add to the Order Form: "4. Rate Lock. Notwithstanding Section 4.3 of the Terms, the list rates shown in this Order Form apply to the named models for the entire term and any renewal term, and any other model's list rate will not increase during a term. List-rate decreases apply immediately. Tokens are counted using the tokenizer Quillstream publishes for each model on the Effective Date, and a change in tokenizer or metering will not increase the Usage Fees for the same traffic during a term."
- **Fallback:** increases only at renewal, capped at 5%, with notice at least 30 days before the non-renewal deadline.

### 3. Unused commitment is forfeited every month, and you cannot get out
- **Where:** Terms 4.1, 5.3, 5.2; Order Form Monthly Committed Spend
- **What it says:** "Unused Committed Spend expires at the end of each month, does not roll over, and is not refundable"; "Committed Spend is non-cancellable. Upon termination of an Order Form for any reason other than termination by Customer under Section 5.2, all Committed Spend for the remainder of the then-current term becomes immediately due."
- **What it means for you:** a committed-spend discount is normal, but here the commitment is measured month by month, so slow pre-launch months are simply lost while busy months go into overage. You have no right to leave except for Quillstream's uncured material breach. If Quillstream terminates you for a breach - including one by your end users under 2.4, or a failed card payment - all remaining months are due at once, and payment obligations are uncapped (10.3).
- **Worst case:** $7,600 forfeited in four slow months; $27,500 due at once if terminated after the first monthly charge.
- **Ask for:** a commitment pooled over the year, and acceleration only for unpaid undisputed amounts.
> Replace the last sentence of Terms Section 4.1 with: "Committed Spend is measured over each twelve-month term; Usage Fees in any month are drawn down against the total Committed Spend for the term, and Overage arises only once that total is used. Up to one month of unused Committed Spend rolls over into the next term."
> Replace the second sentence of Terms Section 5.3 with: "If Quillstream terminates an Order Form under Section 5.2 because Customer failed to pay undisputed amounts, the Committed Spend for the following three (3) months becomes due. No other Committed Spend accelerates on termination. If Customer terminates under Section 5.2, Quillstream will refund prepaid Committed Spend for the period after termination."
- **Fallback:** quarterly pooling, and acceleration limited to three months for any termination for your breach.

### 4. You pay for all usage on a stolen key, with no spending limit
- **Where:** Terms 3.2, 3.3, 4.4, 10.3
- **What it says:** Customer is responsible for all Fees "whether or not such use was authorized by Customer, including use resulting from the loss, theft, or compromise of an API Key"; alerts are "for convenience only" and Quillstream "has no liability for usage exceeding any threshold."
- **What it means for you:** once your product is live, a key leaked from a log or a bug in a retry loop can run up charges with no ceiling, and Quillstream may charge your card each time overage passes $1,000 in a month (4.4). "Fees" is not even defined. If the card then declines, you can be suspended in 5 days (Issue 10).
- **Worst case:** $20,400 for each billion output tokens on qs-large-3 (1,000M x $24.00 x 0.85), with no cap.
- **Ask for:** a hard monthly spending limit you set, and no liability for use after you report a compromise.
> Add to Terms Section 3.3: "Quillstream will stop processing requests under Customer's account once Usage Fees in a month reach the hard limit Customer sets in the console (initially $7,500, being three times the monthly Committed Spend). Customer is not responsible for Fees from use of an API Key after Customer notifies Quillstream that the key is compromised, or for use Quillstream's systems flag as anomalous before Customer is notified."
- The $7,500 initial limit is my suggestion; set it to what your budget can absorb.
- **Fallback:** a guaranteed alert at a threshold you set, and a good-faith review of charges from a compromised key.

### 5. Your customers' prompts and the outputs can train Quillstream's models, forever, and are not confidential
- **Where:** Terms 1.2, 1.7, 6.1, 6.2, 6.3, 6.5, 11.1
- **What it says:** Quillstream gets "a worldwide, royalty-free, perpetual, and irrevocable license to use, reproduce, and analyze Service Data to provide, maintain, secure, and improve the Services and Quillstream's models, and to develop new products and services"; "Service Data is governed by Section 6 and is not Confidential Information."
- **What it means for you:** the no-training promise in 6.2 covers only "Customer Content" - files uploaded through the Data Upload feature - and only "general-purpose models". Everything that actually flows through your product (prompts, retrieved context inserted into prompts, end-user data, outputs, logs) is "Service Data", which Quillstream may use to train models and build new products, forever, with no anonymisation, and which has no confidentiality protection. Your "ownership" of Inputs and Outputs in 6.1 is "subject to" this licence. And 6.5 makes you get consent from every individual for this processing, which your customers will not give; a claim about it comes back to you under your indemnity (Issue 8).
- **Worst case:** your customers' confidential data is used to train a model serving your competitors; you breach your own customer contracts and privacy promises with no recourse.
- **Ask for:** use only to provide the service, no training on any of your data, and confidentiality for Inputs and Outputs.
> Replace Terms Section 6.3 with: "6.3 Service Data. Quillstream will use Inputs and Outputs only to provide the Services to Customer, and will not use Customer Content, Inputs or Outputs to train, fine-tune or improve any model or to develop other products. Quillstream may use logs, telemetry and metadata to provide, maintain and secure the Services, and may retain Inputs and Outputs for no more than thirty (30) days for abuse monitoring." (Thirty days is my suggested opening.)
> In Terms Section 11.1, replace "Service Data is governed by Section 6 and is not Confidential Information." with "Customer Content, Inputs and Outputs are Customer's Confidential Information."
> In Terms Section 6.5, delete "as described in this Agreement" and add: "Quillstream will process personal data only on Customer's instructions and in accordance with a data processing addendum to be signed with this Order Form."
- **Fallback:** a written opt-out from all training (not only on general-purpose models), with Inputs and Outputs confidential.

### 6. Models can be retired, changed or throttled while you keep paying
- **Where:** Terms 7.1, 7.2, 2.3, 1.3; Order Form Services
- **What it says:** Quillstream "may deprecate or retire any model, model version, or API endpoint upon fourteen (14) days' notice. Deprecation or retirement does not reduce Committed Spend or entitle Customer to any refund, credit, or termination right."
- **What it means for you:** your Order Form names qs-large-3, qs-swift-3 and qs-embed-2, but 7.2 lets Quillstream switch any of them off in two weeks, and the replacement is priced at whatever list applies (Issue 2). 7.1 lets it change model behaviour at any time, and rate limits (2.3) live in Documentation it can rewrite. A retired embedding model means re-indexing everything; a retired base model may take your fine-tunes with it. You still owe the commitment and cannot leave.
- **Worst case:** qs-large-3 retired in month 2: 14 days to re-test and ship, and the remaining ten monthly charges (months 3-12, 10 x $2,500 = $25,000) still owed, with no exit.
- **Ask for:** long notice, an equal replacement at no higher price, and an exit with refund.
> Add to the Order Form: "5. Model Continuity. Notwithstanding Section 7.2 of the Terms, Quillstream will give at least one hundred eighty (180) days' notice before retiring any model or endpoint Customer has used in the preceding ninety (90) days, and will make available a replacement of equal or better capability at a list rate no higher than the retired model's. If it does not, or if Quillstream materially reduces Customer's rate limits, Customer may terminate this Order Form on notice with no further Committed Spend due and a refund of prepaid Committed Spend for the period after termination."
- **Fallback:** 90 days' notice, and the termination right only.

### 7. Quillstream's total liability is about $2,500
- **Where:** Terms 10.2, 10.3, 10.1
- **What it says:** "THE AMOUNTS PAID BY CUSTOMER TO QUILLSTREAM UNDER THE AGREEMENT IN THE ONE (1) MONTH PRECEDING THE EVENT"
- **What it means for you:** the most Quillstream can owe you for anything - leaking your customers' data, breaching its security warranty (8.1), its IP indemnity (9.1) - is one month's payment, and $0 before your first charge clears. All three exceptions in 10.3 apply only to you: your payments, your indemnity and your breach of the use restrictions are uncapped, and the waiver of lost profits stops protecting you for those. The cap reads as mutual but works one way.
- **Worst case:** a Quillstream breach exposes your customers' prompts: recovery about $2,500, whatever the cost to you.
- **Ask for:** 12 months of fees with a floor, a higher cap for data and confidentiality, and Quillstream's indemnity outside the cap.
> Replace Terms Section 10.2 with: "10.2 Cap. EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE AMOUNTS PAID AND PAYABLE BY CUSTOMER UNDER THE AGREEMENT IN THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM AND (B) $50,000. QUILLSTREAM'S LIABILITY FOR BREACH OF SECTION 6, 8.1 OR 11 IS SUBJECT TO A SEPARATE CAP OF THREE (3) TIMES THAT AMOUNT, IN ADDITION TO THE FOREGOING."
> Replace Terms Section 10.3 with: "10.3 Exceptions. SECTIONS 10.1 AND 10.2 DO NOT APPLY TO CUSTOMER'S OBLIGATION TO PAY FEES, EITHER PARTY'S OBLIGATIONS UNDER SECTION 9, CUSTOMER'S WILLFUL BREACH OF SECTION 2.2(a) OR 2.2(b), OR EITHER PARTY'S FRAUD, GROSS NEGLIGENCE OR WILLFUL MISCONDUCT. THE FOLLOWING ARE DIRECT DAMAGES NOT EXCLUDED BY SECTION 10.1: COSTS OF BREACH NOTIFICATION, FORENSIC INVESTIGATION AND CREDIT MONITORING TO THE EXTENT CAUSED BY QUILLSTREAM'S BREACH OF SECTION 8.1."
- The $50,000 floor is my suggested opening, not a market figure.
- **Fallback:** 12 months paid and payable with no floor, and Quillstream's 9.1 indemnity outside the cap.

### 8. You indemnify Quillstream, without limit, for its models' outputs
- **Where:** Terms 9.2, 9.1(a), 10.3, 8.2
- **What it says:** Customer indemnifies against any third-party claim "arising out of or relating to (a) Inputs or Customer Content; (b) Outputs, or Customer's use or distribution of Outputs; or (c) Customer Applications"; Quillstream has no obligation for claims arising from "(a) Outputs".
- **What it means for you:** if a model produces copyrighted or defamatory text and someone sues Quillstream, that claim "relates to Outputs", so you pay Quillstream's defense and any award - uncapped (10.3) - even though the cause is Quillstream's model or training data. Quillstream, in turn, excludes Outputs from its own indemnity. Clause (c) covers your whole product.
- **Worst case:** open-ended; Quillstream's contribution to the same claim is $0.
- **Ask for:** your indemnity limited to what you control, and excluding claims caused by Quillstream.
> Replace Terms Section 9.2 with: "9.2 By Customer. Customer will defend Quillstream against any third-party claim to the extent arising from Customer Content or Inputs, Customer's breach of Section 2.2, or Customer Applications (excluding the Services and Outputs as generated), and will pay damages finally awarded or agreed in settlement. Customer has no obligation for claims arising from the Services, Quillstream's models or training data, or Outputs used in accordance with the Documentation."
- **Fallback:** keep (a) and (c) with the exclusion sentence, and delete (b).

### 9. No duty to tell you about a data breach
- **Where:** absent (searched: breach, incident, notify, notification, unauthorized, compromise); Terms 8.1 is the only security term
- **What it means for you:** your customers' data passes through Quillstream on every request, but nothing obliges Quillstream to tell you if it is exposed, so you cannot meet your own notice duties to customers or under state law.
- **Worst case:** you learn of a breach of your customers' data from the news or from a customer.
> Add to Terms Section 8.1: "Quillstream will notify Customer without undue delay, and in any event within forty-eight (48) hours after becoming aware of any unauthorized access to or acquisition of Customer Content, Inputs or Outputs, and will provide the information Customer reasonably needs to notify its own customers and regulators. On request, once a year, Quillstream will provide its most recent SOC 2 Type II report or ISO 27001 certificate."
- **Fallback:** 72 hours.

### 10. You may get no data back at expiry, and only uploaded files are covered
- **Where:** Terms 5.4, with 1.2, 6.3, 2.2(b) and Order Form Special Term 1
- **What it says:** "Upon termination, Customer's access to the Services ends. Customer may download its Customer Content for thirty (30) days after termination, after which Quillstream will delete it."
- **What it means for you:** the clause speaks only of "termination"; the most likely ending, non-renewal, is expiry, so Quillstream can argue you have no download window at all. Even when it applies, it covers only uploaded files - not fine-tuned models, embeddings built from your data, or logs - while Quillstream keeps your Inputs and Outputs forever under 6.3. Access ends on the same day the window opens, with no stated method.
- **Worst case:** you give non-renewal notice, the term expires January 14, 2028, and your fine-tuning datasets, retrieval corpora and fine-tunes are gone.
> Replace Terms Section 5.4 with: "5.4 Effect of Termination. For thirty (30) days after any termination or expiration of an Order Form, however caused, Customer may download all Customer Content and any fine-tuned model weights or adapters (where Quillstream's platform supports export), embeddings and configurations created from it in a standard machine-readable format at no charge. Quillstream will then delete Customer Content, Inputs and Outputs and confirm deletion in writing on request."
> Add to Terms Section 6.1: "Customer also owns any fine-tuned models, adapters and embeddings created from Customer Content, and Quillstream will use them only to provide the Services to Customer."
- **Fallback:** the expiry fix and written deletion confirmation, covering Customer Content only.

### 11. Quillstream's IP indemnity excludes outputs and nearly every real use
- **Where:** Terms 9.1, 10.2
- **What it says:** no obligation for any claim arising from "(a) Outputs; (b) Inputs or Customer Content; (c) the combination of the Services with any product, data, or service not provided by Quillstream".
- **What it means for you:** excluding claims caused by your own content and modifications is normal. But for an AI product the main infringement risk is the model's output, and (a) excludes it entirely, while you indemnify Quillstream for the same claims (Issue 8). Exclusion (c) has no "but for" limit, and an API is always combined with your software and data, so it can swallow almost any claim. There is no procure/modify/refund remedy, and whatever is left is capped at about $2,500 (Issue 7).
- **Worst case:** a rights-holder sues over text your feature generated; Quillstream owes you nothing and you owe Quillstream its defense (Issue 8).
> In Terms Section 9.1, replace clauses (a) and (b) with "(a) Outputs, to the extent the claim arises from Inputs or Customer Content that Customer knew or should have known were infringing; (b) Inputs or Customer Content, to the extent the claim arises from Customer's own materials;" and replace clause (c) with "(c) the combination of the Services with any product, data, or service not provided, recommended or required by Quillstream, where the claim would not have arisen but for the combination;" and add: "If the Services are or may be enjoined, Quillstream will procure the right for Customer to continue using them, modify them to be non-infringing, or terminate the affected Order Form with no further Committed Spend due."
- **Fallback:** the "but for" wording, plus Outputs covered where you did not ask the model to reproduce third-party material.

### 12. Five-day suspension for any failed payment, while you keep paying
- **Where:** Terms 4.5, 4.4
- **What it says:** suspension "if any payment fails and is not remedied within five (5) days."
- **What it means for you:** the clause does not require any notice. A card decline - including on a charge you dispute, or after a key-leak overage charge - can take your product's AI features offline in five days, while the commitment keeps accruing (4.1), so you pay for a service you cannot use.
- **Worst case:** your AI features are offline from day 6 after a declined charge, while $2,500 a month keeps accruing.
> Replace Terms Section 4.5 with: "4.5 Suspension. Quillstream may suspend Customer's access to the Services if an undisputed payment is more than ten (10) business days overdue after Quillstream gives written notice to Customer's Technical Contact and account email address. Committed Spend does not accrue during any suspension that is not for Customer's undisputed non-payment." (Ten business days is my suggested opening.)
- **Fallback:** written notice plus the five days.

## Should-fix

### 13. No uptime commitment or remedy
- **Where:** Terms 7.3 ("commercially reasonable efforts ... as further described in the Documentation"), 8.3; absent (searched: SLA, service level, uptime, credit)
- **What it means for you:** if the API is unreliable, your product is unreliable, you keep paying $2,500 a month, and "commercially reasonable efforts" is hard to prove breached.
> Add to Terms Section 7.3: "If the Services are unavailable for more than 0.5% of any calendar month (excluding scheduled maintenance notified 48 hours in advance), Quillstream will credit 10% of that month's Committed Spend for each 0.5% of additional unavailability. If availability misses this target in any three (3) months in a six-month period, Customer may terminate the affected Order Form with no further Committed Spend due." (The figures are my suggested opening.)
- **Fallback:** the termination right for chronic failure only.

### 14. Terms can be rewritten for your renewal after your deadline passes
- **Where:** Terms 12.3
- **What it says:** "Quillstream may revise these Terms by posting a new version. Revised Terms apply to an Order Form beginning with its next renewal term."
- **What it means for you:** mid-term changes are not allowed, which is good, but a revision posted after November 15, 2027 binds you for the whole next year with no notice.
> Add to Terms Section 12.3: "A revision applies to a renewal term only if Quillstream emails it to Customer at least thirty (30) days before the non-renewal deadline for that term."
- **Fallback:** a right to terminate within 30 days of a materially adverse revision with no further Committed Spend due.

### 15. Unseen Acceptable Use Policy and a vague "compete" ban, both uncapped
- **Where:** Terms 2.2(a), 2.2(c), 2.4, 10.3
- **What it says:** Customer will not "use the Services or Outputs to develop models that compete with Quillstream"; Customer is responsible for end users' "compliance with the Acceptable Use Policy".
- **What it means for you:** a breach of 2.2 is uncapped (10.3) and grounds for termination with acceleration (Issue 3). "Compete" is undefined, so training a small model of your own on outputs could be argued to breach it, and an end user's misuse under a policy you have not seen becomes your breach.
> In Terms Section 2.2(a), replace "models that compete with Quillstream" with "general-purpose foundation models offered to third parties in competition with Quillstream". The Section 10.3 replacement in Issue 7 limits the uncapped exception to wilful breach of 2.2(a) or (b).
- **Fallback:** keep 2.2(a) as written, with the Issue 7 wilful-breach limit.

### 16. No data processing terms or subprocessor controls
- **Where:** absent (searched: DPA, data processing, processor, subprocessor, location, transfer); Terms 6.5
- **What it means for you:** your customers' personal data goes through Quillstream with no processor commitments, no list of who else handles it, and no control over where. Your own customer contracts may require these.
> Add to the Terms: "Quillstream will maintain a list of subprocessors that process Customer Content, Inputs or Outputs, give Customer at least thirty (30) days' notice before adding one, and if Customer reasonably objects, Customer may terminate the affected Order Form with no further Committed Spend due."
- **Fallback:** the list and notice, without the termination right.

### 17. No way to check or dispute usage charges
- **Where:** Terms 4.2, 4.4 (card charged automatically); absent (searched: invoice, dispute, usage report)
> Add to Terms Section 4.4: "Quillstream will provide itemized usage by model and API Key in the console. Customer may dispute any charge in writing within sixty (60) days, and disputed amounts are not grounds for suspension while the parties resolve the dispute."
- **Fallback:** usage reports on request.

## Nice-to-have

### 18. Launch support expires before you may launch
- **Where:** Order Form Special Term 2 (4 hours in the first 60 days, ending March 15, 2027)
> In Order Form Special Term 2, replace "during the first sixty (60) days of the term" with "during the first one hundred eighty (180) days of the term".
- **Fallback:** 90 days.

### 19. Confidentiality ends three years after termination
- **Where:** Terms 11.2. Fine for business information, short for customer data Quillstream may still hold.
> Add to Terms Section 11.2: "Obligations for Customer Content, Inputs and Outputs continue for as long as Quillstream holds them."
- **Fallback:** accept once deletion (Issue 10) is agreed.

### 20. Insurance
- **Where:** absent (searched: insurance, cyber, coverage)
> Add to the Terms: "Quillstream will maintain cyber liability and technology errors and omissions insurance of at least $2,000,000 each during the term and provide certificates on request." (The amount is my suggested opening.)
- **Fallback:** a certificate of whatever cover Quillstream holds.

### 21. Assignment to a competitor and San Francisco venue
- **Where:** Terms 12.5 (mutual, merger exception), 12.1 (California law, San Francisco courts; you are in Rhode Island). Low risk: there is no arbitration, jury waiver or shortened claims period.
> Add to Terms Section 12.5: "The assigning party will give written notice of any assignment, and if Quillstream assigns to a competitor of Customer, Customer may terminate with no further Committed Spend due."
- **Fallback:** notice only.

## Fine to accept
- **Committed spend with a 15% discount and overage at the same discounted rate** (Terms 4.1, 4.2; Order Form): the structure is market; Issues 2-3 fix the terms around it.
- **Output accuracy disclaimer** (Terms 8.2): standard for AI services; build review into your product where outputs matter, because your product will distribute them and Issue 8 puts output claims on you.
- **Output similarity** (Terms 6.4): models can produce similar text for others; that is inherent and harmless on its own (your ownership of Outputs is limited by Issue 5 and your indemnity by Issue 8).
- **You own your Inputs, Outputs and Customer Content** (Terms 6.1): good, once the licence in Issue 5 is narrowed.
- **No training on uploaded content** (Terms 6.2): helpful as far as it goes (Issue 5 extends it).
- **Security warranty with no material decrease during the term** (Terms 8.1): a real, in-contract commitment; it needs breach notice (Issue 9) and a meaningful cap (Issue 7) behind it.
- **Use restrictions** (Terms 2.2(b), (d)): no extracting weights or reselling raw API access - standard.
- **API key hygiene** (Terms 3.1): keeping keys out of client code is reasonable.
- **Termination for cause** (Terms 5.2): mutual, 30-day cure, and no acceleration when you terminate; the missing refund of the prepaid month is fixed in Issue 3.
- **Taxes and card billing monthly in advance** (Terms 4.4, 4.6): market.
- **Notices by email to legal@quillstream.example** (Terms 12.4): easy to use; make sure your account email is watched, since that is where Quillstream's notices go.
- **Mutual waiver of lost profits and indirect damages** (Terms 10.1): standard, once the asymmetric exceptions in Issue 7 are fixed.
- **Implied-warranty disclaimer** (Terms 8.3): standard alongside the express security warranty.

## Not reviewed
- **Pricing Page** (quillstream.example/pricing): sets every usage price and can change on 15 days' notice (Issue 2). Save a copy on signing.
- **Documentation** (docs.quillstream.example): sets your rate limits (2.3) and the only availability description (7.3); Quillstream can change it (Issues 6, 13). Ask for your current rate limits in writing.
- **Acceptable Use Policy**: named in 2.2 and 2.4 but not linked or attached; breach is uncapped (Issue 15). Ask for a copy.
- **Ambiguities:** 5.3 and 5.4 apply "upon termination", and a non-renewal expiry is not a termination, so as written neither the acceleration nor the download window applies at expiry; whether the Order Form's list of named models overrides 7.2 under the precedence clause (12.2) is arguable, and you should not rely on it; "Fees" is used but not defined; which version of the Terms applies, since the Order Form does not name one. Whether your own customer contracts require a data processing agreement or breach-notice deadline is outside these documents; check them before signing. Some states restrict automatic renewals without a reminder, but do not rely on that here. Fill in the Pellbrook signature name, title and date on the Order Form when you sign.

## Negotiation plan
1. **Insist on these five:** the renewal fix (Issue 1), a rate lock (Issue 2), no training on Inputs and Outputs with confidentiality restored (Issue 5), model-retirement protection with an exit (Issue 6), and a spend cap for compromised keys (Issue 4). These are the things that decide whether you can run a product on this API.
2. **Then press for:** annual pooling and narrower acceleration (Issue 3), a 12-month liability cap (Issue 7), a narrower customer indemnity (Issue 8), 48-hour breach notice (Issue 9) and the export fix (Issue 10), the IP indemnity covering outputs (Issue 11) and notice before suspension (Issue 12).
3. **Trade away if needed:** the SLA credits in Issue 13 (keep the chronic-failure exit), the subprocessor termination right (Issue 16), the super-cap in Issue 7, and all nice-to-haves (Issues 18-21).
4. Ask first whether Quillstream has a standard no-training or zero-retention addendum; if it does, it may settle Issue 5 quickly.

Paste-ready note to Quillstream:
> Elena - we want to build on Quillstream and would like to sign once these points are addressed: (1) renewal at the same commitment with a 30-day window and a written reminder; (2) Order Form rates locked for the term; (3) no use of our Inputs or Outputs for training or new products, and Inputs and Outputs treated as our Confidential Information, with a DPA; (4) 180 days' notice and an equivalent replacement before retiring a model we use, or the right to exit with nothing further owed, and 180 days' notice if you decide not to renew; (5) a hard spend limit and no liability for usage after we report a compromised key; (6) commitment pooled annually, a refund of the prepaid month if we terminate for cause, and acceleration limited to three months and only for unpaid undisputed amounts; (7) liability cap of 12 months' fees with a floor, and your IP indemnity outside it; (8) our indemnity limited to what we control, excluding claims caused by your models; (9) 48-hour breach notification; (10) a 30-day export window after any termination or expiry, including fine-tunes, which we own; (11) suspension only after written notice and only for undisputed amounts; (12) your IP indemnity covering outputs as generated. Proposed contract language for each point follows.

## Coverage map
| Area | Where in the contract | Verdict |
|------|----------------------|---------|
| Renewal | Order Form Special Term 1; Terms 5.1, 12.4 | Issue 1 |
| Price | Terms 4.2, 4.3; Order Form rate table, Special Term 1 | Issues 1, 2 |
| Billable units | Terms 4.2 (tokens, list rates), 3.2 | Issues 4, 17 |
| Commitments | Terms 4.1; Order Form Monthly Committed Spend | Issue 3 |
| Payment | Terms 4.4, 4.5, 4.6 | Issues 12, 17; taxes fine |
| Acceleration | Terms 5.3 | Issue 3 |
| Professional services | Order Form Special Term 2 | Issue 18 |
| Cap | Terms 10.2 | Issue 7 |
| Carve-outs | Terms 10.3 | Issue 7 |
| Consequential | Terms 10.1 | fine; breach costs in Issue 7 |
| Indemnities | Terms 9.1, 9.2, 9.3 | Issues 8, 11 |
| Warranty/SLA | Terms 7.3, 8.1, 8.2, 8.3 | Issue 13; 8.1, 8.2 fine |
| Insurance | absent (searched: insurance, cyber, coverage) | Issue 20 |
| Data use | Terms 6.1, 6.2, 6.3 | Issue 5 |
| AI | Terms 6.3 (training), 6.4, 7.1, 8.2; no third-party model providers named (searched: third party, provider, subprocessor) | Issues 5, 6; 6.4 and 8.2 fine |
| Security | Terms 8.1 | fine; Issue 9 |
| Breach notice | absent (searched: breach, incident, notify, unauthorized) | Issue 9 |
| Subprocessors | absent (searched: subprocessor, location, transfer) | Issue 16 |
| Exit | Terms 5.4 | Issue 10 |
| DPA | absent (searched: DPA, data processing, processor); Terms 6.5 | Issues 5, 16 |
| Confidentiality | Terms 11.1, 11.2 | Issues 5, 19 |
| Precedence | Terms 12.2; Order Form Special Term 3 | Order Form wins: Special Term 1 overrides Terms 5.1 (Issue 1); rate table is informational and does not override 4.3 (Issue 2) |
| Incorporated docs | Terms 1.3, 1.6, 2.2 (Pricing Page, Documentation, AUP) | Issues 2, 6, 15; Not reviewed |
| Changes | Terms 12.3, 4.3, 7.1 | Issues 2, 6, 14 |
| Definitions | Terms 1.2, 1.7, 4.2 "Usage Fees"; "Fees" undefined | Issues 1, 4, 5 |
| Termination | Terms 5.2, 5.3, 7.2 | Issues 3, 6; 5.2 fine |
| Suspension | Terms 4.5 | Issue 12 |
| Survival | no survival clause (searched: surviv); 6.3 is perpetual by its own terms | Issues 5, 19 |
| Assignment | Terms 12.5 | Issue 21 |
| Disputes | Terms 12.1 | Issue 21 (low) |
| Covenants | Terms 2.2(a); no publicity, non-solicit or exclusivity (searched: publicity, solicit, exclusiv) | Issue 15 |
| Audit | absent (searched: audit, inspect, verify) | fine |
| Ownership | Terms 6.1, 6.4; fine-tunes not addressed | Issues 5, 10 |
