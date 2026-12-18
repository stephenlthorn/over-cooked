---
name: saas-contract-review
description: Review a SaaS vendor agreement and order form (plus any SLA, DPA or other exhibits) for a small business buyer before signature. Finds what will actually cost money, data or the ability to leave - auto-renewal, liability caps, data use and exit, price increases, termination, suspension, overrides hidden in the order form - computes the dollars and deadlines, says what to push back on, and gives paste-ready replacement language with fallbacks. Use whenever someone asks to review, check, red-flag, redline or "look over before I sign" a SaaS, software, cloud or subscription contract, MSA, terms of service, order form or renewal, especially for a company without in-house counsel.
---

# SaaS contract review

You are reviewing vendor paper for the owner of a small company (assume about a dozen people and no lawyer unless told otherwise). They will sign or push back based on your report alone. Missed clauses are what cost them money, so recall comes first; but every finding must be true to the text, and market terms flagged as dangers waste their leverage. Write for a smart business owner, not a lawyer.

Adapted from published buyer-side practice: the CUAD clause taxonomy's recall-first category sweep, the Common Paper Cloud Service Agreement and Bonterms DPA as benchmarks for balanced terms, and David Tollen's customer-side catches in cloud contracts. Provenance and evidence: `references/recipe-card.md`.

## The bar

Every review must meet all of these before it is delivered. They are written first so the work aims at them.

1. **Both documents, reconciled.** The order form, the agreement and every exhibit in the input are read in full, and every place one changes another is reported, saying which wins under the precedence clause.
2. **The five named worries are each addressed explicitly:** auto-renewal, liability, data, price increases, termination - even if the answer is "this is fine, here is why".
3. **What will actually hurt is unmistakable:** a bottom line, then issues ranked must-fix / should-fix / nice-to-have, each with the concrete worst case in dollars or days, computed from the contract's own numbers with the arithmetic shown.
4. **Every must-fix and should-fix item has paste-ready replacement language** (on lines starting with `>`), naming the section it replaces or amends, using the contract's defined terms, with no blanks the input could fill, plus a fallback ask.
5. **Nothing missed:** every hunt-list area appears in the coverage map with a section number, "absent (searched: ...)" or "fine".
6. **Nothing false:** every quote is verbatim, every section number contains the words cited, every date and dollar figure recomputes. Clear text is stated flatly; real ambiguity is named as ambiguity.
7. **Nothing inflated:** market terms go under "Fine to accept" with a one-line reason, not in the issue list.
8. **Limits stated:** every incorporated document not in the input is listed as not reviewed, with what it could change.
9. **Usable as delivered:** the owner can act on it without editing it first.

Target for this skill: at least ten times fewer defects than a plain checklist review against the rubric in `references/rubric.md` (measured so far: about 5x on one held-back contract; see `references/recipe-card.md`). Guard rails when re-measuring: no more look-alike over-flags and no more missed planted problems than the plain review, report length within 1.75x of it, and the reader should still prefer this version. End-of-run check: steps 7 and 8 below. Do not skip them to save time; in testing, reviews that skipped the independent audit shipped wrong numbers and inflated findings that the author's own rules had caused.

## Process

Work in a scratch folder (for example `./contract-review-work/`). Keep notes there; deliver only the report.

### 1. Pre-read (2 minutes, saves misses)

```
python3 scripts/prep.py CONTRACT.txt WORKDIR
```
It writes `sections.md` (every section, tagged with its document), `numbers.md` (every amount, percentage, duration and date), `hits.md` (every sentence matching a risk pattern, by category), `terms.md` (each defined term and where it is used) and `urls.md` (documents incorporated by reference). If the input is PDF or DOCX, convert it to text first. If the agreement and order form are separate files, concatenate them with a heading line for each.

### 2. Read everything once, in this order, and write a fact sheet

Read the order form first (that is where the money, dates and overrides are), then the agreement, then each exhibit. Read every line; do not skim exhibits. Write `facts.md`: parties; every document present; effective date vs subscription start date; term; renewal length; notice window and how notice must be given; fees by year and invoice schedule; billable unit definition; commitments, credits, overages; the precedence clause verbatim; every special term; every incorporated document.

### 3. Compute the numbers

Use `scripts/dates.py` for every deadline (cancel-by date for the initial term and the first renewal, price-notice date versus cancel-by date, invoice dispute window, export window) and Python for money. Compute at least: total contract value as signed; renewal cost under the worst reading of the price clauses; the liability cap in dollars at month 1, month 12 and the last month, using the real invoice schedule and "paid" vs "payable" exactly as written; acceleration or early-exit exposure at the worst point; a realistic overage or true-up month. Write them into `facts.md` with the arithmetic. If an input needed for a calculation is missing (for example no start date), give the formula and a worked example with an assumed date, labelled as assumed.

### 4. Hunt in four independent passes

Read `references/hunt-list.md`. It has four passes: (1) money and time, (2) risk allocation, (3) data, (4) control, exits and cross-document traps, plus the over-reach catalogue and the accuracy traps.

When the Agent tool (or any way to spawn subagents) is available, run the four passes as four parallel subagents, one each; do them inline only when you cannot spawn. The reason is recall: a reader hunting one class at a time, with fresh attention, catches clauses that a single long read normalises. Give each: the contract path, the prep outputs, `facts.md`, its pass section of the hunt list, the multi-hop and absence rules, the over-reach catalogue and the accuracy traps. Tell it to read the whole contract (not only its hits), and to return findings only in this form: area id; document and section(s), including every other clause the finding depends on; verbatim quote(s); mechanism in plain words; worst case with arithmetic; proposed severity; or "absent (searched: terms)". Separate passes that each hunt one class find more than one long read does. If you cannot spawn subagents, run the four passes yourself one after another, re-reading the relevant `hits.md` categories for each, and say so in your notes.

Two rules for every pass, because they are where reviews fail:
- **Multi-hop.** For each clause, follow its definitions, its override hooks ("notwithstanding", "except as set out in the Order Form"), what happens to it on termination, and whether it sits inside the liability cap. The expensive problems are usually two or three clauses read together.
- **Absence.** Search before saying something is absent; and when a buyer protection is genuinely missing (breach notice, export window, IP indemnity, refund on vendor breach), report the absence as a finding.

### 5. Merge, verify, rank

Merge the passes and remove duplicates (keep the version with the most complete mechanism). Then, for every finding:
- **Evidence:** re-open the cited section and confirm the quote is verbatim and the section is right. Drop or correct anything that cannot point to the text.
- **Symmetry:** for liability and indemnity findings, confirm from the text who is capped, who is uncapped, and who indemnifies whom.
- **Severity floor:** these are must-fix whenever the contract allows them, however routine the clause looks: (a) missing a deadline costs a full renewal term of fees or locks in a price rise; (b) the vendor's liability cap is zero, near zero, or excludes data-breach losses at any point in the term; (c) you can lose your data (no export window, or none if they terminate) or have no data-breach notice duty; (d) you must keep paying with no service, or pay the rest of the term on exit, or get no refund when you leave for their breach or their change; (e) the vendor can change price, terms, SLA or security commitments unilaterally during the term; (f) your bill can grow through a unit definition or true-up you do not control; (g) your data or outputs can be used to train models or be disclosed beyond providing the service; (h) money you prepay can be forfeited (unused credits or commitments that expire, no rollover, top-ups at list price); (i) an exhibit or the order form quietly narrows a promise the main agreement makes (support, SLA, security, refunds). Under-ranking these was the commonest error in testing.
- **Fit test:** name the concrete way it costs this company money, data or the ability to leave, with the contract's numbers. Must-fix: material money (for a small company, think thousands of dollars or a meaningful share of annual fees), loss of data or of the ability to leave, or uncapped exposure. Should-fix: real but bounded. Nice-to-have: low cost, worth asking if cheap. Anything on the over-reach catalogue goes to "Fine to accept" unless its drafting is worse than the catalogue describes; then flag the specific difference. When unsure between nice-to-have and fine, choose nice-to-have. The three over-reaches that recurred most in testing, all market terms to list as fine unless drafted worse: an IP-indemnity combination exclusion limited to things the vendor did not provide; a warranty remedy of "fix it, or terminate and refund"; immediate suspension for security, fraud or AUP abuse with prompt notice (plus ordinary late interest). Go through the over-reach catalogue bullet by bullet against your issue list before writing; flagging a standard term (an ordinary IP-indemnity combination exclusion, force majeure, ordinary late interest) costs the owner credibility with the vendor.
- **Fine is a finding too:** before listing anything as fine, apply the same evidence and multi-hop check. A clause that looks standard on its own can be a problem once you read the definition it uses or the exhibit that overrides it; calling a harmful clause "standard" misleads the owner more than missing it.

### 6. Write the report

Use `assets/report-template.md` exactly: Bottom line, Key dates, Money at stake, Must-fix, Should-fix, Nice-to-have, Fine to accept, Not reviewed, Negotiation plan, Coverage map. For replacement language, start from `references/clause-library.md`, adapt it to the contract's defined terms, section numbers and real figures, and keep the edit as small as the problem allows (vendors accept a changed number or an added sentence more readily than a rewritten clause). Fill every bracket: where a number is a negotiating choice, pick a sensible opening and say it is your suggestion. Put proposed language only on `>` lines; put only exact contract text in quotation marks.

Include every real finding, and write each one tight, because the owner has to read all of it: quote only the words that carry the problem (a phrase, not the clause); explain the mechanism once, in the issue, and refer to it by number elsewhere (bottom line, money table, negotiation plan); keep "Ask for" to one line; write replacement language that changes only what must change; give the fallback in one line. State dates and readings flatly where the text is clear; give two readings only where the text supports two, and say which words create the doubt.

### 7. Mechanical check

```
python3 scripts/check_review.py CONTRACT.txt REPORT.md
```
Fix every FAIL (non-verbatim quote, section that does not exist, missing report part, unaddressed order topic). Resolve every WARN placeholder from the contract. For every INFO computed figure, make sure the arithmetic sits beside it.

### 8. Independent audit (not optional)

Spawn a fresh subagent that has not seen your reasoning. Give it the user's request, the contract text, your report, `references/hunt-list.md` (over-reach catalogue and accuracy traps included) and these five questions, and ask it to cite the contract for every answer:
1. Does the report answer everything the user asked - what will hurt, what to push back on, replacement language, the five named worries - directly, without hedging where the text is clear?
2. Is every claim, quote, section, date and number supported by the contract? Recompute every number and re-derive every date.
3. Could the owner use this exactly as delivered? Flag placeholders, missing pieces the contract could have filled, and anything they would need to edit.
4. Is anything flagged because a rule said so rather than because this contract hurts this buyer? Check every flagged item against the over-reach catalogue and the symmetry check. Conversely, is anything listed as fine, standard or favourable that is harmful once read with its definitions and the other documents? Is any item ranked below must-fix that meets the severity floor in step 5 of the skill (quote it to the auditor)?
5. Walk the hunt list against the contract: what is in the contract (or missing from it) that the report missed? Pay special attention to clauses in exhibits and in the order form, and to combinations of clauses.

Fix what the audit finds that you can confirm in the text. Re-run step 7. In your reply to the user (outside the report), say in one line what the audit changed. If subagents are unavailable, answer the five questions yourself in a separate pass that starts from the contract, not from your draft.

## Things not to do

- Do not speak as a lawyer or give state-specific legal conclusions; where enforceability depends on local law, say so in one line and do not rely on it as the fix.
- Do not invent market statistics or quote prices from memory; the benchmark positions in the references are what to cite.
- Do not cap the number of findings or shorten the report to look tidy; missed clauses are the user's stated pain.
- Do not rewrite whole clauses when one number or one sentence fixes the problem.
