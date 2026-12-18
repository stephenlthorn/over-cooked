# Hunt list: what experts catch in SaaS vendor paper

Each entry: what to look for, how it hides, how to detect it, and what correct handling looks like. "Benchmark" means the balanced position in the Common Paper Committee's Cloud Service Agreement (CSA), a standard written by a committee of tech-contract attorneys. Sources are in recipe-card.md. Work through every entry for every review; mark each found / absent / not applicable in your scratch notes.

## A. Cross-document traps (do these first)

**A1. Order form overrides the agreement.** Order forms and quotes carry the terms that cost money: term, renewal, notice window, billing, seat minimums, price changes, "special terms". A precedence clause ("the Order Form controls", "notwithstanding the Agreement") lets a one-line field silently replace an agreement protection.
Detect: for every labelled field and every sentence of the order form (prep.py lists them), ask "does this change, add to, or contradict anything in the agreement?" Then read the agreement's precedence clause and decide which wins. If the agreement says the order form wins, every conflict resolves against you unless the order form is the better term.
Handle: report each override as its own issue, naming both sections. Ask that order-form terms override the agreement only where they expressly name the section they change.

**A2. Conflicting numbers.** Two notice windows, two payment terms, two renewal lengths, a discount the agreement caps but the order form ends.
Detect: compare numbers.md rows that describe the same thing across parts.
Handle: state which number controls under the precedence clause and what that costs.

**A3. Terms incorporated by URL or "policy".** AUP, SLA, DPA, privacy, security, support, "Additional Terms" incorporated by link, often "as updated from time to time".
Detect: hunt-hits "unilateral-change" lists every URL and "from time to time".
Handle: list each as not reviewed. If the vendor can change it unilaterally, that is an issue in itself (a changeable SLA or DPA is no commitment). Ask that changes cannot materially reduce your rights during the current term, or freeze the version as of the order date.

**A4. Defined terms that widen your obligations.** "User", "Active Employee", "Seat", "Fees", "Services" (includes future add-ons?), "Affiliate", "Customer Data" (narrow, excluding outputs or derived data?).
Detect: read the definitions section against every place the term sets a price, a limit or a right.
Handle: show the concrete effect (for example, contractors or departed staff counted as billable users).

## B. Money

**B1. Auto-renewal and the notice window.** Renewal for a term as long as the initial term (or longer); long notice windows (60, 90, 120 days); windows measured from an odd anchor (the anniversary of the order date, the end of the "then-current" term, business days); notice that must go to a specific address or method. The benchmark is a non-renewal date on the order form and, in market practice, a window around 30 days.
Detect: find the renewal clause in both documents; compute the actual cancel-by date from the start date, term length and window. Show the arithmetic. If the start date is not stated, give the formula.
Handle: ask for a shorter window, renewal terms of 12 months or month-to-month, and a written reminder before the window closes. Note, hedged, that some states (for example New York's General Obligations Law 5-903) make auto-renewal clauses in some service contracts unenforceable without a reminder notice; whether it applies is a question for a lawyer, so never rely on it as the fix.

**B2. Renewal price increases.** "Then-current list price"; "Provider may adjust fees on renewal"; CPI with no cap; "the greater of X% or CPI" (a floor, not a ceiling); a first-year discount that silently ends at renewal; promotional pricing for the initial term only; mid-term price changes on notice.
Detect: hunt-hits "price-change"; read every hit, including the order form's discount and pricing notes.
Handle: compute the year-2 and renewal price under the worst reading. Ask for a fixed cap on any renewal increase (a single-digit percentage you choose) applied to the prior term's actual fees, no mid-term changes, and discounts that carry into renewals.

**B3. Usage, minimums and true-ups.** Overage rates above the base rate; retroactive true-ups or back-billing for past months; automatic tier upgrades; seat minimums you cannot reduce at renewal; usage measured at peak.
Detect: hunt-hits "usage-overage"; check how the billable unit is defined (A4).
Handle: compute what a realistic overage or a headcount drop costs. Ask for overages at the contracted unit price, prospective billing only after notice, and the right to reduce quantities at renewal.

**B4. Payment, late fees, auto-charge, non-cancellable fees.** High late interest, short payment terms, interest on disputed amounts, auto-charge without invoice, "all fees non-refundable", annual prepayment.
Handle: ask for net 30, interest only on undisputed amounts after written notice, and a dispute right.

**B5. Acceleration and termination fees.** On termination (sometimes even termination for the vendor's breach, or on your non-payment) all remaining fees for the term become due immediately; early termination fees; liquidated damages.
Detect: hunt-hits "acceleration-fees" and "termination".
Handle: compute the dollar figure at the worst point (for example, month 2 of a 36-month term). Ask that fees stop at termination, and that termination for the vendor's breach brings a refund of prepaid unused fees.

## C. Liability and indemnity

**Symmetry check first.** Before flagging anything in this section, build a small table from the text: each party's cap, each carve-out from the cap and which party it helps, each indemnity and who gives it. Flag only what is one-sided against you or materially weaker for you. A carve-out that uncaps both parties' indemnities, or a customer indemnity that mirrors the vendor's, is a mutual structure: describe it accurately (both sides are uncapped for X) and usually accept it. Getting "who is uncapped" wrong is a common accuracy error.

**C1. Low cap.** The benchmark is a mutual cap at 1x fees (in Common Paper's signed-agreement data, almost all caps are 1x of fees). Watch for caps measured on fees "paid" (near zero early in the term) instead of "paid or payable", on short look-backs (1, 3 or 6 months), or a fixed small dollar amount.
Detect: compute the cap in dollars at month 1 and month 12 from the order-form fees. Show the arithmetic.
Handle: ask for the greater of 12 months' fees or a fixed floor, measured as paid or payable.

**C2. Asymmetric cap and one-sided carve-outs.** Only the vendor's liability is capped, or the carve-outs from the cap only protect the vendor (your payment obligations, your indemnity, your breach of the use restrictions) while nothing protects you (their data breach, their confidentiality breach, their IP indemnity).
Handle: make the cap mutual and carve the vendor's data-breach, confidentiality and indemnity obligations out of it, or give them a higher "super-cap" (a multiple of fees) as a fallback.

**C3. Consequential-damages waiver that swallows your real loss.** A mutual waiver of lost profits and indirect damages is standard. The problem is when "loss of data" or all breach costs are excluded, so a data breach costs the vendor nothing.
Handle: ask that breach-response costs (notification, forensics, credit monitoring, regulatory fines to the extent caused by the vendor) count as direct damages subject to the super-cap.

**C4. Broad customer indemnity.** You indemnify the vendor for "any claim arising out of your use of the Service", or uncapped. The benchmark limits each party's indemnity to defined covered claims; the customer's is usually about its own content and unlawful use.
Handle: narrow to third-party claims caused by your content or your breach of the use restrictions, and subject to the cap.

**C5. Missing or hollow vendor IP indemnity.** No indemnity against third-party claims that the service infringes, or exclusions so broad they swallow it. Standard exclusions are fine: your modifications, your content, use in breach of the agreement, and combinations with items the vendor did not provide where the claim would not exist without the combination. The red flag is an unlimited combination exclusion (any use with any non-vendor software or data, with no "but for" limit), because every SaaS product runs alongside other software. A vendor IP indemnity with standard exclusions and the usual mitigation options (procure a license, modify, or terminate and refund) is a protection: list it under fine to accept.
Handle: ask for a vendor IP indemnity (defend and pay), with the combination exclusion limited to combinations the vendor did not provide, recommend or require.

**C6. Indemnity versus the cap.** Whether indemnity obligations sit inside or outside the cap must be explicit. If the contract is silent, say it is unclear rather than guessing.

## D. Data

**D1. Vendor use of your data.** Rights to use customer data "to improve the services", "for any lawful purpose", to train machine learning or AI models, or to create "aggregated" or "anonymized" data with no de-identification standard; vendor ownership of outputs or derived data. The benchmark: vendor uses customer content only to provide and maintain the service, and shares usage data only aggregated and de-identified.
Handle: limit use to providing the service; no AI or model training on your data without written opt-in; aggregated data only if it cannot identify you, your users or your customers.

**D2. Third-party AI or new features on by default.** Generative-AI features or third-party model providers that process your data unless you opt out.
Handle: off by default, opt-in in writing, named providers, no training by them.

**D3. Security and breach notice.** No written security commitment, "commercially reasonable" only, no breach notification duty or one with no time limit.
Handle: notification without undue delay and within a fixed number of hours (72 is a common ask) of confirming an incident affecting your data; a maintained security program; an independent audit report (SOC 2 Type II or ISO 27001) on request.

**D4. Exit: export, return, deletion.** Data deleted immediately on termination, export only for a fee or "on request" with no window, no format commitment. The benchmark only deletes on request within 60 days and says nothing about export, so push beyond it.
Handle: a post-termination window (30 days is a common ask) to export all data in a standard machine-readable format at no extra charge, then deletion with written confirmation.

**D5. Subprocessors and location.** Vendor can add subprocessors or move data offshore without notice.
Handle: published list, advance notice of changes, right to object or terminate with a refund.

## E. Termination, suspension and change

**E1. No exit for you.** No customer termination for convenience, termination for cause only for the vendor, or longer cure periods for you than for them. The benchmark gives both sides termination after a 30-day uncured material breach.
Handle: mutual for-cause termination with a refund of prepaid unused fees. Termination for convenience is a big ask for a small buyer; ask for it at each anniversary as a fallback.

**E2. Vendor can walk.** Vendor termination for convenience on short notice, or a right to discontinue the product, while you are locked in.
Handle: no vendor termination for convenience during a paid term, or a long notice period plus a refund and export window.

**E3. Suspension.** "At its sole discretion", "without notice", for any breach, for disputed invoices, or for small overdue amounts. The benchmark limits suspension to undisputed balances more than 30 days overdue, breach of the use restrictions, or harmful use.
Handle: suspension only for undisputed amounts past due after written notice, or a genuine security emergency, with access restored promptly and data preserved.

**E4. Unilateral changes.** "We may modify these Terms at any time by posting"; continued use means acceptance. The benchmark requires changes to be signed by both parties.
Handle: changes bind you only when signed, or apply only from the next renewal, with a right to terminate and get a refund if a change is materially adverse.

## F. Performance

**F1. Illusory SLA.** Remedies that are "sole and exclusive"; credits only if you claim them within a short window; credits capped at a small share of the monthly fee; credits instead of refunds; downtime defined so narrowly that it rarely counts (all requests must fail, the clock starts at your ticket, short outages excluded, broad scheduled maintenance); no termination right for chronic failure; or no SLA at all.
Handle: an uptime commitment with automatic credits, and a right to terminate with a refund after repeated misses.

**F2. Warranty disclaimers.** A paid service sold entirely "as is". The benchmark keeps a narrow promise that the vendor will not materially reduce functionality during the term, with a fix-or-terminate-and-refund remedy.
Handle: ask for that warranty or one that the service will perform materially as documented.

## G. Legal machinery and covenants

**G1. Assignment.** Vendor may assign freely; you cannot, even in a merger or sale of your business. The benchmark allows either party to assign in a merger or sale on notice.
**G2. Law, venue, disputes.** Arbitration in the vendor's city (venue alone, without the items that follow, is usually nice-to-have at most); class-action and jury waivers; one-way attorneys' fees; a shortened deadline to bring claims.
Handle: your home state or the defendant's home venue; mutual prevailing-party fees; small-claims carve-out.
**G3. Restrictive covenants.** Non-solicitation of vendor staff (sometimes with a fee per hire), non-disparagement (can bar honest reviews), exclusivity.
Handle: delete; fallback: mutual, limited to people who worked on your account, 12 months, with a general job-advertising exception; non-disparagement excluding truthful statements and legal process.
**G4. Publicity.** Use of your name and logo without consent. Low priority unless the order form expands it to case studies or press releases.
**G5. Audit of you.** Vendor can audit your usage, at your cost, with back-fees.
Handle: annual at most, on notice, during business hours, at vendor's cost unless a material underpayment is found.
**G6. IP in what you build.** Vendor owns your templates, workflows, configurations or content created in the product.
Handle: you own your content and configurations; vendor gets only a license to feedback.

## What NOT to flag as serious (the over-reach catalogue)

Flagging standard terms as dangers wastes the owner's leverage and credibility. Treat these as "fine to accept" unless the specific drafting is worse than described:
- A mutual consequential-damages waiver (lost profits, indirect damages) that still leaves breach costs and confidentiality recoverable.
- A mutual liability cap around 12 months' fees with gross negligence, wilful misconduct and fraud uncapped.
- A feedback clause letting the vendor use suggestions you volunteer.
- Use of aggregated, de-identified usage statistics to run and improve the service, where customer content itself is not used.
- A 30-day non-renewal window with a 12-month renewal term.
- Standard use restrictions (no reverse engineering, reselling, competitive benchmarking, illegal use).
- You warranting that you have the right to upload your data.
- Mutual confidentiality, force majeure that does not excuse your payment refund rights or the vendor's security duties, export-control compliance, entire-agreement, counterparts, e-signature, notices clauses.
- The vendor rejecting your purchase-order terms.
- A vendor IP indemnity with standard exclusions and mitigation options (see C5).
- Mutual indemnities treated the same way by the liability clause, even if both are uncapped (see the symmetry check).- A DPA that controls over the agreement for personal data.
- Disclaimer of implied warranties when an express performance warranty or SLA exists.
- Suspension for a genuine security emergency with notice as soon as practicable.
- Governing law and court venue in a major US commercial state (Delaware, New York, California), even if exclusive, unless combined with mandatory arbitration, one-way fee shifting, a shortened claims deadline or a class waiver. For a small buyer the practical risk is low; at most nice-to-have.
- A confidentiality obligation that survives for a fixed period of a few years after termination (or indefinitely for trade secrets).
- Listing you as a customer by name only.
If something on this list is drafted more aggressively than described (one-sided, uncapped, no notice), it is no longer the benign version: flag the specific difference.

## Accuracy traps to check yourself against
- Who is bound: "Customer shall" vs "Provider shall"; mutual vs one-way.
- "Paid" vs "payable"; "preceding" vs "following"; months vs "billing periods".
- Notice windows: "at least 90 days before" the renewal date means the deadline is 90 days before, not 90 days after.
- "Greater of" vs "lesser of".
- Defined terms with capital letters mean the definition, not the everyday word.
- Section numbers: cite the section that actually contains the words, including sub-clause letters.
