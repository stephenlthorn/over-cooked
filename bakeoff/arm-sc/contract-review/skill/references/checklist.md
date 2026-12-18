# SaaS Vendor Agreement Checklist (customer side)

Every item gets a status in the report: **Found** (cite section and quote), **Silent** (the contract does not address it - say whether silence helps or hurts), or **N/A** (say why). Silence is often the risk: no data-export right, no breach-notice deadline, and no price cap all hurt you by omission.

Severity guide for a ~12-person company:
- **High** - can cost real money or lock you in: a missed renewal, an uncapped price increase, losing your data, uncapped liability running from you to the vendor, a large non-cancellable commitment.
- **Medium** - unfair, and worth asking to change, but bounded.
- **Low** - note it, and only ask if you have leverage left.

## Contents
1. Term, renewal, and notice
2. Price and fees
3. Termination and exit
4. Suspension
5. Liability and indemnity
6. Data: ownership, use, AI, security, exit
7. Service quality: SLA, support, warranties
8. Unilateral changes and documents pulled in by reference
9. Legal mechanics: law, disputes, assignment, publicity, audit
10. Cross-document checks (order form vs master agreement)

---

## 1. Term, renewal, and notice
| # | Check | Red flag | Good |
|---|---|---|---|
| 1.1 | Initial term length and start date | Term starts at signing, not when you can actually use the service. Multi-year terms for a tool you haven't proven. | 12 months, starting at go-live/provisioning. |
| 1.2 | Auto-renewal | Renews automatically. Watch for a renewal term **longer than the initial term** ("renews for successive periods equal to the Initial Term" on a 3-year deal = 3 more years). | No auto-renewal, or 12-month renewals at most, or month-to-month after the initial term. |
| 1.3 | Non-renewal notice window | Long windows (60, 90, 120+ days). Notice must go by certified mail or to an address you can't find. Notice only "in accordance with the Notices section" (go read it). | 30 days or less, by email to a named address; vendor must send a reminder 30-60 days before the deadline. |
| 1.4 | Renewal reminder | The vendor has no duty to remind you. | The vendor must send written notice before the deadline; without it the renewal is void or cancellable. |
| 1.5 | Renewal pricing | Renews "at then-current list price" (the discount disappears). See section 2. | Same price, or a capped increase. |
| 1.6 | Order form term overrides | The order form sets a different term, renewal, or notice period than the MSA. **The order form usually wins - check order of precedence.** | Consistent. |

Always compute: the last day to send notice, for the initial term and the first renewal. Use `scripts/scan_contract.py deadline`. State the assumption (received vs sent, calendar vs business days).

## 2. Price and fees
| # | Check | Red flag | Good |
|---|---|---|---|
| 2.1 | Renewal increase cap | No cap. "Then-current list price." A cap that is **per year of the renewal term** (3% x 3 years = 9%) or that compounds. A cap that covers only "subscription fees" but not support, add-ons, or new editions. | One-time cap at renewal of the lower of CPI or 3-5%, covering all fees. |
| 2.2 | Mid-term price changes | "Fees subject to change on N days notice" during a paid term. Online pricing page controls. | Fees fixed for the term. |
| 2.3 | Discounts that expire | "Introductory," "promotional," or "first-year" discounts; ramped pricing (year 2 and 3 higher). Compute the real total. | Discount applies for the whole term and renewals, or the ramp is accepted knowingly. |
| 2.4 | Minimum commitment / seat floors | You can add seats but never reduce, even at renewal. Annual minimum spend. | You can reduce seats at renewal (and ideally reduce 10-20% mid-term). |
| 2.5 | Overages / true-ups | Overage at a premium ("150% of list"). Automatic true-ups billed for the rest of the term. Seats auto-added when users are invited. Usage measured by the vendor with no visibility. | Overage at contract rate, notice before overage billing, a true-up only at renewal, admin approval for new seats. |
| 2.6 | Usage-based / credits | Prepaid credits expire. Unused balance is forfeited. Opaque unit definitions. | Rollover, clear unit definitions, alerts at 80%. |
| 2.7 | Payment terms | Net 15 or less. Annual prepayment of multi-year fees. Auto-charge to a card. | Net 30, annual in advance at most. |
| 2.8 | Late fees and collections | Above 1-1.5%/month. Customer pays collection costs or attorneys' fees one way. Suspension for any late payment. | Late fees only after written notice and 15+ days; no suspension for invoices disputed in good faith. |
| 2.9 | Non-cancellable / non-refundable | Fees non-cancellable and non-refundable **even if the vendor breaches or terminates.** | A pro-rata refund of prepaid fees if you terminate for the vendor's breach, or the vendor terminates for convenience or discontinues the service. |
| 2.10 | Taxes, implementation, and other fees | Setup, onboarding, premium support, API, storage, or export fees buried in the order form or a referenced pricing page. | All fees listed on the order form; no fees not stated there. |
| 2.11 | Total commitment | Not stated plainly. | Compute it: fees x term + known fees, plus worst-case renewal. |

## 3. Termination and exit
| # | Check | Red flag | Good |
|---|---|---|---|
| 3.1 | Customer termination for cause | Long cure periods (60+ days). Termination only for "material" breach with no refund. | 30-day cure, a pro-rata refund of prepaid fees. |
| 3.2 | Customer termination for convenience | None (you are locked in for the full term). | Rarely granted mid-term for small customers. Realistic asks: an exit if the vendor raises prices, changes terms materially, is acquired, or misses the SLA repeatedly. |
| 3.3 | Vendor termination rights | Vendor may terminate for convenience on short notice, or "for any reason." Vendor may discontinue the product. | Vendor terminates only for your uncured material breach or non-payment; 90+ days notice and a refund for discontinuation. |
| 3.4 | Termination for insolvency | One-sided. | Mutual. |
| 3.5 | Effect of termination | All remaining fees for the full term accelerate and become due immediately on termination for any reason. | No acceleration unless you terminate without cause. |
| 3.6 | Transition assistance | None. | 30-90 days of continued access at the same rates, and reasonable help migrating. |

## 4. Suspension
| # | Check | Red flag | Good |
|---|---|---|---|
| 4.1 | Suspension triggers | "Any breach," "any late payment," or "at our sole discretion," with no notice. | Only for an emergency security threat, illegal use, or non-payment 30+ days after written notice. Suspension limited to the offending part, prompt restoration. |
| 4.2 | Fees during suspension | Fees continue while suspended without fault. | No fees during a wrongful suspension. |

## 5. Liability and indemnity
| # | Check | Red flag | Good |
|---|---|---|---|
| 5.1 | Vendor liability cap amount | Fees paid in the prior 1-6 months; a fixed small dollar amount; "fees paid" (vs "paid or payable") when you prepaid or haven't paid yet. | 12 months of fees paid or payable (market baseline). |
| 5.2 | Mutuality | **The cap protects only the vendor.** Your liability (fees, indemnity, "misuse") is uncapped. | Mutual cap, with the same exclusions for both sides. |
| 5.3 | Exclusions from the cap (super cap) | Data breach / confidentiality / data-protection losses fall inside the tiny general cap, or are expressly excluded from vendor liability. | Data breach, confidentiality, and data-protection obligations carry a higher "super cap" (2-5x annual fees, or a fixed floor) or are uncapped. The vendor's IP indemnity, gross negligence, and willful misconduct are uncapped. |
| 5.4 | Consequential damages waiver | It waives "loss of data," notification costs, and regulatory fines, so a breach costs the vendor nothing. | Breach costs (notification, credit monitoring, forensics, regulatory fines, reasonable remediation) are expressly recoverable as direct damages. |
| 5.5 | Vendor IP indemnity | None, or excluded from cap, or "sole remedy is a refund." | The vendor defends you against claims that the service infringes third-party IP; you get a fix, a replacement, or a refund. Uncapped, or under the super cap. |
| 5.6 | Customer indemnity | Broad: you indemnify for "any claim arising from your use of the Services," or for the vendor's own negligence. Uncapped. | Narrow: limited to your data infringing rights or your violation of law/AUP. Capped or mutual. |
| 5.7 | Data-breach indemnity | None. | The vendor indemnifies third-party claims and regulatory actions caused by its security failure. |
| 5.8 | Insurance | No insurance commitment. | Cyber/E&O coverage the vendor commits to (e.g., $1-5M), naming the amount. This makes a super cap credible. |

## 6. Data: ownership, use, AI, security, exit
| # | Check | Red flag | Good |
|---|---|---|---|
| 6.1 | Ownership | Silent, or the vendor owns "outputs," "derived data," or "content created using the Services." | You own your data and all outputs generated from it. |
| 6.2 | Vendor license to your data | "Perpetual," "irrevocable," "worldwide," "for any purpose," "to improve our products and services." | Only as needed to provide the services to you, for the term. |
| 6.3 | Aggregated / de-identified data | The vendor may use and **own** aggregated or anonymized data for any purpose, with no definition or bar on re-identification. | Narrow definition (cannot identify you or any person), no re-identification, no sale, no use of your content (vs usage metrics). |
| 6.4 | AI / ML training | Your data or prompts train vendor or third-party models, including via "service improvement." Opt-out buried. New AI features turned on by default. | No training on your content without opt-in; third-party AI subprocessors bound by the same limits; notice before new AI features process your data. |
| 6.5 | Security standard | "Commercially reasonable" with nothing more. Security docs only "available upon request." | A named standard (SOC 2 Type II / ISO 27001), encryption in transit and at rest, a duty to maintain it for the term. |
| 6.6 | Breach notification | No deadline, or "without undue delay" only, or notice only "as required by law." | Notice within 48-72 hours of discovery, with details and cooperation. |
| 6.7 | Subprocessors | The vendor can add any subprocessor, without notice. | A published list, notice of changes, a right to object or terminate, and the vendor stays liable. |
| 6.8 | DPA / privacy | No DPA when the data includes personal information of customers or employees. HIPAA data without a BAA. | A DPA attached; a BAA if PHI; data location stated if it matters. |
| 6.9 | Data export | No right to export, or export only in a proprietary format, for a fee, or by "request." | Self-serve export any time in a standard format (CSV/JSON/native), at no added cost. |
| 6.10 | Post-termination retention and deletion | Data deleted immediately, or within days, of termination. No retrieval window. Or the opposite: retained indefinitely. | A 30-90 day retrieval window after termination, then deletion with certification on request. |
| 6.11 | Confidentiality | One-way (protects only the vendor), or your data not expressly included as your confidential information. | Mutual; your data is your confidential information. |

## 7. Service quality: SLA, support, warranties
| # | Check | Red flag | Good |
|---|---|---|---|
| 7.1 | Uptime SLA | No SLA, or the SLA lives at a URL the vendor can change. Broad exclusions (any "scheduled" or "emergency" maintenance, third-party outages). | 99.5-99.9% monthly with defined exclusions; maintenance windows with notice. |
| 7.2 | SLA credits | Credits are the "sole and exclusive remedy." Credits capped at 5-10%. Credit must be claimed within a few days. | Escalating credits, plus a right to terminate with a refund after repeated misses (e.g., 3 months in any 12). |
| 7.3 | Support | Undefined, or "commercially reasonable efforts." | Response times by severity. |
| 7.4 | Warranties | "As is." There is no warranty that the service matches its documentation. The vendor can reduce functionality during the term. | The service performs materially per documentation; no material reduction in functionality during the term; fix-or-refund remedy. |

## 8. Unilateral changes and documents pulled in by reference
| # | Check | Red flag | Good |
|---|---|---|---|
| 8.1 | Right to change terms | "We may modify these terms at any time by posting; continued use = acceptance." | Changes bind you only at renewal, or by signed amendment; material adverse changes give you an exit with a refund. |
| 8.2 | Documents pulled in by URL | AUP, SLA, DPA, security policy, pricing, "Product-Specific Terms" incorporated at a URL "as updated from time to time." **You have not seen them; they can change.** | Versions fixed as of the effective date, attached, or changes cannot materially reduce your rights. |
| 8.3 | Order of precedence | Online terms or later click-throughs override the signed agreement. Vendor's invoice terms control. | Signed order form > signed MSA > referenced docs; click-through terms in the product are void. |
| 8.4 | Click-through by users | Any employee clicking "I agree" in-app binds the company to new terms. | Clicks inside the product do not amend the agreement. |

## 9. Legal mechanics
| # | Check | Red flag | Good |
|---|---|---|---|
| 9.1 | Governing law / venue | Vendor's home state or a foreign country; exclusive venue far from you. | Your state, or neutral (Delaware/NY), or "defendant's home venue." |
| 9.2 | Arbitration / jury / class waiver | Mandatory arbitration in the vendor's city, at your expense. | Mutual; small-claims carve-out; costs split or vendor-paid. |
| 9.3 | Attorneys' fees | One-way (you pay the vendor's fees). | Prevailing party, mutual. |
| 9.4 | Shortened claim period | "Any claim must be brought within one year." | Statutory period. |
| 9.5 | Assignment | The vendor can assign freely (including to a competitor of yours); you cannot assign even in a sale of your company. | Mutual; either side may assign in a merger or sale of substantially all assets. |
| 9.6 | Publicity | The vendor may use your name and logo without asking. | Only with prior written consent. |
| 9.7 | Audit of your usage | The vendor can audit you on short notice, you pay its costs, and back-fees at list price. | 30 days notice, once a year, at the vendor's cost unless underpayment exceeds 5%. |
| 9.8 | Restrictions on you | Bans on benchmarking, competing, or hiring vendor staff (non-solicit). | Reasonable restrictions only. |
| 9.9 | Force majeure | Covers the vendor's own failures (subcontractor outages, cyberattacks) and excuses payment of nothing on your side. | Mutual; it excludes events that the vendor's required security or business continuity should have prevented; you may terminate if it lasts 30+ days. |
| 9.10 | Entire agreement | It wipes out sales promises (features, roadmap, integrations) that you are relying on. | Anything you are relying on is written into the order form. |

## 10. Cross-document checks
- Read the **order form first**, then the MSA, then every referenced document provided. Order forms often contain "Special Terms" that override protective MSA clauses ("Section X shall not apply").
- Check the order of precedence clause and apply it to every conflict you find. Report each conflict with both quotes and which one wins.
- Check every **defined term** that drives money or risk ("Fees," "Subscription Term," "Customer Data," "Aggregated Data," "Downtime"). A narrow definition can gut a protective clause (e.g., "Fees" = only "Subscription Fees paid in the prior 3 months").
- Check cross-references: if a clause says "subject to Section 12," read Section 12. Broken cross-references (pointing to a nonexistent section) should be flagged.
- Check survival clauses: which obligations (payment, indemnity, vendor data rights) survive termination?
