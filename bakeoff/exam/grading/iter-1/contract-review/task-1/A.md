# Contract review: Corvane CRM (MSA v2026.3 + Order Form CV-2026-04418) - December 18, 2026

## 1. Bottom line
**Verdict:** Sign after the must-fix changes. The price and seats are reasonable; the paper around them is not.

**Biggest money risks, in dollars:** You commit $33,660 for 2027-2028 with no way out. If Corvane does not have a written non-renewal notice delivered by courier or certified mail by **October 2, 2028**, you are locked into another 24 months at list price with no cap: at today's list that is $39,000, and Corvane only has to tell you the new price by early December, after your deadline has passed. Corvane's liability to you is capped at fees paid in the prior 3 months, which is $0 for most of each year, while your indemnity to Corvane has no cap at all.

**Must-fix before signing (in order):**
1. Renewal: 24-month auto-renewal, 90-day window, courier-only notice (MSA 4.2, 11.3) - one missed date costs $39,000+.
2. Renewal price: discount ends and list price is uncapped, announced after your deadline (Order Form Special Term 1, MSA 3.3) - +25% on seats at today's list, more if list rises.
3. Liability: cap of 3 months' fees "paid" ($0 most months), data loss excluded, while your indemnity is unlimited (MSA 10.1-10.3, 9.2).
4. Your data: Corvane owns anything "derived from" your client data and can train AI on it and sell benchmarks from it (MSA 1.8, 5.3).
5. Exit: data export only 15 days and only after you pay every fee, including accelerated ones (MSA 4.6 with 4.5).
6. No exit at all: the order form deletes your convenience termination and makes the deal "non-cancellable" for every renewal too (Special Term 3).

**Deadline to diarise:** October 2, 2028 (MSA 4.2: 90 days before the Initial Term ends December 31, 2028). Send notice by courier by mid-September 2028 so it is delivered in time.

## 2. Must-fix and should-fix issues (ranked)
| # | Priority | Issue | Where (doc, Sec.) | What it says (quote or plain paraphrase) | What it costs you |
|---|---|---|---|---|---|
| 1 | Must-fix | Long auto-renewal with hard-to-give notice | MSA 4.2, 11.3; Order Form Initial Term | Renews for periods "equal in length to the Initial Term" (24 months) unless notice is given "at least ninety (90) days before the end of the then-current term"; notice to Corvane only by courier or certified mail; email is "not effective" | Miss Oct 2, 2028 and you owe ~$39,000 more for 2029-2030 |
| 2 | Must-fix | Uncapped renewal price, notified after your deadline | Order Form Special Term 1; MSA 3.3 | Discount "applies to the Initial Term only"; renewals at "then-current list price"; Corvane may raise renewal fees by email or in-app message 30 days before renewal | Seats go from $95 to at least $118.75 (+25%); notice can arrive ~Dec 1, 2028, 60 days after you could still cancel |
| 3 | Must-fix | Cap that is usually $0, and one-sided carve-outs | MSA 10.2, 10.3, 9.1 | Cap is fees paid "IN THE THREE (3) MONTHS PRECEDING THE EVENT"; your fees and your indemnity are uncapped; Corvane's IP indemnity and data duties are capped | Corvane owes you at most $0 for a breach in May-Dec; you owe Corvane without limit |
| 4 | Must-fix | Data loss and breach costs excluded | MSA 10.1 | Neither party liable for "LOSS OR CORRUPTION OF DATA" | A lost or leaked client database costs Corvane nothing |
| 5 | Must-fix | Broad, uncapped customer indemnity | MSA 9.2, 10.3(B) | You indemnify Corvane for "any and all claims, losses, damages, fines, penalties" relating to Customer Data, any use of the Services, or any integration; not limited to third-party claims or your fault | If Corvane is breached and your clients sue Corvane, you could be paying Corvane's defence |
| 6 | Must-fix | Vendor owns and trains on data derived from your data | MSA 1.8, 1.3, 5.3; Special Term 4 | Usage Data includes "data derived from Customer Data"; Corvane owns it with a perpetual license "to develop, train, and improve machine learning models" and for reports "made available to third parties" | Your pipeline and client information can feed AI models and benchmark products sold to others, including competitors; only your name is withheld |
| 7 | Must-fix | Data held hostage at exit | MSA 4.6, 4.5 | Export for 15 days, only if you have paid all amounts "including any amounts that become due under Section 4.5" | In a fee dispute you lose your CRM history; 15 days is short |
| 8 | Must-fix | No exit, ever, including renewals | Order Form Special Term 3; MSA 4.4, 4.2 | "Notwithstanding Section 4.4" no convenience termination; "non-cancellable for the Subscription Term" (which includes every Renewal Term) | Locked for 24 months at a time; wording may even be read to cut down your for-cause exit in 4.3 |
| 9 | Should-fix | Acceleration on any termination except yours for cause | MSA 4.5 | All unpaid Fees for the rest of the term become due at once | Worst point (early 2027): $16,080 due immediately; in a renewal, ~$19,500+ |
| 10 | Should-fix | Seats cannot be reduced, added seats at "then-current" rate | Order Form Special Term 2; MSA 3.5 | Minimum 12 Users; "Seat quantities may not be reduced during the Subscription Term"; added seats at "the then-current per-User rate" | Each departed employee costs $1,140/yr; added seats may cost $118.75 instead of $95 ($285/yr more each) |
| 11 | Should-fix | Policies (SLA, DPA, AUP) changeable by posting | MSA 1.2, 11.5, 5.2, 6.1 | Updated policies "effective upon posting"; continued use is acceptance | Security terms and uptime promises can be weakened mid-term while you are locked in |
| 12 | Should-fix | Credits are the only outage remedy, no chronic-failure exit | MSA 6.1, 6.2 | Credits are "Customer's sole and exclusive remedy" for unavailability | Repeated outages give you small credits but no way out |
| 13 | Should-fix | One-way notice rules | MSA 11.3, 3.3 | Corvane can notify you by email (price changes even in-app); you must use courier/certified mail to Austin | A breach notice you email does not start the 30-day cure clock in 4.3 or 7.1 |
| 14 | Should-fix | IP indemnity is capped and has no fix-or-refund remedy | MSA 9.1, 10.3 | Covers patent, copyright, trademark claims; not carved out of the cap | If a patent claim shuts down the CRM, Corvane's exposure may be $0 and you have no refund right |
| 15 | Nice-to-have | Security and breach notice not in the MSA | MSA 5.2 | Safeguards "as described in the DPA" (not provided, changeable) | No fixed breach-notice deadline you can rely on |
| 16 | Nice-to-have | Late interest on disputed amounts | MSA 3.2 | 1.0% per month on "Overdue amounts", not limited to undisputed | ~$176/month on a disputed $17,580 invoice |

## 3. Key numbers
| Item | Value | Source (doc, Sec.) | Arithmetic |
|---|---|---|---|
| Annual fees | Year 1 $17,580; Year 2 $16,080 | Order Form Subscription Details | Seats 12 x $95 x 12 = $13,680; Insights $200 x 12 = $2,400; onboarding $1,500 (Year 1 only). $13,680 + $2,400 + $1,500 = $17,580 |
| Initial term and committed spend | Jan 1, 2027 - Dec 31, 2028; $33,660, non-cancellable | Order Form Start Date, Initial Term, Special Term 3 | $17,580 + $16,080 = $33,660 |
| Renewal term, notice window, cancel-by date | 24 months; 90 days; **Oct 2, 2028** (delivered, by courier/certified mail) | MSA 4.2, 11.3 | Dec 31, 2028 minus 90 days = Oct 2, 2028 (Oct 3 if the term is treated as ending at the start of Jan 1, 2029; use Oct 2) |
| Maximum renewal price increase | No cap | Special Term 1; MSA 3.3 | At today's list: 12 x $118.75 x 12 = $17,100 seats + $2,400 Insights = $19,500/yr vs $16,080 (+$3,420, +21%); seats alone +25% ($118.75 / $95). List can rise further; Insights may also move to list |
| Overage / true-up / minimum exposure | 12-seat floor, no reductions; excess seats billed at the Order Form rate, prorated | Special Term 2; MSA 3.5 | Each unused seat $95 x 12 = $1,140/yr; at list $1,425/yr |
| Vendor's liability cap to you, in dollars | $0 at most points; at most $17,580 for ~3 months after each annual payment | MSA 10.2; Order Form Billing | Month 1 (Jan 2027): $0 until the invoice is paid, then $17,580. Month 12 (Dec 2027): last payment was ~Jan 2027, outside the 3-month window, so $0. If read as three months' worth of fees, ~$4,395 (Year 1) / $4,020 (Year 2) |
| Your liability exposure to the vendor | Unlimited for fees and the 9.2 indemnity | MSA 10.3(A), (B) | No ceiling |
| Worst-case total you could owe | ~$72,660 in fees plus uncapped indemnity | MSA 4.2, 4.5, Special Terms 1, 3 | Committed $33,660 + missed-deadline renewal at today's list $39,000 = $72,660 through 2030, more if list rises; acceleration means it can all fall due at once |

## 4. The five areas you asked about
### Auto-renewal
MSA 4.2: 24-month renewals (equal to the Initial Term) unless notice is given 90 days before term end; MSA 11.3: notice only by courier or certified mail to Austin (email or telling your account executive does not count). The order form does not change this. Verdict: must-fix (issue 1).

### Price increases
Prices are fixed for the Initial Term. At renewal, Special Term 1 ends the 20% discount and MSA 3.3 lets Corvane raise Fees by any amount on 30 days' notice by email or in-app message. Your cancel-by date is Oct 2, 2028, but the price can be announced as late as about Dec 1, 2028, so you must decide before you know it. Added seats may also be at list (Special Term 2). Verdict: must-fix (issues 2, 10).

### Liability
Symmetry check:
| | Corvane | You (Harlow & Finch) |
|---|---|---|
| Cap (10.2) | Fees paid in prior 3 months | Same |
| Uncapped (10.3) | IP infringement of your IP | Fees; your 9.2 indemnity; IP infringement of Corvane's IP |
| Indemnity given | 9.1: IP claims, capped | 9.2: almost everything, uncapped |
| Damages waiver (10.1) | Excludes loss of data (helps Corvane, which holds the data) | Same words, but you hold none of Corvane's data |

The cap looks mutual but is not in practice: your largest exposures are carved out, Corvane's are not. Because fees are paid annually, the cap is $0 for roughly nine months of every year. Verdict: must-fix. Ask for 12 months' fees paid or payable, a higher super-cap for Corvane's data and confidentiality breaches, Corvane's IP indemnity outside the cap, and your indemnity narrowed and capped.

### Data
You own Customer Data (5.1), but Usage Data is carved out of it (1.3) and includes "data derived from Customer Data, whether in aggregated, de-identified, statistical, or other form" (1.8). Corvane owns Usage Data and may use it to train machine-learning models and publish benchmarking reports to third parties (5.3), with no de-identification standard beyond not naming you. The Insights add-on you are buying is built this way (Special Term 4). Security is only as described in the DPA (5.2), which you have not seen and which Corvane can change (11.5). There is no breach-notification deadline or subprocessor commitment in the MSA. At exit you get 15 days to export, only if every fee is paid (4.6). Verdict: must-fix on 5.3 and 4.6; should-fix on security terms.

### Termination
MSA 4.3 is a fair mutual for-cause right with a refund. The order form deletes your 4.4 convenience exit and makes the deal "non-cancellable for the Subscription Term", which covers renewals and arguably cuts across 4.3. Other early terminations accelerate all remaining fees (4.5). Corvane has no convenience exit, which is good. Verdict: must-fix (issue 8); should-fix (issue 9).

## 5. Other issues found
Most other issues are in the table above (seats, policies by link, SLA, notices, IP indemnity, late interest). Two more:
- **Third-Party Integrations (1.6, 1.7, 5.5, 9.2(c)).** Email and calendar connectors sit outside the Services, Corvane takes no responsibility for what they do with your data, and you indemnify Corvane for them. Fixed by the 9.2 change in issue 5.
- **Onboarding and insurance.** The $1,500 onboarding has no stated deliverables and is non-refundable (3.1); there is no insurance clause. Minor for a CRM; not worth spending leverage on.

## 6. Missing protections
- Renewal reminder and email notice; renewal price cap; seat reductions at renewal (issues 1, 2, 10).
- Breach notification deadline, security terms in the MSA itself, SOC 2 report on request (issue 15).
- Subprocessor list and change notice (absent from the MSA; may be in the DPA). Matters because your client contacts leave Corvane's hands without your knowledge.
- Opt-in before Customer Data is used for AI training (issue 6).
- 30-day export window not conditioned on disputed fees, plus deletion confirmation (issue 7).
- Exit for materially adverse policy changes or repeated SLA misses (issues 11, 12).
- Higher liability limit for Corvane's data and confidentiality breaches (issue 3).

## 7. Push-back language
**1. Renewal term and notice (MSA 4.2, 11.3)**
Preferred: "Replace the last sentence of Section 4.2: Each Order Form will then automatically renew for successive renewal periods of twelve (12) months (each, a "Renewal Term"), unless either party gives written notice of non-renewal at least thirty (30) days before the end of the then-current term. Corvane will notify Customer in writing of the upcoming renewal, the renewal Fees and the non-renewal deadline at least thirty (30) days before that deadline; if Corvane does not, Customer may terminate the renewed term on written notice within sixty (60) days after renewal and receive a refund of prepaid Fees for the remainder of that term. Add to Section 11.3: Customer may give notice of non-renewal or termination by email to the legal-notice email address Corvane lists in the Order Form, effective on sending."
Fallback: "Renewal Terms are twelve (12) months, notice of non-renewal is due sixty (60) days before the end of the then-current term, and Customer may give that notice by email to the Corvane legal address."
Why they may accept: costs Corvane little; renewal reminders and email notice are routine asks.

**2. Renewal price (Order Form Special Term 1, MSA 3.3)**
Preferred: "Replace the last sentence of Special Term 1: Fees for any Renewal Term will not increase by more than three percent (3%) over the Fees for the same Services and quantities in the immediately preceding term, and the per-User price for the first Renewal Term will not exceed $97.85. Add to MSA Section 3.3: Any notice of increased Fees must be given at least thirty (30) days before the non-renewal deadline in Section 4.2."
Fallback: "Fees for the first Renewal Term will not exceed $106.88 per User per month (a 10% discount off the current list price of $118.75), and later increases will not exceed five percent (5%) per Renewal Term."
Why they may accept: a cap on a future renewal costs them nothing today; the fallback keeps half the discount.

**3. Liability cap and carve-outs (MSA 10.2, 10.3)**
Preferred: "Replace Section 10.2: Each party's total cumulative liability arising out of or relating to the Agreement will not exceed the greater of (a) the Fees paid or payable by Customer under the applicable Order Form in the twelve (12) months preceding the event giving rise to the claim and (b) $25,000. Add to Section 10.3: (D) Corvane's obligations under Section 9.1, and (E) Corvane's breach of Section 5.2 or Section 8, for which Corvane's total liability will not exceed three (3) times the amount in Section 10.2. Section 10.3(B) is deleted."
Fallback: "Replace Section 10.2 with: twelve (12) months' Fees paid or payable. Add to Section 10.3: Corvane's liability for breach of Section 5.2 or Section 8 will not exceed two (2) times that amount."
Why they may accept: 12 months paid-or-payable is the normal market cap; it fixes the problem of a $0 cap for most of the year.

**4. Data loss and breach costs (MSA 10.1)**
Preferred: "In Section 10.1, delete "LOSS OR CORRUPTION OF DATA,". Add: Reasonable costs of investigating and remediating a security incident caused by Corvane's breach of the Agreement, restoring Customer Data, and notifying affected individuals and regulators are direct damages and are not excluded by this Section 10.1."
Fallback: "Keep Section 10.1, but add: this exclusion does not apply to Corvane's costs of restoring Customer Data from backups or to notification costs required by law following a security incident caused by Corvane, subject to the super-cap in Section 10.3."
Why they may accept: the costs stay under a cap, so their exposure is bounded.

**5. Customer indemnity (MSA 9.2)**
Preferred: "Replace Section 9.2: Customer will defend Corvane against any third-party claim alleging that Customer Data, as provided by Customer, infringes a third party's rights or violates applicable law, or arising from Customer's breach of Section 2.3, and will pay damages finally awarded or agreed in settlement. Customer has no obligation for claims caused by Corvane's breach of the Agreement. Delete Section 10.3(B), so that Customer's obligations under this Section are subject to Section 10.2."
Fallback: "Keep the scope of Section 9.2, limit it to third-party claims, exclude claims to the extent caused by Corvane's breach of the Agreement or negligence, and make it subject to Section 10.2."
Why they may accept: mirrors their own 9.1 indemnity, which is limited to third-party claims.

**6. Usage Data and AI training (MSA 1.8, 5.3)**
Preferred: "Replace Section 1.8: "Usage Data" means aggregated statistical data about the operation and performance of the Services that does not include Customer Data and does not identify, and cannot reasonably be linked to, Customer, its Users, or its clients. Add to Section 5.3: Corvane will not use Customer Data, or any data derived from it, to train or improve artificial-intelligence or machine-learning models, or include it in benchmarking or market reports, without Customer's prior written opt-in."
Fallback: "Add to Section 5.3: Usage Data derived from Customer Data will be de-identified and aggregated with data from at least ten (10) other customers before any use, and will never include names, contact details, deal values or notes about Customer's clients."
Why they may accept: Insights can still run on properly de-identified aggregates.

**7. Data export at exit (MSA 4.6)**
Preferred: "Replace Section 4.6: For thirty (30) days following the expiration or termination of an Order Form, Corvane will make Customer Data available to Customer for export in a standard, machine-readable format (such as CSV) at no additional charge, regardless of any amounts in dispute. Corvane will then delete Customer Data within thirty (30) days and confirm deletion in writing on request."
Fallback: "Replace "fifteen (15) days" with "thirty (30) days" and replace "provided that Customer has paid all Fees and other amounts owed, including any amounts that become due under Section 4.5" with "provided that Customer has paid all undisputed Fees for Services provided through the date of termination"."
Why they may accept: costs them almost nothing; holding data hostage is hard to defend in writing.

**8. Non-cancellable commitment (Order Form Special Term 3)**
Preferred: "Replace Special Term 3: Notwithstanding Section 4.4 of the MSA, Customer may not terminate this Order Form for convenience during the Initial Term. Nothing in this Special Term limits either party's rights under Section 4.3 of the MSA. During any Renewal Term, Customer may terminate for convenience on sixty (60) days' written notice under Section 4.4 and Section 4.5 will not apply."
Fallback: "Replace Special Term 3: Notwithstanding Section 4.4 of the MSA, Customer may not terminate this Order Form for convenience during the Initial Term. Nothing in this Special Term limits either party's rights under Section 4.3 of the MSA."
Why they may accept: they keep the 24-month commitment they priced; you only clarify the cause exit and the renewals.

**9. Acceleration (MSA 4.5)**
Preferred: "Replace Section 4.5: Upon any termination of an Order Form, Customer owes only Fees for Services provided through the effective date of termination. No unpaid Fees for the remainder of the term become due."
Fallback: "Section 4.5 applies only if Corvane terminates under Section 4.3 for Customer's uncured failure to pay undisputed Fees, and is limited to the lesser of the remaining Fees and three (3) months of Fees."
Why they may accept: with Special Term 3 they are already protected against you walking away; acceleration adds little for them.

**10. Seats (Order Form Special Term 2)**
Preferred: "Replace the last two sentences of Special Term 2: Customer may add seats at any time at $95.00 per User per month for the remainder of the Initial Term, coterminous with this Order Form. Customer may reduce seat quantities, to no fewer than ten (10), effective at the start of any Renewal Term by notice before the non-renewal deadline in Section 4.2."
Fallback: "Added seats during the Initial Term are priced at $95.00 per User per month. Customer may reduce seat quantities at the start of any Renewal Term."
Why they may accept: pricing added seats at your contract rate is standard; reductions only at renewal do not hurt their current-term revenue.

**11. Policy changes (MSA 11.5)**
Preferred: "Add to Section 11.5: No update will materially reduce Corvane's obligations, the Services' functionality, security or service levels, or Customer's rights during the current term. Corvane will email Customer at least thirty (30) days before any update to the SLA or DPA takes effect."
Fallback: "If an update to a policy is materially adverse to Customer, Customer may terminate the affected Order Form on written notice within thirty (30) days after the update and receive a refund of prepaid Fees for the unused period."
Why they may accept: it only stops them weakening terms mid-term.

**12. SLA remedy (MSA 6.2)**
Preferred: "Add to Section 6.2: If the Services fail to meet the availability commitment in the SLA in any three (3) months in a rolling twelve (12)-month period, Customer may terminate the affected Order Form under Section 4.3 without a cure period and receive a refund of prepaid Fees for the unused period. Credits are applied automatically to the next invoice."
Fallback: "Add to Section 6.2: Repeated failure to meet the SLA in three (3) consecutive months is a material breach for purposes of Section 4.3."
Why they may accept: they only pay out if they fail badly and repeatedly.

**13. Notices (MSA 11.3)**
Preferred: "Replace the last sentence of Section 11.3: Notices to Corvane may also be sent by email to the legal-notice email address Corvane lists in the Order Form and are effective on sending. Notices of Fee increases, non-renewal, breach, suspension or policy changes to Customer must be sent by email to ops@harlowfinch.example and to the email address of the individual who signs this Order Form for Customer; in-app messages alone are not notice."
Fallback: "Notices to Corvane sent by email to the legal-notice email address Corvane lists in the Order Form are effective when Corvane acknowledges receipt, which it will do within two (2) business days."
Why they may accept: it is administrative and makes notices symmetric.

**14. IP indemnity (MSA 9.1)**
Preferred: "Add to Section 9.1: If the Services become, or in Corvane's opinion are likely to become, the subject of such a claim, Corvane will procure the right for Customer to continue using them, modify them to be non-infringing, or terminate the affected Order Form and refund prepaid Fees for the unused period. Add to Section 10.3: (D) Corvane's obligations under Section 9.1."
Fallback: "Add the procure / modify / refund remedy to Section 9.1, and cap Corvane's obligations under Section 9.1 at three (3) times the amount in Section 10.2."
Why they may accept: these are the standard remedies in most vendor IP indemnities.

**15. Breach notice (nice-to-have; MSA 5.2)**
Preferred: "Add to Section 5.2: Corvane will notify Customer without undue delay, and in any event within seventy-two (72) hours, after confirming a security incident affecting Customer Data, and will provide its most recent SOC 2 Type II report on request."
Fallback: "Corvane will notify Customer of any confirmed security incident affecting Customer Data within five (5) business days."

**16. Disputed invoices (nice-to-have; MSA 3.2)**
Preferred: "Add to Section 3.2: Interest does not accrue on amounts Customer disputes in good faith and in writing before the due date."
Fallback: "Interest on disputed amounts starts only after the dispute is resolved in Corvane's favour."

## 8. Fine to accept
- **4.3 Termination for cause:** mutual 30-day cure with a refund if you terminate. Good.
- **7.1-7.2 Warranty and disclaimer:** a real performance warranty with a fix-or-terminate remedy; the disclaimer is standard.
- **3.4 Suspension:** only for undisputed amounts over 30 days late, after 10 days' written notice. Benign.
- **3.5 Usage audit:** remote, yearly, 15 days' notice, excess billed at the Order Form rate. Benign.
- **5.4 Feedback:** suggestions only, excludes your data. Standard.
- **8 Confidentiality:** mutual, 3 years plus trade secrets. Standard.
- **11.1 Delaware law and courts:** no arbitration, fee shifting or class waiver. Inconvenient for Portland but low risk.
- **11.2 Assignment:** mutual with a merger exception. Standard.
- **11.6 Publicity:** neither side uses the other's name without consent. Better than usual.
- **2.2-2.3 Users and restrictions:** seats can be reassigned; standard use restrictions.
- **3.1, 3.6 Non-refundable fees and taxes:** standard, given 4.3 provides an express refund.
- **11.4, 11.7, 2.4 Force majeure, entire agreement, precedence:** standard on their face.

## 9. Documents referenced but not provided
- Acceptable Use Policy, Service Level Agreement, Data Processing Addendum (MSA 1.2, at corvane.com/legal). Not reviewed. Corvane can change all three by posting (11.5). The DPA holds the only security commitment (5.2) and probably the breach-notice and subprocessor terms; the SLA holds the uptime number and the credits that are your sole remedy (6.2). Ask for current copies before signing.
- Documentation (MSA 1.4), "as updated from time to time". The 7.1 warranty is measured against it.

## 10. Coverage map
| Part | Sec. | Topic | Status | Note |
|---|---|---|---|---|
| MSA | 1.2 | Agreement incl. policies as updated | Flag | Issue 11 |
| MSA | 1.3, 1.8 | Customer Data / Usage Data | Flag | Issue 6 |
| MSA | 1.6, 1.7 | Services exclude integrations | Flag | Covered by issue 5 |
| MSA | 3.2 | Interest | Flag | Issue 16 |
| MSA | 3.3 | Renewal pricing | Flag | Issue 2 |
| MSA | 4.2 | Renewal | Flag | Issue 1 |
| MSA | 4.4 | Termination for convenience | Flag | Removed by Special Term 3 (issue 8) |
| MSA | 4.5 | Acceleration | Flag | Issue 9 |
| MSA | 4.6 | Data retrieval | Flag | Issue 7 |
| MSA | 5.2 | Security | Flag | Issue 15 |
| MSA | 5.3 | Usage Data license | Flag | Issue 6 |
| MSA | 5.5 | Third-Party Integrations | Flag | Issue 5 |
| MSA | 6.1, 6.2 | SLA, sole remedy | Flag | Issue 12 |
| MSA | 9.1 | Corvane IP indemnity | Flag | Issue 14 |
| MSA | 9.2 | Customer indemnity | Flag | Issue 5 |
| MSA | 10.1-10.3 | Liability | Flag | Issues 3, 4 |
| MSA | 11.3 | Notices | Flag | Issues 1, 13 |
| MSA | 11.5 | Policy changes | Flag | Issue 11 |
| Order Form | 1 | Introductory Pricing | Flag | Issue 2 |
| Order Form | 2 | Seat Commitment | Flag | Issue 10 |
| Order Form | 3 | Commitment (non-cancellable) | Flag | Issue 8 |
| Order Form | 4 | Insights Add-On | Flag | Issue 6 |

MSA accepted / n.a.: preamble, 1, 1.1, 1.4 (noted in section 9), 1.5, 1.9, 2, 2.1-2.4, 3, 3.1, 3.4-3.6, 4, 4.1, 4.3, 4.7, 5, 5.1, 5.4, 6, 7, 7.1-7.2, 8, 8.1-8.2, 9, 9.3, 10, 11, 11.1, 11.2, 11.4, 11.6, 11.7.
Order form fields checked and consistent with the MSA: Order Form No., Customer, address, Administrative and Billing Contact (receives Corvane's email notices under 11.3), Account Executive (notices to the AE are not effective under 11.3), Start Date, Initial Term (drives the 24-month renewal), Governing Agreement (v2026.3 matches), subscription table and totals (arithmetic checked), Billing (matches 3.2), signature block (unsigned, undated).

## 11. Email to the vendor
Subject: Order Form CV-2026-04418 - requested changes before signature

Hi Dana,

We would like to sign for January 1. Before we do, we need these changes, in priority order:

1. Renewal (MSA 4.2, 11.3): 12-month renewal terms, a 30-day non-renewal window, a written reminder before the deadline, and email accepted as notice to Corvane.
2. Renewal pricing (Order Form Special Term 1, MSA 3.3): a cap of 3% on renewal increases, and any price notice given before our non-renewal deadline.
3. Liability (MSA 10.2, 10.3): a cap of 12 months' fees paid or payable, a higher cap for Corvane's security and confidentiality obligations, and Corvane's IP indemnity outside the cap.
4. Data loss (MSA 10.1): breach-response and data-restoration costs caused by Corvane treated as direct damages.
5. Our indemnity (MSA 9.2): limited to third-party claims about our data or our misuse, excluding claims caused by Corvane, and subject to the cap.
6. Usage Data (MSA 1.8, 5.3): no AI training or third-party reports using our customer data or data derived from it without our opt-in.
7. Data export (MSA 4.6): 30 days to export in CSV, not conditioned on disputed amounts.
8. Commitment (Special Term 3): confirm it applies to the Initial Term only and does not limit Section 4.3.
9. Acceleration (MSA 4.5): remove it, or limit it to unpaid undisputed fees.
10. Seats (Special Term 2): added seats at $95 during the term, and reductions allowed at renewal.
11. Policies (MSA 11.5, 6.2): no mid-term changes that reduce our rights, and a termination right for repeated SLA misses.
12. Notices (MSA 11.3): price, breach and policy notices by email to us, not in-app only.

Could you also send the current SLA, DPA and Acceptable Use Policy? We can send marked-up language for any of the above.

Thanks,
[Name]
Harlow & Finch Design Co.

---
Not legal advice: this is a structured review to help you negotiate. For high-value or unusual deals, have a lawyer look at the must-fix items.
