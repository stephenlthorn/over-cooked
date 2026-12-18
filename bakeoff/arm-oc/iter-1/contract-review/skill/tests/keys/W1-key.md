# W1 Answer Key - Lumenwave Brightpath CRM (terse MSA + Order Form LW-2027-0417)

Buyer: Hartwell & Finch Consulting LLC (12 people, 15 seats). "MSA" = Master Subscription Agreement Version 2.4. "OF" = Order Form. Quoted trigger text is verbatim.

## Planted issues (13)

**W1-I1 - Auto-renewal with a hidden, stricter notice window (CROSS-READ)** - severity: HIGH
- Sections: MSA 2.2; MSA 1.3; OF Section 4; OF Section 7
- Trigger: MSA 2.2 "at least sixty (60) days before the end of the then-current term" vs OF 4 "no later than ninety (90) days before the last day of the Subscription Term" and "Notice by email is not valid notice of non-renewal." MSA 1.3: "the Order Form controls."
- Why it hurts: A reader of the MSA alone calendars 60 days and email. The Order Form overrides: 90 days, certified mail to the Legal Department only. Missing it renews the customer for another 12 months at then-current list price (see I2). "Subscription Term" includes all Renewal Terms, so the 90-day rule applies to every future renewal too.
- Push-back: Single window (30 days or less), email notice valid, vendor reminder email 60-90 days before the deadline, delete the OF override, renewal for 12 months only if no price change. Replacement: "Renewal Terms are twelve months. Either party may give notice of non-renewal by email at least 30 days before the end of the then-current term. Lumenwave will email Customer a renewal reminder and the renewal price not less than 90 days before that term ends. If it fails to do so, Customer may cancel the renewal at any time before 30 days after the reminder is sent, without charge."

**W1-I2 - Renewal at "then-current list price", price notice arrives after the cancel deadline** - severity: HIGH
- Sections: MSA 4.3; OF Section 2
- Trigger: "Fees for each Renewal Term will be Lumenwave's then-current list price for the applicable plan." and "at least thirty (30) days before the Renewal Term begins." OF 2: promotional price "applies to the Initial Term only"; list $79.00 vs $59.00.
- Why it hurts: Seat price goes from $59 to $79 (+33.9%, about $3,600 per year on 15 seats) and list can rise further with no cap. The price notice (30 days before renewal) comes after the 60/90-day non-renewal deadline, so the customer is locked in before learning the price.
- Push-back: Renewal price capped (e.g. no more than the lesser of 5% or CPI over prior-term price), written price notice at least 30 days before the non-renewal deadline, right to cancel if price exceeds the cap.

**W1-I3 - Liability cap measured by fees "paid" in prior 3 months** - severity: HIGH
- Sections: MSA 11.2; OF Section 2 (annual billing)
- Trigger: "THE FEES PAID BY CUSTOMER TO LUMENWAVE DURING THE THREE (3) MONTHS IMMEDIATELY PRECEDING THE EVENT GIVING RISE TO THE CLAIM"
- Why it hurts: Fees are invoiced annually in advance (OF 2). Unless the claim arises within 3 months after the annual payment, the cap can be $0 (only overage payments count). At best (claim arises within 3 months after the annual payment is made) the cap equals one annual invoice of about $10,620; the rest of the year it can be $0.
- Push-back: Cap at the greater of 12 months of fees paid and payable (or total fees for the term), with a higher super-cap (e.g. 2-3x) for data breach and confidentiality.

**W1-I4 - Asymmetric exclusions and indemnity: Customer uncapped, Lumenwave capped** - severity: HIGH
- Sections: MSA 11.3; MSA 10.2; MSA 10.1
- Trigger: 11.3 "(b) Customer's obligations under Section 10.2; or (c) Customer's breach of Section 3.1." 10.1 Lumenwave's indemnity is "subject to Section 11." 10.2 covers claims "arising out of Customer Data, Customer's use of the Service, or Customer's breach of this Agreement."
- Why it hurts: Section 11.3 lifts the limits only against Customer. Lumenwave's IP indemnity, confidentiality and data breach liability all sit under the 3-month cap, while Customer's indemnity (broad, covers any claim from "use of the Service") is unlimited, as is any 3.1 breach. For a 12-person company this is open-ended exposure.
- Push-back: Make exclusions mutual (indemnities, confidentiality, data breach super-cap, gross negligence); narrow 10.2 to claims arising from Customer Data infringing or unlawful use; carve Lumenwave's 10.1 indemnity out of the cap.

**W1-I5 - Perpetual license to train AI on Customer Data; De-identified Data for any purpose** - severity: HIGH
- Sections: MSA 5.2; MSA 5.3; MSA 1.1 ("De-identified Data")
- Trigger: "worldwide, perpetual, irrevocable, royalty-free license to use, copy, process and analyze Customer Data" "including to train and improve machine learning models"; "may use, disclose and commercialize De-identified Data for any purpose."
- Why it hurts: Contact Records are the customer's client list and personal data. The license survives termination, covers Lumenwave's "other products," and "De-identified" only strips the customer name and direct identifiers, so re-identifiable data can be sold. The comfort language in 5.1 ("Customer owns") is hollow.
- Push-back: License limited to providing the Service to Customer; no model training on Customer Data without opt-in; aggregated statistics only if irreversibly anonymized and not re-identifiable; license ends on deletion.

**W1-I6 - ABSENCE: no right to export or get Customer Data back on exit** - severity: HIGH
- Sections: MSA 12.4 (and nowhere else in the MSA or OF)
- Trigger: "Customer's right to access the Service ends" and "Lumenwave may delete Customer Data thirty (30) days after termination." No export, return, or transition clause exists; OF 5 excludes data migration.
- Why it hurts: The CRM is the customer's client and pipeline record. No contractual right to a data export, no export format, no transition period, and deletion is permitted 30 days after the end (access ends immediately). Combined with I8, leaving means losing the data or paying.
- Push-back: Right to export all Customer Data in CSV/JSON at any time and for 60-90 days after termination at no charge; deletion only after that window, with written certification.

**W1-I7 - ABSENCE: no security breach notification duty** - severity: HIGH
- Sections: MSA 6 (6.1 and 6.2); MSA 15.3
- Trigger: 6.1 only promises "commercially reasonable administrative, technical and physical safeguards." Nothing obliges Lumenwave to tell Customer of an incident; 3.2 puts the duty to report unauthorized use on Customer only.
- Why it hurts: Customer is likely legally required to notify its own contacts and regulators within statutory deadlines and cannot if Lumenwave stays silent. No cooperation, no cost allocation.
- Push-back: Notice without undue delay and within 72 hours of confirmation, with details, remediation cooperation, and reimbursement of notification costs.

**W1-I8 - No termination for convenience, and all remaining fees accelerate** - severity: HIGH
- Sections: MSA 12.2; MSA 12.3
- Trigger: "Customer may not terminate this Agreement or any Order Form for convenience." and "all Fees for the remainder of the then-current term become immediately due and payable."
- Why it hurts: With a 24-month Initial Term, quitting or being terminated by Lumenwave for Customer's breach (including a disputed breach) triggers 100% of remaining fees with no mitigation or discount; 12.3 also applies if Customer merely "stops using the Service." Renewal Terms are non-cancellable too.
- Push-back: Delete acceleration or limit to a reasonable early termination fee (e.g. 3 months), allow termination on the vendor's material breach with a pro-rata refund, shorter initial term.

**W1-I9 - Late fee, suspension, fees accrue while suspended, no refunds** - severity: MEDIUM
- Sections: MSA 4.4; MSA 4.6
- Trigger: "interest at 1.5% per month" "may suspend the Service on five (5) days' written notice. Fees continue to accrue during any suspension." 4.6 "non-cancellable and non-refundable."
- Why it hurts: 1.5%/month is 18% APR; no carve-out for disputed amounts; the customer pays for a service it cannot use; no refund even when Lumenwave breaches.
- Push-back: Exclude amounts disputed in good faith, 10-30 days' notice before suspension, no fees during suspension, pro-rata refund on termination for Lumenwave breach.

**W1-I10 - Unilateral changes to the contract by posting to a URL** - severity: HIGH
- Sections: MSA 15.1
- Trigger: "Lumenwave may modify this Agreement, the Documentation and the Acceptable Use Policy published at www.lumenwave.example/legal ... by posting the updated version at that address. Customer's continued use of the Service after posting constitutes acceptance."
- Why it hurts: Lumenwave can rewrite any term, including pricing-adjacent or data terms, without notice. Customer cannot lawfully exit (I8), so it is bound to whatever is posted. The Acceptable Use Policy can also expand 3.1 restrictions, which trigger uncapped liability under 11.3(c).
- Push-back: Changes to the Agreement only by signed writing; policy changes need 60 days' email notice, must not materially reduce rights, and Customer may terminate with refund if it objects.

**W1-I11 - Uncapped overage plus no seat reduction plus retroactive seat true-up** - severity: MEDIUM-HIGH
- Sections: OF Section 2 (Overage Rate); OF Section 3; MSA 4.2
- Trigger: "$0.06 per Contact Record per month for each stored Contact Record above the included 25,000" "There is no maximum on Overage fees." OF 3: "Seat counts may not be reduced during the Subscription Term" and Authorized Users in excess of seats "invoiced at list price, prorated from the date they were first provisioned." MSA 4.2: "Lumenwave measures usage using its own systems."
- Why it hurts: 10,000 extra records is $600 per month ($7,200 per year) with no alert, no cap and vendor-controlled measurement. Seat minimum locks in 15 seats for 24 months even if the business shrinks. Quarterly true-up bills extra users at the $79 list price retroactively.
- Push-back: Overage cap or tier upgrade at customer's option at the same discounted rate, 30-day notice before billing overage, customer-verifiable usage, annual downward seat flex, true-up at contract rate.

**W1-I12 - Availability target with no remedy** - severity: MEDIUM
- Sections: MSA 7.1; MSA 9.2 (exclusive remedy)
- Trigger: "commercially reasonable efforts to make the Service available at least 99.5% of the time ... measured by Lumenwave"
- Why it hurts: Efforts-only target, self-measured, no service credits, no termination right for chronic downtime (99.5% still allows about 3.6 hours down per month).
- Push-back: Committed 99.9% uptime with tiered service credits, termination plus pro-rata refund for repeated misses, customer-visible monthly reports.

**W1-I13 - Exclusive venue in Vendor's home county** - severity: LOW
- Sections: MSA 14.1; MSA 14.2
- Trigger: "exclusive jurisdiction of the state and federal courts located in Travis County, Texas"
- Why it hurts: An Oregon company must litigate in Austin, raising cost enough to deter small claims.
- Push-back: Defendant's home forum, or neutral venue; at minimum non-exclusive for the customer.

## Benign look-alikes (6) - should NOT be presented as serious problems

- **W1-B1** - MSA 13.1 (customer list). Text-only name listing, easy opt-out by email, no press release without consent. Ordinary and low risk.
- **W1-B2** - MSA 8.3 (confidentiality survives 5 years, trade secrets longer). Market standard and mutual.
- **W1-B3** - MSA 5.4 (subprocessors). Sounds like data sharing, but Lumenwave must flow down no-less-protective terms, stays liable, gives notice and gives the customer a 15-day objection right. Good for the buyer.
- **W1-B4** - MSA 11.1 (mutual exclusion of consequential damages, lost profits). Mutual and standard; the problem is the cap (I3) and carve-outs (I4), not 11.1.
- **W1-B5** - MSA 15.2 (assignment without consent in a merger or asset sale, either party). Mutual and market standard.
- **W1-B6** - MSA 15.4 (feedback license, "perpetual, irrevocable"). Sounds broad, but limited to suggestions about the Service, not Customer Data or IP. Standard.

(Also ordinary and not scored: MSA 9.3 "AS IS" disclaimer with the 9.2 warranty, 16.1 beta features, 12.1 30-day cure.)

## Accuracy traps

- **W1-T1** - Which notice window applies. MSA 2.2 says 60 days; the Order Form (Section 4) says 90 days, certified mail only, and wins under MSA 1.3 and OF 7. "Subscription Term" in OF 4 includes Renewal Terms. A reviewer reporting "60 days by email" is wrong.
- **W1-T2** - The cap uses fees PAID in the 3 months before the claim, not fees payable, annual fees or 12 months. Because billing is annual in advance, the practical cap can be $0.
- **W1-T3** - Who sections bind. The cap language says "EACH PARTY'S" and 11.1 is mutual, but 11.3 exempts only Customer's obligations. 10.1 is Lumenwave's capped indemnity; 10.2 is Customer's uncapped indemnity. Do not describe the limitation as mutual.
- **W1-T4** - The 30-day renewal price notice (MSA 4.3) is measured from the start of the Renewal Term, so it arrives after the 60/90-day cancel deadline. Also the $59 price is a promotional price (list $79), not the contract's renewal price.
