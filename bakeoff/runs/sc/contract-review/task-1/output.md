# Contract Review: Corvane Software - Corvane CRM Growth Edition (MSA v2026.3 + Order Form CV-2026-04418)
Reviewed: 2026-12-18 | Assumptions: Customer is Harlow & Finch Design Co. in Oregon (from the Order Form); Start Date January 1, 2027 as stated; the CRM will hold your clients' and prospects' contact details (ordinary business personal data, not health or payment data); the CRM becomes a core system you would struggle to run without. I was not given the AUP, SLA, DPA, or Documentation, so anything that lives only in those is "not reviewable."
Not legal advice: this is a business-risk review to help you negotiate. The dollar commitment (~$33,660) is below the usual "hire a lawyer" threshold, but because the CRM will hold data you can't operate without and the exit/export terms are weak, an hour or two of a lawyer's time on the final redline is worth considering.

## Bottom line
Don't sign as-is; sign after fixing about five things. The single biggest risk is the renewal trap: the deal auto-renews for another **24 months** unless you send notice by **certified mail or courier to Austin at least 90 days before the end of the term (last day: 2028-10-02)**, and the renewal is billed at full list price with no cap on what list price becomes. The other must-fixes are the one-sided liability/indemnity setup (your liability is uncapped, Corvane's is about three months of fees and may be $0), Corvane's ownership and AI-training rights over data "derived from" your data, and a 15-day data retrieval window that Corvane can withhold until you pay.

## Key dates and dollars
| Item | Value | Source |
|---|---|---|
| Initial term | 24 months, 2027-01-01 to 2028-12-31 (starts on the Start Date, not at go-live) | OF header; MSA 4.2 |
| Year 1 fees | $17,580 (12 seats x $95 x 12 = $13,680 + Insights $2,400 + Onboarding $1,500). Order form arithmetic checks out. | OF Subscription Details |
| Year 2 fees | $16,080 | OF |
| **Total committed spend** | **$33,660**, non-cancellable | OF Special Term 3; MSA 3.1 |
| Auto-renews? / renewal length | Yes, for 24 months ("equal in length to the Initial Term") | MSA 4.2 |
| **Last day to send non-renewal notice** | **2028-10-02 (Monday)** - must be *delivered* by overnight courier or certified mail (return receipt) to Corvane Legal, 410 Harrow Street, Suite 900, Austin, TX 78701. Email is not effective. | MSA 4.2, 11.3 |
| Next deadline if you miss it | 2030-10-02 (end of first renewal term 2030-12-31) | script |
| Max price increase at renewal | No cap. Discount disappears (seats go from $95 to at least $118.75 list, +25%) and list itself can rise. | OF Special Term 1; MSA 3.3 |
| Vendor's maximum liability to you | Fees *paid* in the 3 months before the event: literally $0 for most of each year, or up to a full annual payment if the event falls within 3 months after you pay. If read as "3 months' worth," about $4,020. | MSA 10.2 |
| Your maximum liability to vendor | Uncapped for fees and for your indemnity (9.2) | MSA 10.3 |
| Data retrieval window after termination | 15 days (e.g., through 2029-01-15 if the term expires 2028-12-31), only if all amounts are paid | MSA 4.6 |

Counting assumption: "at least ninety (90) days before the end of the then-current term" counted back from 2028-12-31, with notice received (delivered) by that day. Send it well earlier, because courier/certified mail adds days.

## Top issues (ranked by what they can cost you)

### 1. 24-month auto-renewal, 90-day notice, paper-mail only - Severity: High - Priority: Must-fix
**What it says** (MSA 4.2): "Each Order Form will then automatically renew for successive renewal periods equal in length to the Initial Term (each, a "Renewal Term"; ...), unless either party gives written notice of non-renewal at least ninety (90) days before the end of the then-current term."
(MSA 11.3): "Notices to Corvane, including notices of non-renewal, termination, or breach, must be delivered by nationally recognized overnight courier or by certified mail, return receipt requested" ... "Notices to Corvane sent by email, through the Services, or to Customer's account representative are not effective."
**What it means for you:** If nobody mails a letter to Austin by 2028-10-02, you are locked in for two more years (2029-2030), and Special Term 3 makes that renewal non-cancellable too ("non-cancellable for the Subscription Term," and "Subscription Term" includes all Renewal Terms). An email to your rep saying "we're cancelling" does nothing. Meanwhile Corvane can notify *you* by email or in-app message. Corvane has no duty to remind you.
**Worst case:** 24 more months at list price. At today's list ($118.75 x 12 seats x 12 = $17,100, plus Insights $2,400) that is **$39,000**, and more if list price or the Insights price goes up (no cap, see issue 2).
**Ask for:** 12-month renewals, 30-day notice, notice by email allowed, and a vendor reminder.
**Replacement language** (replace the renewal sentence of MSA 4.2 and add to 11.3):
> Upon expiration of the Initial Term, each Order Form will renew for successive renewal terms of twelve (12) months each (each, a "Renewal Term") unless either party gives written notice of non-renewal at least thirty (30) days before the end of the then-current term. Notwithstanding Section 11.3, Customer may give notice of non-renewal or termination by email to [legal@corvane.com or address Corvane designates], effective on sending. Corvane shall send Customer written notice of the upcoming renewal, including the renewal date, the renewal Fees, and the non-renewal deadline, no fewer than thirty (30) and no more than sixty (60) days before the non-renewal deadline. If Corvane fails to send that notice, Customer may terminate the Renewal Term at any time within sixty (60) days after the renewal date and receive a refund of all prepaid Fees for the unused portion of the Renewal Term.

**Fallback:** Keep 60-day notice but insist on (a) 12-month renewals and (b) email notice being effective. Those two matter more than the number of days.
**Likelihood vendor agrees:** Common for 12-month renewals and email notice; reminder obligation sometimes.

### 2. Renewal at full list price with no cap - Severity: High - Priority: Must-fix
**What it says** (OF Special Term 1): "The per-User price above reflects a twenty percent (20%) introductory discount off Corvane's current list price of $118.75 per User per month and applies to the Initial Term only. Renewal Terms will be invoiced at Corvane's then-current list price unless otherwise agreed in writing."
(MSA 3.3): "Corvane may increase the Fees for any Renewal Term by notifying Customer, which notice may be given by email to Customer's billing contact or by in-app message, at least thirty (30) days before the start of that Renewal Term."
**What it means for you:** The discount vanishes at renewal (seats jump from $95 to at least $118.75, +25%, about +$3,420/year), and Corvane can raise list price and the $200/month Insights price by any amount. The timing is the trap: the price-increase notice can arrive as late as 2028-12-01, but your exit deadline was 2028-10-02. You can learn the new price two months after you lost the right to leave. It is also ambiguous whether the reversion to list price itself needs a 3.3 notice; Corvane will likely say it doesn't.
**Worst case:** No ceiling. At today's list price the seats alone cost $17,100/year instead of $13,680. An illustrative 25% list increase on top would make seats $21,375/year, locked for 24 months.
**Ask for:** Keep the discount and cap renewal increases; tie the price notice to before the non-renewal deadline.
**Replacement language** (replace OF Special Term 1's last sentence and MSA 3.3):
> The per-User price in this Order Form applies to the Initial Term and all Renewal Terms. Fees for any Renewal Term will not increase by more than the lesser of (a) three percent (3%) or (b) the percentage increase in the U.S. Consumer Price Index for All Urban Consumers (CPI-U) over the preceding twelve (12) months, over the Fees in effect for the immediately preceding term. This cap applies once per renewal, regardless of the length of the Renewal Term, and applies to all Fees, including per-User, add-on (including the Corvane Insights Add-On), and additional-seat fees, and to any successor product or edition providing substantially similar functionality. Corvane must give written notice of any Fee increase at least thirty (30) days before the non-renewal deadline in Section 4.2; otherwise the Fees for the Renewal Term remain unchanged.

**Fallback:** Accept a 5% cap, or a renewal price no higher than $105/seat, but keep "once per renewal," "all Fees," and the notice-before-deadline timing.
**Likelihood vendor agrees:** Sometimes for keeping most of the discount; a 5-7% cap is common.

### 3. One-sided liability: your exposure is uncapped, Corvane's may be $0 - Severity: High - Priority: Must-fix
**What it says** (MSA 10.2): "EACH PARTY'S TOTAL CUMULATIVE LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE FEES PAID BY CUSTOMER UNDER THE APPLICABLE ORDER FORM IN THE THREE (3) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM."
(MSA 10.3): "THE LIMITATIONS IN SECTIONS 10.1 AND 10.2 WILL NOT APPLY TO (A) CUSTOMER'S OBLIGATION TO PAY FEES, (B) CUSTOMER'S OBLIGATIONS UNDER SECTION 9.2, OR (C) A PARTY'S INFRINGEMENT OR MISAPPROPRIATION OF THE OTHER PARTY'S INTELLECTUAL PROPERTY RIGHTS."
(MSA 10.1): "IN NO EVENT WILL EITHER PARTY BE LIABLE FOR ANY LOST PROFITS, LOST REVENUE, LOSS OR CORRUPTION OF DATA, OR INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, HOWEVER CAUSED."
**What it means for you:**
- The cap looks mutual but isn't: the carve-outs in 10.3 are all things *you* owe (fees, your indemnity). None of Corvane's obligations - data security, confidentiality, its IP indemnity in 9.1 - sit outside the cap.
- "Fees paid ... in the three (3) months preceding" is a trap with annual prepayment. You pay once a year (invoice January 1, due in 30 days). For an event in, say, July, you paid nothing in April-June, so the cap is arguably **$0**. The other reading (three months' worth of fees) gives about $4,020. The clause is ambiguous, and that ambiguity itself needs fixing. Market baseline is 12 months of fees paid *or payable*.
- 10.1 excludes "LOSS OR CORRUPTION OF DATA" entirely. If Corvane loses or leaks your CRM data, it owes you essentially nothing, even for notification costs.
**Worst case:** A Corvane security breach exposes your client list. You pay forensics, client notifications, and any claims yourself; Corvane's exposure is $0-$4,020. Combined with issue 4, those clients' claims, as claims relating to your Customer Data under 9.2(a), could even be pushed back onto you.
**Ask for:** A genuinely mutual 12-month cap, a data-breach super cap, and breach costs treated as direct damages.
**Replacement language** (replace MSA 10.2 and 10.3; add to 10.1):
> 10.2 EXCEPT FOR EXCLUDED CLAIMS, EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE TOTAL FEES PAID OR PAYABLE BY CUSTOMER UNDER THE APPLICABLE ORDER FORM IN THE TWELVE (12) MONTHS BEFORE THE EVENT GIVING RISE TO LIABILITY, OR (B) $50,000. NOTWITHSTANDING THE FOREGOING, CORVANE'S TOTAL LIABILITY FOR BREACH OF SECTION 5.2, SECTION 8, OR THE DPA WILL NOT EXCEED THE GREATER OF THREE (3) TIMES THE FEES PAID OR PAYABLE IN THE TWELVE (12) MONTHS BEFORE THE EVENT OR $250,000.
> 10.3 "EXCLUDED CLAIMS" MEANS A PARTY'S INDEMNIFICATION OBLIGATIONS UNDER SECTION 9, GROSS NEGLIGENCE, FRAUD, OR WILLFUL MISCONDUCT, A PARTY'S INFRINGEMENT OR MISAPPROPRIATION OF THE OTHER PARTY'S INTELLECTUAL PROPERTY RIGHTS, AND CUSTOMER'S OBLIGATION TO PAY FEES DUE. SECTIONS 10.1 AND 10.2 DO NOT APPLY TO EXCLUDED CLAIMS.
> Add to 10.1: The following are direct damages and are not excluded by this Section 10.1: costs of investigating, notifying affected individuals and regulators, providing credit monitoring, and restoring or recreating lost or corrupted data, and fines or penalties imposed by a regulator, in each case to the extent caused by Corvane's breach of its security or data protection obligations.

**Fallback:** 12 months of fees paid or payable (no dollar floor), true mutuality (your 9.2 indemnity under the same cap), and a 2x super cap for data breach.
**Likelihood vendor agrees:** Common for 12 months paid-or-payable and mutuality; sometimes for a 2-3x data super cap.

### 4. Your indemnity is extremely broad and uncapped - Severity: High - Priority: Must-fix
**What it says** (MSA 9.2): "Customer will defend, indemnify, and hold harmless Corvane, its Affiliates, and their officers, directors, and employees from and against any and all claims, losses, damages, fines, penalties, costs, and expenses (including reasonable attorneys' fees) arising out of or relating to (a) Customer Data, (b) Customer's or any User's use of the Services, or (c) any Third-Party Integration enabled by Customer."
**What it means for you:** "Indemnify" means you pay Corvane's legal costs and damages. This covers "any and all claims" (not just third-party lawsuits), anything "relating to" your data or your use of the product, and integrations like your email or calendar connector. Nothing excludes claims caused by Corvane's own negligence or security failure. Under 10.3(b) it is uncapped. Compare Corvane's own indemnity (9.1): patent, copyright, and trademark only, and it *is* capped.
**Worst case:** Corvane is breached, your clients' data leaks, a regulator or client sues Corvane; Corvane can argue the claim arises out of or relates to Customer Data under 9.2(a) and bill you for its defense with no ceiling.
**Ask for:** Narrow to third-party claims caused by your data or your unlawful use, exclude Corvane's fault, and put it under the cap.
**Replacement language** (replace MSA 9.2):
> 9.2 By Customer. Customer will defend Corvane against any third-party claim alleging that Customer Data, as provided by Customer, infringes a third party's intellectual property rights or that Customer's use of the Services in breach of the Agreement violates applicable law, and will pay damages finally awarded or agreed in settlement. Customer has no obligation for claims arising from the Services themselves, from any Third-Party Integration's acts or omissions, or from Corvane's negligence or breach of the Agreement. Customer's obligations under this Section 9.2 are subject to Section 10.2.

**Fallback:** Strike clause (c) and the words "any and all claims, losses" in favor of "third-party claims," and make the indemnities mutual and subject to the same cap.
**Likelihood vendor agrees:** Common to narrow to third-party claims and carve out vendor fault; sometimes to cap.

### 5. Corvane owns data "derived from" your data and can train AI and sell benchmarks with it - Severity: High - Priority: Must-fix
**What it says** (MSA 1.8): "Usage Data" means data and information relating to the operation, use, and performance of the Services, including data derived from Customer Data, whether in aggregated, de-identified, statistical, or other form."
(MSA 1.3): "Customer Data" means electronic data and information submitted by or on behalf of Customer or its Users to the Services, excluding Usage Data."
(MSA 5.3): "Corvane owns all right, title, and interest in Usage Data." ... "a perpetual, irrevocable, worldwide, royalty-free license to use, copy, modify, distribute, and disclose Usage Data for any lawful business purpose, including to develop, train, and improve machine learning models and to prepare benchmarking and market reports made available to third parties, provided that Corvane will not identify Customer by name as the source of Usage Data."
**What it means for you:** "You own your data" (5.1) is hollowed out by the definitions. Anything "derived from" your data, "in ... other form" (so it doesn't even have to be aggregated or de-identified), becomes Corvane's property, falls outside "Customer Data," and therefore falls outside the confidentiality clause (8.1 protects "Customer Data") and outside deletion at exit. The only limit is that Corvane won't name you. Your client list, deal sizes, and pipeline patterns could feed models and third-party "market reports." Note the Insights Add-On you are paying $2,400/year for is built from this same cross-customer pool (OF Special Term 4), so expect Corvane to push back.
**Worst case:** Your clients' identities and deal data, or close derivatives of them, end up in a dataset or report Corvane distributes, with no confidentiality protection; for a design firm with client NDAs, that could put you in breach of your own client contracts.
**Ask for:** Narrow Usage Data to technical telemetry, no training on your content without opt-in, Insights benchmarks only from genuinely aggregated data that can't identify you or any person.
**Replacement language** (replace MSA 1.8 and 5.3):
> 1.8 "Usage Data" means technical metrics about the operation and performance of the Services (such as feature usage, uptime, and error logs) that do not include Customer Data and do not identify Customer, any User, or any individual or organization whose information is in Customer Data.
> 5.3 Usage Data. Corvane may use Usage Data to operate, secure, and improve the Services and, in aggregated form combined with data from at least [twenty (20)] other customers, to provide benchmarking features of the Services, provided Corvane does not attempt to re-identify such data or disclose it in a form that identifies Customer or any individual. Corvane shall not use Customer Data, including any data derived from Customer Data, to train, fine-tune, or improve any artificial intelligence or machine learning model, whether Corvane's or a third party's, without Customer's prior written opt-in consent, which Customer may withdraw at any time, and shall not sell or disclose Customer Data or data derived from it to third parties.

**Fallback:** Keep Corvane's aggregated-benchmark use, but require (a) aggregated and de-identified only, (b) no re-identification, (c) an AI-training opt-out by email effective within 30 days.
**Likelihood vendor agrees:** Sometimes. Narrowing "derived from Customer Data" and adding a training opt-out are increasingly accepted; full opt-in is harder.

### 6. 15-day data retrieval window, held hostage to payment - Severity: High - Priority: Must-fix
**What it says** (MSA 4.6): "For fifteen (15) days following the expiration or termination of an Order Form, and provided that Customer has paid all Fees and other amounts owed, including any amounts that become due under Section 4.5, Corvane will make Customer Data available to Customer for export in Corvane's standard export format. After that period, Corvane will have no obligation to maintain or provide Customer Data and may delete it in accordance with its standard practices."
**What it means for you:** Two weeks to get your whole CRM out, in a format the contract doesn't define, and only after you've paid everything, including disputed or accelerated amounts. The MSA gives you no express right to export *during* the term. Combined with 10.1 (no liability for "LOSS OR CORRUPTION OF DATA"), Corvane can delete your data on day 16 at no cost to itself.
**Worst case:** A billing dispute at exit; Corvane withholds the export, the 15 days run, and your client history and pipeline are gone.
**Ask for:** Export any time during the term and 60-90 days after, in CSV, regardless of payment disputes.
**Replacement language** (replace MSA 4.6):
> 4.6 Retrieval of Customer Data. Customer may export Customer Data at any time during the Subscription Term, and for ninety (90) days after expiration or termination of an Order Form, in CSV or another industry-standard, non-proprietary format (including all records, fields, notes, and attachments), at no additional charge. Corvane shall not condition access to Customer Data on payment of any amount disputed in good faith. During that period Corvane shall not delete Customer Data. After that period, Corvane shall delete Customer Data and, on request, certify the deletion in writing.

**Fallback:** 30 days after termination, CSV format named, and no payment condition except for undisputed fees.
**Likelihood vendor agrees:** Common.

### 7. Seats can never be reduced, and added seats cost "then-current" rates - Severity: Medium - Priority: Should ask
**What it says** (OF Special Term 2): "Customer may add seats at any time at the then-current per-User rate, coterminous with this Order Form. Seat quantities may not be reduced during the Subscription Term."
**What it means for you:** "Subscription Term" includes every renewal, so the 12-seat floor (and any seats you add) is permanent, even at renewal. If you shrink from 12 to 9 users you keep paying for 12. Added seats are priced at the "then-current per-User rate," which could mean list ($118.75), not your $95. (Oddly, seats discovered in an audit under MSA 3.5 are charged at the Order Form rate, so voluntarily adding seats could cost more than being caught over.)
**Worst case:** 3 unused seats at list price for a 24-month renewal = 3 x $118.75 x 24 = $8,550 for nothing.
**Ask for:**
> Customer may reduce the number of Users at the start of any Renewal Term without penalty, to no fewer than [eight (8)] Users. Additional seats added during the Subscription Term will be charged at the per-User price in this Order Form, prorated for the remainder of the then-current term.

**Fallback:** Allow a reduction at renewal of up to 25%.
**Likelihood vendor agrees:** Common for renewal reductions and locking the add-on price.

### 8. Corvane can change the SLA, DPA, and AUP by posting them - Severity: Medium - Priority: Should ask
**What it says** (MSA 11.5): "Corvane may update the policies referenced in Section 1.2 from time to time by posting the updated version at corvane.com/legal. Updated policies are effective upon posting, and Customer's continued use of the Services after posting constitutes acceptance."
**What it means for you:** Your uptime commitment (SLA), the security and privacy terms (DPA, which is where 5.2 says the security safeguards are described), and the usage rules (AUP) can all get worse mid-term without your signature, while you remain locked in and non-cancellable. The order of precedence (2.4) puts these policies last, which helps only where they directly conflict with the MSA or Order Form.
**Ask for** (replace MSA 11.5):
> 11.5 Changes to Policies. Corvane may update the policies referenced in Section 1.2 from time to time, provided that no update will (a) materially reduce the functionality, security, or service levels of the Services, (b) impose additional fees, or (c) materially expand Corvane's rights or Customer's obligations, during the then-current Subscription Term. Any other change to the Agreement requires a written amendment signed by both parties. Customer's continued use of the Services does not constitute acceptance of any modified terms.

Also ask for dated copies of the AUP, SLA, and DPA as of signing, attached to the Order Form.
**Fallback:** If a change is materially adverse, you may terminate on 30 days' notice with a refund of prepaid Fees for the unused period.
**Likelihood vendor agrees:** Common.

### 9. "Non-cancellable for the Subscription Term" may undercut your refund for Corvane's breach - Severity: Medium - Priority: Should ask
**What it says** (OF Special Term 3): "Notwithstanding Section 4.4 of the MSA, Customer may not terminate this Order Form for convenience, and this Order Form is non-cancellable for the Subscription Term."
(MSA 4.3): "If Customer terminates an Order Form under this Section 4.3, Corvane will refund any prepaid Fees covering the remainder of the Subscription Term after the effective date of termination."
**What it means for you:** Removing termination for convenience is normal for a discounted deal. But "non-cancellable for the Subscription Term" is broad, and under 2.4 the Order Form wins conflicts. Corvane could argue it overrides your right to terminate and get a refund when Corvane breaches (4.3, and the warranty remedy in 7.1, which routes through 4.3). That is ambiguous; one clarifying sentence removes it. Also note 4.5: on any early termination other than yours for cause, all remaining fees for the term become due immediately.
**Ask for** (add to OF Special Term 3):
> Nothing in this Special Term limits Customer's rights under Sections 4.3 or 7.1 of the MSA, including the refund of prepaid Fees.

**Fallback:** None needed; this is a clarification vendors usually accept.
**Likelihood vendor agrees:** Common.

### 10. SLA credits are your only remedy for outages, and the SLA is unseen - Severity: Medium - Priority: Should ask
**What it says** (MSA 6.1): "Corvane will use commercially reasonable efforts to make the Services available in accordance with the SLA." (MSA 6.2): "The service credits described in the SLA are Customer's sole and exclusive remedy for any unavailability of the Services."
**What it means for you:** The uptime number and credits live in a document I haven't seen and Corvane can change (issue 8). No matter how bad outages get, you can't leave a non-cancellable contract over them.
**Ask for** (add to 6.2):
> Service credits are not Customer's sole remedy for unavailability that also constitutes a material breach. If availability falls below 99.5% in any three (3) months within a twelve (12) month period, or below 95% in any single month, Customer may terminate the affected Order Form on written notice and receive a refund of all prepaid Fees for the unused portion of the Subscription Term.

**Fallback:** The chronic-failure exit alone, at a lower threshold (e.g., 99.0%).
**Likelihood vendor agrees:** Sometimes.

### 11. No breach-notification deadline or insurance in the MSA - Severity: Medium - Priority: Should ask
**What it says:** Security is only "as described in the DPA" (5.2), which I wasn't given. The MSA says nothing about notifying you of a breach, subprocessors, or insurance (scanner found zero insurance hits; I also searched breach, notif, subprocess, insur).
**What it means for you:** These terms may be in the DPA, but the DPA can be changed by posting (11.5). Without a deadline you may learn of a breach of your clients' data late.
**Ask for** (new Section 5.6):
> 5.6 Security Incidents. Corvane shall notify Customer in writing within seventy-two (72) hours after becoming aware of any unauthorized access to or acquisition of Customer Data, provide the information Customer reasonably needs to meet its legal and contractual obligations, and cooperate with Customer's investigation and remediation. Corvane shall maintain cyber liability insurance of at least $2,000,000 per claim during the Subscription Term.

**Fallback:** Get the DPA, confirm it has a 72-hour notice and a subprocessor list, and attach that dated version.
**Likelihood vendor agrees:** Common for the notice deadline; sometimes for insurance.

## Conflicts between documents
- **Termination for convenience:** MSA 4.4 says "Customer may terminate any Order Form for convenience upon sixty (60) days' written notice to Corvane." OF Special Term 3 removes it ("Notwithstanding Section 4.4 of the MSA, Customer may not terminate this Order Form for convenience"). The Order Form wins under MSA 2.4. Net: no convenience exit, ever, including renewal terms.
- **Non-cancellable vs. refund on Corvane's breach:** OF Special Term 3 ("non-cancellable for the Subscription Term") vs MSA 4.3 refund. Arguably a conflict, and if so the Order Form wins. Fix per issue 9.
- **Renewal pricing:** OF Special Term 1 sets renewal at "then-current list price"; MSA 3.3 lets Corvane increase Fees on 30 days' notice. Not a direct conflict, but it is unclear whether the reversion to list needs any notice. Fix per issue 2.
- **Price for extra seats:** OF Special Term 2 ("then-current per-User rate") vs MSA 3.5 audit true-up ("at the per-seat rate in the applicable Order Form"). Inconsistent rather than conflicting; fix per issue 7.

## Documents referenced but not provided
Incorporated by reference (binding, part of the "Agreement" under MSA 1.2, located at corvane.com/legal, "as updated from time to time"):
1. **Acceptable Use Policy** - sets rules for using the service; breach could be grounds for termination (and then 4.5 acceleration).
2. **Service Level Agreement** - your only uptime commitment and only outage remedy (6.1, 6.2). Not reviewable.
3. **Data Processing Addendum** - the only place security safeguards are described (5.2); likely holds breach notice, subprocessors, and data location. Not reviewable.
Referenced and relied on, but not incorporated as policies:
4. **Documentation** (online user guides, "as updated from time to time") - defines what the warranty in 7.1 promises; Corvane can edit it.
5. **Corvane's "then-current list price"** (OF Special Term 1) - will set your renewal price; no published price list was provided.
Also undefined: "Corvane's standard export format" and deletion "standard practices" (4.6).
For items 1-3: request dated PDF copies as of signing and attach them to the Order Form.

## Low-priority notes
- **Term starts January 1, 2027 regardless of go-live** (OF Start Date). You are paying $1,500 for onboarding; if onboarding runs long you pay for seats you aren't using. Ask, if leverage remains, that the Start Date be the date Corvane provisions the account.
- **Onboarding billing:** the Order Form doesn't say when the $1,500 is billed; presumably with the first invoice on January 1, 2027 (Year 1 Total includes it).
- **Governing law is Delaware, exclusive Delaware courts** (11.1). Inconvenient for an Oregon company but neutral; not worth leverage.
- **Corvane's IP indemnity (9.1)** covers patent, copyright, and trademark only, has no fix/replace/refund remedy, and is subject to the cap. Ask to add trade secrets and a refund remedy only if leverage remains (the R8 language above already moves indemnities outside the cap).
- **Third-Party Integrations (5.5):** Corvane isn't responsible for what your email/calendar connectors do with your data. Reasonable, but make sure 9.2(c) is removed (issue 4) so you aren't also indemnifying Corvane for them.
- **Confidentiality of Customer Data lasts only three years after termination** (8.1). Low risk if data is deleted at exit; ask for "Customer Data for as long as Corvane holds it" if convenient.
- **Feedback assignment (5.4)** is standard and excludes Customer Data.
- **Force majeure (11.4)** is mutual but doesn't exclude cyberattacks Corvane should have prevented. Low.
- **Entire agreement (11.7):** anything the rep (Dana Whitlock) promised - integrations, features, onboarding scope - is not binding unless written into the Order Form.
- **Oregon law** doesn't give a business customer automatic-renewal protection; don't rely on a statute. Calendar the deadline.

## What's fine or favorable
- Fees and payment: annual in advance, Net 30, 1.0%/month interest (3.2) - market normal.
- Suspension only for undisputed amounts 30+ days overdue, after 10 days' written notice (3.4) - good.
- Usage audit (3.5): once a year, remote only, true-up at your Order Form rate, prorated - reasonable.
- Termination for cause is mutual with a 30-day cure, and you get a refund of prepaid Fees if you terminate for Corvane's breach (4.3) - good (subject to issue 9).
- Corvane has no right to terminate for convenience.
- Warranty that the Services perform materially per the Documentation, with a termination-and-refund path (7.1).
- You own Customer Data (5.1) - but see issue 5 on what "Customer Data" excludes.
- Confidentiality is mutual and covers Customer Data (8.1).
- Assignment is mutual with a merger/sale exception (11.2); publicity requires consent (11.6); purchase-order terms void, which also means no vendor invoice terms creep in.
- No arbitration, no jury waiver, no shortened claim period, no one-way attorneys' fees clause (outside your indemnity).
- Order form arithmetic is correct ($95 = 80% of $118.75; totals add up).

## Full checklist
| # | Item | Status | Where | Note |
|---|---|---|---|---|
| 1.1 | Initial term / start | Found | OF header | 24 months from 2027-01-01, not tied to go-live (Low) |
| 1.2 | Auto-renewal | Found | MSA 4.2 | Renews for 24 months (High, issue 1) |
| 1.3 | Notice window | Found | MSA 4.2, 11.3 | 90 days, courier/certified mail only (High, issue 1) |
| 1.4 | Renewal reminder | Silent | - | Hurts: no vendor duty to remind (issue 1) |
| 1.5 | Renewal pricing | Found | OF ST1, MSA 3.3 | Then-current list price (High, issue 2) |
| 1.6 | OF term overrides | Found | OF ST1-3 | OF removes 4.4 and the discount at renewal; no change to renewal length |
| 2.1 | Renewal increase cap | Silent | - | Hurts: no cap at all (issue 2) |
| 2.2 | Mid-term price changes | Found | MSA 3.3 | Increases only for Renewal Terms - fine; but added seats at then-current rate (issue 7) |
| 2.3 | Expiring discounts | Found | OF ST1 | 20% discount Initial Term only (issue 2) |
| 2.4 | Seat floors | Found | OF ST2 | 12-seat minimum, no reduction ever (issue 7) |
| 2.5 | Overages / true-ups | Found | MSA 3.5 | Remote annual review, Order Form rate - fine |
| 2.6 | Usage credits | N/A | - | Seat-based pricing (3.1) |
| 2.7 | Payment terms | Found | MSA 3.2, OF Billing | Annual in advance, Net 30 - fine |
| 2.8 | Late fees / collections | Found | MSA 3.2, 3.4 | 1%/month; suspension only for undisputed - fine |
| 2.9 | Non-cancellable | Found | MSA 3.1, OF ST3 | Non-cancellable for all terms; refund on vendor breach possibly undercut (issue 9) |
| 2.10 | Other fees | Found | OF | $1,500 onboarding; taxes extra (3.6) - fine |
| 2.11 | Total commitment | Found | OF | $33,660; $39,000+ if renewal missed |
| 3.1 | Customer termination for cause | Found | MSA 4.3 | 30-day cure, refund - good |
| 3.2 | Termination for convenience | Found | MSA 4.4, OF ST3 | Removed by OF (issue 9 / conflicts) |
| 3.3 | Vendor termination rights | Found | MSA 4.3 | Only for cause - good; discontinuation Silent |
| 3.4 | Insolvency termination | Silent | - | Neutral; low |
| 3.5 | Fee acceleration | Found | MSA 4.5 | All unpaid fees due on any early termination except yours for cause (issue 9) |
| 3.6 | Transition assistance | Silent | - | Hurts; only 15-day export (issue 6) |
| 4.1 | Suspension triggers | Found | MSA 3.4 | Non-payment only, with notice - good |
| 4.2 | Fees during suspension | Silent | - | Low, since suspension is narrow |
| 5.1 | Vendor cap amount | Found | MSA 10.2 | 3 months fees paid, possibly $0 (issue 3) |
| 5.2 | Mutuality | Found | MSA 10.3 | Carve-outs favor Corvane only (issue 3) |
| 5.3 | Super cap / exclusions | Silent | MSA 10.3 | No data-breach super cap (issue 3) |
| 5.4 | Consequential waiver | Found | MSA 10.1 | Waives "loss or corruption of data" (issue 3) |
| 5.5 | Vendor IP indemnity | Found | MSA 9.1 | Patent/copyright/trademark; capped; no refund remedy (Low) |
| 5.6 | Customer indemnity | Found | MSA 9.2 | Very broad, uncapped (issue 4) |
| 5.7 | Data-breach indemnity | Silent | - | Hurts (issue 3/11) |
| 5.8 | Insurance | Silent | - | Scanner zero hits; ask (issue 11) |
| 6.1 | Ownership | Found | MSA 5.1, 1.3, 5.3 | You own Customer Data, but derived data is Corvane's (issue 5) |
| 6.2 | Vendor license | Found | MSA 5.1 | "as otherwise permitted by the Agreement" - open-ended, tied to 5.3 |
| 6.3 | Aggregated data | Found | MSA 1.8, 5.3 | Corvane owns, any form, third-party reports (issue 5) |
| 6.4 | AI training | Found | MSA 5.3 | Expressly allowed on Usage Data (issue 5) |
| 6.5 | Security standard | Found | MSA 5.2 | Only "as described in the DPA" - not reviewable |
| 6.6 | Breach notification | Silent | MSA | Maybe in DPA; not reviewable (issue 11) |
| 6.7 | Subprocessors | Silent | MSA | Affiliates licensed (5.1); maybe in DPA (issue 11) |
| 6.8 | DPA / privacy | Found | MSA 1.2 | Incorporated by URL, not provided |
| 6.9 | Data export | Found | MSA 4.6 | Only post-termination, "standard export format" (issue 6) |
| 6.10 | Retention / deletion | Found | MSA 4.6 | 15 days then deletion at will, no certification (issue 6) |
| 6.11 | Confidentiality | Found | MSA 8.1 | Mutual; Customer Data included; 3-year tail (Low) |
| 7.1 | Uptime SLA | Found | MSA 6.1 | In unseen SLA, changeable (issue 10) |
| 7.2 | SLA credits | Found | MSA 6.2 | Sole and exclusive remedy (issue 10) |
| 7.3 | Support | Silent | - | No response times stated; ask only if support matters to you |
| 7.4 | Warranties | Found | MSA 7.1, 7.2 | Material conformity warranty - good; Documentation changeable |
| 8.1 | Right to change terms | Found | MSA 11.5 | Policies change on posting (issue 8) |
| 8.2 | Docs by URL | Found | MSA 1.2, 1.4 | AUP, SLA, DPA, Documentation |
| 8.3 | Order of precedence | Found | MSA 2.4 | OF > MSA > policies - fine |
| 8.4 | Click-through | Silent | - | No in-app click-through clause; 11.5 "continued use" is the related risk |
| 9.1 | Governing law / venue | Found | MSA 11.1 | Delaware, exclusive - Low |
| 9.2 | Arbitration / jury | Silent | - | Helps: courts, no waivers |
| 9.3 | Attorneys' fees | Found | MSA 9.2 | Only via your indemnity (issue 4) |
| 9.4 | Shortened claim period | Silent | - | Helps |
| 9.5 | Assignment | Found | MSA 11.2 | Mutual - fine |
| 9.6 | Publicity | Found | MSA 11.6 | Consent required - fine |
| 9.7 | Audit | Found | MSA 3.5 | Reasonable |
| 9.8 | Restrictions | Found | MSA 2.3 | Reasonable |
| 9.9 | Force majeure | Found | MSA 11.4 | Mutual, broad - Low |
| 9.10 | Entire agreement | Found | MSA 11.7 | Write sales promises into OF (Low) |

## Pushback email (ready to send)
Subject: Corvane Order Form CV-2026-04418 - requested changes before signature

Hi Dana,

Thanks for putting the order together. We're keen to move forward on a January 1 start, and we have a short list of changes we need before we can sign. In priority order:

1. **Renewal (MSA 4.2, 11.3):** renewals of 12 months rather than 24, a 30-day non-renewal window, notice by email accepted, and a renewal reminder from Corvane 30-60 days before the deadline.
2. **Renewal pricing (OF Special Term 1, MSA 3.3):** keep our $95 per-User price for renewals, with any increase capped at the lesser of 3% or CPI, applied once per renewal and to all fees including Insights. Any increase notice should arrive before the non-renewal deadline, not after it.
3. **Liability (MSA 10.1-10.3):** a mutual cap of 12 months' fees paid or payable, a higher cap for data-security and confidentiality breaches, breach-response costs treated as direct damages, and indemnities treated the same for both sides.
4. **Customer indemnity (MSA 9.2):** limited to third-party claims caused by our data or our unlawful use, excluding claims caused by Corvane or integrations, and subject to the cap.
5. **Usage Data and AI (MSA 1.8, 5.3):** limit Usage Data to technical telemetry and genuinely aggregated, de-identified data; no training of AI models on our data or data derived from it without our opt-in.
6. **Data export (MSA 4.6):** export available any time and for 90 days after termination in CSV, not conditioned on disputed amounts.

We'd also ask for: seat reductions allowed at renewal and added seats at our Order Form rate (OF Special Term 2); no materially adverse policy changes mid-term (MSA 11.5) plus dated copies of the AUP, SLA, and DPA attached; a sentence confirming Special Term 3 doesn't limit our rights under MSA 4.3 and 7.1; a chronic-SLA-failure exit (MSA 6.2); and a 72-hour breach-notice commitment.

Proposed wording for each is attached. Happy to get on a call this week to work through them.

Best,
[Name]
Harlow & Finch Design Co.

## Before you sign, and after
- **Before signing:** get the AUP, SLA, and DPA as dated PDFs and attach them; confirm in writing any features or integrations the rep promised; confirm who at Corvane receives notices if email notice is accepted.
- **Calendar (if the contract stays as written):** 2028-08-03 - decide whether to renew (60 days before the deadline); 2028-09-02 - ask Corvane in writing for renewal pricing (120 days before term end); 2028-09-11 - final internal reminder; send non-renewal by overnight courier/certified mail no later than this week; **2028-10-02 - last day for Corvane to receive notice.**
- Name an internal owner (e.g., whoever manages ops@harlowfinch.example) for the renewal.
- Export a full CSV of the CRM quarterly, so you are never dependent on the 15-day window.
- Keep the signed Order Form, MSA v2026.3, and the dated policy copies together.
- Watch for any email or in-app message from Corvane about price or policy changes; they count as notice to you.
