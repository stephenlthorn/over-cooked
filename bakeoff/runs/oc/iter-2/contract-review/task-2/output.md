# Contract review: Tallyfield Core Payroll + HR - Order Form TF-OF-118209

Reviewed: Tallyfield Payroll and HR Services Agreement (for Order Forms executed on or after October 1, 2026) and Order Form TF-OF-118209, both in input/agreement.md. Not provided: Tallyfield's Documentation (help center and product guides), its import template, and its security program and SOC reports. Not a substitute for a lawyer; where a call depends on law in your state, this says so.

## Bottom line
Do not sign as-is. The monthly price is modest ($250 a month at 12 employees), but the paper puts nearly all the risk of running your payroll and tax filings on you. Five things will actually hurt: (1) leaving for any reason in the first 24 months, even because Tallyfield botched your filings or Tallyfield itself chose not to renew, costs up to **$7,500** in fees, 2.5 times a year's service (Issues 1-2); (2) Tallyfield's total liability for anything is **one month's fees - about $250, and $0 in the first month** (Issue 3); (3) if Tallyfield leaks your employees' Social Security and bank numbers, **you pay for the notices and credit monitoring** and cannot recover them (Issue 4); (4) the "Tax Penalty Guarantee" pays only if you report an error **within 10 days of the filing's due date**, and then at most about $250 (Issue 5); and (5) you indemnify Tallyfield, without limit, for claims caused by Tallyfield's own payroll and tax errors, and it can take any amount it decides you owe straight from your bank account (Issues 6-7). Fix those before handing over 12 people's payroll.

## Key dates
All dates assume go-live on the Order Form's Target Go-Live Date of February 1, 2027; the contract does not define "Go-Live Date", so every date moves if go-live slips (Issue 9).

| Date | What happens | Source |
|------|--------------|--------|
| Every filing due date + 10 days | Deadline to tell Tallyfield in writing about a tax-filing error, or lose the Tax Penalty Guarantee (for example, a return due April 30 must be reported by May 10). Send all notices to Tallyfield by email to legal@tallyfield.example with a first-class mail copy | Agreement 7.3, 12.2 |
| Within 5 business days of receipt | Forward any tax-agency notice to Tallyfield | Agreement 3.4 |
| 2027-11-03 | Last day Tallyfield can give notice of a renewal price increase (max 7%) | Agreement 5.5 |
| 2027-12-02 (Thu) | Last day to give non-renewal notice for the first renewal. **Do not use it unless you accept the $4,800 charge** (Issue 1) | Agreement 4.1; Order Form Special Term 1 |
| 2028-01-31 | Initial Term ends | Order Form Initial Term |
| 2028-11-03 | Last day for notice of a price increase for the second renewal (from February 1, 2029) | Agreement 5.5 |
| 2028-12-01 (Fri) | Send non-renewal notice by this day if you want to leave at the end of the Commitment Period (deadline 2028-12-02 is a Saturday). Notice goes by email to legal@tallyfield.example plus a first-class mail copy to 1600 Larimer Street, Suite 2400, Denver, CO 80202 | Agreement 4.1, 12.2 |
| 2029-01-31 | Commitment Period and first Renewal Term end | Order Form Special Term 1 |
| End date + 30 days | Last day to request your one-time records export ($1,500); after this Tallyfield may delete everything | Agreement 4.4 |
| Any December 1 after the Commitment Period | Give 30 days' written convenience notice (email plus mail copy, as above) to leave on December 31 and avoid the $1,200 Year-End Close Package | Agreement 4.3, 4.4 |

## Money at stake
| Scenario | Cost | Arithmetic | Source |
|----------|------|------------|--------|
| Monthly fee at 12 employees | $250/month, $3,000/year | $45 + 12 x $12 = $189, below the $250 Minimum Monthly Fee | Order Form fee table |
| Exit any time before 2029-01-31, for any reason | up to $7,500 | Implementation $4,800 + Records Export $1,500 + Year-End Close $1,200 | Order Form Special Term 1; Agreement 4.4 |
| Exit after the Commitment Period, on a date other than December 31 | $2,700 | $1,500 + $1,200 | Agreement 4.4 |
| Tallyfield's liability cap, February 2027 | $0 | fees paid in the preceding one month; first monthly invoice is in arrears | Agreement 11.1, 5.1 |
| Tallyfield's liability cap, month 12 (January 2028) and last month of the Commitment Period (January 2029) | about $250 ($267.50 if the minimum rises 7% at renewal) | one month's fee: $250, or $250 x 1.07 | Agreement 11.1, 5.5 |
| Tax penalty caused by Tallyfield (illustrative $1,000 penalty) | you absorb $750 or more | reimbursement capped at about $250, and $0 if not reported within 10 days of the due date | Agreement 7.3, 11 |
| Renewal price at the maximum increase | $3,210/year | $250 x 1.07 = $267.50 x 12 | Agreement 5.5 |
| Billing count with 3 contractors and 5 departed staff | $285/month (+$420/year) | 12 + 3 + 5 = 20 counted; $45 + 20 x $12 = $285, vs $250 | Agreement 1.1 |
| Your liability to Tallyfield under your indemnity | unlimited | carved out of the cap | Agreement 10.2, 11.3 |

## Must-fix (push back before signing)

### 1. $4,800 charge if the contract ends "for any reason" in the first 24 months
- **Where:** Order Form Special Term 1 (controls over the Agreement under 12.3 and Special Term 3), with Agreement 4.1, 4.2, 4.3 and 5.2
- **What it says:** "If this Agreement terminates or expires for any reason, including non-renewal by Customer, before the end of the Commitment Period, the full Implementation Fee will become immediately due"
- **What it means for you:** the Agreement looks like a 12-month term with a 30-day exit (4.3), but this special term quietly turns it into a 24-month commitment. "For any reason" includes your leaving because Tallyfield breached the contract (4.2) and Tallyfield's own decision not to renew. The fee is taken by bank debit, with no invoice or dispute step. If go-live never happens and you terminate, Tallyfield could still claim it.
- **Worst case:** $4,800 (about 19 months of fees: $4,800 / $250 = 19.2) on top of the exit fees in Issue 2. Even refusing a 7% price rise ($250 x 12 x 7% = $210 a year) costs $4,800 to walk away, so in practice you cannot say no to the first increase.
- **Ask for:** no fee when you leave for Tallyfield's breach, when Tallyfield does not renew, or if go-live does not happen; otherwise a fee that shrinks each month.
> Add to the end of Order Form Special Term 1: "The Implementation Fee will not become due if this Agreement ends because Customer terminates under Section 4.2, Tallyfield gives notice of non-renewal, Tallyfield gives notice of a Fee increase under Section 5.5 and Customer then gives notice of non-renewal, Tallyfield terminates for any reason other than Customer's uncured material breach, or the Go-Live Date has not occurred by April 1, 2027. In all other cases, the amount due is reduced by $200 for each full month of service completed after the Go-Live Date." ($200 is $4,800 / 24 months; April 1, 2027 gives a month's slack over the March 1 go-live deadline suggested in Issue 10. Both are my suggested openings.)
- **Fallback:** keep the full fee for your convenience exits, but with the five exceptions.

### 2. Leaving costs $2,700 more, access ends on day one, and your records can be deleted after 30 days
- **Where:** Agreement 4.4, with 6.2, 4.5 and the Order Form fee table
- **What it says:** access to "historical payroll registers, pay statements, and tax forms stored in the Services, will end"; a "one-time export" only "upon payment of the Records Export Fee"; "Tallyfield has no obligation to retain Customer Data after that thirty (30) day period"; on any end date other than December 31, no W-2s, 1099-NECs, Form 940 or fourth-quarter 941 "unless Customer purchases the Year-End Close Package".
- **What it means for you:** under 6.2 you, not Tallyfield, must keep payroll records for the periods the law requires, which run for years. Yet you lose access the day the contract ends and must pay $1,500 for a single export with no stated format, delivery date or scope ("historical records" may not include HR files). Because your anniversaries fall on January 31, every natural expiry is a non-December-31 end, so the $1,200 package always applies; it is also unclear whether a January 31 exit leaves Tallyfield owing the prior year's W-2s. Nothing obliges Tallyfield to help move your tax accounts to a new provider or to delete your data.
- **Worst case:** $2,700 at every exit (only a December 31 exit avoids the $1,200), plus late-filed year-end forms if you do not buy the package; records gone if the export is missed or incomplete.
- **Ask for:** free self-service export at any time and for 60 days after exit, year-end forms for every period Tallyfield ran payroll, and a transition and deletion duty.
> Replace Agreement Section 4.4 with: "Upon termination or expiration, Customer's access to the Services ends sixty (60) days after the effective date of termination or expiration." followed by: "During the term and for sixty (60) days after termination or expiration, however caused, Customer may export all Customer Data and all payroll registers, pay statements, tax forms and HR records in standard machine-readable and PDF formats at no charge. Tallyfield will prepare and file all quarterly and year-end returns and forms (including Forms W-2, W-3, 1099-NEC, 940 and 941) for every period in which it processed Customer's payroll, at no additional charge, and will cooperate with Customer's successor provider in transferring tax accounts and revoking its agency authorization. After the sixty-day period, Tallyfield will delete Customer Data and confirm deletion in writing on request, except for copies it must keep by law, which remain subject to Sections 8.1 to 8.3. This Section 4.4 controls over any Order Form."
> In the Order Form fee table, delete the rows "Records Export Fee" and "Year-End Close Package".
- **Fallback:** export fee waived when you exit for Tallyfield's breach, and year-end forms included for the last full calendar year of service.

### 3. Tallyfield's total liability is one month of fees: about $250, and $0 at the start
- **Where:** Agreement 11.1, 11.3 (with monthly billing in arrears under 5.1)
- **What it says:** "THE FEES PAID BY CUSTOMER TO TALLYFIELD IN THE ONE (1) MONTH IMMEDIATELY PRECEDING THE EVENT"
- **What it means for you:** for a provider that moves all your payroll money, deposits your taxes and holds every employee's Social Security and bank numbers, the most it can owe you for anything is about $250. Nothing is paid before your first invoice, so in February 2027 the cap is $0. Tallyfield's patent/copyright indemnity (10.1) is not carved out, so it sits under the same $250, and gross negligence is not carved out either. Your own obligations - fees and your indemnity - are uncapped (11.3). The words are mutual; the effect is not.
- **Worst case:** Tallyfield sends a payroll to the wrong accounts or misses a tax deposit: recovery about $250.
- **Ask for:** 12 months of fees with a floor, plus a higher cap for data and tax errors, and Tallyfield's indemnity outside the cap.
> Replace Agreement Section 11.1 with: "11.1 Cap. EXCEPT AS PROVIDED IN SECTION 11.3, EACH PARTY'S TOTAL LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE FEES PAID AND PAYABLE IN THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM AND (B) $50,000. TALLYFIELD'S LIABILITY FOR BREACH OF SECTIONS 8.1 TO 8.3 OR FOR ERRORS IN PAYROLL RUNS OR TAX FILINGS IS SUBJECT TO A SEPARATE CAP OF $250,000, IN ADDITION TO THE CAP IN THE PRECEDING SENTENCE."
> In Agreement Section 11.3, replace "OR A PARTY'S FRAUD OR WILLFUL MISCONDUCT" with "TALLYFIELD'S OBLIGATIONS UNDER SECTION 10.1, OR A PARTY'S FRAUD, GROSS NEGLIGENCE OR WILLFUL MISCONDUCT".
- The $50,000 floor and $250,000 data and tax cap are my suggested openings; they are sized to a payroll run and a breach affecting 12 people, not market statistics.
- **Fallback:** 12 months' fees paid and payable with a $25,000 floor, and the 10.1 carve-out.

### 4. You pay for Tallyfield's data breach or data loss, and may hear about it late
- **Where:** Agreement 8.3, 8.4, 11.2, with 10.2(a) and 1.3
- **What it says:** Customer is responsible, "at its own expense", for notices "and for any credit monitoring, identity protection, or other remediation"; 11.2 excludes "COSTS OF NOTIFICATION, CREDIT MONITORING, IDENTITY PROTECTION, OR OTHER REMEDIATION ARISING FROM A SECURITY INCIDENT"; notice within five business days "after Tallyfield confirms a Security Incident".
- **What it means for you:** Customer Data includes your workers' Social Security numbers, dates of birth and bank details. If Tallyfield or its subcontractor is hacked, you pay for notifying everyone and for credit monitoring, and 11.2 bars you from recovering it. 11.2 also excludes "LOSS OR CORRUPTION OF DATA", so if Tallyfield loses your employee files and payroll history (which it hosts under 6.1), the cost of rebuilding them is unrecoverable at any cap. If a worker then sues Tallyfield, your indemnity (Issue 6) can make you pay that too. The notice clock starts only when Tallyfield "confirms" an incident, with no limit on how long confirming takes, and you are the one with the legal notice duties. Colorado and other state breach-notice laws set their own deadlines; check them with counsel rather than relying on this contract.
- **Worst case:** all breach-response costs for 12 current workers plus former workers whose records stay in the system, with $0 recovered.
- **Ask for:** Tallyfield pays breach costs it causes, and notifies within 48 hours of becoming aware.
> Replace Agreement Section 8.4 with: "8.4 Incident Responsibilities. Customer will provide any notices to Workers, regulators, or other third parties required by law in connection with a Security Incident. To the extent a Security Incident results from a breach of this Agreement by Tallyfield or its subcontractors, Tallyfield will reimburse Customer's reasonable costs of those notices and of credit monitoring and identity protection for affected individuals for at least twelve (12) months."
> In Agreement Section 11.2, replace "OR FOR LOST PROFITS, LOSS OR CORRUPTION OF DATA, OR COSTS OF NOTIFICATION, CREDIT MONITORING, IDENTITY PROTECTION, OR OTHER REMEDIATION ARISING FROM A SECURITY INCIDENT" with "OR FOR LOST PROFITS", and add: "Costs of restoring or re-creating lost or corrupted Customer Data, and the costs described in Section 8.4, are direct damages."
> In Agreement Section 8.3, replace "within five (5) business days, after Tallyfield confirms a Security Incident" with "within forty-eight (48) hours, after Tallyfield becomes aware of a Security Incident or a reasonably suspected Security Incident", and add: "Tallyfield will provide the information Customer reasonably needs to meet its own notification obligations."
- **Fallback:** 72-hour notice, and breach costs recoverable up to the data cap in Issue 3.

### 5. The Tax Penalty Guarantee is nearly impossible to claim and capped at about $250
- **Where:** Agreement 7.3, with 11.1, 1.7, 5.2(c) and 4.5
- **What it says:** reimbursement only for a penalty assessed "solely as a result of an error by Tallyfield", "provided that Customer notifies Tallyfield in writing within ten (10) days after the due date of the Tax Filing at issue"; it is "subject to Section 11" and the "sole and exclusive remedy for any error in a Tax Filing".
- **What it means for you:** a penalty notice normally arrives after the filing's due date has passed, so you will rarely know of an error within 10 days. If you do, the payout is capped at one month's fees (Issue 3). "Solely" lets Tallyfield refuse if any of your data contributed. A return Tallyfield never filed may not be a "Tax Filing" at all (1.7 covers returns "prepared, filed, or deposited by Tallyfield"). Meanwhile 5.2(c) lets Tallyfield debit "tax penalties and interest assessed against Customer's tax accounts" from your bank, and 7.3 does not survive termination (4.5).
- **Worst case:** a $1,000 penalty caused by Tallyfield (illustrative): you recover at most $250, usually $0.
- **Ask for:** a real guarantee: notice from when you learn of the penalty, outside the cap, covering missed filings.
> Replace Agreement Section 7.3 with: "7.3 Tax Penalty Guarantee. If a tax agency assesses a penalty or interest against Customer to the extent caused by an error or omission by Tallyfield in preparing, filing, or depositing any return or deposit that Tallyfield is responsible for under this Agreement, Tallyfield will pay that penalty and interest (excluding any underlying tax owed) and will correct the error at no charge, provided that Customer notifies Tallyfield within sixty (60) days after Customer receives the agency's notice. Section 11.1 does not apply to this Section 7.3, which survives termination."
- **Fallback:** 30 days from the agency notice, and a separate cap of 12 months' fees for this guarantee.

### 6. Your indemnity covers Tallyfield's own payroll and tax errors, without limit
- **Where:** Agreement 10.2, with 11.3
- **What it says:** Customer indemnifies Tallyfield against "any third-party claim, including any claim by a Worker or a governmental authority ... arising out of or relating to (a) Customer Data; ... or (c) any payroll run, payment, or Tax Filing processed through the Services on Customer's behalf."
- **What it means for you:** (b), covering your own pay, classification and employment decisions, is normal. But (a) and (c) have no exception for Tallyfield's mistakes. If Tallyfield misses a deposit and the IRS or an employee pursues Tallyfield, you pay Tallyfield's defense and any award, uncapped (11.3).
- **Worst case:** open-ended; Tallyfield's liability for the same error is about $250.
- **Ask for:** an exception for claims caused by Tallyfield.
> Add to the end of Agreement Section 10.2: "Customer has no obligation under this Section 10.2 to the extent a claim arises from Tallyfield's breach of this Agreement, negligence, or willful misconduct, or from a Security Incident caused by Tallyfield or its subcontractors."
- **Fallback:** delete clause (c) and keep (a) and (b) with the same exception.

### 7. Tallyfield can debit your bank for anything it decides you owe
- **Where:** Agreement 5.2(c), with 4.5 (Section 5 survives), 5.6 and Order Form Special Term 1
- **What it says:** debits for "any other amounts that Tallyfield determines are owed by Customer under this Agreement or are reasonably necessary to cover Customer's obligations, including ... tax penalties and interest assessed against Customer's tax accounts, and amounts Tallyfield reasonably anticipates will become owed."
- **What it means for you:** debiting payroll, taxes and invoiced fees is how payroll services work. This goes further: Tallyfield can pull money it merely expects to be owed, or penalties it caused, with no notice, itemized invoice or dispute window, and the authority lasts until 90 days after everything is settled after termination. The $4,800 (Issue 1) and exit fees can simply be taken. 5.6 refers to "undisputed amounts" but there is no way to dispute.
- **Worst case:** a $7,500 exit charge or a disputed penalty taken from the account you use to fund payroll, days before a pay date.
- **Ask for:** debits limited to payroll, taxes and invoiced, undisputed fees, after notice.
> Replace clause (c) of Agreement Section 5.2 with: "(c) Fees and other amounts stated in an invoice delivered to Customer at least ten (10) days before the debit, other than amounts Customer disputes in good faith in writing before the debit date." Add at the end of Section 5.2: "Tallyfield will not debit any amount for tax penalties or interest that Tallyfield caused."
- **Fallback:** 5 business days' itemized notice before any debit other than payroll and taxes.

### 8. "Active Employee" bills contractors and departed staff until December 31
- **Where:** Agreement 1.1, 5.1; Order Form fee table
- **What it says:** counts anyone with a record "at any time during a calendar month, including employees, independent contractors, and former workers", with a former worker counting "through December 31 of the calendar year in which that worker's final payment was processed".
- **What it means for you:** someone who leaves in January is billed for 11 more months; a contractor paid once is billed all month; there is no proration. Today the $250 minimum hides this, because the per-person price only bites at 18 counted records ($45 + 18 x $12 = $261). As you grow or turn over staff, you pay for people who no longer work for you, under a count only Tallyfield sees. It is also unclear whether the two years of history Tallyfield imports under Special Term 2 creates billable "worker records" for people who left before you joined Tallyfield; if it does, the count jumps from day one.
- **Worst case:** 12 staff + 3 contractors + 5 departed = 20 records: $285 a month, $420 a year over the minimum; more as you grow.
- **Ask for:** bill only workers paid in the month.
> Replace the first sentence of Agreement Section 1.1 with: ""Active Employee" means each Worker who receives a payment processed through the Services during a calendar month." Delete the second sentence. Add to Section 5.1: "Each invoice will list the Active Employees billed. Records imported under Special Term 2 of the Order Form are not Active Employees."
- **Fallback:** former workers count only through the month after their final payment.

### 9. What the "Services" are can be changed by editing the help center
- **Where:** Agreement 1.4, 1.6, 2.1
- **What it says:** "Documentation" means "help center articles and product guides, as updated from time to time"; Services are those "described in the Order Form and the Documentation".
- **What it means for you:** the Order Form names a plan ("Tallyfield Core Payroll + HR") but describes nothing. Scope, cut-off times and procedures live in web pages Tallyfield can rewrite during your term, and the precedence clause (12.3) does not rank them, so you are locked in (Issue 1) to whatever they become.
- **Worst case:** a service you rely on (for example off-cycle corrections or new-hire reporting) is narrowed mid-term, and leaving costs $7,500.
- **Ask for:** no mid-term reduction.
> Add to Agreement Section 2.1: "Tallyfield will not change the Documentation in a way that materially reduces the Services during the then-current term. If the Documentation conflicts with this Agreement or an Order Form, this Agreement or the Order Form controls."
- **Fallback:** a right to terminate without the fees in Special Term 1 and Section 4.4 within 30 days after a materially adverse change.

### 10. "Go-Live Date" is undefined, and the $4,800 implementation has no scope
- **Where:** Order Form Target Go-Live Date, Initial Term, fee table, Special Terms 1 and 2
- **What it says:** "Initial Term: Twelve (12) months from the Go-Live Date"; only a "Target Go-Live Date" is given.
- **What it means for you:** every deadline in Key dates, the Commitment Period and possibly when fees start hang on an undefined event. There is no remedy if go-live slips, and no scope for the implementation you are "buying" with the 24-month commitment.
- **Worst case:** you calendar the wrong non-renewal date, or pay fees before you are live.
> Add to the Order Form: "Go-Live Date means the pay date of the first live payroll Tallyfield processes for Customer. No Fees accrue before the Go-Live Date. Tallyfield will complete implementation, including the data migration in Special Term 2, so that the Go-Live Date occurs by March 1, 2027." (The date is my suggested opening.)
- **Fallback:** define Go-Live Date and add the no-fees-before-go-live sentence only.

### 11. No confidentiality clause, and data protections lapse at termination
- **Where:** absent (searched: confiden, proprietary, non-disclos); Agreement 8.1-8.3 and 8.2 are not in the survival list (4.5)
- **What it means for you:** 8.2 limits how Tallyfield uses your data while the contract runs, but nothing forbids disclosure, and after termination Tallyfield may keep the data (no deletion duty) with no use limit or security duty at all.
- **Worst case:** 12 workers' Social Security and bank numbers sit with Tallyfield after you leave, with no duty to protect, not disclose, or tell you of a breach.
> Add to Agreement Section 8.2: "Tallyfield will keep Customer Data confidential and will not disclose it except to its subcontractors bound by written obligations at least as protective as Sections 8.1 to 8.3, or as required by law." Add "8.1, 8.2, 8.3" to the list in Section 4.5, followed by "(for as long as Tallyfield holds Customer Data)".
- **Fallback:** survival only, plus the deletion sentence in Issue 2.

## Should-fix

### 12. No commitment to pay workers on time, and no rule on who pays for correction runs
- **Where:** Agreement 9.1 (the only performance promise), 5.3; Order Form fee table (Off-Cycle Payroll Run $25); absent (searched: SLA, uptime, on time, availability)
- **What it means for you:** if a properly funded and approved payroll goes out late or wrong, there is no specific duty to fix it, and the contract does not say who pays the $25 Off-Cycle Payroll Run fee for a run needed to correct Tallyfield's error. 7.3 also makes the guarantee the sole remedy for tax-filing errors, which takes the 9.1 warranty off the table for those.
> Add to Agreement Section 9.1: "If Customer approves and funds a payroll run by the Funding Deadline, Tallyfield will deliver net pay to Workers on the scheduled pay date. Tallyfield will correct any error it causes in a payroll run or Tax Filing promptly and at no charge, including any off-cycle run needed."
- **Fallback:** the no-charge correction sentence only.

### 13. Tax filing covers only Federal and Colorado
- **Where:** Order Form Tax Jurisdictions ("Federal; Colorado"), Agreement 7.1
- **What it means for you:** if any of the 12 lives or works outside Colorado, or a local tax applies, Tallyfield has no duty to file it and the guarantee does not apply. Confirm where everyone works before signing.
> Replace the Order Form Tax Jurisdictions line with: "Tax Jurisdictions: Federal; Colorado; and every other state or locality in which any Worker lives or works, as notified by Customer, with no additional fee for jurisdictions added during the term."
- **Fallback:** list every current jurisdiction now and agree a fixed price for additions.

## Nice-to-have

### 14. Price increases up to 7% a year
- **Where:** Agreement 5.5. Increases come only at renewal and notice arrives 90 days before it, ahead of your non-renewal deadline, which is good drafting. 7% is on the high side and applies to the export and year-end fees too; the lock-in that stops you refusing it is fixed in Issue 1.
> In Agreement Section 5.5, replace "seven percent (7%)" with "three percent (3%)".
- **Fallback:** 5%.

### 15. No subprocessor list or notice
- **Where:** Agreement 2.3 ("Tallyfield may use subcontractors and subprocessors"). Tallyfield stays responsible, which helps.
> Add to Agreement Section 2.3: "Tallyfield will make a current list of subprocessors that access Customer Data available on request, give Customer at least thirty (30) days' notice of any new one, and store Customer Data only in the United States."
- **Fallback:** list on request only.

### 16. No insurance commitment
- **Where:** absent (searched: insurance, cyber, crime, errors and omissions). Tallyfield holds payroll money and identity data.
> Add to the Agreement: "Tallyfield will maintain cyber liability, errors and omissions, and crime insurance of at least $1,000,000 each during the term and provide certificates on request." (The amount is my suggested opening.)
- **Fallback:** a certificate of whatever cover Tallyfield holds.

### 17. Notices and SOC report access
- **Where:** Agreement 12.2 (notices to you go to "the email address of Customer's primary contact", currently accounts@ostranderlabs.example); 8.1 (annual SOC 1 Type II and SOC 2 Type II audits, but no right to see them). Set the primary contact to an address you watch.
> Add to Agreement Section 8.1: "Tallyfield will provide its most recent SOC 1 Type II and SOC 2 Type II reports to Customer on request."
- **Fallback:** a summary letter from the auditor.

## Fine to accept
- **Auto-renewal** (Agreement 4.1): 12-month renewals with a 60-day window are reasonable, and 4.3 lets you leave on 30 days' notice at any time (the problem is the cost of leaving, Issues 1-2).
- **Termination rights** (Agreement 4.2, 4.3): mutual for-cause termination with a 30-day cure, and a convenience exit only you have.
- **Minimum Monthly Fee, monthly billing in arrears, 1% interest on undisputed amounts** (Order Form fee table; Agreement 5.1, 5.6): market.
- **Interest on funds in transit** (Agreement 5.4): a common way payroll providers are paid; the funds sit at FDIC-insured banks and the amount at stake for 12 employees is small.
- **Insufficient funds** (Agreement 5.3): delaying an unfunded payroll is reasonable, provided Tallyfield cannot drain the payroll account with anticipatory debits first (Issue 7).
- **Your responsibility for accurate inputs and employment decisions** (Agreement 3.1-3.3) and the matching indemnity for your own employment practices (10.2(b)): standard.
- **Limited tax agency and Form 8655** (Agreement 2.2): needed for the service.
- **Data use limit** (Agreement 8.2): use "only to provide the Services, to comply with law, and as otherwise directed by Customer" is the benchmark position; no AI training or resale rights.
- **Security program with annual SOC 1 Type II and SOC 2 Type II audits** (Agreement 8.1): good.
- **Warranty** (Agreement 9.1, 9.2): an express professional-performance warranty with implied warranties disclaimed is standard; note that for tax-filing errors 7.3 replaces it (Issue 5).
- **IP indemnity limited to the United States** (Agreement 10.1): market in scope; only its cap is a problem (Issue 3).
- **Mutual waiver of lost profits and indirect damages** (Agreement 11.2): standard, once the data-loss and breach-cost words are removed (Issue 4).
- **No suspension right; Colorado law and Denver courts; mutual assignment with a merger exception** (Agreement 12.1, 12.4): fine, and Denver is near you.
- **Free migration of two years of history** (Order Form Special Term 2): helpful; get the import template before signing.

## Not reviewed
- **Documentation** (help center and product guides): defines what the Services are (Issue 9). Ask for the current pages covering payroll, tax filing, year-end and cut-off times.
- **Tallyfield's import template** (Order Form Special Term 2): free migration depends on your data fitting it.
- **Written information security program and SOC 1 / SOC 2 reports** (Agreement 8.1): referred to, not attached.
- **Agency forms including IRS Form 8655** (Agreement 2.2): you agree to sign whatever is "reasonably required".
- **Ambiguities:** whether the $250 minimum is a floor on the total monthly bill (read here as yes); whether fees start before go-live; whether a January 31 exit leaves Tallyfield owing the prior year's W-2s and Q4 941; whether expiry exactly on January 31, 2029 counts as "before the end of the Commitment Period". Record-retention periods for payroll and tax records are set by federal and Colorado law; confirm them with your accountant.

## Negotiation plan
1. **Insist on these five:** the Special Term 1 exceptions (Issue 1), free export plus year-end forms on exit (Issue 2), a real liability cap with a data and tax super-cap (Issue 3), Tallyfield paying for breaches it causes (Issue 4), and a usable Tax Penalty Guarantee (Issue 5). For a payroll provider these are the whole value of outsourcing.
2. **Then press for:** the indemnity exception (Issue 6), limits on bank debits (Issue 7), the Active Employee fix (Issue 8) the Documentation freeze (Issue 9), a defined Go-Live Date (Issue 10) and confidentiality that survives (Issue 11). Frame Issues 6 and 7 as each side paying for its own mistakes.
3. **Trade away if needed:** the shrinking-fee sentence in Issue 1 (keep the four exceptions), the super-cap amount in Issue 3 (keep 12 months and the carve-outs), and all nice-to-haves (Issues 14-17).
4. Confirm the tax jurisdictions (Issue 13) before you sign; it is a fact to check, not a concession.

Paste-ready note to Tallyfield:
> Priya - we are ready to move forward subject to these changes: (1) the implementation fee in Special Term 1 is not charged if we leave for your breach, if you do not renew, or if go-live does not happen; (2) free data export during the term and for 60 days after, year-end forms for every period you ran our payroll, and help transferring to a successor; (3) liability cap of 12 months' fees with a floor, and a higher cap for data and tax errors; (4) you cover breach-notification and credit-monitoring costs for incidents you cause, with 48-hour notice; (5) the Tax Penalty Guarantee runs from when we receive the agency notice and sits outside the cap; (6) our indemnity excludes claims caused by your errors; (7) bank debits limited to payroll, taxes and invoiced, undisputed fees; (8) Active Employees billed only for workers paid that month; (9) no mid-term reduction of the Services through Documentation changes; (10) a defined Go-Live Date with no fees before it. Proposed contract language for each point follows.

## Coverage map
| Area | Where in the contract | Verdict |
|------|----------------------|---------|
| Renewal | Agreement 4.1, 12.2 | fine (Issues 1, 10 for anchor) |
| Price | Agreement 5.5 | Issues 1, 14 |
| Billable units | Agreement 1.1, 5.1 | Issue 8 |
| Commitments | Order Form Special Term 1, Minimum Monthly Fee | Issue 1; minimum fine |
| Payment | Agreement 5.1, 5.2, 5.3, 5.6 | Issue 7; rest fine |
| Acceleration / exit costs | Order Form Special Term 1; Agreement 4.4 | Issues 1, 2 |
| Professional services | Order Form fee table (Implementation Fee), Special Term 2 | Issue 10 |
| Cap | Agreement 11.1 | Issue 3 |
| Carve-outs | Agreement 11.3 | Issue 3 |
| Consequential | Agreement 11.2 | Issue 4 (data loss and breach costs); otherwise fine |
| Indemnities | Agreement 10.1, 10.2, 10.3 | Issue 6; 10.1 fine except cap |
| Warranty/SLA | Agreement 9.1, 9.2, 7.3; no SLA (searched: SLA, uptime, availability) | Issues 5, 12 |
| Insurance | absent (searched: insurance, cyber, crime, errors and omissions) | Issue 16 |
| Data use | Agreement 8.2 | fine |
| AI | absent (searched: AI, artificial, machine learning, model, train) | fine; 8.2 limits use |
| Security | Agreement 8.1 | fine; Issue 17 |
| Breach notice | Agreement 8.3, 8.4 | Issue 4 |
| Subprocessors | Agreement 2.3 | Issue 15 |
| Exit | Agreement 4.4, 6.2 | Issue 2 |
| DPA | absent (searched: DPA, data processing, personal data, privacy); Sections 8.1-8.4 serve instead | Issues 4, 11 |
| Confidentiality | absent (searched: confiden, proprietary, non-disclos) | Issue 11 |
| Precedence | Agreement 12.3; Order Form Special Term 3 | Order Form wins: Special Term 1 overrides 4.1/4.3 exits (Issue 1); fee table sets exit prices (Issue 2) |
| Incorporated docs | Agreement 1.4, 2.2; Order Form Special Term 2 | Issue 9; Not reviewed |
| Changes | no amendment-by-posting clause (searched: modify, amend, update, from time to time); Documentation only | Issue 9 |
| Definitions | Agreement 1.1, 1.3, 1.4, 1.7; "Go-Live Date" and "Fees" undefined | Issues 5, 8, 9, 10 |
| Termination | Agreement 4.2, 4.3 | fine; cost in Issues 1, 2 |
| Suspension | absent (searched: suspend); Agreement 5.3 | fine |
| Survival | Agreement 4.5 | Issues 5, 11 |
| Assignment | Agreement 12.4 | fine |
| Disputes | Agreement 12.1 | fine |
| Covenants | absent (searched: solicit, publicity, exclusive, disparag) | fine |
| Audit | absent (searched: audit of Customer); count visibility in Issue 8 | fine |
| Ownership | absent (searched: own, ownership, license, intellectual property); 8.2 limits use | nice-to-have, covered by Issue 11 |
