# Contract Review: Tallyfield - Core Payroll + HR (Payroll and HR Services Agreement + Order Form TF-OF-118209)
Reviewed: 2026-12-18 | Assumptions: Customer is Ostrander Labs LLC in Boulder, Colorado; go-live happens on the Target Go-Live Date of February 1, 2027 (the Initial Term runs from the actual Go-Live Date, so shift every date below if go-live slips); 12 employees and no more than 17 Active Employees in any month, so the $250 Minimum Monthly Fee applies; the data includes all 12 employees' Social Security numbers, bank details, dates of birth, and pay.
Not legal advice: this is a business-risk review to help you negotiate. The fees are small, but the vendor will hold your employees' SSNs and bank details, file your payroll taxes as your agent, and control the records you are legally required to keep. That combination is worth a short review by a lawyer, or at least your CPA, before signing.

## Bottom line
Sign only after fixing four or five things. The price is fine; the risk is that this contract makes Tallyfield's liability almost nothing while your exposure through it is large. Tallyfield's total liability is capped at one month of fees (about **$250**), and that cap also limits its "Tax Penalty Guarantee," so a payroll-tax mistake by Tallyfield would cost it at most about $250. If Tallyfield is breached and your employees' SSNs leak, you pay for the notices and credit monitoring. On top of that, you authorize open-ended debits from your bank account, and when you leave you lose access to your own payroll records unless you pay $1,500 within 30 days.

## Key dates and dollars
| Item | Value | Source |
|---|---|---|
| Initial term | 12 months from Go-Live: 2027-02-01 to 2028-01-31 (assumed) | OF header; Agmt 4.1 |
| Monthly fee | $250 (Minimum Monthly Fee). Platform $45 + 12 x $12 = $189, below the minimum. Per-employee pricing only matters at 18+ Active Employees ($261). | OF Fees; Agmt 5.1 |
| Annual fees | ~$3,000, plus $25 per off-cycle run | OF |
| **Real commitment** | **24 months (~$6,000)**: leaving before 2029-01-31 for any reason, including non-renewal, triggers the $4,800 "waived" Implementation Fee | OF Special Term 1 |
| Auto-renews? / renewal length | Yes, 12-month Renewal Terms | Agmt 4.1 |
| **Last day to send non-renewal notice** | **2027-12-02** for the initial term; **2028-12-02** for the first renewal. Send by email to legal@tallyfield.example **and** a copy by first-class mail to 1600 Larimer Street, Suite 2400, Denver, CO 80202. (Non-renewal before 2029-01-31 triggers the $4,800 fee.) | Agmt 4.1, 12.2; script |
| Max price increase at renewal | 7% per renewal, with 90 days' notice (by 2027-11-03 for the first renewal) | Agmt 5.5 |
| Vendor's maximum liability to you | Fees paid in the prior 1 month: **~$250** - and that includes the Tax Penalty Guarantee | Agmt 11.1, 7.3 |
| Your maximum liability to vendor | Uncapped for fees and for your indemnity (10.2) | Agmt 11.3 |
| Data retrieval after termination | Access ends at termination; one export within 30 days for **$1,500**; no retention after 30 days | Agmt 4.4; OF |
| Exit cost after the commitment | At least $2,700 (Records Export $1,500 + Year-End Close Package $1,200, because your term always ends January 31, not December 31) | Agmt 4.4; OF |

Counting assumption: notice must be received 60 days before the term's last day (January 31).

## Top issues (ranked by what they can cost you)

### 1. Tallyfield's liability is about $250, including for its own tax mistakes - Severity: High - Priority: Must-fix
**What it says** (Agmt 11.1): "EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT WILL NOT EXCEED THE FEES PAID BY CUSTOMER TO TALLYFIELD IN THE ONE (1) MONTH IMMEDIATELY PRECEDING THE EVENT GIVING RISE TO THE CLAIM."
(Agmt 7.3): "Tallyfield will reimburse Customer for that penalty and interest (excluding any underlying tax owed), provided that Customer notifies Tallyfield in writing within ten (10) days after the due date of the Tax Filing at issue. Tallyfield's obligations under this Section 7.3 are subject to Section 11 and are Customer's sole and exclusive remedy for any error in a Tax Filing."
(Agmt 11.3): "SECTIONS 11.1 AND 11.2 DO NOT APPLY TO CUSTOMER'S PAYMENT OBLIGATIONS, CUSTOMER'S OBLIGATIONS UNDER SECTION 10.2, OR A PARTY'S FRAUD OR WILLFUL MISCONDUCT."
**What it means for you:** The "Tax Penalty Guarantee" sounds like protection but is mostly empty:
- It is capped by 11.1, so it pays at most about one month's fees (~$250).
- You must notify Tallyfield within 10 days after the filing's due date. Tax agencies usually send penalty notices weeks or months later, so in practice you will often not know there is an error inside that window.
- It is your "sole and exclusive remedy" for any filing error, so you can't claim anything else.
The "mutual" cap isn't mutual in practice: the exceptions in 11.3 are your payment obligations and your indemnity. Market baseline for SaaS is 12 months of fees, and payroll providers commonly back their tax-filing guarantee without the general cap.
**Worst case (illustrative):** Tallyfield misses a quarterly federal deposit of $30,000 for your 12 employees. A late-deposit penalty in the 10% range is about $3,000, plus interest. Tallyfield owes you at most ~$250, and nothing if you didn't write within 10 days of the due date.
**Ask for:** Take the tax guarantee out of the cap, make the notice period run from when you learn of the penalty, and raise the general cap.
**Replacement language** (replace Agmt 7.3's proviso and last sentence, and 11.1; add to 11.3):
> 7.3 (revised proviso) ... provided that Customer notifies Tallyfield in writing within thirty (30) days after Customer receives notice of the penalty or interest from the tax agency. Tallyfield's obligations under this Section 7.3 are not subject to Section 11.1 or 11.2.
> 11.1 EXCEPT AS PROVIDED IN SECTION 11.3, EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE FEES PAID OR PAYABLE BY CUSTOMER TO TALLYFIELD IN THE TWELVE (12) MONTHS IMMEDIATELY PRECEDING THE EVENT GIVING RISE TO THE CLAIM, OR (B) $50,000.
> 11.3 (add) SECTIONS 11.1 AND 11.2 ALSO DO NOT APPLY TO TALLYFIELD'S OBLIGATIONS UNDER SECTION 7.3 OR SECTION 10.

**Fallback:** Keep the general cap at 12 months of fees, but insist the tax guarantee sits outside the cap and that the notice window runs from receipt of the agency notice.
**Likelihood vendor agrees:** Sometimes for the uncapped tax guarantee (many payroll providers advertise exactly that); common for a 30-day-from-notice window; 12-month cap is common.

### 2. If Tallyfield leaks your employees' SSNs, you pay - Severity: High - Priority: Must-fix
**What it says** (Agmt 8.4): "Customer is responsible, at its own expense, for providing any notices to Workers, regulators, or other third parties that are required by law in connection with a Security Incident affecting Customer Data, and for any credit monitoring, identity protection, or other remediation offered to affected individuals."
(Agmt 11.2): "NEITHER PARTY WILL BE LIABLE FOR ANY INDIRECT, INCIDENTAL, CONSEQUENTIAL, SPECIAL, OR PUNITIVE DAMAGES, OR FOR LOST PROFITS, LOSS OR CORRUPTION OF DATA, OR COSTS OF NOTIFICATION, CREDIT MONITORING, IDENTITY PROTECTION, OR OTHER REMEDIATION ARISING FROM A SECURITY INCIDENT, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES."
(Agmt 8.3): "Tallyfield will notify Customer without undue delay, and in any event within five (5) business days, after Tallyfield confirms a Security Incident affecting Customer Data."
**What it means for you:** Customer Data expressly includes "Social Security numbers, bank account details" (1.3). Even when the breach is entirely Tallyfield's fault, every breach-response cost is yours, Tallyfield excludes those costs from its own liability, and anything left is capped at ~$250. The 5-business-day clock only starts when Tallyfield "confirms" an incident, which it controls. Also note there is no general confidentiality clause in the agreement (the scanner found zero confidentiality hits); 8.2 limits how Tallyfield may *use* your data but doesn't expressly bar disclosure. The SOC 1 Type II and SOC 2 Type II commitment in 8.1 is good.
**Worst case:** A breach exposes 12 current employees plus former workers. You pay for legally required notices, credit monitoring, outside counsel, and possibly employee claims, with no recovery from Tallyfield. Under issue 5, employee claims "relating to (a) Customer Data" could even be pushed onto you as indemnity.
**Ask for:** Tallyfield pays breach costs it causes, faster notice, and a confidentiality commitment.
**Replacement language** (replace Agmt 8.3 and 8.4; strike the security-incident costs from 11.2):
> 8.3 Security Incidents. Tallyfield will notify Customer in writing within seventy-two (72) hours after becoming aware of any actual or reasonably suspected Security Incident affecting Customer Data, provide the information Customer reasonably needs to meet its legal obligations, and cooperate with Customer's investigation and remediation. "Security Incident" means any unauthorized access to or acquisition of Customer Data.
> 8.4 Incident Responsibilities. To the extent a Security Incident results from Tallyfield's (or its subcontractors') breach of this Agreement, Tallyfield will reimburse Customer for the reasonable costs of legally required notices to Workers, regulators, and other third parties, and of at least twenty-four (24) months of credit monitoring and identity protection for affected individuals. These costs are direct damages and are not excluded by Section 11.2. Tallyfield's total liability for breach of this Section 8 will not exceed the greater of $250,000 or three (3) times the Fees paid or payable in the twelve (12) months before the event.
> 8.5 Confidentiality. Tallyfield will hold Customer Data in confidence, will not disclose it except to subcontractors bound by obligations at least as protective as this Agreement or as required by law, and will maintain cyber liability insurance of at least $2,000,000 per claim. This Section 8 survives for as long as Tallyfield or its subcontractors hold any Customer Data.

In 11.2, delete: "OR COSTS OF NOTIFICATION, CREDIT MONITORING, IDENTITY PROTECTION, OR OTHER REMEDIATION ARISING FROM A SECURITY INCIDENT".
**Fallback:** Tallyfield covers notification and credit monitoring for incidents it causes (strike the 11.2 language and fix 8.4), with a super cap of at least $100,000; notice within 72 hours of confirmation.
**Likelihood vendor agrees:** Sometimes. Vendors holding SSNs usually carry cyber insurance, which makes this a reasonable ask.

### 3. Open-ended authority to debit your bank account, lasting past termination - Severity: High - Priority: Must-fix
**What it says** (Agmt 5.2): "(c) any other amounts that Tallyfield determines are owed by Customer under this Agreement or are reasonably necessary to cover Customer's obligations, including returned or reversed transactions, tax penalties and interest assessed against Customer's tax accounts, and amounts Tallyfield reasonably anticipates will become owed. This authorization remains in effect until ninety (90) days after all amounts owed by Customer have been paid following termination of this Agreement."
**What it means for you:** Debiting payroll, taxes, and fees (5.2(a) and (b)) is normal. Clause (c) is not: Tallyfield can pull any amount *it* decides you owe, or "reasonably anticipates" you will owe, with no advance notice and no chance to dispute first. Special Term 1 also authorizes it to debit the $4,800 Implementation Fee under this section. That means a fee dispute is settled by Tallyfield taking the money, and you sue to get it back - with Tallyfield's liability capped at ~$250. Note too that 5.6 limits interest to "Undisputed amounts," but 5.2 lets Tallyfield take disputed amounts anyway.
**Worst case:** At exit, Tallyfield debits $4,800 (Special Term 1) plus any amount it "anticipates" (e.g., possible penalties) from the account you use to fund payroll, right before a pay date, and the next payroll bounces.
**Ask for:** Limit automatic debits to approved payroll, taxes, and invoiced undisputed fees; everything else only after written notice and time to dispute.
**Replacement language** (replace Agmt 5.2(c) and the last sentence):
> (c) any other undisputed amount owed by Customer under this Agreement, but only after Tallyfield has given Customer written notice itemizing the amount and its basis at least ten (10) business days before the debit, and Customer has not disputed the amount in good faith in writing within that period. Tallyfield will not debit amounts it anticipates may become owed. This authorization ends ninety (90) days after termination of this Agreement, except for debits for payroll runs and Tax Filings approved before termination.

**Fallback:** Keep (c) but strike "amounts Tallyfield reasonably anticipates will become owed," and add the 10-business-day notice-and-dispute step.
**Likelihood vendor agrees:** Common for notice before non-payroll debits; sometimes for striking "anticipated" amounts.

### 4. When you leave, you lose your payroll records unless you pay $1,500 within 30 days - Severity: High - Priority: Must-fix
**What it says** (Agmt 4.4): "Upon termination or expiration, Customer's access to the Services, including historical payroll registers, pay statements, and tax forms stored in the Services, will end. During the thirty (30) days following termination or expiration, Customer may request a one-time export of its historical records, which Tallyfield will provide upon payment of the Records Export Fee stated in the Order Form. Tallyfield has no obligation to retain Customer Data after that thirty (30) day period. If this Agreement terminates or expires on any date other than December 31, Tallyfield will not prepare or file year-end forms or reconciliations for that calendar year (including Forms W-2, W-3, 1099-NEC, and 940, and the fourth-quarter Form 941) unless Customer purchases the Year-End Close Package at the price stated in the Order Form."
(Agmt 6.2): "Customer is responsible for determining and meeting any retention periods for employment and payroll records that apply to Customer under applicable law."
(OF): "Records Export Fee | $1,500.00 per export" and "Year-End Close Package | $1,200.00"
**What it means for you:**
- You are legally required to keep payroll and tax records for years (federal employment-tax records are generally kept at least four years; confirm periods with your CPA), and 6.2 puts that burden on you. But the records live in Tallyfield's system, access ends the day the contract ends, and you get one export, for $1,500, only if you ask within 30 days. The contract doesn't say what format the export is in. Nothing gives you a right to export during the term.
- The year-end trap is built into your dates: the Initial Term and every 12-month renewal end on January 31, never December 31. So any exit at term end means Tallyfield won't do the W-2s and other year-end forms for January's wages in that calendar year unless you pay $1,200. You *can* terminate for convenience on 30 days' notice (4.3) effective December 31, but before 2029-01-31 that triggers the $4,800 Implementation Fee (issue 6).
- Tallyfield has no obligation to retain your data after 30 days, but also no obligation to delete it - and its data-protection obligations in 8.1-8.3 are not in the survival clause (4.5).
**Worst case:** You switch providers and miss the 30-day window (e.g., by 2028-03-01 if the term ends 2028-01-31); your historical pay registers and filed tax forms are gone when an IRS or state notice arrives. Even done right, leaving costs about $2,700 ($1,500 + $1,200).
**Ask for:** Self-serve download of all records any time, a free export at exit, a longer window, and year-end forms for wages Tallyfield processed.
**Replacement language** (replace the first three sentences of Agmt 4.4 and add a year-end sentence):
> 4.4 Effect of Termination. Customer may download its payroll registers, pay statements, tax forms, Tax Filings, and HR records at any time during the term in PDF and CSV formats at no charge. For ninety (90) days following termination or expiration, Customer will retain read-only access to the Services and may request a complete export of Customer Data in CSV and PDF formats, which Tallyfield will provide within ten (10) business days at no charge. After that period, Tallyfield will delete Customer Data (except as required by law) and certify the deletion on request. Tallyfield will prepare and file all year-end forms and reconciliations for wages paid through the Services in the calendar year of termination at no additional charge, unless Customer terminates for convenience under Section 4.3 or Tallyfield terminates for Customer's uncured breach under Section 4.2.

**Fallback:** A 60-day window with one free export at exit; Year-End Close Package waived if the agreement simply expires at the end of a term.
**Likelihood vendor agrees:** Common for a longer window and self-serve downloads; sometimes for waiving the export and year-end fees.

### 5. You indemnify Tallyfield for claims about payroll it processed, even when it made the error - Severity: High - Priority: Must-fix
**What it says** (Agmt 10.2): "Customer will defend, indemnify, and hold harmless Tallyfield and its affiliates, officers, and employees from and against any third-party claim, including any claim by a Worker or a governmental authority, and all resulting losses, damages, penalties, and expenses (including reasonable attorneys' fees), arising out of or relating to (a) Customer Data; (b) Customer's compensation, classification, benefits, or employment practices; or (c) any payroll run, payment, or Tax Filing processed through the Services on Customer's behalf."
**What it means for you:** "Indemnify" means you pay Tallyfield's legal bills and damages. Part (b) is fair: your employment decisions are yours (3.3). But (a) and (c) cover any claim about your data or about *any* payroll or tax filing Tallyfield processed, with no exception for Tallyfield's own mistakes or security failures, and 11.3 makes it uncapped. Tallyfield's own indemnity (10.1) covers only U.S. IP infringement.
**Worst case:** Tallyfield miscalculates withholding, an employee or the state brings a claim, and Tallyfield sends you the bill for defending itself, without limit.
**Ask for** (add at the end of Agmt 10.2):
> Customer has no obligation under this Section 10.2 for any claim to the extent it arises from Tallyfield's (or its subcontractors') error, negligence, breach of this Agreement, or Security Incident. Tallyfield will defend, indemnify, and hold harmless Customer from and against any third-party claim, including any claim by a Worker or a governmental authority, to the extent arising from those causes.

**Fallback:** Just the carve-out sentence (no reverse indemnity), plus making 10.2 subject to the same cap as Tallyfield's liability.
**Likelihood vendor agrees:** Common for the carve-out of vendor fault; sometimes for the reverse indemnity.

### 6. The "waived" $4,800 fee turns a 12-month deal into a 24-month lock - Severity: Medium - Priority: Should ask
**What it says** (OF Special Term 1): "If this Agreement terminates or expires for any reason, including non-renewal by Customer, before the end of the Commitment Period, the full Implementation Fee will become immediately due, and Customer authorizes Tallyfield to collect it under Section 5.2 of the Agreement."
**What it means for you:** The agreement says you have a 12-month term (OF) and can terminate for convenience on 30 days' notice (4.3), but the Order Form (which controls under 12.3 and Special Term 3) makes leaving before 2029-01-31 cost $4,800. "For any reason" even includes you terminating because Tallyfield materially breached (4.2), and Tallyfield terminating. The full fee is due no matter how close you are to the 24-month mark.
**Worst case:** Tallyfield botches payroll in month 6, you terminate for cause, and it debits $4,800 from your payroll account under 5.2.
**Ask for** (add to OF Special Term 1):
> The Implementation Fee will not become due if this Agreement is terminated by Customer under Section 4.2 or by Tallyfield for any reason other than Customer's uncured material breach. Any Implementation Fee that becomes due will be reduced by one twenty-fourth (1/24) for each full month of service completed after the Go-Live Date.

**Fallback:** At minimum, exclude termination for Tallyfield's breach.
**Likelihood vendor agrees:** Common for the breach carve-out; sometimes for the monthly proration.

### 7. No commitment to pay your employees on time - Severity: Medium - Priority: Should ask
**What it says:** The agreement has no service level, uptime, or support commitment (the scanner found zero SLA/support hits). The only performance promise is 9.1: "Tallyfield warrants that it will perform the Services in a professional and workmanlike manner consistent with generally accepted industry standards." 5.3 deals with late *funding by you*, but nothing addresses Tallyfield failing to deliver pay on the pay date when you funded on time.
**What it means for you:** Late wages can create employee claims and state wage penalties for you as the employer. Under this contract Tallyfield's exposure for a late payroll is the ~$250 cap.
**Ask for** (new Section 7.4):
> 7.4 Timely Payment. If Customer has approved a payroll run and provided cleared funds by the Funding Deadline, Tallyfield will deliver net pay to Workers by the scheduled pay date. If Tallyfield fails to do so, Tallyfield will reimburse Customer for any resulting late-payment penalties, bank fees, and wage claims, and these amounts are not subject to Section 11.1. Tallyfield will provide support for payroll-blocking issues with a response time of no more than four (4) business hours.

**Fallback:** The on-time commitment plus reimbursement of fees and penalties up to 12 months of Fees.
**Likelihood vendor agrees:** Sometimes.

## Conflicts between documents
- **Term and exit:** Agmt 4.3 says "Customer may terminate this Agreement for convenience upon thirty (30) days' written notice to Tallyfield," and the OF sets a 12-month Initial Term. OF Special Term 1 imposes a 24-month "Commitment Period," with the $4,800 fee due on any earlier termination or non-renewal. Not a strict conflict (you can still leave), but the Order Form controls under Agmt 12.3 and OF Special Term 3, so the fee applies. See issue 6.
- **"Waived" fee:** the OF fee table says "$4,800.00 (waived; see Special Term 1)," but Special Term 1 makes it a conditional deferral, not a waiver.
- Both precedence clauses (Agmt 12.3 and OF Special Term 3) say the Order Form controls; they are consistent.

## Documents referenced but not provided
1. **Documentation** - "Tallyfield's help center articles and product guides, as updated from time to time" (1.4). It is not formally incorporated, but it defines part of what the "Services" are (1.6) and how they must be provided (2.1), and Tallyfield can change it. Ask for a written list of the services you are buying (payroll, tax filing for Federal and Colorado, new-hire reporting, HR records) in the Order Form, or a dated copy of the relevant guides.
2. **Tallyfield's import template** (OF Special Term 2) - mentioned only; it controls whether the free data migration applies. Ask for it now so your current provider's export can match it.
(IRS Form 8655 in 2.2 is a standard IRS authorization form, not a Tallyfield document.)

## Low-priority notes
- **Go-Live Date is not defined.** The Initial Term and Commitment Period run from the "Go-Live Date," but the Order Form only states a "Target Go-Live Date." Ask to define it as the date of your first live payroll run, so all deadlines are clear.
- **"Active Employee" counts contractors and former workers** through December 31 of the year they were last paid (1.1). With the $250 minimum this only matters if you reach 18 Active Employees; after turnover you will pay for former workers until year-end.
- **Interest on payroll funds (5.4):** Tallyfield keeps the interest on your money in transit. Common in the industry. More important: ask for a sentence that funds in custodial accounts are held for the benefit of Customer and its Workers and are not Tallyfield's property, in case Tallyfield goes insolvent.
- **10-day tax-filing notice and 5-business-day agency-notice duty (3.4):** forward any agency letter immediately so Tallyfield can't argue late notice.
- **No insurance commitment** (the one "insurance" hit is unemployment insurance rates). Covered in issue 2's ask.
- **No force majeure clause** - neutral to slightly helpful for you.
- **Subcontractors (2.3):** Tallyfield remains responsible for them, which is good; there's no subprocessor list or notice. Ask for the list only if leverage remains.
- **Governing law Colorado, Denver courts (12.1)** - convenient for a Boulder company. Fine.

## What's fine or favorable
- Pricing is simple and modest; fees invoiced monthly in arrears (5.1).
- Renewal price increases capped at 7% with 90 days' notice, which arrives before your 60-day non-renewal deadline (5.5). Ask for 5% only if you have leverage to spare.
- 12-month renewals, 60-day notice, notice by email (plus a mailed copy) (4.1, 12.2).
- Customer termination for convenience on 30 days (4.3), subject to issue 6.
- Mutual termination for cause with a 30-day cure (4.2).
- No vendor right to suspend service, and no vendor termination for convenience.
- Data use limited to providing the Services, complying with law, and your directions (8.2); no AI training or aggregated-data rights.
- Annual SOC 1 Type II and SOC 2 Type II audits (8.1) - ask for the latest reports.
- Interest on late payment applies only to undisputed amounts, at 1%/month (5.6).
- Assignment is mutual with a merger exception (12.4). No arbitration, no jury waiver, no one-way attorneys' fees outside the indemnity, no publicity clause.
- Order Form arithmetic checks out; the $250 minimum is what you'll actually pay.

## Full checklist
| # | Item | Status | Where | Note |
|---|---|---|---|---|
| 1.1 | Initial term / start | Found | OF | 12 months from Go-Live (undefined; Low) |
| 1.2 | Auto-renewal | Found | Agmt 4.1 | 12-month renewals - fine |
| 1.3 | Notice window | Found | Agmt 4.1, 12.2 | 60 days, email + mailed copy - fine |
| 1.4 | Renewal reminder | Silent | - | Mildly hurts; calendar it |
| 1.5 | Renewal pricing | Found | Agmt 5.5 | 7% cap - fine |
| 1.6 | OF term overrides | Found | OF ST1 | 24-month Commitment Period (issue 6) |
| 2.1 | Renewal increase cap | Found | Agmt 5.5 | 7% of Fees, once per renewal - fine |
| 2.2 | Mid-term price changes | Found | Agmt 5.5 | Only at renewal - fine |
| 2.3 | Expiring discounts | Found | OF ST1 | "Waived" fee is conditional (issue 6) |
| 2.4 | Minimums | Found | OF | $250/month minimum; drives actual price |
| 2.5 | Overages / true-ups | Found | Agmt 1.1, 5.1 | Counts contractors and former workers (Low) |
| 2.6 | Usage credits | N/A | - | Not credit-based |
| 2.7 | Payment terms | Found | Agmt 5.1, 5.2 | Monthly in arrears by ACH - fine |
| 2.8 | Late fees / collections | Found | Agmt 5.6, 5.2 | 1%/mo fine; debit of disputed amounts (issue 3) |
| 2.9 | Non-cancellable | Found | OF ST1 | $4,800 on early exit for any reason (issue 6) |
| 2.10 | Other fees | Found | OF | Export $1,500, Year-End $1,200, off-cycle $25 (issue 4) |
| 2.11 | Total commitment | Found | OF | ~$6,000 over 24 months; ~$7,800 if you leave after 12 months ($3,000 fees + $4,800) |
| 3.1 | Customer termination for cause | Found | Agmt 4.2 | 30-day cure, but triggers $4,800 (issue 6) |
| 3.2 | Termination for convenience | Found | Agmt 4.3 | 30 days - favorable, subject to ST1 |
| 3.3 | Vendor termination rights | Found | Agmt 4.2 | Only for cause - fine |
| 3.4 | Insolvency | Silent | - | Low; see funds-in-transit note |
| 3.5 | Fee acceleration | Found | OF ST1 | Implementation Fee only (issue 6) |
| 3.6 | Transition assistance | Silent | Agmt 4.4 | Hurts: access ends immediately (issue 4) |
| 4.1 | Suspension triggers | Silent | - | Scanner zero hits; only payroll delay for missing funds (5.3) - favorable |
| 4.2 | Fees during suspension | N/A | - | No suspension right |
| 5.1 | Vendor cap amount | Found | Agmt 11.1 | 1 month of fees, ~$250 (issue 1) |
| 5.2 | Mutuality | Found | Agmt 11.3 | Exceptions favor Tallyfield (issue 1) |
| 5.3 | Super cap / exclusions | Silent | Agmt 11.3 | No data-breach super cap (issue 2) |
| 5.4 | Consequential waiver | Found | Agmt 11.2 | Excludes breach-response costs (issue 2) |
| 5.5 | Vendor IP indemnity | Found | Agmt 10.1 | U.S. patent/copyright/trademark; capped - Low |
| 5.6 | Customer indemnity | Found | Agmt 10.2 | Uncapped, covers Tallyfield's errors (issue 5) |
| 5.7 | Data-breach indemnity | Silent | - | Hurts (issue 2/5) |
| 5.8 | Insurance | Silent | - | Ask (issue 2) |
| 6.1 | Ownership | Silent | - | No ownership clause; 8.2 use limit helps. Low |
| 6.2 | Vendor license | Found | Agmt 8.2 | Limited to providing Services - favorable |
| 6.3 | Aggregated data | Silent | - | Helps: no aggregated-data right |
| 6.4 | AI training | Silent | Agmt 8.2 | Barred by 8.2's use limit - favorable |
| 6.5 | Security standard | Found | Agmt 8.1 | SOC 1/SOC 2 Type II - favorable |
| 6.6 | Breach notification | Found | Agmt 8.3 | 5 business days after "confirms" (issue 2) |
| 6.7 | Subprocessors | Found | Agmt 2.3 | Vendor remains responsible; no list - Low |
| 6.8 | DPA / privacy | Silent | - | No DPA; 8.1-8.4 cover security. Covered by issue 2 asks |
| 6.9 | Data export | Found | Agmt 4.4 | One export, $1,500, post-termination only (issue 4) |
| 6.10 | Retention / deletion | Found | Agmt 4.4, 6.2 | 30 days, no deletion duty (issue 4) |
| 6.11 | Confidentiality | Silent | - | Scanner zero hits; hurts (issue 2) |
| 7.1 | Uptime SLA | Silent | - | Scanner zero hits (issue 7) |
| 7.2 | SLA credits | Silent | - | N/A without SLA (issue 7) |
| 7.3 | Support | Silent | - | Issue 7 |
| 7.4 | Warranties | Found | Agmt 9.1 | Workmanlike - fine |
| 8.1 | Right to change terms | Silent | - | No unilateral-change clause - favorable |
| 8.2 | Docs by URL | Found | Agmt 1.4 | Documentation "as updated" defines Services |
| 8.3 | Order of precedence | Found | Agmt 12.3, OF ST3 | OF controls |
| 8.4 | Click-through | Silent | - | Low |
| 9.1 | Governing law / venue | Found | Agmt 12.1 | Colorado/Denver - fine for you |
| 9.2 | Arbitration / jury | Silent | - | Helps |
| 9.3 | Attorneys' fees | Found | Agmt 10.2 | Only via your indemnity (issue 5) |
| 9.4 | Shortened claim period | Found | Agmt 7.3 | 10-day notice for tax errors (issue 1) |
| 9.5 | Assignment | Found | Agmt 12.4 | Mutual - fine |
| 9.6 | Publicity | Silent | - | Low |
| 9.7 | Audit of your usage | Silent | - | N/A |
| 9.8 | Restrictions on you | Silent | - | None - fine |
| 9.9 | Force majeure | Silent | - | Scanner zero hits; neutral |
| 9.10 | Entire agreement | Found | Agmt 12.5 | Put any sales promises in the OF |


## Pushback email (ready to send)
Subject: Tallyfield Order Form TF-OF-118209 - requested changes before signature

Hi Priya,

Thanks for sending the paperwork. We're ready to move ahead for a February 1 go-live, and we'd like to resolve a few points first, since we'll be trusting Tallyfield with our employees' SSNs, bank details, and our tax filings. In priority order:

1. **Liability and the Tax Penalty Guarantee (Sections 7.3, 11):** please take the Tax Penalty Guarantee out of the liability cap, let the notice period run 30 days from when we receive the agency's penalty notice, and raise the general cap to 12 months of fees (or $50,000, whichever is greater).
2. **Security incidents (Sections 8.3, 8.4, 11.2):** if a breach is caused by Tallyfield, Tallyfield should cover legally required notices and credit monitoring for affected employees; notice to us within 72 hours; and a confidentiality commitment for our data.
3. **Bank debits (Section 5.2(c)):** automatic debits limited to approved payroll, taxes, and invoiced fees; anything else only after itemized written notice and 10 business days to dispute; no debits for anticipated amounts.
4. **Records at exit (Section 4.4):** self-serve downloads during the term, 90 days of read-only access and a free export after termination, and year-end forms for wages Tallyfield processed.
5. **Indemnity (Section 10.2):** no indemnity from us for claims caused by Tallyfield's errors or a Tallyfield security incident.

We'd also ask that the Implementation Fee not apply if we terminate for Tallyfield's breach and be prorated over the 24 months (Order Form Special Term 1); a commitment to deliver pay on the pay date when we fund on time; and a definition of "Go-Live Date" as our first live payroll run.

Proposed wording for each is attached. Happy to discuss on a call.

Best,
[Name]
Ostrander Labs LLC

## Before you sign, and after
- **Before signing:** ask for Tallyfield's latest SOC 1 Type II and SOC 2 Type II reports and confirm its cyber insurance; get the import template; confirm the Go-Live Date in writing.
- **Calendar (based on a 2027-02-01 go-live):** 2027-11-03 - deadline for Tallyfield's price-increase notice for the first renewal; 2027-12-02 - first non-renewal deadline (but leaving before 2029-01-31 costs $4,800); 2028-12-02 - non-renewal deadline at the end of the Commitment Period; send by email to legal@tallyfield.example plus a first-class mail copy, three weeks earlier to be safe.
- **If you leave:** request the records export the same week the agreement ends (30-day window), decide in advance whether you need the Year-End Close Package, and plan any switch for a December 31 cutover if the $4,800 fee no longer applies.
- **Every quarter and every year-end:** download and keep your own copies of payroll registers, Forms 941, W-2s, and W-3s. Don't rely on Tallyfield's system as your record of retention.
- **Any tax agency letter:** forward it to Tallyfield the same day (3.4 gives you 5 business days; 7.3 gives you 10 days after the filing's due date as written).
- Fund the Customer Account early; Tallyfield may delay or cancel a payroll if cleared funds aren't in by 5:00 p.m. Mountain Time two banking days before the pay date (1.5, 5.3).
