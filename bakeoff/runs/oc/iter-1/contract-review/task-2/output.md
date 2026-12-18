# Contract review: Tallyfield Core Payroll + HR (Services Agreement + Order Form TF-OF-118209) - December 18, 2026

## 1. Bottom line
**Verdict:** Sign after the must-fix changes. The monthly price is small; the risk is that Tallyfield touches your bank account, your tax filings and 12 people's Social Security numbers, and the contract leaves almost all of that risk with you.

**Biggest money risks, in dollars:** Tallyfield's total liability to you is the fees paid in the prior month, about $250, and that cap also limits its Tax Penalty Guarantee. You, in contrast, indemnify Tallyfield without any cap for claims about any payroll run or tax filing, even ones Tallyfield got wrong. The "12-month" deal is really 24 months: leaving before January 31, 2029 for any reason costs a $4,800 implementation fee, and leaving on any date other than December 31 costs $1,500 for your records plus $1,200 for year-end forms, so a clean exit can cost $7,500.

**Must-fix before signing (in order):**
1. Liability cap of one month's fees, about $250, covering tax errors and data breaches (Sec. 11.1, 11.3).
2. Your uncapped indemnity for Tallyfield's own payroll and tax errors and data breaches (Sec. 10.2).
3. Tax Penalty Guarantee that is capped at ~$250 and needs notice within 10 days after the filing due date (Sec. 7.3).
4. Open-ended right to debit your bank account for anything Tallyfield "anticipates" (Sec. 5.2(c)).
5. You pay all breach notification and credit monitoring costs, even for Tallyfield's breach (Sec. 8.4, 11.2).
6. $4,800 clawback on any exit before month 24, even for Tallyfield's breach (Order Form Special Term 1).
7. Records locked behind a $1,500 export fee, and year-end forms behind $1,200 (Sec. 4.4).

**Deadline to diarise:** December 2, 2027 is the first non-renewal deadline (Sec. 4.1, 60 days before January 31, 2028), but do not use it: non-renewing then triggers the $4,800 fee. The practical date is **December 2, 2028** (non-renewal effective January 31, 2029, the end of the Commitment Period). Both assume go-live on February 1, 2027.

## 2. Must-fix and should-fix issues (ranked)
| # | Priority | Issue | Where (doc, Sec.) | What it says (quote or plain paraphrase) | What it costs you |
|---|---|---|---|---|---|
| 1 | Must-fix | Liability cap of one month's fees | Agreement 11.1, 11.3 | Cap is "THE FEES PAID BY CUSTOMER TO TALLYFIELD IN THE ONE (1) MONTH IMMEDIATELY PRECEDING THE EVENT"; carve-outs protect only Tallyfield (your payments, your indemnity) | Tallyfield owes you at most ~$250 for a missed tax deposit, a late payroll or a data breach; $0 in February 2027 |
| 2 | Must-fix | Uncapped customer indemnity covering Tallyfield's errors | Agreement 10.2, 11.3 | You defend Tallyfield against claims "by a Worker or a governmental authority" relating to "Customer Data" or "any payroll run, payment, or Tax Filing processed through the Services"; no exception for Tallyfield's fault | If Tallyfield mis-files and an agency or employee pursues Tallyfield, or Tallyfield is breached and employees sue it, you pay its defence and losses with no limit |
| 3 | Must-fix | Tax Penalty Guarantee is close to empty | Agreement 7.3, 11.1 | Reimburses penalty and interest only if solely Tallyfield's error and you give written notice "within ten (10) days after the due date of the Tax Filing"; subject to the cap; it is your only remedy for any filing error | Penalty notices usually arrive well after the due date, so the window will often have closed; any payout is capped at ~$250 |
| 4 | Must-fix | Unlimited debit authority | Agreement 5.2(c) | Tallyfield may debit "any other amounts that Tallyfield determines are owed", including penalties and amounts it "reasonably anticipates will become owed"; lasts until 90 days after final payment | Money can leave your operating account with no invoice, notice or dispute step, including penalties caused by Tallyfield |
| 5 | Must-fix | You pay for Tallyfield's data breach | Agreement 8.4, 11.2, 8.3 | You are responsible "at its own expense" for legally required notices and credit monitoring; 11.2 excludes those costs from Tallyfield's liability; notice to you within 5 business days after Tallyfield "confirms" | A breach of 12 employees' SSNs and bank details at Tallyfield is your cost to fix |
| 6 | Must-fix | $4,800 exit fee for 24 months, for any reason | Order Form Special Term 1; Agreement 4.1, 4.2, 4.3 | Fee becomes immediately due if the Agreement ends before month 24 "for any reason, including non-renewal by Customer"; collected by debit | Turns a 12-month term with a 30-day convenience exit into a 24-month lock; applies even if you terminate for Tallyfield's breach |
| 7 | Must-fix | Records and year-end forms held for fees | Agreement 4.4, 6.2; Order Form fees | Access to registers, pay statements and tax forms ends at termination; export only on request within 30 days for $1,500; no year-end forms (W-2, 941, 940) unless you buy the $1,200 package if the end date is not December 31 | Leaving costs $2,700 on top of anything else; miss the 30 days and you lose payroll records you are responsible for keeping (6.2) |
| 8 | Should-fix | No commitment to pay on time or file on time | Agreement 9.1, 2.1; absent SLA | Only a "professional and workmanlike" warranty; no on-time payroll or deposit promise; no remedy beyond the cap | A late payroll caused by Tallyfield leaves you with employee and wage-law exposure and no remedy |
| 9 | Should-fix | Funds held without protection if Tallyfield fails to pay them out | Agreement 5.3, 5.4 | Funds sit in custodial accounts; nothing says they are held in trust for you or what happens if Tallyfield does not disburse them | If funds you sent are not paid to employees or the IRS, "Customer remains responsible" and Tallyfield's liability is capped at ~$250 |
| 10 | Should-fix | Services defined by changeable help articles | Agreement 1.4, 1.6, 2.1 | Services are as described in the Documentation, "as updated from time to time" | Tallyfield can narrow what it delivers mid-term |
| 11 | Should-fix | Term start date is only a target | Order Form Target Go-Live Date, Initial Term | Initial Term and Commitment Period run from a "Target" date; fee start not stated | If go-live slips, every deadline moves; fees could be argued to start on signing |
| 12 | Should-fix | Security duties end at termination | Agreement 4.5 | Survival list includes 8.4 (your costs) but not 8.1-8.3 (Tallyfield's security, use limits, breach notice) | Tallyfield still holds SSNs for at least 30 days after exit with no surviving security promise |
| 13 | Nice-to-have | Former workers and contractors billed | Agreement 1.1, 5.1 | Contractors and former workers count as Active Employees through December 31 of the year they leave | Little effect now (the $250 minimum absorbs up to 17 records); each record beyond 17 costs $12/month |
| 14 | Nice-to-have | No duty to forward agency notices | Agreement 3.4, 2.2 | You must forward agency notices within 5 business days; Tallyfield, as your filing agent, has no matching duty | You may learn of a problem late |

## 3. Key numbers
| Item | Value | Source (doc, Sec.) | Arithmetic |
|---|---|---|---|
| Annual fees | $3,000 (minimum applies) | Order Form Fees; Agreement 5.1 | $45 + 12 x $12 = $189/month, below the $250 minimum, so $250 x 12 = $3,000. Off-cycle runs $25 each extra |
| Initial term and committed spend | Feb 1, 2027 - Jan 31, 2028 (if go-live is on target); effectively 24 months to Jan 31, 2029 | Order Form Initial Term, Special Term 1 | 24 months x $250 = $6,000 in fees, plus $4,800 if you leave earlier |
| Renewal term, notice window, cancel-by date | 12 months; 60 days; Dec 2, 2027 (first), Dec 2, 2028 (first without the $4,800) | Agreement 4.1, 12.2 | Jan 31, 2028 minus 60 days = Dec 2, 2027; Jan 31, 2029 minus 60 days = Dec 2, 2028. Notice by email to legal@tallyfield.example plus a mailed copy |
| Maximum renewal price increase | 7% per renewal, 90 days' notice | Agreement 5.5 | $250 x 1.07 = $267.50/month in year 2; notice due by about Nov 3, 2027 (90 days before Feb 1, 2028), before your Dec 2 deadline |
| Overage / true-up / minimum exposure | $250/month floor; $12 per record above 17 | Order Form Fees; Agreement 1.1 | 17 records: $45 + $204 = $249. 18 records: $261 |
| Vendor's liability cap to you, in dollars | ~$0 in month 1; ~$250 in month 12 | Agreement 11.1, 5.1 | Fees are billed monthly in arrears, so nothing is paid before about March 2027: month 1 cap $0. Month 12 (Jan 2028): December's $250 invoice paid in the prior month, cap $250 |
| Your liability exposure to the vendor | Unlimited for fees, debits and the 10.2 indemnity | Agreement 11.3 | No ceiling |
| Worst-case total you could owe | Exit at month 12: $10,500; plus uncapped indemnity and unreimbursed penalties | Agreement 4.4; Order Form Special Term 1 | Fees $3,000 + implementation $4,800 + export $1,500 + year-end $1,200 = $10,500. Exit at month 24 without the $4,800: $6,000 + $2,700 = $8,700 |

## 4. The five areas you asked about
### Auto-renewal
Agreement 4.1 renews for 12-month terms unless either party gives notice 60 days before the term ends. The order form sets a 12-month Initial Term. Renewal itself is not the trap, because 4.3 lets you terminate for convenience on 30 days' notice. The trap is Special Term 1: non-renewal or termination before January 31, 2029 costs $4,800. Verdict: the 60-day window is acceptable given the 30-day convenience exit; fix Special Term 1 (issue 6).

### Price increases
Agreement 5.5 caps renewal increases at 7% of the prior term's Fees, only at renewal, with 90 days' notice, which arrives before your non-renewal deadline. That is a real ceiling. The order-form fees ($1,500 export, $1,200 year-end, $25 off-cycle) are not otherwise fixed. Verdict: fine to accept; a lower cap is a trade item only.

### Liability
Symmetry check:
| | Tallyfield | You (Ostrander Labs) |
|---|---|---|
| Cap (11.1) | Fees paid in prior month (~$250) | Same, but see carve-outs |
| Uncapped (11.3) | Fraud, willful misconduct | Fraud, willful misconduct; all payment obligations; your 10.2 indemnity |
| Indemnity given | 10.1: US IP claims only, inside the cap | 10.2: worker, agency and third-party claims about data, employment practices, and any payroll or tax filing, uncapped |
| Excluded damages (11.2) | Breach notification and credit monitoring excluded, which helps only Tallyfield as data holder | Same words |

The structure is one-sided. Tallyfield's biggest risks to you (tax errors, a missed payroll, a breach of SSNs) are capped at about a month's fees, while your obligations to Tallyfield are unlimited. Gross negligence is not carved out. Verdict: must-fix (issues 1, 2, 3, 5).

### Data
Good: a written security program and annual SOC 1 Type II and SOC 2 Type II audits (8.1); use only to provide the Services (8.2); no AI-training or aggregation rights. Weak: breach notice is within 5 business days after Tallyfield "confirms" an incident (8.3), you bear all breach response costs (8.4, 11.2), the 10.2(a) indemnity makes you defend Tallyfield against claims about Customer Data even if Tallyfield caused the breach, records access ends at termination with a $1,500 export fee (4.4), and the security duties do not survive (4.5). Subcontractors are allowed with Tallyfield remaining responsible (2.3), but there is no list. Verdict: must-fix on 8.4/11.2 and 4.4; should-fix on 8.3 and survival.

### Termination
Agreement 4.2 gives both sides a 30-day cure termination right; 4.3 gives you termination for convenience on 30 days' notice; Tallyfield has no convenience exit and there is no suspension clause. That is better than usual. The order form undoes it: Special Term 1 charges $4,800 on any exit before month 24, including your termination for Tallyfield's breach, and 4.4 adds $1,500 for records and $1,200 for year-end forms unless the end date is December 31. Because the Initial Term ends January 31, a normal expiry never lands on December 31. Verdict: must-fix (issues 6, 7).

## 5. Other issues found
- **Payroll funding (1.5, 3.2, 5.3).** Funds must clear by 5:00 p.m. Mountain Time two banking days before payday, and you must approve before that. If funds are late, Tallyfield may cancel the run and you still owe your employees. Standard for payroll, but set an internal approval deadline at least three banking days out.
- **Funds in transit (5.4).** Tallyfield keeps interest on your funds; trivial at your size. The real gap is issue 9.
- **Tax jurisdictions (7.1, 7.2; Order Form).** Federal and Colorado only. A remote hire in another state is not covered until you add that jurisdiction, and the order form gives no price for doing so. Ask before hiring out of state.
- **Year-end timing (4.4).** If you leave on January 31, it is unclear whether Tallyfield files the prior year's W-2s and Q4 941 (due around then) or treats them as "that calendar year". Issue 7's fix covers this.
- **Migration (Order Form Special Term 2).** Free import of two years of history in Tallyfield's template. Good; confirm imported former employees do not count as Active Employees.
- **No confidentiality clause.** Customer Data is protected by 8.2, but your other business information (pricing, plans) is not. Minor.
- **No insurance requirement.** For a vendor holding payroll funds and SSNs, cyber and errors-and-omissions cover is worth asking about as a trade item.
- **Notices (12.2).** Tallyfield notifies you by email to accounts@ostranderlabs.example. Make sure that mailbox is watched; the 7% price notice and breach notices go there.

## 6. Missing protections
- On-time payroll and tax deposit commitment, with Tallyfield paying resulting penalties and late-wage costs when it is at fault.
- Trust or segregation language for payroll funds, and Tallyfield liability for funds it receives but fails to disburse.
- Liability carve-out (or a higher super-cap) for Tallyfield's data breach, tax errors and gross negligence.
- Breach notice within 72 hours and cooperation in the response.
- Free records export at exit, in a standard format, and continued access to pay stubs and W-2s for employees for a transition period.
- Transition help: final quarter returns and year-end forms filed for the period Tallyfield ran payroll.
- Notice and dispute step before any non-payroll debit.
- Subprocessor list and notice of changes.

## 7. Push-back language
**1. Liability cap (Sec. 11.1, 11.3)**
Preferred: "Replace Section 11.1: Except as provided in Section 11.3, each party's total liability arising out of or relating to this Agreement will not exceed the greater of (a) the Fees paid or payable by Customer in the twelve (12) months preceding the event giving rise to the claim and (b) $50,000. Add to Section 11.3: Sections 11.1 and 11.2 do not apply to a party's gross negligence, and Tallyfield's liability for a Security Incident caused by its breach of Section 8 or for errors by Tallyfield in a Tax Filing or payroll run will not exceed $250,000."
Fallback: "Each party's total liability will not exceed the greater of (a) twelve (12) months' Fees paid or payable and (b) $25,000, and Tallyfield's liability for a Security Incident caused by its breach of Section 8 or for its errors in a Tax Filing will not exceed $100,000."
Why they may accept: payroll vendors routinely carry insurance for exactly these risks; a one-month cap is far outside market.

**2. Customer indemnity (Sec. 10.2)**
Preferred: "Add at the end of Section 10.2: Customer has no obligation under this Section 10.2 for any claim to the extent it arises from Tallyfield's breach of this Agreement, negligence, or wilful misconduct, including any error by Tallyfield in calculating, paying, depositing or filing amounts based on information Customer submitted accurately, or any Security Incident. Add a new Section 10.4: Tallyfield will defend Customer against any third-party claim, including any claim by a Worker or a governmental authority, to the extent arising from Tallyfield's breach of Section 8 or its errors in processing a payroll run or Tax Filing, and will pay resulting damages, penalties and reasonable attorneys' fees."
Fallback: "Add at the end of Section 10.2: Customer has no obligation under this Section 10.2 for any claim to the extent caused by Tallyfield's breach of this Agreement or negligence, and Customer's obligations under this Section 10.2 are subject to the cap in Section 11.1."
Why they may accept: indemnifying a vendor for the vendor's own mistakes is hard to defend in writing.

**3. Tax Penalty Guarantee (Sec. 7.3)**
Preferred: "Replace Section 7.3: If a tax agency assesses a penalty or interest against Customer to the extent resulting from an error or delay by Tallyfield in preparing, filing, or depositing a Tax Filing, Tallyfield will pay that penalty and interest (excluding underlying tax that Customer would have owed anyway), provided that Customer notifies Tallyfield in writing within thirty (30) days after Customer receives the agency's notice. Tallyfield's obligations under this Section 7.3 are not subject to Section 11.1. Tallyfield will not debit any such penalty or interest under Section 5.2."
Fallback: "Replace "solely as a result of" with "to the extent resulting from", replace "within ten (10) days after the due date of the Tax Filing at issue" with "within thirty (30) days after Customer receives notice of the penalty", and replace "are subject to Section 11" with "are subject to a separate limit of $25,000"."
Why they may accept: this is their marketing promise; the edits make it work as advertised.

**4. Debit authority (Sec. 5.2(c))**
Preferred: "Replace Section 5.2(c): (c) Fees and other amounts stated on an invoice delivered to Customer at least ten (10) days before the debit, other than amounts Customer disputes in good faith in writing, and returned or reversed payroll transactions. Tallyfield will not debit amounts it anticipates will become owed, or tax penalties or interest, without Customer's prior written approval of each debit."
Fallback: "Add to Section 5.2: Before any debit under clause (c), Tallyfield will give Customer five (5) business days' written notice stating the amount and basis, and will not debit amounts Customer disputes in writing during that period."
Why they may accept: they keep automatic collection of payroll and fees, which is what matters to them.

**5. Breach costs and notice (Sec. 8.3, 8.4, 11.2)**
Preferred: "Add to Section 8.4: If a Security Incident results from Tallyfield's breach of Section 8.1 or 8.2, or from the acts of Tallyfield's subcontractors, Tallyfield will reimburse Customer's reasonable costs of legally required notices and of twelve (12) months of credit monitoring for affected Workers. In Section 11.2, delete "COSTS OF NOTIFICATION, CREDIT MONITORING, IDENTITY PROTECTION, OR OTHER REMEDIATION ARISING FROM A SECURITY INCIDENT". In Section 8.3, replace "within five (5) business days" with "within seventy-two (72) hours"."
Fallback: "Add to Section 8.4: If a Security Incident results from Tallyfield's breach of Section 8, Tallyfield will bear the costs of legally required notices and credit monitoring, subject to the super-cap in Section 11.3."
Why they may accept: with 12 workers the cost is small for them and insurable; refusing it signals a weak security posture.

**6. Implementation fee clawback (Order Form Special Term 1)**
Preferred: "Replace the second sentence of Special Term 1: If Customer terminates this Agreement under Section 4.3 before the end of the Commitment Period, Customer will pay a portion of the Implementation Fee equal to $200 multiplied by the number of full months remaining in the Commitment Period. No Implementation Fee is due if this Agreement ends because of Tallyfield's breach, under Section 4.2, or by non-renewal at the end of the Initial Term."
Fallback: "Replace the second sentence of Special Term 1: If this Agreement ends before the end of the Commitment Period for any reason other than termination by Customer under Section 4.2, Customer will pay a portion of the Implementation Fee equal to $200 multiplied by the number of full months remaining in the Commitment Period."
Why they may accept: pro-rating ($4,800 / 24 = $200 a month) still recovers their onboarding cost; charging you for their own breach is indefensible.

**7. Records and year-end forms at exit (Sec. 4.4)**
Preferred: "Replace Section 4.4: Upon termination or expiration, Customer and its Workers will retain read-only access to historical payroll registers, pay statements and tax forms for ninety (90) days, and Tallyfield will provide on request, at no charge, a complete export of Customer Data in a standard, machine-readable format. Tallyfield will then delete Customer Data within thirty (30) days and confirm deletion in writing, except as required by law. Tallyfield will prepare and file all quarterly and year-end Tax Filings, including Forms W-2, W-3, 1099-NEC, 940 and 941, for every pay period it processed, for no additional Fee beyond the Fees for the final month."
Fallback: "Replace the second sentence of Section 4.4: During the sixty (60) days following termination or expiration, Customer may download its historical records from the Services at no charge. Delete the Year-End Close Package requirement if this Agreement ends between December 1 and January 31."
Why they may accept: export is a near-zero-cost ask; year-end forms for periods they processed are work they are set up to do.

**8. On-time performance (Sec. 9.1)**
Preferred: "Add to Section 9.1: Provided Customer approves and funds a payroll run by the Funding Deadline, Tallyfield will pay Workers on the scheduled pay date and make each tax deposit and Tax Filing by its due date. If Tallyfield fails to do so, Tallyfield will reimburse Customer for resulting late-payment penalties, bank fees and wage-payment penalties, in addition to Section 7.3."
Fallback: "Add to Section 9.1: Failure by Tallyfield to pay Workers on time for a funded payroll run on two (2) or more occasions in any twelve (12) month period is a material breach under Section 4.2, and Special Term 1 of the Order Form will not apply to a termination for that breach."
Why they may accept: this is the core service; a funded payroll should go out.

**9. Payroll funds (Sec. 5.4)**
Preferred: "Add to Section 5.4: Funds debited for payroll and taxes are held in trust for Customer, are segregated from Tallyfield's operating funds, are not available to Tallyfield's creditors, and will be used only to pay Workers and tax agencies on Customer's behalf. If Tallyfield fails to disburse such funds when due, Tallyfield will return them to Customer within two (2) banking days, and Section 11 will not limit that obligation."
Fallback: "Add to Section 5.4: Tallyfield's obligation to disburse or return funds it has received for a payroll run or tax deposit is not subject to Section 11.1."
Why they may accept: reputable payroll providers already hold funds this way; it costs them only words.

**10. Changeable Documentation (Sec. 1.4, 2.1)**
Preferred: "Add to Section 2.1: Tallyfield will not materially reduce the Services or their functionality during the Initial Term or any Renewal Term."
Fallback: "If Tallyfield materially reduces the Services, Customer may terminate on thirty (30) days' notice and Special Term 1 of the Order Form will not apply."

**11. Go-Live Date (Order Form header)**
Preferred: "Add to the Order Form: "Go-Live Date" means the date of the first live payroll run processed through the Services. Fees begin on the Go-Live Date, and the Initial Term and the Commitment Period run from it."
Fallback: "Fees begin on the earlier of the Go-Live Date and March 1, 2027, unless the delay is caused by Tallyfield."

**12. Survival of security duties (Sec. 4.5)**
Preferred: "In Section 4.5, add Sections 8.1, 8.2 and 8.3, which survive for as long as Tallyfield or its subcontractors hold any Customer Data."
Fallback: "Sections 8.1 to 8.3 survive for ninety (90) days after termination or expiration."

**13. Billable records (nice-to-have; Sec. 1.1)**
Preferred: "In Section 1.1, delete "and former workers" and the second sentence, and add: Records imported under Special Term 2 of the Order Form for workers not paid through the Services are not Active Employees."
Fallback: "A former worker counts as an Active Employee only in the month of that worker's final payment."

**14. Agency notices (nice-to-have; Sec. 3.4)**
Preferred: "Add to Section 3.4: Tallyfield will forward to Customer any notice it receives from a tax agency about Customer within five (5) business days after receipt."
Fallback: "Tallyfield will notify Customer within ten (10) business days of any agency notice it receives about Customer's accounts."

## 8. Fine to accept
- **4.2, 4.3 Termination rights:** mutual 30-day cure; your 30-day convenience exit is better than most vendors offer (once Special Term 1 is fixed).
- **5.5 Price cap:** 7% maximum at renewal, with notice before your deadline. Reasonable.
- **5.6 Late interest:** only on undisputed amounts. Standard.
- **2.2 Limited agency / Form 8655:** required for a payroll provider to file for you.
- **2.3 Subcontractors:** Tallyfield remains responsible for them.
- **3.1-3.3 Your accuracy and employment decisions:** standard; Tallyfield is excused only "to the extent" your data was wrong.
- **8.1, 8.2 Security program and use limits:** SOC 1 and SOC 2 Type II, use limited to the Services. Good.
- **9.2 Disclaimer:** standard alongside the 9.1 warranty.
- **10.1, 10.3 IP indemnity and procedure:** standard for a vendor IP indemnity.
- **10.2(b) Your employment practices:** fair; your classification and pay decisions are yours.
- **12.1 Colorado law, Denver courts:** your home state; no arbitration.
- **12.3, 12.4, 12.5 Precedence, assignment, entire agreement:** standard on their face (the order form uses precedence in Special Term 1).
- **6.1 Hosting:** benign.
- **No suspension clause, no vendor convenience exit, no publicity clause:** good for you.

## 9. Documents referenced but not provided
- Documentation (help center articles and product guides, 1.4), "as updated from time to time". It defines the Services (1.6, 2.1). Not reviewed; Tallyfield can change it.
- SOC 1 Type II and SOC 2 Type II reports (8.1). Ask for the latest copies before signing.
- IRS Form 8655 and any state agency authorizations (2.2). Standard; read them when sent.

## 10. Coverage map
| Part | Sec. | Topic | Status | Note |
|---|---|---|---|---|
| Agreement | 1.1 | Active Employee | Flag | Issue 13 |
| Agreement | 1.4, 1.6 | Documentation / Services | Flag | Issue 10 |
| Agreement | 2.1 | Provision per Documentation | Flag | Issue 10 |
| Agreement | 3.4 | Agency notices | Flag | Issue 14 |
| Agreement | 4.4 | Effect of termination | Flag | Issue 7 |
| Agreement | 4.5 | Survival | Flag | Issue 12 |
| Agreement | 5.2 | Debit authorization | Flag | Issue 4 |
| Agreement | 5.3, 5.4 | Insufficient funds; funds in transit | Flag | Issue 9 |
| Agreement | 6.2 | Records retention | Flag | Combines with 4.4 (issue 7) |
| Agreement | 7.3 | Tax Penalty Guarantee | Flag | Issue 3 |
| Agreement | 8.3, 8.4 | Breach notice and costs | Flag | Issue 5 |
| Agreement | 9.1 | Workmanlike warranty only | Flag | Issue 8 |
| Agreement | 10.2 | Customer indemnity | Flag | Issue 2 |
| Agreement | 11.1-11.3 | Liability | Flag | Issues 1, 5 |
| Order Form | 1 | Implementation Fee Waiver | Flag | Issue 6 |
| Order Form | header | Target Go-Live Date | Flag | Issue 11 |

Agreement accepted / n.a.: preamble, 1, 1.2, 1.3, 1.5, 1.7, 1.8, 2, 2.2, 2.3, 3, 3.1-3.3, 4, 4.1-4.3, 5, 5.1, 5.5, 5.6, 6, 6.1, 7, 7.1, 7.2, 8, 8.1, 8.2, 9, 9.2, 10, 10.1, 10.3, 11, 12, 12.1-12.5.
Order Form accepted: 2 (Data Migration), 3 (Precedence, mirrors Agreement 12.3).
Order form fields checked against the Agreement: Order Form No., Customer, Address, Primary Contact (receives notices under 12.2), Initial Term (matches 4.1), Plan, Pay Frequency (semi-monthly, 24 runs a year, off-cycle runs extra), Tax Jurisdictions (limits 7.1), fee table (Platform, Per Active Employee, Minimum, Implementation, Off-Cycle, Records Export used by 4.4, Year-End Close Package used by 4.4), signature block (unsigned, undated).

## 11. Email to the vendor
Subject: Order Form TF-OF-118209 - changes before we sign

Hi Priya,

We would like to move ahead with Tallyfield for a February 1 go-live. Because you will be handling our payroll funds, tax filings and our employees' personal data, we need these changes before signing, in priority order:

1. Liability (Sec. 11.1, 11.3): a cap of the greater of 12 months' fees or $50,000, with a higher cap for security incidents and tax or payroll errors caused by Tallyfield, and gross negligence carved out.
2. Our indemnity (Sec. 10.2): no indemnity for claims caused by Tallyfield's errors, negligence or a security incident, and a matching Tallyfield indemnity for those.
3. Tax Penalty Guarantee (Sec. 7.3): "to the extent" rather than "solely", notice within 30 days after we receive an agency notice, and outside the general cap.
4. Debits (Sec. 5.2(c)): non-payroll debits only for invoiced, undisputed amounts, with notice; no debits for anticipated amounts or penalties.
5. Security incidents (Sec. 8.3, 8.4, 11.2): Tallyfield bears notice and credit monitoring costs for incidents it causes; notice to us within 72 hours.
6. Implementation fee (Order Form Special Term 1): pro-rated at $200 per remaining month, and not due if we leave for your breach or at the end of the Initial Term.
7. Exit (Sec. 4.4): free data export, 90 days of read-only access, and quarterly and year-end filings for every period you processed.
8. On-time payroll (Sec. 9.1) and payroll funds held in trust (Sec. 5.4).
9. Smaller items: no material reduction of the Services (Sec. 2.1), Go-Live Date defined as the first live payroll, security duties surviving termination (Sec. 4.5).

Could you also send your latest SOC 1 and SOC 2 Type II reports? Happy to send marked-up language for any of these.

Thanks,
Ostrander Labs LLC

---
Not legal advice: this is a structured review to help you negotiate. For high-value or unusual deals, have a lawyer look at the must-fix items.
