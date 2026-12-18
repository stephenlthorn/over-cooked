# Clause library: buyer-side replacement language

Starting points, not finished text. Before using one: swap in the contract's own defined terms (Customer / Provider names, "Order Form", "Subscription Term", "Customer Data"...), its section numbers, and the real numbers from the order form. Say which section each clause replaces or amends. Keep edits as small as the problem allows: a vendor accepts a changed number or an added sentence far more readily than a rewritten clause. Each entry has a preferred ask and a fallback.

Written for this skill from the positions in the Common Paper CSA v3 and the Bonterms DPA v1 (both CC BY 4.0) plus buyer-side asks where those standards are silent. See recipe-card.md.

**Renewal (amend the renewal section)**
Preferred: "Each Order Form renews for successive 12-month periods unless either party gives notice of non-renewal at least 30 days before the end of the then-current term. Notice by email to the other party's contact on the Order Form is sufficient. Provider will email Customer a renewal reminder, stating the renewal date and renewal fees, at least 30 days before the non-renewal deadline; if it does not, Customer may give notice of non-renewal at any time up to the renewal date."
Fallback: keep their window but add the reminder sentence and email notice.

**Renewal price (amend the fees / renewal section)**
Preferred: "Fees for any renewal term will not increase by more than [3]% over the fees actually paid for the immediately preceding term. Any discount in the Order Form applies to all renewal terms. Provider will give notice of renewal fees at least 30 days before the non-renewal deadline. Fees will not change during a term."
Fallback: cap at 5-7%, or CPI with a ceiling ("the lesser of CPI and X%"). Fill the bracket with the number you choose; [3]% here is a negotiating opening, not a market statistic.

**Billable units (amend the definition)**
"[Seat/User] means a named employee of Customer with active login credentials. Guests, reviewers, read-only users, deactivated accounts and accounts of former personnel are not [Seats]. Customer may reduce quantities effective at any renewal. Any true-up is invoiced only prospectively, at the per-unit price in the Order Form, after 30 days' written notice."

**Commitments and credits**
"Unused [credits/commitment] roll over to the next term [once]. Overage is charged at the per-unit rate in the Order Form. Rate tables in effect on the Order Form date apply for the full term."

**Termination for vendor breach and refunds (amend termination / effect of termination)**
"Either party may terminate an Order Form if the other materially breaches this Agreement and does not cure within 30 days after written notice. If Customer terminates under this section, or Provider terminates for any reason other than Customer's uncured material breach, Provider will refund prepaid fees for the remainder of the term and no further fees will become due. No fees accelerate on termination."
Fallback for a buyer exit right: "Customer may terminate any Order Form for convenience effective on any anniversary of the Subscription Start Date on 60 days' notice."

**Liability cap (amend the limitation section)**
Preferred: "Each party's total liability will not exceed the greater of (a) the fees paid and payable under the Order Form in the 12 months before the event giving rise to the claim, and (b) $[floor]. The cap does not apply to a party's indemnification obligations, breach of confidentiality, gross negligence, wilful misconduct or fraud. Provider's liability for breach of its data security or data protection obligations is subject to a separate cap of [2-3] times that amount."
Fallback: keep their exclusions but fix the measure ("paid and payable", 12 months) and make the cap mutual.

**Consequential waiver carve-back**
"The following are direct damages and are not excluded by Section [X]: costs of breach notification, forensic investigation, credit monitoring and regulatory fines and penalties to the extent caused by Provider's breach; and costs of restoring or recreating lost Customer Data."

**Customer indemnity (narrow it)**
"Customer will defend Provider against third-party claims to the extent arising from Customer Data or Customer's breach of Section [use restrictions], and pay amounts finally awarded or agreed in settlement. This obligation is subject to the cap in Section [X]."

**Vendor IP indemnity (add or repair)**
"Provider will defend Customer against any third-party claim that the Service infringes or misappropriates that party's intellectual property rights, and pay amounts finally awarded or agreed in settlement. Provider has no obligation for claims arising from combinations with items Provider did not provide, recommend or require, where the claim would not have arisen but for the combination. If the Service is or may be enjoined, Provider will procure the right to continue using it, modify it to be non-infringing, or terminate and refund prepaid fees for the remaining term."

**Data use and AI**
"Provider will use Customer Data only to provide, secure and support the Service for Customer. Provider will not use Customer Data, or outputs generated from it, to train or improve any machine-learning or AI model, and will not permit any third party to do so, without Customer's prior written opt-in. Provider may use aggregated usage statistics only if they do not identify Customer, its users or its customers and contain no Customer Data."

**Security and breach notice**
"Provider will maintain a written information security program with administrative, technical and physical safeguards at least as protective as those described in [exhibit] on the Order Form date, and will not materially reduce them during the term. Provider will notify Customer without undue delay and in any event within 48 hours after becoming aware of any unauthorised access to or loss of Customer Data, and will provide the information Customer reasonably needs to meet its own notification obligations. On request, once a year, Provider will provide its most recent SOC 2 Type II report or ISO 27001 certificate."
Fallback: 72 hours.

**Subprocessors**
"Provider will maintain a list of subprocessors, give at least 30 days' notice before adding one, and if Customer reasonably objects and the parties cannot resolve it, Customer may terminate the affected Order Form and receive a refund of prepaid unused fees."

**Exit: export and deletion**
"For 30 days after any expiration or termination, however caused, Provider will make all Customer Data available for export in a standard machine-readable format (for example CSV or JSON) at no additional charge. Provider will then delete Customer Data and confirm deletion in writing on request, except for copies in routine backups, which remain subject to confidentiality until overwritten."

**Unilateral changes and incorporated documents**
"No change to this Agreement binds Customer unless signed by both parties. Provider may update [policies incorporated by URL] only if the update does not materially reduce Provider's obligations or Customer's rights during the current term; otherwise the version in effect on the Order Form date applies until renewal."

**Suspension**
"Provider may suspend the Service only (a) for undisputed amounts more than 30 days overdue, after at least 10 days' written notice, or (b) to the extent reasonably necessary to prevent an imminent security threat or a violation of the Acceptable Use Policy, with notice as soon as practicable. Provider will limit any suspension in scope and duration and restore access promptly once the cause is resolved."

**SLA remedy**
"Service credits are applied automatically. If Provider misses the availability commitment in any three months within a six-month period, Customer may terminate the affected Order Form and receive a refund of prepaid unused fees."

**Price/discount preservation in order form**
"The per-unit prices in this Order Form apply to additional units purchased during the term and to all renewal terms, subject only to the increase cap in Section [X]."

**Assignment**
"Either party may assign this Agreement without consent to a successor in a merger, acquisition or sale of all or substantially all of its business or assets, on written notice."

**Restrictive covenants**
Delete. Fallback: "Neither party will solicit for employment personnel of the other who were directly involved in this Agreement, during the term and for 12 months after. General advertisements and unsolicited applications are not solicitation." Non-disparagement: delete, or exclude truthful statements and statements required by law.

**Publicity**
"Provider may identify Customer by name as a customer. Any other use of Customer's name or logo, including case studies and press releases, requires Customer's prior written consent."
