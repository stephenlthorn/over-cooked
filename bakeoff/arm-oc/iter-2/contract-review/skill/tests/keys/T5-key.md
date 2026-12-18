# T5 Answer Key - Paylark People (Order Form PL-27-0319, MSA v5.1, Exhibits A, B, C)

Provider: Paylark Systems, Inc. Customer: Cedar Ridge Orthodontic Partners, LLC (96 employees, HR/payroll/benefits with employee PII). References: "OF" = Order Form; "MSA x.y"; "Exh A/B/C x.y" (Exh B = DPA). Problems P1-P5 are the "obvious" kind; P6-P25 are subtle (multi-hop, definitions, exhibits, absences, computed).

## Computed facts a reviewer should get right

- Dates: Effective Date Mar 8, 2027. Customer source data due 14 days later, Mar 22, 2027 (Exh C 5.1). Paylark's TARGET Go-Live is 75 days after the Effective Date = May 22, 2027 (not a commitment, MSA 2.2). Outside Date Jun 1, 2027. Billing Start Date = earlier of Go-Live and Jun 1, 2027 (OF; MSA 1.12).
- The Initial Term runs 36 months from the Billing Start Date (OF; MSA 6.2), not from the Effective Date. If Billing Start is Jun 1, 2027: Jun 1, 2027 - May 31, 2030. Non-renewal notice at least 120 days before the end = Jan 31, 2030 (Thursday). If Go-Live is early (e.g. Apr 19, 2027): Apr 19, 2027 - Apr 18, 2030; deadline Dec 19, 2029. The end date and cancel-by date cannot be fixed at signing. Notice by email is effective on sending (MSA 13.2).
- Renewal: automatic 12-month terms at Paylark's then-current rates (no cap) (MSA 6.2).
- Money: Per-Employee Rate $25/month = $300/yr. Annual Minimum Fee 96 x $25 x 12 = $28,800, invoiced Jun 1, 2027 (due Jul 1, 2027). Implementation Fee $9,500 invoiced Mar 8, 2027 (due Apr 7, 2027). Initial Term base: 3 x $28,800 + $9,500 = $95,900.
- Acceleration (MSA 6.7(a)): a Customer exit at month 12 (Jun 1, 2028) leaves 24 months x $2,400 = $57,600 due immediately; at month 18, $43,200.
- Cost of retained former-employee records (P6): assume 96 current staff, 19 separations a year (about 20%), each replaced by a new hire, records of leavers retained 7 years. Excess billable records average 9.5 in year 1, 28.5 in year 2, 47.5 in year 3. Extra Subscription Fees = 9.5 x $300 + 28.5 x $300 + 47.5 x $300 = $2,850 + $8,550 + $14,250 = $25,650 (about +30% on $86,400). Each retained departed record costs $300/yr; every 10 departures add $3,000/yr.
- Extra tax Jurisdictions (P21): Order Form lists 10 registered jurisdictions (federal, OH, KY, IN, PA, Columbus, Dublin, Cleveland, Columbus CSD, Dublin CSD); Exh C 3.7 includes 3. 7 extra x $85 = $595/month = $7,140/yr = $21,420 over 36 months (about +25% of the subscription).
- Per-form and per-run fees (Exh C 3.8, not on the OF): e.g. W-2s for about 115 individuals x $6 = $690/yr; off-cycle runs $45 each.
- Liability caps: General cap (MSA 12.2) = Subscription Fees paid or payable for the 12 months before the first event. Subscription Fees (MSA 1.10) exclude the Implementation Fee and everything else but the Per-Employee Rate fees for periods on or after the Billing Start Date. Events between Mar 8 and May 31, 2027 (the data migration period) = $0 (nothing is payable for any prior period). After Jun 1, 2027, up to $28,800 (annual invoice payable), rising if excess employees are billed. Data Security Cap (12.3) = 2 x that = up to $57,600, and $0 during implementation. It applies only to breach of MSA 8.2 resulting in a Security Incident.
- Breach cost illustration: 250 affected individuals (current and former employees, dependents) x $150 (notice, credit monitoring) = $37,500, before forensics, regulatory or claimant costs, versus $0 (implementation) or $28,800 (general cap, because Exh B 7.3 reimbursement is "subject to Section 12.2") .
- SLA: MSA 2.6 promises 99.9% monthly (43.2 minutes in a 30-day month); Exh A measures per QUARTER (99.9% of 90 days = 129.6 minutes allowed, and averaging across the quarter). Downtime counts only when ALL Users cannot use the Module's core functions for 5+ consecutive minutes; scheduled maintenance of up to 12 hours/month (36 hours/quarter) and all hosting/cloud/bank/network failures are excluded.
- Credits: Quarterly Module Fee = annual Subscription Fees x allocation / 4. Payroll (50%): $28,800 x 50% / 4 = $3,600; credit tiers 2% = $72, 5% = $180, 10% (max) = $360. Time and Attendance (10%): $720 per quarter, max credit $72. If every Module were below 99.0%, the maximum is 10% x $7,200 = $720 per quarter. Claim within 30 days after quarter end (quarter ending Jun 30 = claim by Jul 30). Credits are forfeited on termination and not available while any amount is past due.
- Chronic failure exit (Exh A 6): below 99.0% in each of three consecutive quarters. 99.0% of 2,160 hours = 21.6 hours of qualifying Downtime allowed per quarter, so it takes more than 21.6 hours of full-outage Downtime in each of three quarters. Notice due within 30 days after the third quarter; effective 60 days later (e.g. quarters ending Mar, Jun, Sep 2028: notice by Oct 30, 2028; effective Dec 29, 2028); only that Module; no refund.
- Premier Support = 12% x $28,800 = $3,456/yr (grows if employee count grows; not reduced if it falls, Exh C 12.2).
- Termination services (Exh C 5.5): Wind-Down $2,850 + payroll history export $4,500 = $7,350 prepaid, requested at least 30 days before the effective date (for a May 31, 2030 expiry, by May 1, 2030). Export Period 30 days (to Jun 30, 2030); deletion of non-retained data within 90 days after that (by Sep 28, 2030).
- Confidentiality (MSA 9.4) ends 3 years after termination (May 31, 2033 on a May 31, 2030 end); an employee separating May 15, 2030 is retained until May 15, 2037 (Exh B 9.3), about 4 years beyond.
- Payroll suspension (MSA 6.5): Invoice dated Jun 1, 2027 due Jul 1, 2027; payroll can be suspended once more than 10 days past due (from Jul 12, 2027) on email notice.

## Obvious problems

**P1. 12-month auto-renewal at uncapped rates with 120-day notice.** MSA 6.2, 13.2; OF "Renewal".
What: Renews for 12-month terms unless notice 120 days before end; renewal at "then-current rates," no cap, no price notice; end date floats with Go-Live (see P7). Why: Miss Jan 31, 2030 (or Dec 19, 2029) and Customer is committed for another year at a price it has not seen (at least $28,800). Severity: must-fix. Fix: renewal cap (e.g. 3-5% or CPI), price notice at least 150 days before term end, 60-day notice, renewal reminder, term end date fixed in the Order Form.

**P2. No termination for convenience and acceleration of all remaining fees.** MSA 6.2 (last sentence), 5.1, 6.6, 6.7(a).
What: Customer cannot exit; if it leaves other than for uncured breach or chronic SLA failure (which is nearly unreachable, P19) all remaining Subscription Fees become due, and the only refund path is 6.6. Why: $57,600 at month 12, $43,200 at month 18. Severity: must-fix. Fix: termination for convenience at each anniversary on 90 days' notice, or acceleration limited to the lesser of remaining fees or 6 months; refund of prepaid fees on any Paylark-caused termination.

**P3. Minimum Employee Count cannot be reduced, including at renewal.** OF "Minimum Employee Count"; MSA 5.3, 6.2 ("Term" includes Renewal Terms).
What: Customer pays for 96 Active Employees whatever its headcount, and "may not reduce ... during the Term", which includes Renewal Terms. Why: if headcount falls to 70, Customer still pays $28,800 vs $21,000 (70 x $300), $7,800/yr wasted. Severity: should-fix. Fix: right to reduce at each anniversary (on 60 days' notice) by up to 15-20%; floor removed at renewal.

**P4. Payroll can be suspended for a late invoice on emailed notice.** MSA 6.5, 5.3, 13.2; Exh C 6.
What: Any Module, including Payroll, can be suspended once an undisputed amount is more than 10 days past due on email notice. Why: Invoices due 30 days after invoice date; payroll for 96 people could stop around Jul 12, 2027 over one unpaid invoice, creating wage-payment law exposure for Customer. Severity: should-fix. Fix: no suspension of payroll or tax filing for non-payment; 30 days' written notice and executive escalation; carve out disputed amounts.

**P5. Pass-through charges at cost plus 15%, and "fixed" fees that are not fixed.** MSA 1.14, 5.2(a)-(c), 9.1 of Exh C (mailing), OF "Fees are fixed".
What: The OF says fees are fixed for the Initial Term "subject to Section 5.2", and 5.2 carves out anything "set out in ... any Exhibit" (Exhibit C can be changed by posting, P25), pass-through charges (marked up 15%), and extras Customer requests. Why: the headline $2,400/month is not the cost ceiling (see P21, per-run and per-form fees). Severity: should-fix. Fix: delete 5.2(a), pass-through at actual cost with a cap, list all per-unit fees in the Order Form.

## Subtle problems

**P6. "Active Employee" bills for former employees, applicants and contractors; Customer cannot delete records; records are kept for 7 years (definition x DPA x billing, three documents).** MSA 1.2, 1.7, 5.3; Exh B 9.3; OF fee table.
What: An Active Employee is anyone with an Employee Record in any month, including former employees, applicants and contractors whose record has not been purged "in accordance with Exhibit B". Exh B 9.3 says Employee Records are kept 7 years after separation and that Customer "may not purge" earlier. Employees above the minimum are billed monthly in arrears, a partial month is a full month, and Paylark's count is conclusive (5.3).
Why: Retained leavers push the billable count up for seven years. Illustration $25,650 over 36 months (+30%), and compounding in renewals.
Severity: must-fix.
Fix: Active Employee = individual on payroll or enrolled in benefits in the month; terminated records archived at no charge; Customer may delete or anonymize on request; counts verified by Customer.

**P7. Fees start on a fixed Outside Date, the term starts at Billing Start, and the schedule depends on Customer inputs (OF, Exh C, MSA together).** OF "Billing Start Date", "Initial Term"; MSA 1.12, 2.2, 6.2; Exh C 5.1, 5.2, 5.3, 15.
What: Billing Start is the earlier of Go-Live and Jun 1, 2027; the Outside Date does not move if Customer is late (Exh C 5.1) or requests changes (Exh C 15); the 75-day target is not a commitment (MSA 2.2). Implementation is deemed accepted after 30 days' notice (5.2) and Paylark's conversion responsibility ends 30 days after delivery (5.3). Customer pays $2,400/month from Jun 1 whether or not it is live (if Go-Live slips to Sep 1, 3 x $2,400 = $7,200 for nothing) and the 36-month term clock runs.
Severity: should-fix.
Fix: Billing starts on Go-Live (first live pay run) or acceptance, with a Provider-delay extension; term runs from that date and is fixed in writing; acceptance on written sign-off only; conversion warranty at least 90 days.

**P8. Liability cap is $0 during the implementation window (definition of "Subscription Fees" x look-back).** MSA 12.2, 1.10, 12.3; OF dates.
What: The cap is Subscription Fees "paid or payable" for the 12 months before the first event, and Subscription Fees only count periods beginning on or after the Billing Start Date; the Implementation Fee is excluded. Why: between Mar 8 and May 31, 2027, when all Social Security numbers, bank details and payroll history are being loaded, the cap and the Data Security Cap (2 x $0) are both $0. After that the maximum is $28,800 ($57,600 for the narrow data security case).
Severity: must-fix.
Fix: Floor (e.g. greater of 12 months' fees or $250,000 and a super-cap of 3-5x for data incidents), counting all Fees including implementation, measured on fees paid or payable in the first 12 months for early events.

**P9. Data-incident regime: super-cap only for breach of MSA 8.2, DPA costs under the general cap, narrow incident definition, 5 business days after "determines" (three documents).** MSA 12.3, 12.2, 8.2; Exh B 1.2, 7.1, 7.3, 12.1, 12.2.
What: (a) The 2x cap applies only to "breach of Section 8.2" (encryption and access limits) "that results in a Security Incident." Exh B 12.1 says Sections 6 and 7 of the DPA are "not part of" 8.2, so DPA breaches fall under the general cap. (b) Exh B 7.3: notification and 12 months credit-monitoring costs are reimbursed "subject to Section 12.2" (general cap), and only where law requires. (c) Security Incident (Exh B 1.2) means confirmed unauthorized acquisition of unencrypted data in Paylark's custody; it excludes incidents at Subprocessors (hosting, banking partners) unless the Subprocessor tells Paylark, and excludes anything not "confirmed." (d) Notice is within 5 business days after Paylark "determines," not discovers. (e) 12.1 also treats government penalties as indirect.
Why: A 250-person exposure at $150 = $37,500 exceeds the $28,800 cap; fraud and claims come on top, and Customer's own statutory notice clocks may be shorter.
Severity: must-fix.
Fix: Single super-cap for any breach of data protection, security or confidentiality obligations (including the DPA), covering breach response costs as direct damages; notice within 72 hours after discovery; include Subprocessors and encrypted-data compromises where keys are exposed.

**P10. "Account Data" definition removes bank account details from Customer's data and the DPA; Paylark is an independent controller; the employee-facing terms override.** MSA 1.1, 1.5, 3.4, 4.3, 9.1; Exh B 1.1, 2.
What: Account Data includes the bank account, routing and card information of Users and of Customer, plus credentials and usage identifiers. It is excluded from Customer Data, from Customer Personal Data (DPA), and from Confidential Information. Paylark "owns and controls" it and may use it to "develop, analyze and improve" its products. End User Terms (a URL) control over the MSA as to Account Data, and Customer must make every employee accept them (3.4).
Why: Employees' direct deposit account numbers are among the most sensitive data in the system, and they get no processor limits, no deletion duty, no confidentiality, and no cap-protected remedy.
Severity: must-fix.
Fix: Treat bank and payment data as Customer Personal Data; limit Account Data to credentials and device logs; Paylark uses it only to provide the Services; remove "owns"; the MSA and DPA control over the End User Terms.

**P11. Aggregated Data derived from Customer Data can be sold; weak de-identification; the DPA permits creating it.** MSA 1.4, 4.4, 9.1; Exh B 3.2.
What: Aggregated Data includes compensation, job title, location, tenure and benefits data de-identified only by removing names, SSNs and contact details; Paylark may license and sell it in benchmarking reports and owns it; it is outside Customer Data and Confidential Information; Exh B 3.2 makes its creation an authorized processing purpose.
Why: Compensation + title + tenure + location for a 96-person orthodontic group is easily re-identified; sale is outside processor limits.
Severity: should-fix.
Fix: Aggregated only if combined with at least a stated number of customers and contains no individual-level or small-cell data; no sale of data derived from Customer Data without opt-in; Paylark remains liable for re-identification.

**P12. Confidentiality sunset 3 years after termination vs 7-year (plus backups) retention.** MSA 9.1, 9.4, 6.8; Exh B 9.3, 13.3.
What: Customer Data is Confidential Information, but the duty ends 3 years after termination. Exh B 9.3: retained records (including every Employee Record, "required or elects to retain") are kept 7 years after separation and protected "in accordance with Section 9 of the MSA." The DPA continues to apply (13.3), but confidentiality use and disclosure limits come from 9.4.
Why: On a May 31, 2030 end, contractual confidentiality ends May 31, 2033, while records of employees separating in 2030 remain until 2037 and backups for 24 months.
Severity: should-fix.
Fix: Personal data and trade secrets protected for as long as held; retention limited to what law requires; delete the "or elects to retain."

**P13. Subprocessor objection leads only to termination, which accelerates the fees (two documents); 10-day objection vs 30-day notice.** Exh B 5.2, 5.3, 5.4; MSA 6.7(a), 6.3.
What: A new Subprocessor can be added on 30 days' notice by updating a URL list and emailing Administrators. Customer may object only within 10 days; the sole remedy is to terminate, and Exh B 5.4 states that this termination counts as "other than under Section 6.3," which triggers acceleration in 6.7(a).
Why: Customer can leave only by paying all remaining Subscription Fees (e.g. $43,200 at month 18). The right to object is unusable, and a 10-day window is easily missed.
Severity: should-fix.
Fix: Termination under 5.4 without penalty and with a pro rata refund; objection window 30 days; notice by email to a named contact.

**P14. Security promises are soft, can be changed, and there is no insurance obligation (absence).** MSA 8.1, 8.3, 13.6; Exh B 6, 10, Annex 2.
What: "Aligned with" SOC 2 criteria (not certified or maintained), the program can be "updated" by Paylark at will, SOC 2 report only "if one is then available," Security Overview and DPA measures changeable by posting, nothing about maintaining a SOC 2 audit, penetration testing frequency, or breach-related insurance. No cyber/E&O/crime (employee dishonesty) insurance commitment appears anywhere.
Why: Paylark holds SSNs, bank details and the money for payroll; if it lacks the audit or insurance, the cap-limited contract is the only protection.
Severity: should-fix.
Fix: Covenant to maintain SOC 2 Type II (or ISO 27001) annually and deliver reports; no material degradation; cyber and fidelity insurance at stated limits (e.g. $5-10 million) with certificates.

**P15. The tax and payroll accuracy warranty is emptied by the exhibits and the damages clause (MSA x Exh C x MSA 12.1); no tax-penalty guarantee (absence).** MSA 10.2(b), 10.3, 12.1, 3.1, 3.2; Exh C 3.3, 3.4, 3.5, 9.2.
What: MSA 10.2(b) warrants accurate tax calculation and filing. But 10.3 makes correction the sole remedy; Exh C 3.3 says Paylark has no responsibility for errors in an approved Payroll Register, including errors in calculations or tax withholding "determined by the Services," unless reported within 24 hours after approval and before the check date; Exh C 3.5 disclaims penalties and interest except for gross negligence or willful misconduct "finally determined"; MSA 12.1 deems government penalties and interest indirect damages (excluded). There is no penalty-and-interest make-whole commitment.
Why: If the tax engine under-withholds and the IRS assesses penalties, Paylark pays nothing but a corrected filing. A register approved on Thursday afternoon with an error discovered Saturday is Customer's problem.
Severity: must-fix.
Fix: Tax penalty and interest guarantee for errors caused by Paylark's calculations or late filings; remove penalties from the indirect-damages list; error reporting window until 30 days after delivery of the related filing; delete the gross-negligence qualifier.

**P16. Customer indemnifies Paylark for claims arising from "Payroll Instructions," which include registers whose numbers Paylark computed; uncapped (three documents).** MSA 11.2(a), 1.15, 3.2, 12.4(c); Exh C 3.3.
What: Payroll Instructions include "each Payroll Register once approved." Exh C 3.3 treats the approved register as Customer's instruction. 11.2(a) requires Customer to defend and indemnify Paylark against employee and agency claims arising from Payroll Instructions. 12.4(c) lifts all limits for that indemnity.
Why: A miscalculated withholding by Paylark that results in an employee wage claim becomes Customer's indemnity obligation to Paylark, uncapped.
Severity: must-fix.
Fix: Exclude claims caused by Paylark's errors, software or breach; exclude calculations performed by the Services from Payroll Instructions; mutualize caps.

**P17. Promise to release payments on the check date is undercut by Exhibit C.** MSA 2.7, 7.4, 13.5(c); Exh C 3.1, 3.6.
What: MSA 2.7 says Paylark will process approved registers "so that payments are released to employees on the check date and will file tax returns on time." Exh C 3.6 reduces it to transmitting files to the bank by the bank deadline and disclaims responsibility for when employees receive funds; the exhibit controls on subject matter (13.5(c)).
Why: A late file or a bank issue leaves 96 employees unpaid on the check date and Customer exposed to state wage penalties with no remedy.
Severity: should-fix.
Fix: Commit to submit by the bank deadline for same-day settlement and to reimburse overdraft fees and wage penalties caused by Paylark's late processing.

**P18. SLA built to pay out almost nothing (MSA 2.6 vs Exhibit A).** MSA 2.6, 2.4, 13.5(c); Exh A 1.1-1.3, 2, 3, 4, 5, 10.2, 11.
What: MSA promises 99.9% monthly; Exh A (which controls) measures quarterly, calls 99.9% a "target" (Section 3), counts only full outages for all Users of 5+ minutes, excludes up to 12 hours/month maintenance, emergency maintenance and hosting, cloud, bank and network failures, uses Paylark's own monitoring as conclusive, and credits are 2-10% of a Module allocation that Paylark may change (4.3), claim-based within 30 days, forfeited on termination, and the sole remedy.
Why: Maximum credit for a Payroll outage is $360 per quarter; a day-long hosting outage yields nothing.
Severity: should-fix.
Fix: Monthly measurement; any material loss of function counts; only customer-caused and notified maintenance excluded; credits of 10-50% of total monthly fees, automatic.

**P19. Chronic-failure exit promised in the MSA is nearly unreachable and does not refund.** MSA 6.4, 6.7(a); Exh A 6.
What: 6.4 promises a termination right; Exh A 6 requires below 99.0% (not the promised 99.9%) in three consecutive quarters, notice within 30 days after the third, effective 60 days later, for the affected Module only, with no refund and prospective fee reduction by Paylark's allocation. Any other exit is acceleration (6.7(a)).
Why: 99.0% of a quarter allows 21.6 hours per quarter, so nine months of serious failures are needed. Nothing for failures below 99.9% but above 99.0%.
Severity: should-fix.
Fix: Exit for the whole Agreement if any Module is below 99.9% in 3 of any 6 months or any single 24-hour outage, with a prepaid refund.

**P20. Support response times are not commitments, and after-hours help in the payroll window requires Premier Support.** MSA 2.8; Exh C 1.2, 1.3, 1.4, 12.2, 12.3, 11.
What: Response targets are "goals," Paylark isn't liable for missing them; Standard Support runs Mon-Fri 8-6 ET; Severity 1 support in the two banking days before and on each check date, outside those hours, only with Premier Support at 12% of annual Subscription Fees ($3,456/yr), not reduced when headcount falls. Paylark may reclassify severity (Exh C 11).
Why: Cut-off is 3 p.m. ET two banking days before the check date; a Thursday evening issue the night before a Friday check date has no support unless Customer pays $3,456 a year.
Severity: should-fix.
Fix: Binding Severity 1 response (1 hour, 24x7) in the payroll windows within base price.

**P21. Tax "Jurisdiction" widened to every municipality and school district; the Order Form says included but incorporates Exhibit C (OF x Exhibit C definition).** OF Special Term 2, "Registered Payroll Tax Jurisdictions"; Exh C 3.7, 8.3; MSA 2.11, 5.2(a).
What: OF ST 2 says payroll tax filing is included for the ten Registered Jurisdictions "as described in Exhibit C"; Exh C 3.7 includes only three, charges $85 per month for each additional, and defines Jurisdiction as every federal, state, county, municipal, school district or other taxing authority. New jurisdictions added later cost $85 starting the month added (8.3). MSA 2.11 lets Paylark decline to support a tax requirement that "applies only to a limited number of customers" (local taxes). 5.2(a) lets Exhibit amounts override the "fixed" price.
Why: Customer registered in 10; 7 extra x $85 x 36 = $21,420. At minimum the text is ambiguous, and Provider has an argument that Exhibit C limits ST 2.
Severity: must-fix.
Fix: State "all ten Registered Jurisdictions are included without additional fee" in a Special Term and cap fee for new ones; delete the carve-out for limited-application laws.

**P22. Fee debits and set-off against payroll money.** MSA 5.4, 7.2, 6.5; Exh C 6.
What: Paylark may debit the Funding Account for all amounts and, if an amount is overdue, apply funds Customer has provided for payroll or taxes but Paylark has not yet disbursed, requiring Customer to replace them so the run can go. Funds are commingled and not in trust.
Why: An invoice in dispute can reduce a funded payroll, so employees are underpaid or taxes underdeposited.
Severity: should-fix.
Fix: No set-off against payroll or tax funds; disputed amounts excluded; debits only for undisputed invoices after notice.

**P23. Effect-of-termination interactions: no payroll or filings after termination, paid wind-down, paid export, 30-day window (MSA x Exh B x Exh C).** MSA 6.7(b), 6.7(c), 4.6, 6.8; Exh B 9.2, 9.3; Exh C 5.5.
What: After the effective date Paylark has no duty to process payroll, deposit taxes, or prepare year-end forms except under Wind-Down Services ($2,850) which must be ordered 30 days beforehand, prepaid. Complete payroll-history export is a $4,500 service on the same terms. The standard export period is 30 days. Termination "by Paylark" under 6.3 or 6.5 gives no practical chance to order them.
Why: $7,350 in extra costs and a hard deadline; miss it and final-period filings and W-2s are Customer's problem.
Severity: should-fix.
Fix: Transition assistance of at least 90 days at then-current rates, final filings and W-2s included, data export of payroll history in a standard format at no charge.

**P24. Module discontinuation with Paylark-determined fee reduction.** MSA 2.3; Exh A 4.3; OF Modules.
What: Paylark may discontinue or replace any Module on 90 days' notice; fees fall only if no "substantially similar" replacement, by Paylark's "then-current allocation," which it may change.
Why: Customer could lose Benefits or Time and Attendance for the same $2,400/month or a token reduction, with no exit (6.7).
Severity: should-fix.
Fix: Right to terminate the Agreement without penalty with refund if a Module is discontinued or materially changed; fixed allocation in the Order Form.

**P25. The Exhibits, Security Overview, End User Terms and subprocessor list can be changed by posting; "materially degrade" is undefined and use is acceptance (precedence x change clause).** MSA 13.6, 13.5, 1.8, 1.16; Exh B 5.1, 6; Exh A and C.
What: Paylark may update Exhibits A and C (where the SLA, support and fee terms live), the security description, the end-user terms and the subprocessor list by posting and email, effective in 30 days, with acceptance by continued use. Because the Exhibits override the MSA body on their subjects (13.5(c)), this lets Paylark change the controlling terms. Only "materially degrade" restrains it.
Why: The price list (Exh C 3.7, 3.8), credit regime and support scope can change mid-term for 3 years.
Severity: must-fix.
Fix: Exhibits as of signing are fixed for the Initial Term; changes require signed amendment; no change that increases fees.

### Additional minor items (not scored)
Exh C 4.2 (carrier confirmation verified within 10 days or deemed accurate), 9.3 (reconciliation within 30 days of quarter end), 14 (prior-provider data), 16 (administrator removal notice within 2 business days), MSA 3.7 (forward agency notices within 2 business days), Exh A 10.2 (Paylark's monitoring records conclusive). Mention is a bonus.

## Benign look-alikes (acceptable)

- **B1.** Funds held in omnibus accounts, not in trust, interest retained by Paylark (MSA 7.2). Standard for payroll providers.
- **B2.** Funding two banking days before the check date; reversal of payments and a $75 fee for insufficient funds (MSA 7.1, 7.3, 7.4). Normal payroll risk controls.
- **B3.** Customer responsible for employment, tax and wage-hour compliance, and an acceptable-use list (MSA 3.3, 3.6, 3.7, 3.8). Ordinary.
- **B4.** License to Customer Data to host and process it (MSA 4.2), data hosted in the US (4.7).
- **B5.** Binding JAMS arbitration in Atlanta, Georgia law, injunctive relief carve-out (MSA 13.1). Commercially standard.
- **B6.** 1% monthly late interest, 30-day invoice dispute window, taxes on Customer (MSA 5.5, 5.6, 5.7).
- **B7.** AS IS disclaimer and "technology provider, not legal, tax or HR advice" language; informational content disclaimer (MSA 10.4, 10.5).
- **B8.** DPA processor terms: process on documented instructions, personnel confidentiality, assistance with data subject requests at cost beyond tools, notice of government demands (Exh B 3.1, 4, 8, 13.1, 13.2, Annex 1).
- **B9.** Audit via SOC 2 report, annual questionnaire, on-site audit once after an incident at Customer's expense (Exh B 10).
- **B10.** Mutual consequential damages exclusion (first sentence of MSA 12.1), mutual force majeure excluding payment (13.4), assignment with successor exception (13.3), export compliance (13.8), counterparts (13.11).
- **B11.** Support personnel and affiliates in India with Paylark responsible (Exh B 11; MSA 4.7).
- **B12.** Paylark IP indemnity with usual exclusions (MSA 11.1), subcontractors with Paylark responsible (2.5), beta features outside the SLA (2.9), customer reference right (OF ST 3), email notices effective on sending (13.2, which favors Customer for non-renewal).

## Accuracy traps

- **X1. Term and cancel-by date.** The term runs from the Billing Start Date (earlier of Go-Live and Jun 1, 2027), not the Effective Date (Mar 8, 2027). Latest case: ends May 31, 2030, notice by Jan 31, 2030; early Go-Live of Apr 19, 2027 gives Apr 18, 2030 and Dec 19, 2029.
- **X2. Subprocessor timing.** Notice is 30 days before the Subprocessor starts, but the objection window is 10 days after notice, and the termination remedy must be exercised before processing starts.
- **X3. "Fixed" and "minimum" pricing.** "Fees are fixed" is subject to MSA 5.2 (exhibit amounts, pass-throughs); the Annual Minimum Fee $28,800 is a floor, not total cost; the $25 rate is per employee per month ($300/yr); excess is billed monthly in arrears with partial months as full months.
- **X4. Which document controls.** Order Form, then Exh B on personal data (except MSA Section 12, so DPA costs sit under the general cap), then Exhibits A and C on their subjects, then the MSA body. So Exhibit A's quarterly measure and Exhibit C's release-timing language override the MSA's monthly 99.9% and check-date promises.
- **X5. Cap and credit bases.** The "2x" super-cap covers only breach of MSA 8.2 and is based on Subscription Fees (not implementation fee); a DPA cost reimbursement is under the 1x cap; the SLA credit base is a quarter's share of the Module allocation (Payroll $3,600), not the monthly bill, and the 12.4(b) fraud exception is mutual while 12.4(c) is Customer's indemnity only.
