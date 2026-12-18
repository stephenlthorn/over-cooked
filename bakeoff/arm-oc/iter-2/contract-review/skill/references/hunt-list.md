# Hunt list: what an expert buyer-side reviewer catches in SaaS vendor paper

Organised into four passes so each pass (or each subagent) hunts one class. Every entry: what to look for, how it hides, how to detect it, and what correct handling looks like. "Benchmark" = the balanced position in the Common Paper Cloud Service Agreement (CSA v3) or the Bonterms DPA; "market" = what published deal data shows is common. Sources are in recipe-card.md.

Two rules apply to every entry:
- **Multi-hop rule.** The costly problems usually live in two or three clauses read together, often in different documents. For each finding, ask: which definition feeds this clause, which document can override it, what happens to it on termination, and is it inside or outside the liability cap?
- **Absence rule.** Before you write "the contract does not say X", search the full text (hits.md, then grep for two or three synonyms). Models often answer "no such clause" when one exists. Equally, a protection that is really missing is a finding: say "absent", name what a buyer would normally have, and give language to add.

---

## Pass 1: Money and time

**1.1 Renewal mechanics.** Renewal length (same as initial term, or longer; multi-year renewals of a multi-year deal), notice window (60, 90, 120 days, business days), the anchor ("before the end of the then-current term", "before the anniversary of the Effective Date", which may differ from the Subscription Start Date), how notice must be given (a named address, certified mail, a portal; email not valid), and whether the order form changes any of it.
Detect: find every renewal sentence in every document. Run `scripts/dates.py term START MONTHS --notice-days N --renewal-months M`. If the start date is not stated, give the formula and an example.
Handle: state the cancel-by date as a calendar date, the reading used, and what missing it costs (one full renewal term of fees). Ask for 12-month or month-to-month renewal, a 30-day window, email notice valid, and a written reminder 30 days before the window closes. Hedged note: some US states (for example New York General Obligations Law 5-903) make automatic renewal of some service contracts unenforceable without a reminder; never rely on it as the fix.

**1.2 Price on renewal and mid-term.** "Then-current list price"; "may adjust fees on renewal"; CPI with no ceiling; "the greater of X% or CPI" (a floor, not a ceiling); an increase cap that applies to list price instead of what you pay; a first-term discount or promotional rate that ends silently; price-change notice shorter than the non-renewal window (so you learn the new price after you can no longer leave); mid-term changes on notice; "fees for new modules at then-current rates".
Detect: compare the price-change notice date to the cancel-by date (dates.py). Recompute the renewal price under the worst reading.
Handle: show year-by-year cost under the worst reading. Ask: renewal increase capped at a fixed low single-digit percentage of the prior term's actual fees; price notice at least 30 days before the cancel-by date; discount carries into renewals; no mid-term changes.

**1.3 What counts as a billable unit.** A definition of User / Seat / Employee / Contact / Envelope / Credit / Active Record that counts contractors, guests, departed staff, inactive accounts, API calls or peak usage; seat counts you cannot reduce; true-ups billed retroactively or for the rest of the term at list price; automatic tier upgrades.
Detect: read each unit definition (terms.md) against every fee and true-up clause. Model one realistic month (a few guests, one departure) in dollars.
Handle: billable unit = active named employees; reduce quantities at renewal; true-ups prospective, at the contracted rate, after notice.

**1.4 Commitments, credits and overages.** Committed spend that is owed even if unused; credits that expire, do not roll over, or are forfeited on termination; overage rates above the contracted rate; consumption measured in ways you cannot see; rate tables incorporated by URL and changeable.
Handle: compute the unused-commitment and overage exposure. Ask for rollover for at least one term, overages at the contracted rate, and frozen rate tables for the term.

**1.5 Payment mechanics that bite.** Short dispute windows that deem invoices accepted; auto-charge to a card without invoice; interest on disputed amounts; collection costs one-way; non-payment suspension on very short notice; all fees non-cancellable even when the vendor is in breach.
Handle: dispute window of at least 30 days, interest and suspension only on undisputed amounts after written notice. (Ordinary late interest around 1-1.5% a month, Net 30, annual prepayment and a non-refundable setup fee are market: list as fine unless combined with something above.)

**1.6 Acceleration and exit costs.** On termination (sometimes even for the vendor's breach, or on your non-payment), all fees for the remaining term become due; early-termination fees; liquidated damages; no refund of prepaid fees when you terminate for their breach; paid transition or export assistance.
Detect: compute the worst point (for example month 2 of a 36-month term) in dollars.
Handle: fees stop at termination; termination for the vendor's breach brings a pro-rata refund of prepaid unused fees (the benchmark gives that refund for its specific termination rights).

**1.7 Professional services.** Implementation fees due up front with no deliverables, acceptance or completion date; hourly overruns uncapped; "change orders" at vendor rates; implementation delays that do not delay the subscription start (you pay for a product you cannot use).
Handle: subscription starts at go-live or a fixed date after kickoff with a refund if missed; fixed fee or cap; acceptance criteria.

---

## Pass 2: Risk allocation

**Symmetry check first.** Before flagging anything here, build a small table from the text: each party's cap; each carve-out from the cap and which party it actually helps; each indemnity and who gives it. Flag only what is one-sided against you or materially weaker for you. Mutual structures (both uncapped for indemnity, mutual consequential waiver) are described accurately and usually accepted. Getting "who is uncapped" or "who indemnifies whom" wrong is the commonest accuracy error in this pass.

**2.1 Cap size and measurement.** Market (two independent data sets) is a cap of about 12 months' fees. Watch for: fees "paid" (near zero in month 1 if invoiced later, or excluding amounts invoiced but unpaid) instead of "paid or payable"; short look-backs (1, 3 or 6 months); look-back "preceding the event" when fees are paid annually in advance; a fixed small dollar amount; a cap tied to the specific module that failed.
Detect: compute the cap in dollars at month 1, month 12 and in the last month of the term from the actual invoice schedule.
Handle: greater of 12 months' fees or a fixed floor, measured as paid or payable.

**2.2 One-sided cap and carve-outs.** Only the vendor is capped; or carve-outs protect only the vendor (your payment obligations, your indemnity, your breach of use restrictions) and nothing protects you (their data breach, confidentiality breach, IP indemnity).
Handle: mutual cap; vendor's data-security, confidentiality and indemnity obligations carved out or under a higher "super-cap" (a multiple of fees). Super-caps for data and confidentiality are common in negotiated deals, so this is a market ask.

**2.3 Consequential-damages waiver that swallows the real loss.** A mutual waiver of lost profits and indirect damages is standard (fine). The problem is when "loss of data", "breach costs", "costs of procurement of substitute services" or all regulatory fines are excluded, so a data breach or outage costs the vendor nothing.
Handle: breach-response costs (notification, forensics, credit monitoring, fines to the extent caused by the vendor) and restoring lost data are direct damages, subject to the super-cap.

**2.4 Indemnities.** Start from what is fine, because over-flagging here was the commonest over-reach in testing: a vendor IP indemnity that excludes your modifications, your content, your breach, and combinations with things the vendor did not provide (where the claim would not exist without the combination), with procure / modify / terminate-and-refund options, is market and goes under "Fine to accept". Flag it only for the specific difference: no IP indemnity at all; a combination exclusion with no "but for" limit or that covers combinations the vendor provided, recommended or required; or a remedy of termination with no refund. Then check: your indemnity covers "any claim arising from your use of the service" (which includes the vendor's own failures), or is uncapped while theirs is capped. The vendor's IP indemnity is missing, or hollowed out: an unlimited combination exclusion (any use with any non-vendor software or data), exclusion of claims based on "Customer Data" so broad it covers ordinary use, or a sole remedy of termination without refund. Standard exclusions (your modifications, your content, your breach, combinations the vendor did not provide where the claim would not exist without the combination) and standard mitigation options (procure a licence, modify, or terminate and refund) are fine; so is an IP indemnity limited to the country you operate in.
Handle: your indemnity limited to third-party claims caused by your content or your breach of use restrictions; vendor IP indemnity with the combination exclusion limited to combinations the vendor did not provide, recommend or require.

**2.5 Indemnity inside or outside the cap.** Must be explicit. If silent, say it is unclear rather than guessing, and ask that the vendor's indemnities sit outside the cap (or under the super-cap).

**2.6 Warranties and SLA.** A paid service sold entirely "as is" with no performance promise. Illusory SLA: credits as "sole and exclusive remedy"; credits only if claimed in a short window; credits capped at a small share of a monthly fee; downtime defined narrowly (all users must be affected, clock starts at your ticket, outages under N minutes excluded, broad or unannounced "emergency maintenance"); SLA exhibit that can be changed by URL; no termination right for chronic failure; SLA measured over a period that dilutes outages.
Detect: read the SLA exhibit definitions against the main agreement's warranty and remedy clauses; compute the maximum credit in dollars for a bad month.
Handle: uptime commitment with automatic credits, and a right to terminate with a pro-rata refund after repeated misses (for example 3 months in any 6). A warranty whose remedy is "we will correct it, and if we cannot, you may terminate and get a refund of prepaid fees" is market even when called the sole remedy (the benchmark uses exactly that structure); flag it only if the refund is missing or the warranty itself is hollow. A fix-or-terminate-and-refund warranty remedy is market (the benchmark uses one): list it as fine. Disclaiming implied warranties is fine when an express performance warranty or SLA exists.

**2.7 Insurance.** Usually absent in small-buyer paper; a vendor holding sensitive data with no cyber insurance commitment is a nice-to-have ask, not a must-fix.

---

## Pass 3: Data

**3.1 Vendor use of your data.** Rights to use customer data "to improve the services", "for any lawful purpose", or to train machine-learning / AI models; "aggregated" or "anonymised" data with no de-identification standard; a "Usage Data" or "Derived Data" definition that swallows your content, prompts, outputs, records or structures; vendor ownership of outputs; "Confidential Information" defined to exclude data the vendor generates from yours. Benchmark: content used only to provide and maintain the service; usage data shared only aggregated and non-identifying.
Handle: use only to provide the service; no model training (vendor's or third parties') on your data or outputs without written opt-in; aggregated data only if it cannot identify you, your users or your customers.

**3.2 Third-party AI and new features on by default.** Generative-AI features or model providers that process your data unless you opt out; AI outputs disclaimed entirely while you indemnify for them.
Handle: off by default, written opt-in, named providers, zero retention and no training by them.

**3.3 Security commitments.** "Commercially reasonable" only, or a security policy the vendor can change at will (by URL or "from time to time"), or a commitment that lives only in a non-binding overview.
Handle: a maintained written security programme that will not be materially weakened during the term; an independent audit report (SOC 2 Type II or ISO 27001) on request.

**3.4 Breach notice.** No duty, no deadline, notice only of "confirmed" breaches after an investigation of unlimited length, or notice by posting on a status page. Benchmark (Bonterms DPA): without undue delay and within 48 hours of becoming aware, with information you need for your own notices. 72 hours is a common fallback.
Handle: ask for notice within 48 hours (fallback 72) of becoming aware, cooperation, and the information you need to notify your own people or regulators.

**3.5 Subprocessors and location.** Vendor may add subprocessors or move data offshore without notice. Benchmark (Bonterms DPA): published list, 30 days' notice before a new subprocessor, right to object, and if unresolved, terminate the affected order with a refund of prepaid unused fees.

**3.6 Exit: export, return, deletion.** Short or no export window after termination; export only "on request" or for a fee; no export at all if the vendor terminates; deletion "without liability" immediately; export formats unspecified; vendor keeps copies indefinitely. Neither benchmark gives an export right, so push beyond them: this is a buyer-side ask.
Detect: combine the export clause with every termination path (expiry, your termination, theirs, suspension, non-payment).
Handle: at least 30 days after any termination or expiry to export all data in a standard machine-readable format at no extra charge, regardless of who terminated; then deletion with written confirmation (backup retention under confidentiality is fine).

**3.7 Personal data (DPA).** For employee, customer or health/financial data: is there a DPA, does it apply automatically, does the main agreement or order form override it, is the DPA by URL and changeable? A DPA that controls over the agreement for personal data is fine.

**3.8 Confidentiality.** One-way confidentiality (only yours is protected), or your data excluded from "Confidential Information", or a short survival period for your data. A fixed survival of a few years (longer for trade secrets) is fine.

---

## Pass 4: Control, exits and cross-document traps

**4.1 Order of precedence and override hooks.** "The Order Form controls", "notwithstanding anything in the Agreement", "except as set out in the Order Form", "Special Terms" that change a single number. Detect: for every order-form field and special term, ask "does this change, add to or contradict anything in the agreement or an exhibit?" Then apply the precedence clause and say which wins. Report each override as its own issue naming both sections. Also check exhibits against the main agreement: an SLA or DPA can undercut a promise in the agreement, and a precedence clause may make the exhibit win.

**4.2 Terms incorporated by URL or "as updated from time to time".** AUP, SLA, DPA, security policy, rate card, support policy, "additional terms". A document you cannot see was not reviewed: list each by name. A document the vendor can change unilaterally is no commitment: ask that changes cannot materially reduce your rights during the current term, or that the version as of signature applies.

**4.3 Unilateral changes to the agreement.** "We may modify these terms at any time by posting"; continued use = acceptance. Benchmark: changes in a writing accepted by both. Ask for that, or changes only from the next renewal with a right to terminate and get a refund if materially adverse.

**4.4 Defined terms that change meaning.** Read every definition (terms.md) against every place it sets a price, limit, right or deadline. Typical: "Services" includes future add-ons (priced at then-current rates); "Fees" includes interest and collection costs (so a cap on "Fees" moves); "Business Day" in the vendor's time zone; "Effective Date" differs from "Subscription Start Date"; "Downtime" or "Availability" defined to exclude most outages; "Customer Data" excludes outputs.

**4.5 Termination rights.** No exit for you (no termination for convenience; for-cause termination only for the vendor; longer cure for you than for them); vendor termination for convenience or product discontinuation while you are locked in; cross-default (breach of one order terminates all).
Handle: mutual for-cause termination after 30 days' uncured breach, with refund of prepaid unused fees; no vendor termination for convenience during a paid term (or long notice plus refund and export window). Termination for convenience for the buyer is a big ask; a fallback is the right to exit at each anniversary.

**4.6 Suspension.** "At its sole discretion", "without notice", for any breach, for disputed invoices, for small overdue amounts. Benchmark: undisputed balances over 30 days overdue, breach of use restrictions, or harmful use. Immediate suspension for a genuine security emergency, fraud or AUP abuse, with notice as soon as practicable, is fine. Check what suspension does to the SLA (excluded from downtime?) and fees (still payable?).

**4.7 Effect of termination and survival.** Which clauses survive (does your payment obligation survive, but their data-return duty not?); acceleration (1.6); export (3.6); licence to your data that survives termination.

**4.8 Assignment.** Vendor may assign freely (including to a competitor of yours); you cannot, even in a merger or sale of your business. Benchmark: either party may assign on a merger or sale with notice.

**4.9 Law, venue, disputes.** Exclusive venue in the vendor's state alone is low practical risk for a small buyer (nice-to-have at most). It becomes a should-fix when combined with mandatory arbitration, one-way attorneys' fees, a shortened deadline to bring claims, or a class or jury waiver.

**4.10 Restrictive covenants and publicity.** Non-solicitation of vendor staff (with a fee per hire); non-disparagement that could bar honest reviews; exclusivity; use of your name in case studies or press releases without consent. Listing you as a customer by name only is fine.

**4.11 Audit of you.** Vendor may audit your usage at your cost with back-fees at list price. Ask: at most annually, on notice, business hours, vendor's cost unless a material underpayment is found, back-fees at contracted rates.

**4.12 Ownership of what you build.** Vendor owns your templates, workflows, configurations, prompts or content created in the product. You own your content and configurations; the vendor gets a licence only to feedback you volunteer.

---

## Over-reach catalogue: what NOT to flag as a problem

Flagging market terms as dangers wastes the owner's limited leverage and credibility with the vendor. Put these under "Fine to accept" with one line saying why, unless the specific drafting is worse than described (then flag the specific difference):
- A mutual consequential-damages waiver that still leaves confidentiality and data-breach costs recoverable.
- A mutual cap around 12 months' fees with gross negligence, wilful misconduct and fraud uncapped.
- Mutual indemnities treated the same way by the cap, even if both are uncapped.
- A vendor IP indemnity with standard exclusions and mitigation options; one limited to the country you operate in.
- A warranty remedy of "fix it, or terminate and refund prepaid fees" as the sole remedy; disclaimer of implied warranties alongside an express warranty or SLA.
- Feedback clauses; standard use restrictions (no reverse engineering, reselling, competitive benchmarking); you warranting you have the right to upload your data.
- Aggregated, de-identified usage statistics used to run and improve the service, where your content itself is not used.
- A 30-day non-renewal window on a 12-month renewal.
- Ordinary late interest (around 1-1.5% a month or the legal maximum if lower) on undisputed amounts; Net 30; annual billing in advance; a non-refundable setup fee; taxes on the customer.
- Immediate suspension for a security emergency, fraud, or abuse of the AUP, with notice as soon as practicable.
- Governing law and courts in a major US commercial state, without arbitration, one-way fees, class waiver or shortened claims period.
- Confidentiality surviving a fixed number of years after termination (indefinitely for trade secrets).
- A DPA that controls over the agreement for personal data; the vendor rejecting your purchase-order terms.
- Force majeure that does not excuse payment refunds or the vendor's security duties; entire-agreement, counterparts, e-signature, notices, export-control clauses.
- Listing you as a customer by name only.

Fit test for everything you flag: name the concrete way it costs this 12-person company money, data, or the ability to leave, using the contract's own numbers. If you cannot, it is nice-to-have or fine. When unsure between nice-to-have and fine, list it as nice-to-have (it costs the owner nothing to see it) rather than escalating it.

## Accuracy traps to check every finding against
- Who is bound: "Customer shall" vs "Provider shall"; mutual vs one-way.
- "Paid" vs "payable"; "preceding" vs "following"; months vs billing periods; calendar vs business days.
- "At least N days before" the end means a deadline N days before, not after; anchors (Effective Date vs Subscription Start Date vs anniversary) can differ.
- "Greater of" vs "lesser of"; "including" vs "limited to".
- A capitalised defined term means its definition, not the everyday word.
- Which document controls under the precedence clause.
- Cite the section that actually contains the words, with the document name when section numbers repeat across documents.
