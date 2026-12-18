# T6 Answer Key - Stratum Data Cloud (Order Form SD-2027-5528, MSA v7.0, Exhibits A, B, C)

Provider: Stratum Data Cloud, Inc. Customer: Tidewater Logistics Group, Inc. References: "OF" = Order Form ("ST n" = Special Term n); "MSA x.y"; "Exh A/B/C x.y" (Exh A = SLA, Exh B = DPA, Exh C = Support and Professional Services). P1-P5 are the "obvious" kind; P6-P23 are subtle (multi-hop, definitions, exhibits, absences, computed).

## Computed facts a reviewer should get right

- Dates: Effective Date Apr 1, 2027; Initial Term 24 months, Apr 1, 2027 - Mar 31, 2029. Contract Year 1 = Apr 1, 2027 - Mar 31, 2028; Contract Year 2 = Apr 1, 2028 - Mar 31, 2029. Invoice 1 dated Apr 1, 2027, due May 1, 2027 (30 days). Non-renewal notice 90 days before Mar 31, 2029 = Dec 31, 2028; email to renewals@ is effective when sent (MSA 5.3). Onboarding hours expire 90 days after the Effective Date = Jun 30, 2027 (OF ST 2, Exh C 3.1).
- Purchased Credits: $60,000 / $2.50 = 24,000 per Contract Year. Price ladder: contract $2.50; list $3.00 (MSA 4.12); On-Demand $3.50. $3.50 is 40% above contract; $3.00 is 20% above contract.
- Renewal at list: 24,000 x $3.00 = $72,000 per year (+$12,000, +20%), with no cap; Renewal Term Apr 1, 2029 - Mar 31, 2030.
- Credits expire at 11:59 p.m. UTC on Mar 31 (MSA 4.5), which is 7:59 p.m. Eastern Daylight Time in Norfolk (UTC-4 on Mar 31). Year-1 credits therefore expire Mar 31, 2028 at 7:59 p.m. local.
- Rollover example (MSA 4.4, 4.5): Year 1 consumption 15,000 Credits, so 9,000 unused. Rollover cap = 10% x 24,000 = 2,400; the other 6,600 Credits expire = 6,600 x $2.50 = $16,500 forfeited. Rollover Credits are applied after the Year 2 Purchased Credits (4.4), so if Year 2 consumption is 24,000 or less, the 2,400 Rollover Credits ($6,000) expire unused too. Total value lost = 9,000 x $2.50 = $22,500, 37.5% of one year's commitment.
- On-Demand overage (MSA 4.6): 3,000 On-Demand Credits cost 3,000 x $3.50 = $10,500 instead of $7,500 at contract price (premium $3,000), with no notice to Customer and no suspension.
- Expansion ratchet (OF ST 1): Year 1 consumption 27,000 Credits (24,000 purchased + 3,000 On-Demand = 12.5%, over the 10% trigger). Year 2 Committed Annual Spend resets to the greater of $60,000 and 110% x 27,000 x $2.50 = 29,700 x $2.50 = $74,250 (+$14,250), and every Renewal Term. Spike scenario: normal use 22,000 + one runaway 4X-Large Warehouse for 48 hours (128 Credits/hr x 48 = 6,144 Credits) = 28,144 Credits; On-Demand = 4,144 (17.3%), costing 4,144 x $3.50 = $14,504; Year 2 commit = 110% x 28,144 = 30,958.4 Credits x $2.50 = $77,396 (+$17,396, permanently).
- Runaway cost (MSA 3.2): 4X-Large 128 Credits/hr x 48 hours = 6,144 Credits = $15,360 at $2.50, $21,504 at $3.50. A multi-cluster X-Large (16 Credits/hr per cluster, Exh C 13.1) at the default maximum of 10 clusters (Exh C 2.2) for 24 hours = 16 x 10 x 24 = 3,840 Credits = $9,600 ($13,440 at $3.50).
- Refund formula (MSA 6.5): prepaid $60,000; terminate for Stratum's breach after 14,000 Credits consumed: refund = $60,000 - 14,000 x $3.50 = $11,000, versus $60,000 - 14,000 x $2.50 = $25,000 on the contract price: $14,000 lost. The refund is not prorated for time.
- Storage and Data Transfer (MSA 4.7, OF): outside Credits and outside the commitment. Illustration: 12 TB active data plus 6 TB of time-travel, fail-safe and clones = 18 TB x $23 = $414/month versus $276 for active data alone (+$138/month, $1,656/yr). Exporting 18 TB at termination (MSA 6.7) at $90/TB = $1,620.
- SLA (Exh A): 99.9% of a 30-day month (43,200 minutes) allows 43.2 minutes of Downtime (Exh A 9.1) before exclusions; 99.0% allows 7.2 hours. Monthly Fee = $60,000 / 12 = $5,000. Credits: 5% = $250 (100 Credits), 10% = $500 (200 Credits), 20% = $1,000 (400 Credits), issued as Credits that expire at the end of the Contract Year (Exh A 3.3). Premier Support costs 10% x $60,000 = $6,000 per year (Exh C 1.3) and is needed for any credit; Customer has Standard Support (OF).
- Liability cap (MSA 11.2): Fees PAID in the 12 months before the first event. Before Invoice 1 is paid (due May 1, 2027) = $0; after payment up to $60,000 plus usage invoices. Customer's own Fee, indemnity and Section 3.1 (Policies) liabilities are uncapped (11.3).
- Acceleration (MSA 6.4): Stratum terminating in Contract Year 1 for a Policy violation (6.3) makes the unpaid Contract Year 2 commitment of $60,000 due at once, with no refund of Year 1 (6.5 applies only to Customer termination under 6.1).

## Obvious problems

**P1. Auto-renewal at list price.** MSA 5.2, 5.3, 5.4, 4.12; OF "Credit Price Protection".
What: Renews for 12 months unless notice 90 days before the end (Dec 31, 2028); renewal Credit Price and commitment at "then-current list prices" ($3.00 on the date of this MSA); no reminder required (5.4). Why: +$12,000/yr on the same volume, and uncapped; price discovered after the deadline. Severity: must-fix. Fix: renewal price capped at the Initial Term price plus 3-5% or CPI; price notice 120 days before term end; right to renew for shorter terms.

**P2. Non-cancellable take-or-pay commitment with acceleration.** MSA 4.1, 6.3, 6.4, 6.5, 6.6; OF.
What: The Committed Annual Spend is payable whether or not Credits are consumed; no termination for convenience; if Stratum terminates (6.1 or 6.3) or Customer leaves other than for cause, all unpaid commitment for the Term is due (6.4); unused Credits expire on termination (6.6). Why: Up to $60,000 more is due at once; prepaid credits are forfeited. Severity: must-fix. Fix: cap acceleration, allow reduction at each anniversary, refund unused prepaid commitment on any Stratum-caused termination.

**P3. Automatic overage at a 40% premium with no notice or spending cap.** MSA 4.6, 4.4; OF "On-Demand Rate".
What: Once Credits run out the Services continue at $3.50 per Credit; Stratum "has no obligation to notify" or suspend; additional Credits can only be bought at list ($3.00) in $10,000 blocks that expire and do not offset On-Demand Credits already used. Why: 3,000 overage Credits cost $10,500, $3,000 more than at the contract price. Severity: should-fix. Fix: On-Demand Rate equal to the Credit Price, notice at 75/90/100% consumed, ability to set a hard cap.

**P4. One-way carve-outs from a cap based on Fees "paid".** MSA 11.2, 11.3, 10.2, 3.1.
What: Cap is Fees paid in the prior 12 months; 11.3 lifts all limits for Customer's payment obligations, Customer's indemnity (which covers claims arising from "the acts of its Authorized Users") and breach of 3.1 (compliance with Policies, which are URLs Stratum can change on posting). Nothing is lifted for Stratum (IP indemnity 10.1, data breach, confidentiality, gross negligence). Why: $0 until the first payment on May 1, 2027, then at most the fees paid; Customer's side is unlimited. Severity: must-fix. Fix: mutual cap at the greater of 12 months of fees paid or payable and a floor; mutual carve-outs (indemnities, confidentiality, data breach super-cap, willful misconduct); narrow 3.1 and 10.2.

**P5. Rates and Policies can be changed by posting.** MSA 2.4, 12.6, 1.3, 1.7, 1.11, 12.5(e).
What: Credit rates and charges for every feature other than Warehouse sizes listed on the Effective Date (serverless features, automated maintenance, search optimization, materialized views, replication, data sharing, AI functions) can be added, removed or changed on 30 days' notice by posting; Policies and Documentation change on posting; use is acceptance. Only Warehouse hourly rates are protected, only within a Contract Year (2.4). Why: Consumption on newer features can cost many multiples of today's rates and reduces how long 24,000 Credits last. Severity: must-fix. Fix: price and rate lock for the Initial Term for all features in use; 90 days' notice and a right to terminate with refund for adverse changes.

## Subtle problems

**P6. Expansion ratchet (Special Term overrides the "fixed" commitment, counts On-Demand Credits and is permanent).** OF ST 1; MSA 4.2, 4.6, 12.5(a).
What: MSA 4.2 says the commitment is fixed for the Initial Term, but ST 1 begins "Notwithstanding Section 4.2" and the Order Form controls (12.5). If On-Demand Credits exceed 10% of Purchased Credits (2,400 Credits), the commitment for every later Contract Year and Renewal Term resets to at least 110% of ALL Credits consumed the previous year x $2.50.
Why: A single runaway or a seasonal spike raises the commitment permanently: $74,250 (+$14,250) in the 27,000-Credit case; $77,396 (+$17,396) in the spike case.
Severity: must-fix.
Fix: Delete, or make it a voluntary option; if kept, apply only to recurring on-demand use, never to a spike, with a price at the committed rate, and with an ability to reduce.

**P7. Rollover: 10% cap, last-in order, UTC expiry, no rollover at end of Term (OF "Rollover" imports MSA 4.4 and 4.5).** OF "Rollover"; MSA 4.4, 4.5, 1.4, 6.6.
What: The Order Form says unused Credits "roll over" but only "as described in Section 4.5." Section 4.5 caps rollover at 10% of Purchased Credits and expires the rest without refund; Rollover Credits are applied after the new year's Purchased Credits (4.4), so they expire unused unless the new year exceeds 24,000; Credits unused at the end of the Initial Term roll over only if the Order Form renews; all unused Credits expire on termination (6.6); expiry is at 23:59 UTC.
Why: In the example Customer loses 9,000 Credits = $22,500 (37.5%).
Severity: must-fix.
Fix: Rollover of 100% of unused Credits (or 20-25% with an extension), applied oldest-first, expiring at 12 months after roll, a local-time expiry date, and a final-year extension.

**P8. Storage and data-transfer charges sit outside the commitment, include retention copies, and apply to exit.** MSA 4.7, 6.7, 6.9; OF ("Storage", "Data Transfer").
What: Storage is billed at $23/TB/month on data "including data retained for time travel and fail-safe recovery, cloned objects and staged files." Data Transfer is billed at $90/TB for data out of the Region or to another cloud platform, "including by export of Customer Data," and the 30-day export window (6.7) uses the same charge. Neither is drawn from Credits.
Why: Retention copies inflate the TB billed (+$1,656/yr in the example); leaving costs $1,620 for 18 TB; both are extra to the $60,000, and the rates are in a URL table (P5). Replication (2.9) multiplies both.
Severity: should-fix.
Fix: Storage on logical active data, retention copies at a reduced rate; free data-transfer allowance and no charge for termination exports; both applied against the commit.

**P9. Customer pays for every Credit consumed, including runaway queries, compromised credentials, reader accounts, failed and queued time and default-on features, while protections are off by default.** MSA 3.2, 3.4, 4.3(c), 2.2(b), 4.6; Exh C 2.1, 2.2, 2.3; Exh C 13.1.
What: 3.2 covers consumption "whether or not authorized ... and whether or not Customer was aware," including consumption by data-sharing recipients; 4.3(c) bills Warehouse time during which queries are "queued, fail or are re-executed"; resource monitors are "not enabled by default," notifications are best-efforts, and Stratum is not liable for failure to send them (Exh C 2.1); default settings include a 10-minute suspend window and up to 10 clusters (Exh C 2.2); Preview Features can be on by default and consume Credits (MSA 2.2(b), Exh C 2.3). There is no obligation to notify of unusual consumption (4.6).
Why: $15,360 for a 48-hour 4X-Large runaway ($21,504 if On-Demand) or $9,600 for a default multi-cluster mishap; also triggers P6.
Severity: must-fix.
Fix: Resource monitors and per-account spend caps enabled by default; anomaly alerts; refund of consumption after compromise reported within 72 hours or caused by Stratum errors; no charges for Stratum-error retries.

**P10. Metering is conclusive, the console lags 72 hours, and disputes expire 30 days after the invoice date.** MSA 4.3(d), 4.9, 4.14, 4.15, 4.8.
What: Stratum's metering is "conclusive absent manifest error"; the console may be 72 hours behind; the monthly statement is for information only; any dispute of an invoice "or the consumption on which it is based" must be made within 30 days after the invoice date (e.g. a June 1 invoice for May use: July 1); no set-off.
Why: A spike in the last days of a month can be unseen until the invoice, and the dispute window runs from the invoice date, not discovery.
Severity: should-fix.
Fix: 90-day dispute window from receipt of a detailed usage report; metering records open to audit; billing errors correctable for 12 months.

**P11. The refund formula values consumed Credits at the On-Demand Rate, and three documents use it.** MSA 6.5; Exh A 5; Exh B 4.4; MSA 10.1.
What: 6.5 refunds prepaid commitment for the then-current Contract Year less consumed Credits "valued at the On-Demand Rate" ($3.50), not the $2.50 Customer paid, and without time proration. Exhibit A (chronic failure) and Exhibit B (subprocessor objection) both route the refund through 6.5.
Why: $11,000 instead of $25,000 in the example, a $14,000 shortfall (56% of fair refund); the later in the year, the less is refunded. Also the refund is available only on Stratum's uncured breach (6.1).
Severity: must-fix.
Fix: Value consumed Credits at the Credit Price, refund the unused portion of prepaid fees in all Stratum-caused exits (SLA, subprocessor, IP, discontinuation).

**P12. SLA is narrowed to a single function and excludes most real outages; Exhibit A controls over the MSA promise.** MSA 2.8, 12.5(c); Exh A 1.1, 1.2, 1.3, 2, 6, 9.
What: MSA 2.8 promises 99.9% availability of "the Services." Exh A (which controls on its subject) calls 99.9% a "target" for the "Core Query Service" only (ability to query a running Warehouse), measured per Region, Downtime counts only when ALL users are blocked for 10+ minutes, and excludes the cloud platform provider's failures (Stratum runs on that provider), loading and ingestion, storage, data sharing, replication, serverless features, UI and APIs, weekly releases, emergency maintenance and Preview Features.
Why: A regional cloud outage or a failure of data loading does not count as Downtime at all.
Severity: should-fix.
Fix: Availability of all production features, measured per account; any material impairment counts; exclude only customer-caused and announced maintenance; cloud provider outages not excluded.

**P13. Service credits are available only with Premier Support, are paid in expiring Credits, and are small.** Exh A 3.1, 3.2, 3.3, 4.1, 4.2, 6; Exh C 1.3; OF "Support".
What: Exh A 4.1 limits credits to Premier Support subscribers; the Order Form gives Customer Standard Support, and Premier costs 10% of the commitment ($6,000/yr). Credits are percentages of one-twelfth of the commit ($5,000): $250 / $500 / $1,000, issued as Credits that expire at Contract Year end, claim within 15 days after month end, not while any amount is past due; the sole remedy (Exh A 6).
Why: Customer is not eligible; even with Premier, the best monthly credit ($1,000) is less than a sixth of the annual Premier fee.
Severity: should-fix.
Fix: Credits available to all customers, automatic, based on the total monthly bill (including usage), applicable to cash refund at termination.

**P14. Chronic-failure exit is narrow and its refund is understated (SLA x refund formula).** Exh A 5, 6; MSA 6.5.
What: The right requires three months below 99.0% in a rolling 12 months (a month with over 7.2 hours of qualifying Downtime, with all P12 exclusions), notice within 30 days after the third month or the right lapses; refund is per 6.5 (P11).
Why: In practice unreachable; and if reached, the refund is cut by the On-Demand valuation.
Severity: should-fix.
Fix: Termination right for any two months below 99.9% in 6, or one month below 99.0%, with full refund of prepaid unused commitment valued at the Credit Price.

**P15. "Service Metadata" is owned and commercialized by Stratum and falls outside confidentiality and the DPA.** MSA 1.6, 1.16, 7.1, 8.2; Exh B 1.1.
What: Service Metadata includes query text, query plans and names of databases, schemas, tables and columns "whether or not it contains or reveals Customer Data." It is not Customer Data, not Confidential Information, and not Customer Personal Data; Stratum may use, disclose and commercialize it for any purpose, including training models, during and after the Term.
Why: Query text contains literals, business logic, customer names and identifiers; schema names reveal business structure; none is protected, deletable or confined.
Severity: must-fix.
Fix: Limit Service Metadata to technical telemetry that does not contain or reveal Customer Data; treat anything containing literals as Customer Data.

**P16. Security Incident is narrow, liability is under the general cap, and no breach-cost commitments exist (absence).** Exh B 1.2, 3.2, 3.3, 8; MSA 11.2; 8.4.
What: "Security Incident" requires a confirmed breach of Stratum's systems; it excludes incidents at the cloud platform provider (the main hosting target) or at connected third-party services. Notice is within 72 hours after Stratum "becomes aware" (fine in itself). Liability for incidents is under 11.2 (Fees paid); there is no obligation to reimburse notification, forensics or credit-monitoring costs and no super-cap.
Why: A compromise at the hosting provider is not a covered incident; and breach costs fall on Customer subject to a $0 to $60,000 cap.
Severity: must-fix.
Fix: Define Security Incident to include any unauthorized access to Customer Data in Stratum's or its Subprocessors' control (including the infrastructure provider); reimbursement of breach costs as direct damages with a super-cap (3-5x annual fees).

**P17. Subprocessor changes by list update; objection exit refunds at the wrong rate and ends the whole Agreement; third-party AI models are not Subprocessors.** Exh B 4.1-4.5; MSA 12.6, 2.2(c), 6.5.
What: New Subprocessors are "noticed" by updating a URL list (Customer "may subscribe"), active in 30 days; objection within 14 days; remedy is terminating the Agreement before they begin, with the refund per 6.5 (P11); third-party models described in MSA 2.2(c) or enabled by Customer are "under their own terms and are not Subprocessors."
Why: A data-protection objection costs the whole Agreement and a reduced refund; AI vendors can receive Customer Data without notice.
Severity: should-fix.
Fix: Email notice 30 days ahead with a 30-day objection window, right to terminate affected Services only, refund at the Credit Price, and treat any entity processing Customer Data as a Subprocessor.

**P18. Policy changes by posting + immediate termination + acceleration (three clauses read together).** MSA 1.11, 3.1, 6.3, 6.4, 12.6, 11.3(c).
What: The Acceptable Use and Fair Use Policy is a URL Stratum updates "on posting"; any violation of the Policies (not only material, uncured ones) permits immediate termination under 6.3; 6.4 then accelerates the unpaid commitment for the rest of the Term; 6.5 refunds nothing; 11.3(c) makes breach of 3.1 uncapped.
Why: A policy edit or an "excessive use" finding in Contract Year 1 can end the contract and make $60,000 (Year 2) due immediately while Year 1 prepaid fees are lost.
Severity: must-fix.
Fix: Termination only for material breach after a 30-day cure; no acceleration; policies fixed as of signing.

**P19. ABSENCE: no recovery objectives and no covenant to maintain certifications.** Exh A 7; MSA 8.4; Exh B 3.1, Annex 2.
What: Stratum "maintains plans," "tests annually" and "replicates across availability zones," but commits to no recovery point or recovery time objective, no region-level failover, and 8.4 says it "currently maintains" SOC 2 and ISO 27001 while reserving the right to change safeguards.
Why: After a regional failure Customer has no contractual recovery time or data-loss limit; if attestations lapse, nothing is breached.
Severity: should-fix.
Fix: RPO of 1 hour and RTO of 8 hours for the production region, covenant to maintain SOC 2 Type II and ISO 27001, notice of lapse and a right to terminate.

**P20. License to use Customer Data to "improve the Services" (DPA instruction and MSA together).** MSA 8.1, 1.6, 12.5(b); Exh B 2.2.
What: Customer licenses Stratum to "host, copy, process and use Customer Data to provide, secure, support and improve the Services." The DPA treats "the Agreement" as Customer's documented instructions (2.2), so product-improvement use, including model training, is an authorized instruction even for personal data.
Why: Customer's shipment, customer and pricing data could train Stratum's models and features.
Severity: should-fix.
Fix: Strike "improve"; limit use of Customer Data to providing the Services to Customer; no training or benchmarking on Customer Data.

**P21. Default-on Preview Features and AI functions can send Customer Data to third-party models outside the Region.** MSA 2.2(b), 2.2(c), 8.5, 9.2; Exh B 4.5; Exh C 2.3.
What: Preview Features can be enabled by default; some features process Customer Data with third-party-hosted models "or in locations outside the Region," as described in a changeable Documentation; Exhibit B excludes those models from the Subprocessor regime; Preview Features carry no SLA and are "as is."
Why: Data residency commitments (Region) and DPA protections can be bypassed unless Customer finds and disables each feature; the consumption is billable.
Severity: should-fix.
Fix: All features that move Customer Data out of the Region or to a third-party model are opt-in; third-party model providers are Subprocessors; data residency covenant.

**P22. "Credit Price fixed for the Initial Term" does not extend to additional Credits or the 'list' reference.** OF "Credit Price Protection"; MSA 4.2, 4.6, 4.12.
What: The price lock is limited to Credits purchased through the Committed Annual Spend (4.2). Additional Credits bought mid-term cost "then-current list" ($3.00) in $10,000 increments, do not retroactively reduce On-Demand charges, and expire with the Contract Year. 
Why: A customer that watches its consumption and tops up still pays 20% over contract: $10,000 buys 3,333 Credits instead of 4,000, 667 Credits ($1,667) lost.
Severity: should-fix.
Fix: Additional Credits at the Credit Price and in any amount; credit applied to On-Demand Credits already billed in the month.

**P23. Onboarding hours expire in 90 days, migration and delays are Customer's, and the Contract Year does not move (absence of a ramp).** OF ST 2; Exh C 3.1, 3.3, 3.4, 12.1; MSA 4.5, 2.3.
What: 40 hours expire Jun 30, 2027; Customer is responsible for migration and "delay by Customer does not extend the Contract Year, the expiration of Credits or any other date." Stratum provisions Credits within 5 business days after payment (MSA 2.3), and the first Contract Year starts Apr 1 regardless. No ramped commitment for the migration period.
Why: A slow migration burns Year 1 Credits that expire Mar 31, 2028, with only a 10% rollover (P7).
Severity: should-fix.
Fix: Year 1 ramp (e.g., 50% in the first six months) or a 90-day extension; onboarding hours valid for 12 months.

## Benign look-alikes (acceptable)

- **B1.** Per-second Warehouse billing with a 60-second minimum on each start or resume (MSA 4.3(b)). Market practice.
- **B2.** Storage measured as average daily compressed volume (MSA 4.7(a)), billed monthly in arrears. The measurement method is standard (the retention-copy scope is P8).
- **B3.** Shared-responsibility terms: legality of Customer Data, security configuration, credentials, authorized-user records, cooperation, acceptable-use list (MSA 3.3, 3.4, 3.5, 3.6, 3.7, 8.7).
- **B4.** Mutual confidentiality for 5 years, trade secrets as long as secret (MSA 7.2-7.4).
- **B5.** Stratum IP indemnity with usual exclusions and remedies; exclusive-remedy and procedure language (MSA 10.1, 10.3, 10.4).
- **B6.** Aggregated, de-identified performance statistics that do not identify Customer (MSA 8.3).
- **B7.** New York law, New York County courts, mutual jury waiver (MSA 12.1).
- **B8.** Preview Features "as is" and outside the SLA; warranty with correction remedy; AS IS disclaimer (MSA 9.1, 9.2, 9.4). (The default-on aspect is P21.)
- **B9.** DPA processor basics: documented instructions, personnel confidentiality, assistance with data subject requests, audit through SOC 2/ISO reports and annual questionnaires, standard contractual clauses, authority requests, customer duties (Exh B 2.2 first sentence, 2.3, 5, 6, 9, 10, 12).
- **B10.** Payment mechanics: 1% monthly late interest, suspension only after 15 days' written notice of unpaid undisputed amounts, taxes on Customer, purchase order language, no set-off (MSA 4.10, 4.11, 4.13, 4.15).
- **B11.** Suspension for security threats or legal compliance on notice where practicable; mutual force majeure excluding payment; mutual assignment with successor exception; anti-corruption, export, interpretation clauses (MSA 6.2, 12.2, 12.3, 12.9, 12.11-12.14).
- **B12.** Customer-favorable items that look odd: non-renewal by email effective when sent (MSA 5.3); Credit Price fixed for the Initial Term (OF); customer reference right (OF ST 3, MSA 12.8); additional accounts under the same pool (MSA 2.9).

## Accuracy traps

- **X1. Dates and time zone.** Contract Year 1 is Apr 1, 2027 - Mar 31, 2028; Credits expire at 11:59 p.m. UTC, which is 7:59 p.m. Eastern on Mar 31, not midnight local; Initial Term ends Mar 31, 2029 and the cancel-by date is Dec 31, 2028 (email effective when sent); onboarding hours expire Jun 30, 2027; the first invoice is due May 1, 2027 (and until it is paid the liability cap is $0).
- **X2. Direction and size of prices.** On-Demand $3.50 is 40% ABOVE the $2.50 contract price; list $3.00 is 20% above (renewal = $72,000, not $60,000); the ratchet is 110% of Credits CONSUMED (including On-Demand), times $2.50, not 110% of the commitment.
- **X3. Which document controls.** OF ST 1 ("Notwithstanding Section 4.2") overrides the MSA's "fixed" commitment; the OF's "roll over" is expressly "as described in Section 4.5" so the MSA's limits apply; Exhibits A and C control over the MSA body on their subjects (so the 99.9% "target" for one function replaces MSA 2.8's promise); the Consumption Table, Documentation and Policies rank lowest yet can change by posting.
- **X4. Refund valuation.** The refund subtracts consumed Credits at $3.50 (On-Demand Rate), not $2.50, and is not prorated by time: $11,000, not $25,000, in the example.
- **X5. SLA base and form.** Monthly Fee is one-twelfth of the Committed Annual Spend ($5,000), excluding storage and overage; credits are paid in Credits (not cash) that expire at Contract Year end; and eligibility depends on Premier Support, which Customer does not have.
