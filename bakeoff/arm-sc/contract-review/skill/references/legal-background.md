# Legal background (US-focused; researched December 2026; verify before relying on it)

Use this to add context. Do not present any of it as a guarantee. The safest assumption for a business buyer is that **the contract's words control**, so negotiate the clause instead of counting on a statute to rescue you.

## Auto-renewal statutes mostly protect consumers, not businesses
- Most US state automatic-renewal laws (California's ARL and the newer New York consumer law among them) protect **consumers**. A company buying SaaS usually falls outside them.
- The FTC's 2024 "Click-to-Cancel" (Negative Option) rule was **vacated by the Eighth Circuit on July 8, 2025** on procedural grounds, before it took effect. The older 1973 Negative Option Rule, ROSCA, and Section 5 still exist, but they mostly concern consumers. Do not tell the user the FTC rule protects them.
- **Two states do reach business-to-business contracts:**
  - **New York General Obligations Law 5-903:** covers contracts for service, maintenance, or repair of real or personal property with an automatic renewal longer than one month. The renewal clause is unenforceable against the customer unless the provider gave written notice, **at least 15 and no more than 30 days** before the customer's deadline to cancel, calling attention to the renewal clause. Courts have read the scope broadly, but whether a particular SaaS contract counts as a "service" contract under 5-903 is not settled. Raise it as a possible argument only, when NY law governs or the customer is in NY.
  - **Wisconsin Stat. 134.49:** covers business-services contracts and business equipment leases with a Wisconsin connection, for renewals longer than one month. It requires a conspicuous disclosure in the contract (with the customer's initials on that page) and a written reminder **15 to 60 days** before the decline deadline; if not met, the renewal provision is unenforceable. Customer damages remedies exist in some cases.
  - Illinois's Automatic Contract Renewal Act reportedly excludes business-to-business contracts.
- Practical upshot: always tell the user the exact non-renewal deadline and to calendar it, regardless of state law. Mention NY/WI only if the contract or customer location makes it relevant, framed as "possible leverage, confirm with a lawyer."

## Market norms (for calibrating "is this normal?")
These come from practitioner and buyer-side commentary, not law. Use them to judge how hard to push.
- **Liability cap:** 12 months of fees paid/payable is the common baseline. Caps of 1-6 months are vendor-favorable. Customer-side counsel routinely ask for a higher **super cap** (often 2-5x annual fees, sometimes uncapped) for data breach, confidentiality, and data-protection claims, and for indemnities to sit outside the general cap. Vendors usually carry cyber insurance, which supports the ask.
- **Renewal price caps:** buyer-side anchors are about 3-5% per year or CPI-linked ("lesser of X% or CPI"). Many contracts have no cap at all, so expect pushback, but asking is normal. Watch for the newer pattern of multiplying the cap by renewal-term years (3% x 3 years = 9%), and for caps that skip add-ons, new editions, or the base list price.
- **AI and data use:** the clause patterns that quietly allow AI training are "provide, maintain, and improve the services," "aggregated/anonymized/de-identified data" carve-outs (sometimes with vendor *ownership*), cross-customer "insights," and usage-data definitions broad enough to include prompts. Unilateral updates by hyperlinked policy can expand data use mid-term. The customer-side fix is purpose limitation, separate rules for content vs telemetry, opt-in for training, a narrow definition of derived data with no re-identification, and changes only by signed amendment.
- **Breach notice:** 24-72 hours from discovery is a common customer ask. "Without undue delay" with no number is weak.
- **Termination for convenience:** small customers rarely get mid-term convenience termination on annual SaaS deals. Ask for targeted exit triggers instead (price increase beyond cap, material adverse change, chronic SLA failure, change of control, discontinued features).
- **Data export:** a 30-90 day post-termination retrieval window, in a standard format, is a common and usually achievable ask.

## When to tell the user to get a lawyer
Recommend a paid lawyer review (a few hours of a lawyer's time) when any of these apply:
- Total commitment over the term is large relative to the company (rule of thumb: above ~$50k, or above a month of payroll).
- Regulated data: health information (HIPAA/BAA), payment card data, children's data, EU/UK personal data at scale, or data subject to customer contracts that impose their own security terms.
- The vendor will hold data the business can't operate without, and export is weak.
- Personal guarantees, exclusivity, non-competes, or IP assignment from the user to the vendor.
- Foreign governing law or mandatory arbitration abroad.
