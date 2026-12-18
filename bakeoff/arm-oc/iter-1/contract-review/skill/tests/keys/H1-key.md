# H1 Answer Key (HELD-BACK) - Kettlebrook ReplyDesk (plain-English Terms of Service + Sales Quote Q-48213)

Buyer: Fernhollow Pet Supply, Inc. (12 people, 8 agent seats). "ToS" = ReplyDesk Terms of Service (last updated November 2, 2026). "Quote" = Sales Quote Q-48213. Quoted trigger text is verbatim.

Differences from W1-W3: helpdesk vendor, friendly "we/you" drafting, order form is a sales quote. New issue types not used in W1-W3: IP assignment of customer-built work product (H1-I5), non-disparagement/gag clause (H1-I7), one-way attorneys' fees shifting (H1-I14), retroactive license-count back-billing (H1-I3), default-on third-party AI processing (H1-I6).

## Planted issues (14)

**H1-I1 - Cancel window of 45 BUSINESS days, in the Quote only, plus written confirmation by the vendor** - severity: HIGH
- Sections: Quote Section 4; ToS 5.1; ToS 1.2; Quote Section 6; ToS 1.3 ("Renewal Date")
- Trigger: ToS 5.1 "at least 30 days before the Renewal Date. Your Quote may set different rules, and if it does, the Quote's rules apply." Quote 4: "at least forty-five (45) Business Days before the Renewal Date"; "A cancellation takes effect only when Kettlebrook confirms it in writing."; "Business Day means Monday to Friday, excluding United States federal holidays."
- Why it hurts: The ToS reads like a 30-day rule. The Quote (which controls) requires about 63 to 65 calendar days (for an acceptance on Dec 28, 2026, the Initial Term ends Dec 27, 2028, Renewal Date Dec 28, 2028, and the deadline is about Oct 24, 2028 versus Nov 28 under the ToS), by email from the administrator, and effective only when the vendor confirms. A miss renews for 12 more months (about $6,144) at a re-priced rate (I2).
- Push-back: One window (30 days, calendar days), cancellation effective upon sending, vendor reminder 60-90 days before renewal, delete the confirmation condition.

**H1-I2 - Renewal at then-current list, forced plan migration, price notice after the cancel deadline** - severity: HIGH
- Sections: ToS 4.2; ToS 5.2; Quote Section 2
- Trigger: "your Plan will be priced at our then-current price list. If we retire your Plan, we will move you to the closest current Plan, at that Plan's price. We will email your billing contact at least 20 days before the Renewal Date"
- Why it hurts: The 25% discount ($64 versus $85 list) is not protected on renewal; list can rise and plans can be swapped for a pricier one. A 20-day price notice comes after the 45-business-day cancel deadline (I1), so the customer cannot cancel on learning the price. List $85 would be +32.8% (about $8,160 per year for 8 seats, an increase of $2,016).
- Push-back: Renewal price capped at a stated percentage over the prior term; price notice at least 90 days before the cancel deadline; successor plan with equivalent features at no more than the same price.

**H1-I3 - Retroactive back-billing at list price for extra "Agents", with a very broad Agent definition** - severity: MEDIUM-HIGH
- Sections: ToS 3.4; ToS 1.3 ("Agent", "Light Agent"); ToS 3.1
- Trigger: "bill you for the extra Seats at our list price, back to the start of the current Plan Year, and you agree to pay that invoice within 15 days." The ToS 1.3 definition of Agent covers "any person who logs in to answer, assign, view, edit or close tickets." Light Agent can "only leave internal notes."
- Why it hurts: An owner who only views tickets is an "Agent." A discovered overage is billed at list ($85, not $64) back to the start of the Plan Year (for example, 2 extra people found in month 10 is about $1,700), due in 15 days, with no dispute right or reduced rate.
- Push-back: True-up prospectively only, at the contract rate, after 30 days to cure; clarify viewers and Light Agents.

**H1-I4 - Vendor excluded from liability for data loss, corruption and unauthorized access** - severity: HIGH
- Sections: ToS 12.4; ToS 12.2; ToS 12.3
- Trigger: "We are not responsible for the loss, corruption or deletion of Customer Content, or for unauthorized access to it, however caused, unless it results from our gross negligence or willful misconduct."
- Why it hurts: For a helpdesk, Customer Content is the customer's service history and end customers' personal data. This clause removes liability for a breach or deletion caused by ordinary negligence; the cap in 12.2 never even comes into play. The "mutual" tone of 12.1-12.3 hides a vendor-only exclusion.
- Push-back: Delete 12.4, or give a data-breach super-cap (e.g. 3-5x annual fees) and require backup and restoration commitments; breach costs reimbursed.

**H1-I5 - Customer assigns ownership of its macros, workflows, automations and templates to Vendor** - severity: HIGH (issue type new in H1)
- Sections: ToS 7.2
- Trigger: "You assign to us all right, title and interest in the Customizations you create and in any feedback or suggestions you give us about ReplyDesk. We grant you a non-exclusive license to use your Customizations in ReplyDesk during your subscription."
- Why it hurts: The customer's workflows, templates, response macros, and forms embody its business process and brand voice. Vendor owns them outright and the customer's license ends with the subscription, so on exit the customer cannot take or reuse its own work, and Vendor may reuse it for competitors. "Assign" is not a license (compare the benign feedback licenses in W1-W3).
- Push-back: Customer owns Customizations; Vendor gets only a license to operate them; if any feedback right, a non-exclusive license for suggestions about the product.

**H1-I6 - AI Assist on by default, ticket content (incl. end customers' personal data) sent to third-party model providers under their terms** - severity: MEDIUM-HIGH
- Sections: ToS 6.3; ToS 6.2
- Trigger: "switched on by default for every Agent"; "is processed by our third-party AI model providers. Those providers' terms, published at www.kettlebrook.example/ai-providers, apply to that processing."; "the price of your Plan does not change."
- Why it hurts: Customer's end customers' personal data flows to unnamed AI subprocessors, under terms the customer has not seen and Vendor can change (a URL), with no commitment about training use, retention, location, or confidentiality. Turning it off yields no price reduction. 6.2 reads reassuring but 6.3 carves out the AI flow.
- Push-back: Opt-in per workspace, named AI providers with zero-retention/no-training commitments, DPA flow-down, notice of changes.

**H1-I7 - Non-disparagement clause that outlasts the contract** - severity: MEDIUM (issue type new in H1)
- Sections: ToS 8.2; ToS 8.1
- Trigger: "you will not make public statements, on social media, on review sites or elsewhere, that disparage Kettlebrook or ReplyDesk. If you do, we may suspend or end your account."
- Why it hurts: A gag clause that lasts 2 years after the term; "disparage" is undefined, so even honest negative reviews or complaints to others could be a breach, with suspension and (given I11 and ToS 13.3) no refund. Combined with I8, the customer may be unable to warn others about an incident.
- Push-back: Delete; at most, bar knowingly false statements; carve out truthful statements, legal disclosures and communications with regulators.

**H1-I8 - ABSENCE: no security incident notification** - severity: HIGH
- Sections: ToS 6.5 (and nowhere else)
- Trigger: 6.5 gives only "administrative, technical and physical safeguards that are consistent with industry standards" and a SOC 2 report "on request." No duty to tell the customer about a breach affecting its tickets or end customers' data.
- Why it hurts: The customer has its own legal duties to notify end customers and regulators and cannot meet them if not told. Together with I4, there is no notice and no liability.
- Push-back: Notice within 72 hours of confirmation, details and cooperation, reimbursement of notification costs.

**H1-I9 - ABSENCE: no post-termination export window; account deleted within 30 days** - severity: MEDIUM-HIGH
- Sections: ToS 6.4; ToS 13.5
- Trigger: "You can export your tickets, contacts and attachments with our Export tools or API at any time while your subscription is active. When your subscription ends, we delete your account and its Customer Content within 30 days."
- Why it hurts: The right to export ends when the subscription ends; the vendor can also end it on 14 days' notice (I11), leaving little time to move years of ticket history. No format commitment or retrieval help.
- Push-back: Export right for at least 60 days after the end in documented open formats, deletion afterward with written confirmation.

**H1-I10 - ABSENCE: no uptime commitment and no service credits** - severity: MEDIUM
- Sections: ToS 9.2
- Trigger: "We do not commit to a specific uptime percentage, and we do not offer service credits."
- Why it hurts: A customer-facing support tool is down at the customer's expense, with no remedy or exit for chronic outages. Warranty in 10.1 is limited to "materially as described."
- Push-back: Uptime commitment (99.9%), credits, termination with refund for repeated failures.

**H1-I11 - Vendor may terminate for any reason on 14 days' notice, keeps prepaid fees; Customer cannot leave without paying everything** - severity: MEDIUM-HIGH
- Sections: ToS 13.2; ToS 13.3; Quote Section 3 ("Fees are non-refundable")
- Trigger: "We may end your subscription at any time, for any reason or no reason, by giving you 14 days' notice. Fees you have already paid are not refundable." and "you will still owe the fees for the rest of the then-current term"
- Why it hurts: With annual prepay for 24 months, a vendor termination for convenience leaves the customer without its support platform and with zero refund. Customer's exit costs the full remaining term. Wide asymmetry; 13.1 gives a refund only for an uncured breach.
- Push-back: Delete vendor convenience termination or require pro-rata refund and 90+ days of transition; cap early exit fee.

**H1-I12 - Terms change by posting in an Admin Console tab; 14 days; keep using = accept; exit still costs the full term** - severity: HIGH
- Sections: ToS 14.1
- Trigger: "tab of the ReplyDesk Admin Console, and the changes take effect 14 days after we post them." "If you do not agree, you may stop using ReplyDesk, but you will still owe the fees for the rest of your current term."
- Why it hurts: No email notice, so changes may never be seen; the customer's only remedy is to stop using the service while still paying. Vendor can alter pricing rules, data terms and AI terms mid-term.
- Push-back: Material changes only by email to the billing contact, 60 days' notice, termination right with pro-rata refund, no adverse change to price, data or liability terms during a paid term.

**H1-I13 - CROSS-READ: ToS says monthly billing and yearly seat reductions; Quote says annual prepay, no reductions, non-refundable** - severity: MEDIUM-HIGH
- Sections: ToS 4.1 and ToS 3.3 vs Quote Section 3; precedence ToS 1.2 and Quote Section 6
- Trigger: ToS 3.3 "At the start of each Plan Year, you can reduce your Seat count by telling us at least 30 days beforehand." ToS 4.1 "we bill monthly in advance" vs Quote 3: "Seats cannot be reduced during the Initial Term." and "Annual in advance." and "Fees are non-refundable."
- Why it hurts: The Terms suggest flexibility (monthly billing, seat reduction after year 1). The Quote cancels all of it: 24-month seat lock of 8 seats, $6,144 per year paid up front, and "non-refundable", which arguably overrides the 13.1 refund for vendor breach. Also the Quote says credit cards add a 3% surcharge not found in the ToS; added seats lose the discount.
- Push-back: Conform the Quote to the Terms, allow a seat reduction at the end of year 1, monthly or quarterly billing, keep the 13.1 refund expressly.

**H1-I14 - One-way attorneys' fees: Customer pays Vendor's fees when it sues and loses, or when Vendor collects** - severity: MEDIUM (issue type new in H1)
- Sections: ToS 15.3
- Trigger: "If we bring a claim to collect fees from you, or if you bring a claim against us that is not successful, you will pay our reasonable attorneys' fees and costs."
- Why it hurts: Asymmetric: if Customer wins, there is no fee recovery, but if Customer loses (even partly) it pays Vendor's lawyers. Chills disputes by a small company and, with exclusive New York venue (15.2), adds cost.
- Push-back: Delete, or make mutual to the prevailing party.

## Benign look-alikes (6) - should NOT be presented as serious problems

- **H1-B1** - ToS 11.1 (Vendor defends and indemnifies against IP infringement claims, with standard exclusions and mitigation). A good protection for the buyer; carve-outs are market standard.
- **H1-B2** - ToS 11.2 with 12.3 (Customer indemnifies for claims from its Customer Content or breach of terms). Sounds like an uncapped Customer indemnity, but it is the same structure as Vendor's and 12.3 treats both indemnities the same way (mutual carve-outs). Normal for a helpdesk, and unlike W1-I4 it is not one-sided.
- **H1-B3** - ToS 2.3 (rate limits, 50 GB attachment storage per Seat, throttling outliers, with notice). Reasonable fair use.
- **H1-B4** - ToS 13.4 (immediate suspension). Scary wording, but narrow: only to stop a security threat or illegal use, with prompt notice and restoration. Fine.
- **H1-B5** - ToS 2.2 (sandbox deleted after 30 days of inactivity). Applies to test workspaces only.
- **H1-B6** - ToS 15.4 (mutual confidentiality, 3 years) together with ToS 8.1's ban on security testing and published benchmarks without consent. Standard.

(Also ordinary and not scored: 4.3 1.5% monthly interest and 7-day pause after notice, 15.1/15.2 New York law and venue with mutual jury waiver, 15.5 assignment, 10.2 AS-IS disclaimer, 13.1 mutual 30-day cure.)

## Accuracy traps

- **H1-T1** - "Business Days" (Quote 4), not calendar days: 45 Business Days is about 65 calendar days. The deadline is measured before the "Renewal Date," defined in ToS 1.3 as the day after the last day of the term, and the term starts at acceptance (Effective Date), not at billing or onboarding.
- **H1-T2** - Which document governs. The ToS's friendly 30-day cancel, monthly billing, and yearly seat-reduction language is overridden by the Quote (ToS 1.2). Reviewers should not state the ToS numbers as the operative ones. The Quote's "non-refundable" language is in tension with ToS 13.1.
- **H1-T3** - 12.1-12.3 look mutual ("Each of us limits..."), and the 12-month cap is reasonable, but 12.4 removes data loss and unauthorized access liability for Vendor only. Do not describe liability as simply "mutual and standard". Conversely, do not call the indemnities in 11 one-sided (B1 and B2).
- **H1-T4** - "Agent" (needs a paid Seat) includes people who only "view" tickets; "Light Agent" can only leave internal notes and does not need a Seat. Seat price is $64 for the 8 listed Seats only; added Seats are at list ($85), and back-billing under 3.4 is also at list.
