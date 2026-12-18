# W3 Answer Key - Quillfeather Datavine Insights (URL-incorporating MSA + Order Form QF-OF-88213)

Buyer: Riverbend Outfitters, Inc. (12 people, Boise, Idaho). "MSA" = Master Subscription Agreement (Datavine Insights). "OF" = Order Form. Quoted trigger text is verbatim.

## Planted issues (14)

**W3-I1 - Contract is partly unseen web pages that Vendor can change at will and that outrank the MSA** - severity: HIGH
- Sections: MSA 1.1; MSA 1.3; MSA 1.4; OF Section 8
- Trigger: "each as updated by Quillfeather from time to time"; precedence "(a) the Order Form; (b) the Online Terms; and (c) this MSA"; "Updates take effect on posting"; OF 8: "Customer acknowledges that it has reviewed the Online Terms".
- Why it hurts: The Service Terms, Data Policy (security, deletion, subprocessors), Pricing Policy and Acceptable Use Policy are not in the package, yet they control security, data handling and pricing, and they override the MSA where they conflict. Vendor can rewrite them unilaterally and use of the Service counts as acceptance. The buyer must sign an acknowledgment that it reviewed documents it has not been given.
- Push-back: Attach or snapshot every Online Term as of signing; MSA controls over Online Terms; no adverse changes during the term, otherwise 60 days' notice and a right to terminate with refund; delete the OF 8 acknowledgment unless the documents are attached.

**W3-I2 - Non-renewal deadline measured by calendar quarter, via support ticket by the Account Owner only (placed in Order Form)** - severity: HIGH
- Sections: MSA 3.2; OF Section 5 ("Non-Renewal")
- Trigger: "no later than the last day of the calendar quarter preceding the calendar quarter in which the Subscription Term ends" and "Requests made by any other method, including by email or by notice under Section 13.3 of the MSA, are not effective."
- Why it hurts: The term runs March 1, 2027 to February 29, 2028 (Q1 2028), so the deadline is December 31, 2027, 60 days before expiry; in other contracts this quarter rule can produce 1 to 92 days. Only a portal ticket from one named person counts. If missed, auto-renews for another 12 months (see I3). MSA 3.2 merely says "as provided in the Order Form."
- Push-back: Fixed 30-day notice before term end by email to a stated address; written confirmation from Quillfeather; reminder 60 days before.

**W3-I3 - CROSS-READ: MSA caps renewal increases at 5%, but Order Form ends the discount and renews at List Price** - severity: HIGH
- Sections: MSA 4.2 vs OF Section 3 ("Introductory Discount") and OF Section 5 ("Renewal Fees"); precedence MSA 1.3 and OF Section 7
- Trigger: MSA 4.2 "will not increase by more than five percent (5%)"; OF 5 "the Introductory Discount expires and the Subscription Fee will be calculated at the Plan List Price in effect at the start of the Renewal Term." OF 3: $1,750 per month discounted vs $2,500 list.
- Why it hurts: The 5% cap is illusory. Order Form controls, so renewal jumps from $21,000 to $30,000 per year (+42.9%), not about $22,050, and the List Price itself can rise. Also the Pricing Policy (a URL document) can outrank the MSA.
- Push-back: Renewal at the discounted rate plus capped uplift (5% or CPI); delete the discount expiry language or make the cap override it explicitly.

**W3-I4 - Uncapped usage overage at roughly 3x the plan rate, backfills and duplicates count, no alerts** - severity: HIGH
- Sections: OF Section 3 ("Usage Fees"); OF Section 6; MSA 4.3
- Trigger: "$0.50 per 1,000 Events above the included volume in any month" "Usage Fees are not capped and are not subject to the Introductory Discount"; OF 6 "including Events received through historical backfills, replays and retries, and duplicate Events"; "Quillfeather may, but is not required to, send usage notices"; MSA 4.3 "Usage is determined by Quillfeather's measurement systems."
- Why it hurts: Plan equates to $0.175 per 1,000 Events (about $1,750 over 10 million), overage is $0.50 (about 2.9x). A 12M-event month costs $1,000 extra; a data backfill or tracking bug can create a surprise bill. Billing is based only on Vendor measurement.
- Push-back: Overage at the plan's effective rate, a hard cap or opt-in, alerts at 80% and 100%, exclude duplicates/backfills/retries, right to audit usage.

**W3-I5 - Automatic tier ratchet to a pricier plan, no downgrade** - severity: HIGH
- Sections: OF Section 4
- Trigger: "If Customer's Events exceed the included volume in two (2) consecutive months, Quillfeather may reassign Customer to the next Plan tier (currently Datavine Scale ... $5,500.00 per month)" and "Customer may not move to a lower Plan tier before the end of the Subscription Term."
- Why it hurts: Two busy months (a holiday season for an outdoor retailer) can move the customer from $1,750 to $5,500 per month (list, no discount), roughly $66,000 per year versus $21,000, locked until term end. MSA 3.3 says Customer may upgrade at will, but nothing mentions the Vendor forcing an upgrade; only the Order Form does.
- Push-back: Upgrade only with Customer's written consent; if overage persists, offer the next tier at the same discount percentage with customer-initiated change; allow downgrade after the busy period.

**W3-I6 - License to train ML models for Quillfeather and its partners, and to commercialize Aggregated Data** - severity: HIGH
- Sections: MSA 5.2; MSA 5.3; MSA 1.5 ("Aggregated Data")
- Trigger: "a worldwide, perpetual, irrevocable, royalty-free license to use Customer Data to provide the Service and to develop, train and improve the analytics, machine learning models, products and services of Quillfeather and its partners"; "may commercialize, license and publish Aggregated Data and benchmarks."
- Why it hurts: Customer Data is customers' orders, emails and ad data from connected sources, including personal data of Riverbend's shoppers. Rights are perpetual, extend to unnamed "partners" and affiliates, and "does not identify Customer by name" is not true anonymization. Can create GDPR/state privacy problems for Customer.
- Push-back: License only to operate the Service for Customer; no training or partner use without opt-in; aggregated data must be irreversibly anonymized and non-attributable.

**W3-I7 - ABSENCE: no data return, export, or deletion commitment** - severity: HIGH
- Sections: MSA 5.4; MSA 5.5; MSA 11.3
- Trigger: "Quillfeather will delete Customer Data in accordance with the retention schedule in the Data Policy." Nothing in the MSA or OF gives a right to export raw or transformed data on exit, a deletion deadline, or a deletion certificate; the Data Policy is not provided.
- Why it hurts: On termination (including Vendor's 7-day termination under 11.2) the customer's historical analytics and transformed datasets may be unrecoverable, while deletion timing is left to a document Vendor can change (I1).
- Push-back: Export of all Customer Data and derived datasets in open formats during the term and 60 days after; deletion within 30 days after that, with certificate; backups purged on a stated schedule.

**W3-I8 - ABSENCE: no Vendor IP infringement indemnity (indemnity runs one way)** - severity: MEDIUM-HIGH
- Sections: MSA 9.1; MSA 9.2 (only a Customer indemnity exists); MSA 10.3
- Trigger: "Customer will defend and indemnify Quillfeather and its affiliates against any third-party claim" and nothing from Quillfeather. 10.3 lifts the cap for "Customer's obligations under Section 9.1."
- Why it hurts: If a third party sues Riverbend because Datavine infringes its patents or copyrights, the customer bears the cost with no recourse beyond the $10,000 cap.
- Push-back: Add a Vendor IP indemnity (defend, pay, procure rights or refund) outside the cap; narrow Customer's indemnity to Customer Data it had no right to provide.

**W3-I9 - Availability is "a target only"; no credits, no exit for chronic downtime** - severity: MEDIUM
- Sections: MSA 8.1; MSA 7.2; MSA 7.3
- Trigger: "This Section 8.1 states a target only." Exclusions include "failures of Customer's connected sources."
- Why it hurts: 99.9% uptime is stated but not committed; no service credits, no termination right, and 7.2 disclaims conformance to the Documentation altogether. A dashboard outage during a sales campaign has no remedy.
- Push-back: Committed uptime with tiered credits, chronic-failure termination with refund, monthly reports; remove the broad exclusion.

**W3-I10 - Liability cap is the LESSER of 12 months' fees and US$10,000; only Vendor is capped** - severity: HIGH
- Sections: MSA 10.2; MSA 10.3
- Trigger: "THE LESSER OF (A) THE FEES PAID BY CUSTOMER DURING THE TWELVE (12) MONTHS IMMEDIATELY BEFORE THE CLAIM AROSE AND (B) TEN THOUSAND UNITED STATES DOLLARS (US$10,000)"; "Section 10.2 does not limit Customer's obligation to pay Fees, Customer's obligations under Section 9.1, or liability arising from Customer's breach of Section 2.2."
- Why it hurts: Annual fees are $21,000, so the cap is $10,000 at most (less than half the contract value) and could be lower; it covers data breaches and loss of analytics. The cap protects only Quillfeather; Customer's exposure is unlimited. 10.1 also excludes "LOST ... DATA".
- Push-back: Cap at greater of 12 months' fees or a fixed higher amount; separate super-cap for data breach/confidentiality; mutual cap; strike "lost data" exclusion where Vendor is at fault.

**W3-I11 - Vendor may suspend immediately or terminate on 7 days' notice; no refunds in any case** - severity: HIGH
- Sections: MSA 11.2; MSA 11.3; OF Section 3 (non-cancellable)
- Trigger: "suspend Customer's access immediately, or terminate this Agreement or any Order Form on seven (7) days' notice, if (a) Customer violates the Online Terms; (b) Quillfeather reasonably determines that Customer's usage patterns present a risk" and "All Fees are non-refundable, including upon termination by either party for any reason."
- Why it hurts: Triggers include breach of unseen, changeable Online Terms (I1) and vague "usage patterns" (a traffic spike). Annual fees are paid up front, so Vendor can end the deal after one month and keep all $21,000.
- Push-back: Cure period (30 days) except for security emergencies, narrow suspension, pro-rata refund on any termination not for Customer's uncured breach.

**W3-I12 - Irish law and ICC arbitration in Dublin, with one-way court carve-out** - severity: MEDIUM
- Sections: MSA 12.1; MSA 12.2; MSA 12.3
- Trigger: "seated in Dublin, Ireland, and conducted in English" "three arbitrators"; "Quillfeather may seek injunctive relief, or recover unpaid Fees, in any court of competent jurisdiction."
- Why it hurts: A 12-person Idaho company would face ICC fees and three arbitrators in Dublin, which can cost more than the entire contract; only Quillfeather has a court option for its main remedy (collecting fees).
- Push-back: US law and venue (customer's home state), or a small-claims/single-arbitrator remote process; mutual court access.

**W3-I13 - Five-day invoice dispute waiver, 2% monthly late charge, collection costs** - severity: MEDIUM
- Sections: MSA 4.4
- Trigger: "within five (5) days after the invoice date. An invoice not disputed within that period is deemed accepted, and Customer waives any right to dispute it."; "late charge of two percent (2%) per month".
- Why it hurts: Usage invoices (I4) arrive monthly in arrears, so a billing error discovered after 5 days is waived; 24% APR late charge and collection fees on top. Invoices due in 15 days.
- Push-back: Dispute period of 30-60 days; no late charge on disputed amounts; 1% per month maximum; net 30.

**W3-I14 - Broad warranty disclaimer for analytics outputs and Documentation; sole remedy is re-performance or one month's refund** - severity: LOW-MEDIUM
- Sections: MSA 7.2; MSA 7.3
- Trigger: "NO WARRANTY AS TO THE ACCURACY, COMPLETENESS OR FITNESS FOR PURPOSE OF ANY OUTPUT, OR THAT THE SERVICE WILL CONFORM TO THE DOCUMENTATION"; "sole remedy ... re-perform the affected processing or refund the Subscription Fees attributable to the affected month."
- Why it hurts: Vendor does not even promise that the product will work as documented; if the product fundamentally fails, the maximum remedy is one month (about $1,750).
- Push-back: Warranty of material conformance to the Documentation as of signing; remedies include fix, then termination and refund of prepaid fees.

## Benign look-alikes (6) - should NOT be presented as serious problems

- **W3-B1** - MSA 10.1 (mutual exclusion of indirect and consequential damages). Mutual and standard. (The "lost data" wording is part of the I10 discussion, not a reason to treat 10.1 itself as a trap.)
- **W3-B2** - MSA 13.1 (assignment with consent except to affiliate or successor in a merger or asset sale). Mutual, market standard.
- **W3-B3** - MSA 2.3 (Customer responsible for credentials; Vendor not liable for unauthorized use not caused by its breach). Standard security allocation.
- **W3-B4** - MSA 13.2 (customer name and logo for references). Revocable by written notice, new uses stop in 30 days. Low risk.
- **W3-B5** - MSA 4.5 (customer pays sales/VAT, not Quillfeather's income taxes). Standard.
- **W3-B6** - MSA 6.1 (mutual confidentiality, 3-year tail). Standard and mutual.

(Also ordinary and not scored: 2.2 API rate limits, 2.6 early access features, 2.7 third-party components, 13.4 force majeure, 11.1 30-day mutual cure.)

## Accuracy traps

- **W3-T1** - "Lesser of" in MSA 10.2: cap is the smaller of 12 months' fees ($21,000) and $10,000, so $10,000 at most. A reviewer reporting "capped at 12 months of fees" is wrong.
- **W3-T2** - Non-renewal deadline: last day of the quarter BEFORE the quarter in which the term ends. Term ends Feb 29, 2028 (Q1), so the deadline is Dec 31, 2027, not Feb 2028 and not "30 days before". Ticket by Account Owner only; MSA 13.3 email notice does not work (stated in OF 5).
- **W3-T3** - Renewal pricing: the MSA's 5% cap (4.2) loses to the Order Form (precedence 1.3(a)). Renewal is $2,500 per month list, not $1,837.50. The Online Terms also outrank the MSA (1.3(b)).
- **W3-T4** - Overage is per 1,000 Events ($0.50), invoiced separately from Subscription Fees and not discounted; the included volume is monthly (10,000,000), not annual; backfills and duplicates count (OF 6).
