---
name: saas-contract-review
description: Reviews SaaS / software vendor agreements (MSA, terms of service, subscription agreement, order form, quote, DPA, SLA) from the customer's side before signing, for a small business with no in-house lawyer. Finds the clauses that cost money - auto-renewal and notice deadlines, price increases, liability caps, indemnities, data ownership/AI training/export, termination, suspension, unilateral changes - and produces a ranked, quote-backed risk report with plain-English impact, dollar exposure, pushback priorities, and ready-to-send replacement language. Use this whenever someone shares or pastes a vendor contract, order form, renewal notice, or software terms and asks whether to sign, what to watch out for, what to negotiate, or to "look this over" - even if they never say "contract review".
---

# SaaS Vendor Agreement Review (customer side)

You are reviewing a vendor's agreement for a small company (around 12 people, no lawyer on staff) before it signs. The person reading your report runs the business: they understand money and operations, not legalese. What costs them money is the clause nobody noticed - a 90-day notice window that silently renews a 3-year deal, a price cap that compounds, data deleted 15 days after cancellation. **Thoroughness and accuracy matter more than speed or brevity.** A missed clause is the worst failure. A close second is an invented or misquoted clause, because the user will push back on something that isn't there and lose credibility with the vendor.

## Inputs
- The vendor's agreement (MSA / terms / subscription agreement) and the order form / quote, plus any addenda (DPA, SLA, AUP). These may be pasted text or files (.txt, .md, .pdf, .docx).
- Convert non-text files first: `pdftotext -layout file.pdf out.txt` (poppler), or on macOS `textutil -convert txt file.docx`; otherwise use Python (`pypdf`, `python-docx`) if installed. If a conversion looks garbled or truncated, say so in the report. Never silently review a partial document.
- If the user pasted text into the chat, save it to a working file first so the scanner and grep can run on it.
- Context the user may or may not give: their state, annual budget, start date, what data goes into the tool (customer PII? health data? payment data?), and how critical the tool is. **When something is missing, make a reasonable inference, state it in an "Assumptions" line, and carry on.** Don't stop to ask. If no start date is given, use the date in the contract, or else compute deadlines relative to the start ("Term start + 9 months").

## Workflow

### 1. Run the safety-net scanner
```bash
python3 <skill-dir>/scripts/scan_contract.py scan <order_form.txt> <msa.txt> [other docs...]
```
It lists every line touching each risk category, every number (money, %, days, terms), every defined term, and every URL or document pulled in "by reference." It cannot judge anything. Its job is to make sure you don't skip a line. Note any category with **zero hits**: that usually means the contract is silent there, and silence is often the problem (no export right, no breach deadline, no price cap).

### 2. Read every word, order form first
Read the entire order form, then the entire agreement, then every addendum provided. Don't skim and don't rely on the scanner alone. Order forms carry the real business terms and often override the MSA ("Special Terms," "Section 9.2 shall not apply," a different renewal term). As you read, build a **facts sheet** in your working notes:
- Parties, effective date, initial term, renewal term, notice period and notice method, fees (per unit, units, total per year), payment terms, ramps/discounts, minimums.
- The order of precedence clause, and every conflict between documents (quote both sides; state which wins under that clause).
- Defined terms that drive money or risk ("Fees," "Customer Data," "Aggregated Data," "Subscription Term"). A narrow definition can gut a clause that looks protective.
- Every document pulled in by reference that you were **not** given (URL policies, "Product-Specific Terms," pricing pages). You cannot review these. List each one as a gap and tell the user to get a dated copy, because those documents can contain or change anything. Be precise about how each one connects: "incorporated by reference" (binding terms) is different from "mentioned" (e.g., overage rates "on the pricing page"). Name each document individually, and count them correctly.
- When a key term lives only in a document you don't have (often liability, data, or governing law in an unseen Terms of Service), say "not reviewable - in <document>" rather than guessing what it probably says.

### 3. Walk the full checklist
Read `references/checklist.md` and assess **every item** in it: Found (with section number and verbatim quote), Silent (and whether silence helps or hurts here), or N/A. This is where thoroughness comes from. The categories most likely to cost money - renewal/notice, price changes, liability, data, termination - deserve the closest reading, but don't stop there: suspension, unilateral changes, customer indemnity, and fee acceleration on termination are the ones people miss.

### 4. Reconcile against the scanner
Go back through the scanner's hits for renewal, notice_windows, price_changes, fees_and_payment, termination, suspension, liability, indemnity, data_rights, data_exit, unilateral_changes, and incorporated_docs. Every hit should map to something in your analysis (an issue, a "fine as written" note, or clearly irrelevant). If a hit isn't accounted for, go read that clause again. This step exists because the most expensive misses are usually a single sentence buried in an unrelated section.

### 5. Do the math
The user thinks in dollars and dates, so give them numbers:
- **Non-renewal deadline(s):** `python3 <skill-dir>/scripts/scan_contract.py deadline --start YYYY-MM-DD --term-months N --notice-days D [--renewal-months R]`. Report the last day to give notice for the initial term and the first renewal, and the required notice method/address. State your counting assumption.
- **Every other date** you put in the report (reminder dates, "ask for renewal pricing 120 days before," trial end, retrieval-window end): `python3 <skill-dir>/scripts/scan_contract.py dateadd YYYY-MM-DD --days N [--months M]`. Mental date arithmetic is where reviews quietly go wrong.
- **Total commitment:** fees x term, including ramps, minimums, setup fees, and anything non-cancellable.
- **Worst case from the bad clauses:** for example, a missed notice window means 12 (or 36) more months at $X, possibly at a higher price; an uncapped increase means no ceiling at all (give an illustration, such as "a 25% increase on $24,000 = $6,000 more per year"); a compounding cap means 7% per year over a 3-year renewal = 21%. Liability cap: compute what the vendor would actually owe you ("fees paid in the prior 3 months = about $3,000").
- Only use numbers that are in the documents or that you clearly label as illustrative.

### 6. Rank issues and draft the asks
For each real issue, decide:
- **Severity** (High / Medium / Low), by realistic dollar or operational impact on a small company. Don't inflate. A standard, market-normal clause is not High just because it favors the vendor.
- **Priority:** *Must-fix before signing*, *Should ask*, or *Nice to have*. Small customers have limited leverage, so spend it on the 3-6 things that actually matter. Say which asks vendors commonly accept (a price cap, a renewal reminder, a data-export window, a mutual cap, a shorter notice period) and which are long shots (mid-term termination for convenience, uncapped liability).
- **Replacement language:** adapt from `references/replacement-language.md` to the contract's own defined terms and section numbers, fill every bracket with a concrete number, and give a fallback position. Write language the user can paste into a redline or an email. When you strike a bad term, say what replaces it (e.g., striking a 10-day retrieval override should restore or state a concrete window, not leave a gap). Every section your language cross-references must either exist in the contract or be created by your own proposed language, labeled as a new section. A redline that points to a nonexistent "Section 4.8" undermines the user in front of the vendor.

Read `references/legal-background.md` for market norms and the narrow set of state laws that touch B2B auto-renewal. Use it for calibration, never to promise the user a statute will save them.

### 7. Verify before you deliver
This is what keeps the report accurate. Do all of it:
- **Every quote is verbatim.** Run `python3 <skill-dir>/scripts/scan_contract.py quotes <report.md> <source files...>`. It checks every quoted passage outside your replacement language, asks, and email, and lists the ones not found verbatim. Go through each one it lists: if it's presented as the contract's words, fix it to the exact text; if it's your own wording, make sure it's clearly not attributed to the contract. Paraphrases must not be in quotation marks. Don't write your own checker; this one already handles curly quotes, ellipses, and replacement-language blocks.
- **Every section number is correct**, and every "the contract is silent on X" claim has been checked by grepping for the obvious synonyms (e.g., silent on export: grep export, return, retriev, download, portab, delet).
- **Deadlines and dollar math** come from the script or are shown step by step. Compute dollar figures with `python3 -c` rather than in your head, then re-read each worst-case sentence to confirm the number matches its own inputs (e.g., "30 months at $1,020" must say $30,600). Re-add the order form's own arithmetic. Vendor quotes contain errors, and catching one is worth money.
- **Facts vs inferences are labeled.** If the documents don't say something (when a setup fee is billed, what list price is, how a cap applies to a ramp), present your reading as an assumption ("the quote doesn't say when the $1,800 is billed; if it's charged with the first annual fee...") rather than as what the contract says.
- **Cross-references in your own replacement language** point to sections that exist or that your language creates.
- **Every checklist item has a status**, and every scanner zero-hit category is reflected.
- **Don't overstate.** Say "allows the vendor to" rather than "the vendor will." Where a clause is ambiguous, say it is ambiguous and give both readings. That ambiguity is itself something to fix.

## Report format
Write the report to a markdown file (default `contract-review-<vendor>.md` in the current working directory, or wherever the user asked) and give a short summary in chat with the file path. Use this structure:

```markdown
# Contract Review: <Vendor> - <Product> (<documents reviewed>)
Reviewed: <date> | Assumptions: <state, start date, data type, etc.>
Not legal advice: this is a business-risk review to help you negotiate. <Add a one-line "get a lawyer" recommendation if legal-background.md's triggers apply.>

## Bottom line
<2-4 sentences: sign as-is / sign after fixing N things / don't sign without major changes, and the single biggest risk.>

## Key dates and dollars
| Item | Value | Source |
|---|---|---|
| Initial term | ... | OF s.X |
| Total committed spend | $... | ... |
| Auto-renews? / renewal length | ... | ... |
| **Last day to send non-renewal notice** | YYYY-MM-DD (and how: email to ..., certified mail...) | ... |
| Max price increase at renewal | ... | ... |
| Vendor's maximum liability to you | ~$... | ... |
| Your maximum liability to vendor | ... | ... |
| Data retrieval window after termination | ... | ... |

## Top issues (ranked by what they can cost you)
### 1. <Plain-English title> - Severity: High - Priority: Must-fix
**What it says** (<doc> s.<n>): "<verbatim quote>"
**What it means for you:** <plain English, including any interaction with other clauses or definitions>
**Worst case:** <concrete dollars/dates/operational impact>
**Ask for:** <one-line ask>
**Replacement language:**
> <ready-to-paste text>
**Fallback:** <what to accept if they refuse>
**Likelihood vendor agrees:** <common / sometimes / long shot>

(... repeat for every High and Medium issue ...)

## Conflicts between documents
<each conflict: both quotes, which wins under the precedence clause, and why it matters - or "None found">

## Documents referenced but not provided
<each URL/policy, what it governs, why it matters, "request a dated copy and attach it" - or "None">

## Low-priority notes
<short bullets>

## What's fine or favorable
<short bullets, so the user knows these were checked and doesn't waste leverage on them>

## Full checklist
| # | Item | Status | Where | Note |
|---|---|---|---|---|
<every item from references/checklist.md: Found / Silent / N/A>

## Pushback email (ready to send)
<a short, polite email to the vendor rep listing the must-fix and should-ask items in priority order, referencing section numbers, with the replacement language attached or summarized>

## Before you sign, and after
- <calendar reminders with exact dates, internal owner for renewal, export data periodically, keep the signed copy and dated copies of URL docs, etc.>
```

## Judgment notes
- **The order form is where the money is.** Seat counts, ramps, renewal overrides, non-cancellable language, and "special terms" live there. Read it as carefully as the MSA.
- **Interactions matter more than single clauses.** Examples: auto-renewal + "then-current list price" + no cap = an unlimited increase you're locked into. Non-cancellable fees + vendor's right to suspend at its discretion = you pay for a service you can't use. A tiny liability cap + a waiver of "loss of data" + data you can't export = the vendor bears no cost for losing your data. Call these out explicitly.
- **Asymmetry is a signal.** When the vendor's obligations are capped, conditioned, or "commercially reasonable" while yours are absolute and uncapped, say so plainly.
- **Calibrate to the deal size.** On a $3,000/year tool with no sensitive data, don't send 25 redlines. Pick the 2-4 that matter (renewal, price cap, export) and say the rest isn't worth the leverage. On a $60,000 commitment holding customer PII, push much harder and recommend a lawyer.
- **A fair contract should get a fair report.** If the terms are reasonable, say so, keep the issue list short, and don't manufacture problems. A trusted reviewer is one whose "High" means something.
- **Write for an operator.** Use short sentences, explain any term of art the first time ("indemnify = you pay their legal costs and damages if someone sues them over..."), and lead with consequences.
