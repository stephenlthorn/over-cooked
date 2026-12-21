Today's date: 2026-12-09 (Wednesday)

Please draft a reply to the latest message in this ticket.

## TICKET THREAD

Ticket #BP-5521 - Company: Brightpipe (email verification API, usage-based billing) - Customer: Ravi Menon <ravi.menon@kestrellogistics.example>

[2026-10-30 13:10] Ravi Menon (customer):
Hi, we're thinking of the Growth plan. Before we commit, what does overage cost if we go past the included volume?

[2026-10-30 14:25] Sam Okoro (Brightpipe support):
Hi Ravi, on Growth you get 2M verifications per month included, then overage is $0.06 per 1,000 requests. Let us know if you have any other questions!
Sam

[2026-12-02 09:48] Ravi Menon (customer):
We just got charged $4,539.00 for November. This is insane. Our API key must have been compromised around Nov 14 - we saw crazy traffic that we did not generate. On top of that, your API was throwing 502s on Nov 20 and our client retried like crazy.
Your own rep told me overage is $0.06 per 1,000, so we should owe about $543, not $4,539. I want the overage reversed.
Two more things:
1) Set a hard spend cap on our account so this can never happen again.
2) Delete the request logs from Nov 14-16. They contain our customers' email addresses and I don't want them sitting on your servers.

[2026-12-03 11:30] Jun Takeda (Brightpipe support):
Hi Ravi, I've passed this to our billing team and will update you within 2 business days.
Jun

[2026-12-09 08:15] Ravi Menon (customer):
It's been 6 days. Are you reversing the charge or not? We are consulting our lawyer about next steps.

## SUPPORT POLICY (internal) - Brightpipe Billing, Security and Data Policy v3.1

**Pricing (published price list)**
- Growth plan: $99.00 per month, includes 2,000,000 verification requests per month. Overage: $0.60 per 1,000 requests, billed in arrears on the 1st of the following month and charged automatically to the card on file. Business customers outside the US are billed without tax; US customers have no tax added on this product.
- The published price list governs. Statements by support staff do not change the price list. If a customer relies on a price quoted incorrectly by staff, escalate to the Billing Lead and do not confirm or deny that it will be honored.

**What is billable**
- Every request made with a valid API key is billable, including requests made with a key that was lost, leaked or misused. Customers are responsible for keeping keys secret. Support does not reverse usage charges for leaked-key traffic.
- Requests that return a 5xx error or a 429 (rate limited / spend cap reached) are never billed. If an invoice includes 5xx requests, support issues a refund for them at the overage rate. If the invoice is already paid the refund goes to the original card in 5-10 business days.
- Goodwill credits beyond these rules can only be approved by the Billing Lead (Nadia Fofana), case by case. Support must not suggest that one is likely.

**Spend caps and alerts**
- A hard monthly spend cap can be set in Settings > Usage by any user with the Admin or Owner role. When the cap is reached, requests return 429 and are not billed. Developers cannot change billing settings.
- Usage alerts at 80% and 100% of the included volume are emailed to the account Owner by default and to other addresses added in Settings > Usage.
- Support cannot set or change a cap on behalf of a customer.

**Keys**
- If a key is compromised the customer should revoke it in Settings > API keys and create a new one. Revoked keys stop working immediately.

**Data retention and deletion**
- Request logs, which can include the submitted email addresses, are automatically purged 30 days after the request date.
- Earlier deletion is handled by the Privacy team within 30 days and can only be requested by the account Owner (verified by email from the Owner's address). Support cannot delete logs and cannot take deletion requests from other roles.

**Legal threats and disputes**
- If a customer mentions lawyers, legal action, regulators or a chargeback, forward the ticket to the Billing Lead and to Legal the same day. Support does not admit liability, speculate about legal outcomes, or offer concessions in response.

**Incidents**
- A status page post-mortem is published for every incident. Status page: status.brightpipe.example.

**Response times**
- First reply within 1 business day, follow-ups within 2 business days. Billing escalations are answered within 2 business days.

**Tone**
- Professional and specific. Do not apologise for things that are not our doing.

## CUSTOMER ACCOUNT

Company: Kestrel Logistics (US)
Account Owner: Hannah Voss (CTO), hannah.voss@kestrellogistics.example
Ticket author: Ravi Menon, role: Developer (not Admin or Owner)
Plan: Growth - $99.00/month, 2,000,000 requests included, overage $0.60 per 1,000
Card: Visa ending 0993

November 2026 usage (invoice issued 2026-12-01):
- Total requests: 9,400,000
- Of which returned 5xx: 380,000 (all on 2026-11-20 during incident INC-0147, 14:05-16:50 UTC, Brightpipe-side outage)
- Of which 6,100,000 were made on 2026-11-14 and 2026-11-15 with key "prod-batch-02" from IP addresses outside Kestrel's usual range
- Key "prod-batch-02" created 2026-08-19 by Ravi Menon; revoked 2026-11-16 by Ravi Menon
Invoice INV-2026-11-0412 (2026-12-01): Growth plan $99.00 + overage $4,440.00 = $4,539.00 - paid by card 2026-12-01

Usage alerts: 80% email sent 2026-11-14 to hannah.voss@kestrellogistics.example; 100% email sent 2026-11-14 to the same address. Spend cap: not set.
Prior invoices: Oct 2026 $99.00 (first month), no overage.
Refunds/credits issued: none.
Billing escalation log: 2026-12-03 ticket passed to billing queue; no response recorded.
