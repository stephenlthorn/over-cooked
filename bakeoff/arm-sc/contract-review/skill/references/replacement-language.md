# Replacement Language Library (customer side)

Starting points, not boilerplate to paste blindly. Before using one, **adapt it to the contract**: match its defined terms ("Customer" vs "Subscriber," "Services" vs "Platform," "Subscription Term"), its section numbers, and its style. Fill every bracket with a concrete value. Each entry has an **Ask** (what you want) and a **Fallback** (what you can accept if the vendor refuses). Small customers win more often with targeted, reasonable asks than with a full redline, so prefer the fallback when the ask is unusual in the market.

## Contents
- R1 Auto-renewal and notice
- R2 Renewal price cap
- R3 Mid-term price changes
- R4 Seat reductions, overages, true-ups
- R5 Refund on termination / non-cancellable fees
- R6 Termination rights and exit triggers
- R7 Suspension
- R8 Liability cap: mutuality, amount, super cap
- R9 Breach costs as direct damages
- R10 Vendor indemnity (IP and data breach)
- R11 Narrowing customer indemnity
- R12 Data ownership and license limits
- R13 Aggregated data and AI training
- R14 Security, breach notice, subprocessors
- R15 Data export and post-termination retrieval
- R16 SLA remedies and chronic failure exit
- R17 Unilateral changes and documents pulled in by reference
- R18 Order of precedence and click-through override
- R19 Late payment and disputed invoices
- R20 Assignment, publicity, governing law, attorneys' fees
- R21 Warranty against functionality reduction
- R22 Sales promises written into the contract

---

### R1 Auto-renewal and notice
**Ask:** "This Agreement will not renew automatically. Any renewal requires a written order signed by both parties."
**Fallback:** "Upon expiration of the Initial Term, the Subscription Term will renew for successive renewal terms of twelve (12) months each unless either party gives written notice of non-renewal at least thirty (30) days before the end of the then-current term. Notice of non-renewal may be given by email to [vendor address]. Vendor shall send Customer written notice of the upcoming renewal, including the renewal date, renewal fees, and the non-renewal deadline, no fewer than thirty (30) and no more than sixty (60) days before the non-renewal deadline. If Vendor fails to send that notice, Customer may terminate the renewal term at any time within sixty (60) days after the renewal date and receive a refund of all prepaid fees for the unused portion of the renewal term."

### R2 Renewal price cap
**Ask:** "Fees for any renewal term will not increase by more than the lesser of (a) three percent (3%) or (b) the percentage increase in the U.S. Consumer Price Index for All Urban Consumers (CPI-U) over the preceding twelve (12) months, over the fees in effect for the immediately preceding term. This cap applies once per renewal, regardless of the length of the renewal term, and applies to all fees, including subscription, support, add-on, and usage fees, and to any successor product or edition providing substantially similar functionality. Any discount in this Order Form applies to all renewal terms."
**Fallback:** Raise the cap to 5%, but keep "applies once per renewal, regardless of length," "all fees," "successor product," and the discount carry-over. Those four phrases are where caps leak.

### R3 Mid-term price changes
**Ask:** "Fees are fixed for the Subscription Term and may not be changed during the Subscription Term. Any change to fees applies only to a renewal term, subject to Section [R2 cap], and only if Vendor gives written notice at least ninety (90) days before the non-renewal deadline."

### R4 Seat reductions, overages, true-ups
**Ask:** "Customer may reduce the number of subscribed [Users/units] at each renewal without penalty. Vendor shall not add [Users/units] or charge for excess usage without the prior written approval of Customer's account administrator. Any excess usage will be billed at the per-unit rate in this Order Form (not list price), prorated for the remainder of the then-current term, and only after Vendor gives written notice and Customer has fifteen (15) days to reduce usage."
**Fallback:** Overages billed at the contract rate, with notice. True-up only at renewal.

### R5 Refund on termination / non-cancellable fees
**Ask:** Add to the "non-cancellable" clause: "except that if Customer terminates this Agreement for Vendor's uncured material breach, if Vendor terminates for convenience or discontinues the Services, or if Customer terminates under Section [R6/R16/R17], Vendor shall refund all prepaid fees for the period after the effective date of termination within thirty (30) days, and no further fees will be due."
**Also strike** any acceleration: "Upon any termination, all unpaid fees for the remainder of the Subscription Term become immediately due" - replace with "Upon termination, Customer shall pay fees accrued through the effective date of termination, except as provided in Section [R5]."

### R6 Termination rights and exit triggers
**Ask (for cause, mutual):** "Either party may terminate this Agreement upon written notice if the other party materially breaches this Agreement and fails to cure the breach within thirty (30) days after receiving written notice describing it."
**Exit triggers (realistic asks in place of termination for convenience):** "Customer may terminate this Agreement on thirty (30) days written notice, and receive a pro-rata refund of prepaid fees, if (a) Vendor materially reduces the functionality of the Services, (b) Vendor modifies this Agreement or any incorporated document in a manner materially adverse to Customer, (c) Vendor undergoes a change of control and the acquirer is a competitor of Customer, or (d) Vendor increases fees other than as permitted by Section [R2]."
**Vendor termination:** "Vendor may terminate this Agreement only for Customer's uncured material breach under this Section or for non-payment of undisputed fees more than thirty (30) days after written notice. If Vendor discontinues the Services, it shall give at least ninety (90) days written notice and refund prepaid fees for the unused period."

### R7 Suspension
**Ask:** "Vendor may suspend access to the Services only (a) to the extent reasonably necessary to prevent an imminent threat to the security or integrity of the Services, or (b) if undisputed fees are more than thirty (30) days past due and remain unpaid fifteen (15) days after Vendor's written notice of intended suspension. Vendor shall limit any suspension to the minimum scope and duration necessary, give Customer prompt notice of the reason (in advance where practicable), and restore access promptly once the cause is resolved. Fees do not accrue during a suspension not caused by Customer's breach."

### R8 Liability cap: mutuality, amount, super cap
**Ask:** "EXCEPT FOR EXCLUDED CLAIMS, EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE TOTAL FEES PAID OR PAYABLE BY CUSTOMER UNDER THIS AGREEMENT IN THE TWELVE (12) MONTHS BEFORE THE EVENT GIVING RISE TO LIABILITY, OR (B) $[floor, e.g., 50,000]. NOTWITHSTANDING THE FOREGOING, VENDOR'S TOTAL LIABILITY FOR BREACH OF ITS DATA PROTECTION, SECURITY, OR CONFIDENTIALITY OBLIGATIONS WILL NOT EXCEED THE GREATER OF [three (3)] TIMES THE FEES PAID OR PAYABLE IN THE TWELVE (12) MONTHS BEFORE THE EVENT OR $[e.g., 500,000]. "EXCLUDED CLAIMS" MEANS A PARTY'S INDEMNIFICATION OBLIGATIONS, GROSS NEGLIGENCE, FRAUD, OR WILLFUL MISCONDUCT, AND CUSTOMER'S OBLIGATION TO PAY FEES DUE."
**Fallback:** Accept 12 months paid or payable with no floor, but insist on (1) mutuality and (2) some data-breach super cap, even 2x. The dollar floor matters most when annual fees are small: 12 months of a $6,000 tool is $6,000, which won't cover notifying customers after a breach.
Note why "paid or payable" matters: with "fees paid in the prior 12 months," a claim in month 1 of a prepaid annual deal may be capped at whatever was paid in that window.

### R9 Breach costs as direct damages
**Ask (add to the consequential-damages waiver):** "The following are direct damages and are not excluded by this Section: costs of investigating, notifying affected individuals and regulators, providing credit monitoring, and restoring or recreating lost or corrupted data, and fines or penalties imposed by a regulator, in each case to the extent caused by Vendor's breach of its security or data protection obligations."

### R10 Vendor indemnity (IP and data breach)
**Ask:** "Vendor shall defend Customer and its affiliates, officers, and employees against any third-party claim (a) alleging that the Services, as provided by Vendor, infringe or misappropriate any intellectual property right, or (b) arising from Vendor's breach of its security, data protection, or confidentiality obligations, and shall pay all damages, settlements, fines, and reasonable attorneys' fees finally awarded or agreed in settlement. If the Services become subject to an infringement claim, Vendor shall at its option and expense procure the right for Customer to continue using them, modify them to be non-infringing without material loss of functionality, or terminate and refund all prepaid fees for the unused period."

### R11 Narrowing customer indemnity
**Replace** "Customer shall indemnify Vendor against any claims arising out of or relating to Customer's use of the Services" **with:** "Customer shall defend Vendor against any third-party claim alleging that Customer Data, as provided by Customer, infringes a third party's intellectual property rights or that Customer's use of the Services violates applicable law, and shall pay damages finally awarded or agreed in settlement. Customer has no obligation for claims arising from the Services themselves or from Vendor's negligence or breach. Customer's obligations under this Section are subject to the limitation of liability in Section [R8]."
**Fallback:** Make it mutual and subject to the same cap.

### R12 Data ownership and license limits
**Ask:** "As between the parties, Customer owns all right, title, and interest in Customer Data and in all output, reports, and content generated by the Services from Customer Data. Customer grants Vendor a non-exclusive, non-transferable license, during the Subscription Term, to process Customer Data solely to provide the Services to Customer, to prevent or address security or technical issues, and as required by law. Vendor shall not sell, rent, or disclose Customer Data, or use it for any other purpose."

### R13 Aggregated data and AI training
**Ask:** "Vendor shall not use Customer Data, including prompts, inputs, outputs, and files, to train, fine-tune, evaluate, or improve any artificial intelligence or machine learning model, whether Vendor's or a third party's, without Customer's prior written opt-in consent, which Customer may withdraw at any time. Vendor shall require each subprocessor that provides AI functionality to comply with this restriction. Vendor may collect and use Usage Data, meaning technical metrics about the operation of the Services that do not include Customer Data and do not identify Customer, any individual, or Customer's customers, solely to operate, secure, and improve the Services, provided Vendor does not attempt to re-identify such data or disclose it in a form that identifies Customer."
**Fallback:** Opt-out right exercisable by email at any time with effect within 30 days, plus the narrow definition of aggregated data and the no-re-identification bar.

### R14 Security, breach notice, subprocessors
**Ask:** "Vendor shall maintain administrative, physical, and technical safeguards at least as protective as those described in its [SOC 2 Type II report / ISO 27001 certification], including encryption of Customer Data in transit and at rest, and shall not materially reduce those safeguards during the Subscription Term. Vendor shall notify Customer in writing within seventy-two (72) hours after becoming aware of any unauthorized access to or acquisition of Customer Data, provide the information Customer reasonably needs to meet its legal obligations, and cooperate with Customer's investigation and remediation. Vendor shall maintain a current list of subprocessors, give Customer at least thirty (30) days notice before adding one, and permit Customer to terminate with a pro-rata refund if Customer reasonably objects. Vendor remains liable for its subprocessors' acts and omissions."
**Insurance:** "Vendor shall maintain, during the term and for one year after, cyber liability and technology errors and omissions insurance of at least $[1,000,000-5,000,000] per claim."

### R15 Data export and post-termination retrieval
**Ask:** "Customer may export Customer Data at any time during the Subscription Term, and for ninety (90) days after termination or expiration, in [CSV/JSON/the native format of the Services], at no additional charge. During that period Vendor shall not delete Customer Data and shall provide reasonable assistance with migration at its then-standard rates [or: at no charge for up to X hours]. After that period, Vendor shall delete Customer Data and, on request, certify the deletion in writing."
**Fallback:** 30 days.

### R16 SLA remedies and chronic failure exit
**Ask:** Strike "sole and exclusive remedy" or add: "Service credits are not Customer's sole remedy for a failure that also constitutes a material breach. If Availability falls below [99.5%] in any three (3) months within a twelve (12) month period, or below [95%] in any single month, Customer may terminate this Agreement on written notice and receive a refund of all prepaid fees for the unused portion of the Subscription Term." Also: "Vendor shall apply service credits automatically, without the need for a claim."

### R17 Unilateral changes and documents pulled in by reference
**Ask:** "Vendor may update the [AUP/SLA/Documentation/Policies] from time to time, provided that no update will (a) materially reduce the functionality, security, or service levels of the Services, (b) impose additional fees, or (c) materially expand Vendor's rights or Customer's obligations, during the then-current Subscription Term. Any other change to this Agreement requires a written amendment signed by both parties. Customer's continued use of the Services does not constitute acceptance of any modified terms." Also request copies of every referenced document **as of the effective date**, and attach them.

### R18 Order of precedence and click-through override
**Ask:** "In the event of a conflict, the following order of precedence applies: (1) the Order Form, (2) this Agreement, (3) any addendum signed by both parties (including the DPA), (4) any document incorporated by reference. No terms in any purchase order, invoice, online terms, or click-through or in-product acceptance, including any accepted by a Customer user, will modify this Agreement or bind Customer."
Note: if the order form contains *vendor-favorable* special terms, order-form-first precedence works against you. In that case, fix the special terms rather than the precedence clause.

### R19 Late payment and disputed invoices
**Ask:** "Customer shall pay undisputed invoiced amounts within thirty (30) days after receipt. Customer may withhold amounts disputed reasonably and in good faith, provided it notifies Vendor of the dispute in writing before the due date; the parties will work in good faith to resolve the dispute. Late charges accrue only on undisputed amounts more than fifteen (15) days past due after written notice, at the lesser of 1% per month or the maximum permitted by law."

### R20 Assignment, publicity, governing law, attorneys' fees
**Assignment:** "Neither party may assign this Agreement without the other party's prior written consent, except that either party may assign it without consent to a successor in a merger, acquisition, or sale of all or substantially all of its assets or business to which this Agreement relates, on written notice."
**Publicity:** "Neither party may use the other party's name, logo, or trademarks in any publicity, customer list, or marketing material without that party's prior written consent."
**Governing law:** "This Agreement is governed by the laws of the State of [Customer's state / Delaware], without regard to conflict-of-law rules. Any action shall be brought in the state or federal courts located in [the defendant's home county / neutral venue]."
**Fees:** "In any action to enforce this Agreement, the prevailing party is entitled to recover its reasonable attorneys' fees and costs." (Replace any one-way clause.)

### R21 Warranty against functionality reduction
**Ask:** "Vendor warrants that during the Subscription Term (a) the Services will perform materially in accordance with the Documentation, and (b) Vendor will not materially decrease the functionality, security, or service levels of the Services. For breach of this warranty, Vendor shall correct the nonconformity within thirty (30) days of notice, failing which Customer may terminate the affected Services and receive a refund of prepaid fees for the unused period."

### R22 Sales promises written into the contract
**Ask (order form):** "Vendor commits that the Services include the following features and integrations as of the Effective Date, which are material to Customer's purchase: [list - e.g., Salesforce two-way sync, SSO via Okta, data residency in the US]. If any listed item is unavailable or removed during the Subscription Term, Customer may terminate and receive a refund of prepaid fees for the unused period."
