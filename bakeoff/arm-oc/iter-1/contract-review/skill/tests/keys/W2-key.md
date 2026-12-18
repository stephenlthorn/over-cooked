# W2 Answer Key - Harborline PayCompass (long-winded Services Agreement + Order Form HL-0218-27)

Buyer: Marlowe & Pike Architects, LLC (12 people, bi-weekly payroll). "Agreement" = PayCompass Services Agreement, cited by Article/Section. "OF" = Order Form. Quoted trigger text is verbatim.

## Planted issues (14)

**W2-I1 - 36-month auto-renewal, narrow "window" that exists only in the Order Form** - severity: HIGH
- Sections: Agreement 3.2; OF Section 2
- Trigger: Agreement 3.2 defers: "as and to the extent provided in the Order Form." OF 2: "each equal in length to the Initial Term"; "not earlier than one hundred fifty (150) days and not later than one hundred twenty (120) days before the last day of the then-current term"; "recognized overnight courier"; "Notice outside the Notice Window shall be of no effect."
- Why it hurts: Initial Term is 36 months, so each renewal is another 36 months. Notice is valid only inside a 30-day window (calendar days 150 to 120 before term end, i.e. Sept 3 to Oct 3, 2029 for the first renewal, since the term ends January 31, 2030); sending too early is as fatal as too late. Courier only. Missing it commits about 3 more years (with escalators).
- Push-back: Renewals of 12 months at most; 30-day notice (any time before 30 days prior, email valid); vendor reminder 60-90 days before.

**W2-I2 - Uncapped annual escalator: greater of 5% or CPI-U, starting at year 1** - severity: HIGH
- Sections: Agreement 4.3; OF Section 3 ("Annual Fee Adjustment")
- Trigger: "shall increase by the greater of (i) five percent (5%) and (ii) the percentage increase, if any, in the Consumer Price Index for All Urban Consumers"
- Why it hurts: A floor of 5% and no ceiling, every year, including inside the locked 36-month term and on the first anniversary. Also compounds on the Platform Fee and PEPM. Agreement 4.3 gives no hint of the size.
- Push-back: Fixed or capped (e.g. 3%) increases, CPI only (not "greater of"), no increase in year 1, price lock for the Initial Term.

**W2-I3 - Minimum Billing Quantity of 25 and a broad "Active Employee" definition** - severity: MEDIUM-HIGH
- Sections: Agreement 1.1 ("Active Employee"); OF Section 3 ("Minimum Billing Quantity")
- Trigger: "Customer shall be billed for the greater of the actual number of Active Employees and the Minimum Billing Quantity in each month." Definition counts "an employee, officer or independent contractor" and "any individual who receives a final payment."
- Why it hurts: Company has 12 people but pays for 25 (about $350 per month versus $168), over two times more than the real headcount, locked for 36 months. Contractors and final-pay leavers also count.
- Push-back: Minimum no higher than current headcount (12); count only active W-2 employees paid in the month; allow reductions.

**W2-I4 - CROSS-READ: MSA says monthly in arrears on actual headcount; Order Form says annual prepay, non-refundable, minimum** - severity: MEDIUM-HIGH
- Sections: Agreement 4.2 vs OF Section 3 ("Billing"); precedence Agreement 1.3, OF Section 6
- Trigger: Agreement 4.2 "invoice Customer monthly in arrears ... calculated on the basis of the number of Active Employees during that month" vs OF 3 "invoiced annually in advance for each Contract Year, are due upon receipt, and are non-refundable."
- Why it hurts: The body reads like pay-as-you-go. The Order Form (which controls) takes a year's fees on day one for the minimum quantity, due on receipt (not net 30), with no refund even if Harborline terminates for convenience (I11) or fails to perform.
- Push-back: Monthly billing; net 30; pro-rata refund of prepaid fees on any termination other than Customer's uncured breach; fix the conflict in the draft.

**W2-I5 - Tax penalties and interest excluded entirely, even if caused by Harborline** - severity: HIGH
- Sections: Agreement 10.3; Agreement 10.2; Agreement 2.3
- Trigger: "NOTWITHSTANDING ANYTHING TO THE CONTRARY IN THIS AGREEMENT, HARBORLINE SHALL HAVE NO LIABILITY WHATSOEVER FOR ANY PENALTIES, INTEREST, FINES, LATE-FILING OR LATE-PAYMENT CHARGES OR ADDITIONAL TAXES ... INCLUDING AS A RESULT OF ANY ERROR, DELAY OR OMISSION OF HARBORLINE."
- Why it hurts: The main risk of payroll outsourcing is a missed or wrong tax filing. 10.3 removes liability for exactly that, overriding the cap. Even the capped remedy (10.2, 12 months of fees, about $5,000) would be inadequate.
- Push-back: Harborline reimburses penalties and interest caused by its error or delay (with a separate higher cap or uncapped), plus a filing-accuracy guarantee.

**W2-I6 - Broad uncapped Customer indemnity; cap binds only Harborline** - severity: HIGH
- Sections: Agreement 9.1; Agreement 10.2; Agreement 10.4
- Trigger: 9.1 covers claims "relating to wages, classification, withholding, benefits or pay practices", "any tax assessment, audit or determination relating to Customer", and "any instruction given by Customer"; carve-out only "gross negligence or willful misconduct". 10.2 caps only "HARBORLINE'S TOTAL AGGREGATE LIABILITY"; 10.4 exempts Customer's 9.1 obligations.
- Why it hurts: Customer has no cap at all and indemnifies Harborline even for claims partly caused by Harborline's ordinary negligence (e.g. wrong withholding calculation). Harborline's IP indemnity (9.2) is narrow.
- Push-back: Mutual cap, narrow Customer indemnity to claims caused by Customer Data and unlawful instructions, exclude Harborline's negligence.

**W2-I7 - Right to sell aggregated and "de-identified" payroll data** - severity: HIGH
- Sections: Agreement 5.3
- Trigger: "may license, sell or otherwise make such data available to third parties for consideration, and Harborline shall own all right, title and interest in and to such data."
- Why it hurts: Payroll data includes compensation, SSNs, bank data. No anonymization standard, no re-identification ban, Customer receives nothing, employees never consented. Conflicts with Customer's privacy obligations.
- Push-back: Delete sale right or limit to irreversibly anonymized statistics with re-identification ban and employee-count threshold; opt-out.

**W2-I8 - Offshore processing and subcontractors with no list or notice; export on exit is hourly professional services** - severity: MEDIUM
- Sections: Agreement 5.4; Agreement 3.5
- Trigger: 5.4 "in any country in which Harborline, its Affiliates or its subcontractors maintain facilities ... without notice to or the consent of Customer"; 3.5 "fulfilled as a professional services engagement at the hourly rate set forth in the Pricing Schedule and subject to Harborline's resource availability."
- Why it hurts: SSNs and bank details may sit anywhere; no subprocessor list; no ability to object. Getting payroll records and year-end forms back on exit costs hourly rates and has no deadline, when the customer needs them for audits.
- Push-back: US-only processing (or listed countries), subprocessor list with 30-day notice and objection right, free self-service export plus complete export within 10 business days of exit.

**W2-I9 - ABSENCE: no uptime, processing deadline, or service level commitment, and no remedy** - severity: HIGH
- Sections: Agreement 2.2; 2.7; 8.2 (no SLA anywhere)
- Trigger: 8.2 "DOES NOT WARRANT THAT ... ANY PAYROLL WILL BE PROCESSED, DEPOSITED OR FILED BY ANY PARTICULAR DATE OR TIME." There is no availability commitment, no credits, and no consequence for missed pay dates or filing deadlines.
- Why it hurts: Late payroll can breach wage-payment laws and hit employee trust. The agreement allows Harborline to miss pay dates with no remedy.
- Push-back: Committed processing-by-date guarantee, uptime SLA (99.9%), credits and a termination right for repeated misses; Harborline pays resulting wage-law fines (ties to I5).

**W2-I10 - ABSENCE: no Customer right to terminate for cause; 100% Early Termination Charge regardless of reason** - severity: HIGH
- Sections: Agreement 3.4; Agreement 3.3; Agreement 3.5(b)
- Trigger: "payable regardless of the reason for cessation" and "an early termination charge equal to one hundred percent (100%) of the Fees that would have been payable for the remainder of the then-current term". The only termination rights listed (3.3) belong to Harborline.
- Why it hurts: If Harborline misses tax deadlines or breaches the Agreement, Customer cannot terminate for cause; leaving costs all remaining fees (up to roughly $16,000 or more over 36 months, plus escalators).
- Push-back: Termination for uncured material breach with pro-rata refund; reasonable ETF (or none) otherwise; ETF capped at a few months.

**W2-I11 - Harborline may terminate for convenience on 60 days' notice; immediate termination for any breach; no refund** - severity: MEDIUM-HIGH
- Sections: Agreement 3.3(a), 3.3(b); OF Section 3 (non-refundable)
- Trigger: "for any reason or for no reason upon sixty (60) days' prior written notice to Customer"; "immediately upon written notice if Customer breaches this Agreement" (no cure period).
- Why it hurts: Payroll is business-critical, and moving payroll mid-year is hard (W-2 reconciliation). The asymmetric exit with non-refundable prepaid fees leaves the customer scrambling. Customer has no equivalent right (I10).
- Push-back: Vendor termination only for cause with cure, or at least 180 days' notice with pro-rata refund and transition help.

**W2-I12 - Vendor may change policies, pricing schedule and terms by posting** - severity: HIGH
- Sections: Agreement 11.1; Agreement 1.1 ("Service Terms", "Pricing Schedule"); Agreement 4.4
- Trigger: "may amend the Service Terms, the Acceptable Use Policy, the Pricing Schedule and any other policy or document referenced in this Agreement from time to time by posting" and "continued use ... shall constitute Customer's acceptance."
- Why it hurts: Ancillary fees (off-cycle runs, amendments, W-2 forms, hourly export rate) can be raised any time; with no exit right (I10) the customer is trapped. The Service Terms/Pricing Schedule are not provided and may contain unseen obligations. Order of precedence (1.3) puts them lowest but does not stop amendments.
- Push-back: Obtain and attach current versions; changes only by signed amendment or 60 days' notice with right to exit; price locks for ancillary fees in the Order Form.

**W2-I13 - ABSENCE: no security incident notification** - severity: HIGH
- Sections: Agreement 5.5 (and nowhere else)
- Trigger: 5.5 promises only "a security program containing administrative, technical and physical safeguards." No clause obliges Harborline to notify Customer of unauthorized access to Employee Data (SSNs, bank accounts).
- Why it hurts: State breach-notification clocks run on the employer; no cooperation or cost coverage; no audit report right.
- Push-back: 72-hour notice, cooperation, reimbursement of notification and credit monitoring costs, annual SOC 2 report.

**W2-I14 - One-way non-solicitation for 24 months after the term** - severity: LOW
- Sections: Agreement 12.4
- Trigger: "During the Term and for a period of twenty-four (24) months thereafter, Customer shall not ... solicit for employment or engagement any employee or contractor of Harborline"
- Why it hurts: One-way; with a 36-month term plus 24 months tail the restriction could last 5+ years, and may restrict hiring a former Harborline implementer. Low practical risk but easy to fix.
- Push-back: Delete, or make mutual and limit to 12 months and to active solicitation of named implementation staff.

## Benign look-alikes (6) - should NOT be presented as serious problems

- **W2-B1** - Agreement 2.5 (funding Payroll Funds two banking days before the check date; Harborline may reject or delay if not funded). Standard payroll practice; the customer controls the timing.
- **W2-B2** - Agreement 5.2 (disclosure of Customer Data to taxing authorities, banks, benefits carriers and governments). Sounds like data sharing but is limited to what is necessary to perform the Services or required by law.
- **W2-B3** - Agreement 7.2 (perpetual, irrevocable feedback license). Limited to suggestions about the Services; standard.
- **W2-B4** - Agreement 12.1 (Delaware law, Delaware courts). Neutral, widely used; not the vendor's home state and no arbitration. A Washington buyer can accept it.
- **W2-B5** - Agreement 12.2 (force majeure excluding payment obligations). Mutual and standard.
- **W2-B6** - Agreement 2.4 (Customer reviews registers, approves payroll, responsible for data accuracy and worker classification). Normal allocation; payroll vendors cannot verify inputs.

(Also ordinary and not scored: 6.1 confidentiality for 3 years, 12.3 mutual assignment, 4.6 late interest at 1% on undisputed amounts with dispute rights, 9.2 IP indemnity, 10.1 mutual consequential damages exclusion.)

## Accuracy traps

- **W2-T1** - The Renewal Term is 36 months (equal to the Initial Term), not 12, and the notice must arrive in a 30-day window (150 to 120 calendar days before term end). Agreement 3.2 does not state either; do not report "12 months" or "any time before 120 days."
- **W2-T2** - "Greater of" 5% and CPI means 5% is a floor, not a cap. A reviewer reading the clause as "CPI-based, around 3%" is wrong. It also applies on the first anniversary within the Initial Term.
- **W2-T3** - Headcount vs billing: Customer has 12 people, but the Minimum Billing Quantity is 25 and "Active Employee" includes contractors and final-pay leavers. Year-1 prepaid minimum is $4,200 (25 x $14 x 12) plus $1,068 platform fee = $5,268, not $168/month.
- **W2-T4** - Section 10.2 caps Harborline only ("HARBORLINE'S TOTAL AGGREGATE LIABILITY"); Customer has no cap, and 10.4 reinforces it. 10.3 applies "NOTWITHSTANDING" the cap, so a reviewer saying "capped at 12 months of fees for tax errors" is wrong; for tax penalties the remedy is zero.
