# Contract review: Corvane CRM - Order Form CV-2026-04418

Reviewed: Corvane Master Subscription Agreement Version 2026.3 (MSA) and Order Form CV-2026-04418, both in input/agreement.md. Not in the file and not reviewed: the Acceptable Use Policy, Service Level Agreement (SLA) and Data Processing Addendum (DPA), which the MSA pulls in from corvane.com/legal. Not a substitute for a lawyer; where a call depends on law in your state, this says so.

## Bottom line
Do not sign as-is. The Year 1-2 price itself (20% off list) is not the problem; four things will actually hurt. (1) If you miss a courier-only deadline of **October 2, 2028**, you are locked into another **24 months at full list price with no cap** - about **$39,000** at today's list - and you only learn the new price after that deadline has passed (Issues 1-2). (2) Corvane's liability for anything, including losing or leaking your client data, is **$0 for about 18 of the 24 months** (assuming you pay each annual invoice on its due date), while your own indemnity to Corvane has no limit (Issues 3-4). (3) Corvane owns, can train AI on, and can put into benchmark reports made available to third parties, anything "derived from" your CRM data, forever (Issue 5). (4) There is no way out mid-term, seats can never be reduced, and if Corvane ends the contract for your breach it can demand all remaining fees and keep your data until you pay (Issues 6-7). Fix those, get the three missing policy documents, and this is a reasonable deal. The Start Date is January 1, 2027, so raise these now.

## Key dates
Term runs January 1, 2027 to December 31, 2028 (24 months from the Start Date). "At least ninety (90) days before the end" is counted back from December 31, 2028.

| Date | What happens | Source |
|------|--------------|--------|
| 2027-01-01 | First invoice ($17,580) issued | Order Form, Billing |
| 2027-01-31 | First invoice due (Net 30) | MSA 3.2 |
| 2028-01-01 | Year 2 invoice ($16,080) issued (annual in advance; date inferred) | MSA 3.2 |
| 2028-09-25 | Suggested latest day to send your non-renewal notice by overnight courier or certified mail, so it is delivered with margin | MSA 11.3 |
| **2028-10-02 (Mon)** | **Last day for Corvane to receive written non-renewal notice, by overnight courier or certified mail (return receipt requested) to Corvane Software, Inc., Attn: Legal Department, 410 Harrow Street, Suite 900, Austin, TX 78701. Email does not count.** Miss it and the contract renews for 24 months | MSA 4.2, 11.3 |
| 2028-12-02 | Last day Corvane may tell you the renewal price (61 days after you can no longer leave) | MSA 3.3 |
| 2028-12-31 | Initial Term ends | MSA 4.2; Order Form Initial Term |
| 2029-01-15 | Last day to export your data after expiry (15 days), and only if every invoice is paid | MSA 4.6 |
| 2030-10-02 | Non-renewal deadline for the first Renewal Term (if you renew) | MSA 4.2 |

## Money at stake
| Scenario | Cost | Arithmetic | Source |
|----------|------|------------|--------|
| Contract value as signed | $33,660 | Year 1 $17,580 + Year 2 $16,080 ($13,680 CRM + $2,400 Insights + $1,500 onboarding in Year 1) | Order Form fee table |
| Missed deadline: 24-month renewal at today's list | about $39,000 | 12 seats x $118.75 x 12 = $17,100 + Insights $2,400 (assumed unchanged; the contract gives no list price for it) = $19,500/yr x 2. That is $3,420/yr (+21%) over Year 2; no ceiling if list rises | Order Form Special Term 1; MSA 4.2 |
| Acceleration if Corvane terminates for your breach before you pay the first invoice | $33,660 due at once | all unpaid Fees for the term: $17,580 + $16,080 | MSA 4.5 |
| Acceleration later in Year 1 (Year 1 already paid) | $16,080 due at once | Year 2 invoice | MSA 4.5 |
| Corvane's liability cap, January 2027 (before you pay) | $0 | fees paid in prior 3 months = $0 | MSA 10.2 |
| Corvane's liability cap, February-April 2027 | $17,580 | your Jan 31 payment falls in the 3-month look-back | MSA 10.2 |
| Corvane's liability cap, month 12 (December 2027) and last month (December 2028) | $0 | no payment in the preceding 3 months under annual billing | MSA 10.2 |
| Your liability to Corvane under your indemnity | unlimited | carved out of the cap | MSA 9.2, 10.3(B) |
| Headcount drops from 12 to 9 during a renewal | $8,550 for seats nobody uses | 3 x $118.75 x 12 x 2 years | Order Form Special Term 2 |

## Must-fix (push back before signing)

### 1. 24-month auto-renewal, 90-day deadline, courier-only notice
- **Where:** MSA 4.2 with 11.3; Order Form Initial Term
- **What it says:** "renewal periods equal in length to the Initial Term"; notice "at least ninety (90) days before the end"; notices to Corvane "sent by email ... are not effective."
- **What it means for you:** the contract renews for another full 24 months unless a courier or certified letter reaches Corvane's legal department in Austin by October 2, 2028. An email, an in-app message or telling your account executive does nothing. Corvane, by contrast, can notify you by email - including a breach notice that starts the 30-day cure clock under 4.3 and can end in termination and acceleration (Issue 6) - so watch ops@harlowfinch.example. Some states restrict automatic renewals made without a reminder; do not rely on that.
- **Worst case:** about $39,000 for 2029-2030 at today's list (see Money at stake), with no exit (Issue 6).
- **Ask for:** 12-month renewals, a 30-day window, email notice valid, and a reminder from Corvane.
> Replace the last sentence of MSA Section 4.2 with: "Each Order Form will then automatically renew for successive renewal periods of twelve (12) months (each, a "Renewal Term"; the Initial Term together with all Renewal Terms, the "Subscription Term"), unless either party gives notice of non-renewal at least thirty (30) days before the end of the then-current term. Corvane will email Customer's administrative contact a renewal reminder, stating the renewal date and renewal Fees, at least thirty (30) days before the non-renewal deadline; if it does not, Customer may give notice of non-renewal at any time before the renewal date."
> Add to MSA Section 11.3: "Notwithstanding the foregoing, Customer may also give notice of non-renewal, termination or breach by email to the Corvane Account Executive named on the Order Form, effective on sending. Corvane will send any notice of breach or termination to Customer both by email and by courier to Customer's address on the Order Form."
- **Fallback:** keep 90 days but make renewals 12 months, with email notice and the reminder sentence.

### 2. Renewal at uncapped list price, announced after the deadline
- **Where:** Order Form Special Term 1 (wins over the MSA under MSA 2.4); MSA 3.3
- **What it says:** "Renewal Terms will be invoiced at Corvane's then-current list price"; price notice "at least thirty (30) days before the start of that Renewal Term."
- **What it means for you:** the 20% discount disappears at renewal and the list price has no ceiling. Corvane can tell you the price as late as December 2, 2028, which is two months after you lost the right to leave. Special Term 1 arguably lets Corvane skip the notice altogether, because it sets the renewal price on its own.
- **Worst case:** Year 3 CRM line goes from $13,680 to $17,100 (+25%) at today's list, $3,420 a year more in total; every further 10% list rise adds $1,710 a year.
- **Ask for:** keep the $95 rate into renewals with a 5% cap, and price notice before the cancel-by date.
> Replace the second sentence of Order Form Special Term 1 with: "The per-User price above applies to the Initial Term and to all Renewal Terms, subject only to an increase of no more than five percent (5%) per Renewal Term over the Fees for the immediately preceding term. Corvane will give Customer notice of any increase at least thirty (30) days before the non-renewal deadline in Section 4.2 of the MSA, or the increase will not apply to that Renewal Term."
- **Fallback:** list price minus 20% at renewal, capped at the lesser of CPI and 7%.

### 3. Liability cap is $0 for most of the term, and data loss is excluded
- **Where:** MSA 10.2, 10.1, 10.3 (with the annual billing in 3.2 and Order Form, Billing)
- **What it says:** cap is "THE FEES PAID BY CUSTOMER UNDER THE APPLICABLE ORDER FORM IN THE THREE (3) MONTHS PRECEDING THE EVENT"; 10.1 excludes "LOSS OR CORRUPTION OF DATA"; the carve-outs in 10.3 that matter favour Corvane.
- **What it means for you:** you pay once a year, so the 3-month look-back holds a payment only about 3 months out of 12. The rest of the time Corvane's total liability is $0. Even then, losing or corrupting your client database is excluded outright. Corvane's IP indemnity to you (9.1) is not carved out, so it sits under the same $0 cap, while your obligations (fees and your indemnity) are uncapped. The cap and 10.3(C) read as mutual, but the carve-outs that matter all favour Corvane.
- **Worst case:** Corvane leaks or wipes your client records in December 2027: recovery $0. Best month of the term: $17,580.
- **Ask for:** a 12-months-paid-or-payable cap with a floor ($25,000 is my suggested opening, about 1.4x Year 1 fees of $17,580), Corvane's indemnity and data/confidentiality breaches outside it or under a super-cap, and data-breach costs treated as direct damages.
> Replace MSA Section 10.2 with: "EACH PARTY'S TOTAL CUMULATIVE LIABILITY ARISING OUT OF OR RELATING TO THE AGREEMENT WILL NOT EXCEED THE GREATER OF (A) THE FEES PAID AND PAYABLE UNDER THE APPLICABLE ORDER FORM IN THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM AND (B) $25,000. CORVANE'S LIABILITY FOR BREACH OF SECTION 5.2 OR SECTION 8.1 IS SUBJECT TO A SEPARATE CAP OF THREE (3) TIMES THAT AMOUNT."
> In MSA Section 10.3, replace "(B) CUSTOMER'S OBLIGATIONS UNDER SECTION 9.2," with "(B) EACH PARTY'S OBLIGATIONS UNDER SECTION 9," and add "OR (D) A PARTY'S GROSS NEGLIGENCE, WILFUL MISCONDUCT OR FRAUD." (This one edit also covers Issue 4.)
> Add to MSA Section 10.1: "The following are direct damages and are not excluded by this Section 10.1: costs of breach notification, forensic investigation, credit monitoring and regulatory fines to the extent caused by Corvane's breach of the Agreement, and costs of restoring or recreating lost Customer Data."
- **Fallback:** keep the base as fees paid and payable in the twelve months before the event, with no floor and no super-cap, but keep the carve-outs for 9.1 and data-restoration costs.

### 4. Your indemnity to Corvane is unlimited and covers ordinary use
- **Where:** MSA 9.2 with 10.3(B) and 5.5
- **What it says:** "any and all claims, losses, damages, fines, penalties, costs, and expenses ... arising out of or relating to (a) Customer Data, (b) Customer's or any User's use of the Services, or (c) any Third-Party Integration enabled by Customer."
- **What it means for you:** this is not limited to lawsuits by outsiders, it has no exception for Corvane's own fault, and it is uncapped. If Corvane's security fails and your clients sue Corvane, that claim "relates to Customer Data" and you would have to pay Corvane's costs, while your claim back is capped at $0-$17,580 (Issue 3). Because "losses" and "attorneys' fees" are included, Corvane could also argue it covers Corvane's own legal fees in a dispute with you.
- **Worst case:** open-ended; a single client data-breach claim could exceed your total contract value.
- **Ask for:** third-party claims only, caused by your content or your breach of the use restrictions, and capped.
> Replace MSA Section 9.2 with: "9.2 By Customer. Customer will defend Corvane against any third-party claim to the extent arising from Customer Data or Customer's breach of Section 2.3, and will pay any damages finally awarded or agreed in settlement, except to the extent the claim arises from Corvane's breach of the Agreement or negligence."
> Use the single Section 10.3 edit in Issue 3, which puts both indemnities outside the cap on equal terms.
- **Fallback:** keep 9.2's three triggers, but limit it to third-party claims and exclude claims caused by Corvane's breach.

### 5. Corvane owns, can share and can train AI on data derived from your CRM
- **Where:** MSA 1.8, 1.3, 5.3, survival in 4.7; Order Form Special Term 4
- **What it says:** Usage Data includes "data derived from Customer Data, whether in aggregated, de-identified, statistical, or other form"; Corvane may "distribute, and disclose Usage Data for any lawful business purpose, including to develop, train, and improve machine learning models and to prepare benchmarking and market reports made available to third parties".
- **What it means for you:** "or other form" means the derived data need not be aggregated or anonymised. Anything that counts as Usage Data stops being Customer Data, so it falls outside confidentiality (8.1), security (5.2) and export (4.6). Corvane owns it, the licence is "perpetual, irrevocable", it survives termination, and the only limit is not naming you as the source. Your clients, deal sizes and pipeline can feed Corvane's models and the industry benchmarks it sells to others (the Insights Add-On you are buying is built this way).
- **Worst case:** information about your clients and pricing appears in benchmarks available to competitors; it can never be recalled.
- **Ask for:** Usage Data limited to non-identifying operational statistics, and no AI training on your data without opt-in.
> Replace MSA Section 1.8 with: ""Usage Data" means aggregated statistical data about the operation and performance of the Services that does not include Customer Data and cannot be used to identify Customer, its Users, or any person or organization whose information is in Customer Data."
> Add to MSA Section 5.3: "Corvane will not use Customer Data, or outputs generated from it, to train or improve any machine-learning or AI model, and will not permit any third party to do so, without Customer's prior written opt-in. Usage Data may be included in benchmarking or market reports only if combined with data from at least ten (10) other customers." (Ten is my suggested opening.)
- **Fallback:** keep Corvane's rights in aggregated data, but delete "or other form" and the ML-training words, and add the opt-in sentence.

### 6. No exit for 24 months (or ever, across renewals), seats can never be reduced, and fees accelerate
- **Where:** Order Form Special Terms 2 and 3 (win over the MSA under 2.4); MSA 4.4, 4.5, 4.2 ("Subscription Term" includes all Renewal Terms)
- **What it says:** "Notwithstanding Section 4.4 of the MSA, Customer may not terminate this Order Form for convenience, and this Order Form is non-cancellable for the Subscription Term"; "Seat quantities may not be reduced during the Subscription Term"; on any early termination other than yours for cause, "all unpaid Fees for the remainder of the then-current term will become immediately due".
- **What it means for you:** Special Term 3 deletes the MSA's 60-day exit. Because "Subscription Term" means the Initial Term plus every renewal, both the lock and the 12-seat floor carry into every renewal; the only way to shrink is not to renew. If Corvane terminates for a breach by you (for example a disputed invoice it treats as unpaid), the whole remaining term becomes due at once and outside the liability cap (10.3(A)). "Non-cancellable" is loose enough that Corvane could argue it limits your for-cause exit too. Even the MSA's original 60-day exit (4.4) was worth little, because 4.5 makes all remaining fees due on a convenience exit; restoring 4.4 only helps if 4.5 changes too.
- **Worst case:** $33,660 due at once if terminated before the first invoice is paid; $16,080 later in Year 1; in a renewal at list, up to $19,500 per remaining year. Three unused seats in a renewal: $8,550.
- **Ask for:** lock and seat floor limited to the Initial Term, seat reductions at renewal, acceleration only for undisputed non-payment.
> Replace Order Form Special Term 3 with: "Customer may not terminate this Order Form for convenience during the Initial Term. Nothing in this Special Term limits Customer's rights under Sections 4.2, 4.3 or 7.1 of the MSA."
> In Order Form Special Term 2, replace "during the Subscription Term" with "during the Initial Term; Customer may reduce seat quantities effective at the start of any Renewal Term", and replace "at the then-current per-User rate" with "at the per-User price in this Order Form".
> Replace MSA Section 4.5 with: "4.5 Effect of Early Termination. If Corvane terminates an Order Form under Section 4.3 because Customer failed to pay undisputed Fees, the unpaid Fees for the then-current twelve-month billing period will become due. No other Fees accelerate on termination."
- **Fallback:** keep the Initial Term lock, but restore MSA 4.4 from each Renewal Term onward and limit acceleration to the current billing year.

### 7. Your data can be held until you pay disputed or accelerated fees, then deleted after 15 days
- **Where:** MSA 4.6 with 4.5, 3.4, 10.1
- **What it says:** export for "fifteen (15) days" and only "provided that Customer has paid all Fees and other amounts owed, including any amounts that become due under Section 4.5", in "Corvane's standard export format"; then Corvane "may delete it".
- **What it means for you:** if Corvane terminates and accelerates (Issue 6), you get nothing back until the accelerated sum is paid, disputed or not. Even on a clean expiry, 15 days is short, the format is unspecified, and loss of data is excluded from damages (10.1). There is no export right during a suspension.
- **Worst case:** your client history and pipeline are deleted on January 16, 2029 (after a clean expiry) or 15 days after a disputed termination, with $16,080-$33,660 still claimed.
- **Ask for:** 30 days, any termination, no payment condition, machine-readable format, deletion confirmation.
> Replace MSA Section 4.6 with: "4.6 Retrieval of Customer Data. For thirty (30) days after any expiration or termination of an Order Form, however caused, Corvane will make all Customer Data available to Customer for export in a standard machine-readable format (such as CSV) at no additional charge. Corvane will then delete Customer Data and confirm deletion in writing on request, except for copies in routine backups, which remain subject to Section 8.1 until overwritten."
- **Fallback:** 30 days, with the payment condition limited to undisputed Fees for periods before termination.

### 8. The SLA, DPA and AUP are unseen and Corvane can change them by posting
- **Where:** MSA 1.2, 11.5, 5.2, 6.1, 6.2
- **What it says:** policies "as updated from time to time"; "Updated policies are effective upon posting, and Customer's continued use of the Services after posting constitutes acceptance."
- **What it means for you:** your entire uptime promise (6.1) and your entire security commitment (5.2 says "as described in the DPA") live in documents you have not seen and Corvane can rewrite at any time while you are locked in (Issue 6). A new AUP rule you breach could lead to termination and acceleration. The same goes for the Documentation (1.4, "as updated from time to time"), the yardstick for Corvane's only performance warranty (7.1): Corvane can edit the promise away.
- **Worst case:** SLA credits cut to near zero or security commitments weakened mid-term, with no right to leave.
- **Ask for:** attach the current versions, and no mid-term change that reduces your rights.
> Replace the second sentence of MSA Section 11.5 with: "No update will materially reduce Corvane's obligations or Customer's rights under the SLA or DPA, or add material obligations for Customer under the Acceptable Use Policy, during the then-current term, and no update to the Documentation will materially reduce the functionality of the Services during the then-current term; for any such update, the version in effect on the Order Form date applies until the next Renewal Term. Corvane will email Customer at least thirty (30) days before any update takes effect."
- **Fallback:** keep updates, but give you a right to terminate with a refund of prepaid Fees within 30 days of a materially adverse update.

### 9. No data-breach notice duty in the documents provided
- **Where:** absent from the MSA and Order Form (searched: breach, incident, notify, notification, unauthorized, security); MSA 5.2 points to the DPA, which was not provided
- **What it says:** security is only "safeguards designed to protect the security and confidentiality of Customer Data, as described in the DPA."
- **What it means for you:** nothing in the papers you would sign obliges Corvane to tell you, or tell you quickly, if your client data is exposed. The DPA may say something, but it ranks below the MSA (2.4) and can be changed (Issue 8).
- **Worst case:** you learn of a leak of your clients' data from a client, weeks later.
- **Ask for:** a 48-hour notice duty and a yearly security report, in the MSA.
> Add to MSA Section 5.2: "Corvane will notify Customer without undue delay, and in any event within forty-eight (48) hours after becoming aware of any unauthorized access to or loss of Customer Data, and will provide the information Customer reasonably needs to notify affected persons. Corvane will not materially reduce these safeguards during the Subscription Term and will provide its most recent SOC 2 Type II report or ISO 27001 certificate (whichever it holds) on request once a year. This Section 5.2 survives for as long as Corvane holds Customer Data."
- **Fallback:** 72 hours.

### 10. SLA credits are your only remedy for outages, with no exit for chronic downtime
- **Where:** MSA 6.1, 6.2, with Issue 6
- **What it says:** "commercially reasonable efforts"; credits are "Customer's sole and exclusive remedy for any unavailability of the Services."
- **What it means for you:** availability is only a "commercially reasonable efforts" promise and credits are the only remedy, so repeated outages are arguably not a breach you can terminate for under 4.3 or 7.1. You get a small credit (amount unknown; the SLA is not provided), no right to leave, and you keep paying for the full term (Issue 6).
- **Worst case:** months of poor availability while you still owe up to $16,080 a year.
- **Ask for:** a termination right for repeated misses.
> Add to MSA Section 6.2: "Service credits are applied automatically. If Corvane fails to meet the availability commitment in the SLA in any three (3) months within a six (6) month period, Customer may terminate the affected Order Form under Section 4.3 and receive the refund described there."
- **Fallback:** the same right after four misses in any twelve months.

### 11. Added seats priced at "then-current" rate
- **Where:** Order Form Special Term 2 versus MSA 3.5
- **What it says:** "Customer may add seats at any time at the then-current per-User rate"
- **What it means for you:** a new hire's seat may cost list ($118.75) rather than your $95, and it is then locked in (Issue 6); the audit clause (3.5) prices excess seats at the Order Form rate, so the two disagree.
- **Worst case:** 3 added seats: $4,275 a year instead of $3,420 ($855 a year more).
- **Ask for:** the Order Form price for added seats (covered by the Special Term 2 language in Issue 6).
> In Order Form Special Term 2, replace "at the then-current per-User rate" with "at the per-User price in this Order Form".
- **Fallback:** list price minus 20%.

## Should-fix

### 12. Outputs and configurations are not "Customer Data"
- **Where:** MSA 1.3, 1.8, 4.6
- **What it says:** Customer Data is data "submitted by or on behalf of Customer", "excluding Usage Data."
- **What it means for you:** reports, forecasts, custom fields and pipeline setups you build are not clearly "submitted", so they may fall into Corvane-owned Usage Data and outside the export right.
- **Worst case:** at exit you get only raw records, not the configuration and reporting you built over two years.
- **Ask for:** include them.
> Add to the end of MSA Section 1.3: "Customer Data includes Customer's configurations, custom fields, templates, workflows, reports and other outputs generated by the Services from Customer Data."
- **Fallback:** include them in the export right in Section 4.6 only.

### 13. Subprocessors, data location and DPA precedence not addressed
- **Where:** MSA 5.1 (licence to Corvane "and its Affiliates"), 2.4 (DPA ranks last); subprocessors absent (searched: subprocessor, subcontract, location, hosting, transfer)
- **What it says:** "Customer grants Corvane and its Affiliates a non-exclusive license to host, copy, transmit, and process Customer Data"
- **What it means for you:** your clients' personal data can go to any Corvane group company or vendor anywhere without notice, and the DPA loses to the MSA in any conflict.
- **Worst case:** a new processor or offshore move you cannot object to, during a term you cannot exit.
- **Ask for:** a subprocessor list with notice and an objection right; DPA controls for personal data.
> Add to MSA Section 5.1: "Corvane will maintain a list of its subprocessors, give Customer at least thirty (30) days' notice before adding one, and if Customer reasonably objects and the parties cannot resolve it, Customer may terminate the affected Order Form and receive a refund of prepaid Fees for the remainder of the term."
> Add to MSA Section 2.4: "Notwithstanding the foregoing, the DPA controls over this MSA with respect to the processing of personal data."
- **Fallback:** notice of new subprocessors by email, without the termination right.

## Nice-to-have

### 14. Onboarding has no scope or completion date
- **Where:** Order Form fee table ("Guided Onboarding (one-time)", $1,500); MSA 3.1 (non-refundable)
- **What it means for you:** you pay $1,500 up front and fees start January 1, 2027 whether or not onboarding is done.
> Add to the Order Form: "Guided Onboarding will be completed by February 15, 2027, covering data import from Customer's existing system and configuration for twelve (12) Users; if not completed by then, Corvane will refund the $1,500 onboarding fee." The date and scope are my suggested opening; match them to what Corvane promised in the sale.
- **Fallback:** invoice the onboarding fee on completion.

### 15. IP indemnity lacks trade secrets and a refund option
- **Where:** MSA 9.1
- **What it says:** "patent, copyright, or trademark"
> Add to MSA Section 9.1: "This Section also covers misappropriation of trade secrets. If the Services are or may be enjoined, Corvane will procure the right for Customer to continue using them, modify them to be non-infringing, or terminate the affected Order Form and refund prepaid Fees for the remainder of the term."
- **Fallback:** the refund sentence only.

### 16. No invoice dispute process
- **Where:** MSA 3.2 (interest on all "Overdue amounts"), 3.4 refers to "undisputed" amounts but there is no way to dispute
> Add to MSA Section 3.2: "Customer may dispute an invoice in good faith by email to Corvane within thirty (30) days of receipt; interest does not accrue on disputed amounts while the parties work to resolve the dispute."
- **Fallback:** interest on disputed amounts only if the dispute is resolved in Corvane's favour.

### 17. Confidentiality of your data ends 3 years after termination, with no deletion duty
- **Where:** MSA 8.1, 4.6 ("may delete")
> Add to MSA Section 8.1: "Obligations for Customer Data continue for as long as Corvane or its Affiliates hold it."
- **Fallback:** covered if the deletion sentence in Issue 7 is accepted.

### 18. Cyber insurance
- **Where:** absent (searched: insurance, cyber, coverage)
> Add to the MSA: "Corvane will maintain cyber liability insurance of at least $2,000,000 per claim during the Subscription Term and provide a certificate on request." (The amount is my suggested opening.)
- **Fallback:** a certificate of whatever cover Corvane holds.

### 19. Delaware courts
- **Where:** MSA 11.1. You are in Oregon; a dispute means Delaware lawyers. There is no arbitration, jury waiver or shortened claims period, so this is low risk.
> Replace the second sentence of MSA Section 11.1 with: "Any dispute may be brought in the state or federal courts located in the defendant's home state."
- **Fallback:** accept as written.

## Fine to accept
- **Interest at 1% a month, Net 30, annual billing in advance, taxes on you** (MSA 3.2, 3.6): market.
- **Suspension for non-payment** (MSA 3.4): only undisputed amounts over 30 days late, after 10 days' written notice - the benchmark position.
- **Usage audit** (MSA 3.5): once a year, remote, 15 days' notice, excess seats at your Order Form rate and only going forward.
- **Termination for cause** (MSA 4.3): mutual, 30-day cure, refund of prepaid Fees when you terminate - market.
- **Warranty** (MSA 7.1, 7.2): fix-it-or-terminate-with-refund through 4.3 is the market structure; the disclaimer of implied warranties alongside it is standard. It is only as good as the Documentation it measures against (Issue 8) and does not reach outages (Issue 10).
- **Mutual waiver of lost profits and indirect damages** (MSA 10.1): standard, once the data-loss carve-back in Issue 3 is added.
- **IP indemnity structure** (MSA 9.1): covers the Services "as provided by Corvane" with no broad exclusions; only the cap (Issue 3) and the small gaps in Issue 15 need work.
- **Use restrictions** (MSA 2.3) and **Feedback** (MSA 5.4): standard, and Feedback expressly excludes your data.
- **Seat reassignment** (MSA 2.2): helps you; a departing employee's seat moves to a new hire at no cost.
- **Assignment** (MSA 11.2): mutual, with a merger/sale exception for both sides.
- **Publicity** (MSA 11.6): neither side uses the other's name without written consent.
- **Force majeure, entire agreement, purchase-order terms void** (MSA 11.4, 11.7): boilerplate; force majeure does not excuse payment.
- **Third-Party Integrations** (MSA 5.5): Corvane not being responsible for an outside provider you choose to connect is market, once your indemnity for them is narrowed (Issue 4).

## Not reviewed
- **Service Level Agreement** (corvane.com/legal): sets the uptime promise and the credits that are your only outage remedy. Could make Issue 10 better or worse. Ask for the current version attached.
- **Data Processing Addendum** (corvane.com/legal): holds the entire security commitment and may contain breach-notice and subprocessor terms (Issues 9, 13). Ask for it attached and to control for personal data.
- **Acceptable Use Policy** (corvane.com/legal): adds rules whose breach can lead to termination and acceleration (Issue 6). Ask for it attached.
- **Documentation** (MSA 1.4): the warranty in 7.1 is measured against user guides Corvane can edit at will.
- **Corvane's list price**: Special Term 1 renews at "then-current list price", which is not published in the contract. Ask for a written price schedule.
- **Ambiguities:** whether "non-cancellable for the Subscription Term" (Special Term 3) limits your for-cause exit; whether added seats cost $95 or list (Special Term 2 vs MSA 3.5); the MSA's start date ("effective date of the first Order Form") is not defined and the Order Form date is blank - fill in the signature date.

## Negotiation plan
1. **Insist on these five:** 12-month renewal with email notice (Issue 1), a renewal price cap with notice before the deadline (Issue 2), a real liability cap with Corvane's indemnity and data costs outside it (Issue 3), Usage Data narrowed with no AI training (Issue 5), and the 30-day unconditional data export (Issue 7).
2. **Then press for:** a narrowed customer indemnity (Issue 4), the lock and seat floor limited to the Initial Term with acceleration narrowed (Issue 6), an exit for chronic outages (Issue 10), added seats at $95 (Issue 11), policy freeze (Issue 8) and 48-hour breach notice (Issue 9). Corvane may push back on the lock; accept a 24-month Initial Term lock if renewals are 12 months and seat reductions are allowed at renewal.
3. **Trade away if needed:** all nice-to-haves (Issues 14-19), the super-cap in Issue 3 (keep the 12-month base and the carve-outs), and the subprocessor termination right in Issue 13.
4. Ask for the SLA, DPA and AUP before anything else; several asks depend on what they say.

Paste-ready note to Corvane:
> Dana - we would like to sign, subject to these changes: (1) 12-month renewals, 30-day non-renewal notice, email notice accepted, and a renewal reminder; (2) our $95 rate carries into renewals with increases capped at 5% and notified before the non-renewal deadline; (3) liability cap of 12 months' fees paid and payable with a floor, Corvane's IP indemnity and data-breach costs outside it; (4) Usage Data limited to non-identifying statistics and no AI training on our data without opt-in; (5) 30 days to export our data after any termination, without a payment condition; (6) our indemnity limited to third-party claims caused by our data or misuse; (7) the no-convenience-termination commitment and seat floor apply to the Initial Term only, added seats at our $95 rate, and no acceleration of future fees on termination except for undisputed non-payment; (8) copies of the current SLA, DPA and AUP attached, with no mid-term changes that reduce our rights; (9) 48-hour breach notification; (10) a right to exit with a refund after repeated SLA misses. Proposed contract language for each point follows.

## Coverage map
| Area | Where in the contract | Verdict |
|------|----------------------|---------|
| Renewal | MSA 4.2, 11.3 | Issue 1 |
| Price | Order Form Special Term 1; MSA 3.3 | Issue 2 |
| Billable units | MSA 1.9, 2.2, 3.5; Order Form Special Term 2 | Issues 6, 11; reassignment fine |
| Commitments | Order Form Special Terms 2, 3 | Issue 6 |
| Payment | MSA 3.1, 3.2, 3.4, 3.6 | fine; Issue 16 |
| Acceleration | MSA 4.5 | Issue 6 |
| Professional services | Order Form fee table (Guided Onboarding) | Issue 14 |
| Cap | MSA 10.2 | Issue 3 |
| Carve-outs | MSA 10.3 | Issue 3 |
| Consequential | MSA 10.1 | Issue 3 (data loss); otherwise fine |
| Indemnities | MSA 9.1, 9.2, 9.3 | Issues 4, 15 |
| Warranty/SLA | MSA 6.1, 6.2, 7.1, 7.2 | Issue 10; warranty fine |
| Insurance | absent (searched: insurance, cyber, coverage) | Issue 18 |
| Data use | MSA 1.8, 5.3; Order Form Special Term 4 | Issue 5 |
| AI | MSA 5.3 (ML training); no generative-AI features named (searched: AI, artificial, generative, model) | Issue 5 |
| Security | MSA 5.2 (DPA not provided) | Issues 8, 9 |
| Breach notice | absent (searched: breach, incident, notify, unauthorized) | Issue 9 |
| Subprocessors | absent (searched: subprocessor, subcontract, location, hosting); MSA 5.1 Affiliates | Issue 13 |
| Exit | MSA 4.6 | Issue 7 |
| DPA | MSA 1.2, 2.4, 5.2 | Issue 13; not reviewed |
| Confidentiality | MSA 8.1, 8.2 | Issue 17; otherwise fine |
| Precedence | MSA 2.4 | Order Form wins: Special Terms 1-3 override MSA 3.3 and 4.4 (Issues 2, 6) |
| Incorporated docs | MSA 1.2, 1.4 | Issue 8; Not reviewed |
| Changes | MSA 11.5 | Issue 8 |
| Definitions | MSA 1.3, 1.6, 1.7, 1.8, 4.2 "Subscription Term" | Issues 5, 6, 12 |
| Termination | MSA 4.3, 4.4; Order Form Special Term 3 | Issue 6; 4.3 fine |
| Suspension | MSA 3.4 | fine |
| Survival | MSA 4.7 | Issues 5, 9 (5.3 survives, 5.2 does not) |
| Assignment | MSA 11.2 | fine |
| Disputes | MSA 11.1 | Issue 19 |
| Covenants | absent (searched: solicit, hire, disparag, exclusiv); MSA 11.6 publicity | fine |
| Audit | MSA 3.5 | fine |
| Ownership | MSA 5.1, 5.4, 1.3 | Issue 12 |
