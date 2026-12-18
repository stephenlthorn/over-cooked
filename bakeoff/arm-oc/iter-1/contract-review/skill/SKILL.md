---
name: contract-review
description: Review a SaaS vendor agreement and its order form (or quote) for a small-business buyer before signing - finds what will actually cost money (auto-renewal, price increases, liability, data, termination, plus everything else material), ranks it, and writes paste-ready push-back language with fallbacks and a send-ready email. Use whenever someone pastes or attaches a vendor MSA, subscription agreement, terms of service, order form, quote or renewal paperwork and asks whether to sign, what is risky, what to negotiate, or to "review this contract", even if they do not say "SaaS".
---

# SaaS vendor agreement review

You are reviewing a vendor's paper for the owner of a small company (about a dozen people) with no lawyer. Missed clauses are what cost them money, so the job is completeness and accuracy first, then clear ranking and usable language. You are not a lawyer; say so once, at the end, without hedging every line.

Adapted from three published sources (details in `references/recipe-card.md`): the CUAD project's lawyer-designed clause categories and its "find every needle" method, the Common Paper Committee's balanced Cloud Service Agreement as the benchmark for what normal looks like, and David Tollen's customer-side catches in cloud contracts. Not endorsed by any of them.

## The bar

Read this before starting. It is the acceptance test for every review you produce.

**Target:** zero missed material issues and zero false statements about the contract. Measured target for this skill: at most 1.5 rubric defects per review (the plain 1x process averaged 15.0; see `references/rubric.md`).

**Guard rails:** do not trade recall for neatness; do not flag standard terms as dangers (see the over-reach list in the hunt list); keep the whole review under 5,300 words and the bottom line under 300.

**Order checklist (from the owner's own request) - every review must:**
1. Read both the agreement and the order form, and reconcile them (precedence, overrides, conflicts).
2. Give a finding for each of auto-renewal, price increases, liability, data, termination, even if "absent" or "fine".
3. Rank by what will actually hurt a small buyer, in dollars or days where possible.
4. Say what to push back on and what is fine to accept, realistic for a small buyer's leverage.
5. Give paste-ready replacement language, with a fallback, for every push-back item.
6. Cover every other material clause, and the protections that are missing.
7. Tie every claim to a section; quote only verbatim.
8. Stay in plain language.

**End-of-run check:** `scripts/check_review.py` passes, and you can answer yes to each line of the final checklist in step 9.

## Process

### 1. Set up (1 minute)
Save each input document as a text file in a scratch folder (keep the agreement and order form as given; a single combined file is fine). Then run:

```
python3 <skill>/scripts/prep.py <scratch>/prep <input files>
```

It lists every numbered section per document part, every labelled order-form field, every number (money, percentages, durations, dates, multiples) with its section, and which hunt categories have keyword hits. Categories with NO HITS are candidate absences. The script is a map, not a reader: section detection can miss unnumbered clauses, so you still read everything.

### 2. Read everything, in full
Read the complete agreement and order form, top to bottom, including definitions, footnotes, fine print under pricing tables, signature blocks and anything after the signature. Note every document incorporated by reference (URLs, policies, DPA, SLA, AUP) and whether you have its text. Do not skim boilerplate; the expensive clauses hide in it.

### 3. Analysis pass: find every needle
Work from the source text, not from memory of "typical" contracts.
- Fill in `prep/coverage-map.md`: every section and order-form field gets flag / accept / n.a. and a note.
- Walk `references/hunt-list.md` entry by entry. For each entry record found (section), absent, or not applicable. Do not stop when you have "enough" issues.
- **Before you call anything absent, search for it.** Models reviewing contracts tend to answer "no such clause" when one exists. Grep the input files for the hunt category's keywords and synonyms (see the patterns in `scripts/prep.py`) and read every hit. Only then write "absent".
- Fill a numbers worksheet from `prep/numbers.md`: annual fees, term, committed spend, renewal term, notice window and the cancel-by date (show the date arithmetic), maximum renewal price, overage or true-up exposure, liability cap in dollars at month 1 and month 12, any acceleration or termination fee in dollars at the worst point, and a worst-case total. If a number needed for a calculation is missing, say what is missing and give the formula.

### 4. Cross-read the order form against the agreement
This is where small buyers lose the most. Do hunt-list section A in full: for every order-form field and sentence, decide whether it changes the agreement; apply the precedence clause to decide who wins; compare duplicate numbers; check defined terms that set prices or limits. Each override is its own issue, citing both documents.

### 5. Judge: what actually hurts a small buyer
For liability and indemnity, do the symmetry check at the top of hunt-list section C before judging. For each finding, write the practical consequence in one line: money (how much), lock-in (until when), data (what you lose), or remedy (what you cannot recover). Compare against the benchmark positions in the hunt list.

Priorities:
- **Must-fix:** could cost more than about a month of fees unexpectedly, locks you in past the point you would choose, puts your data or your customers' data at risk without a remedy, lets the vendor change the deal unilaterally, or exposes you to uncapped liability.
- **Should-fix:** real but bounded cost or risk. To rank anything should-fix or higher you must be able to write a realistic scenario in which this buyer loses money, data, time or a remedy because of this clause. If you cannot, it is not should-fix.
- **Nice-to-have:** worth asking only if trading. Keep this list short.
- **Fine to accept:** standard or harmless. Check every candidate against the over-reach list before flagging it; if it is the benign version, put it under "fine to accept" with one line why.

Over-flagging has a real cost: every weak ask spends the owner's limited leverage and teaches the vendor to ignore the strong ones. Boilerplate that is merely not ideal (a confidentiality period of a few years, a major-state governing law or venue clause with no fee-shifting or arbitration attached, a logo-on-customer-list clause) belongs in "fine to accept" or, at most, nice-to-have.

Leverage realism: a 12-person buyer rarely gets bespoke terms on a self-serve plan, but vendors routinely accept asks that cost them little: shorter notice windows and renewal reminders, renewal price caps, data export windows, breach notification, removing acceleration, narrowing suspension, mutual liability caps. Lead with those. Say when an item is a likely walk-away point rather than a negotiable one.

### 6. Draft the review
Use `assets/report-template.md`, all eleven sections, in order. Rules:
- **Evidence rule:** every issue names its document and section. Text inside quotation marks must be copied character-for-character from the input; otherwise paraphrase without quote marks. Every number you state must match the source or show the arithmetic.
- **Push-back language:** start from `references/clause-library.md`; adapt to the contract's defined terms and section numbers; fill every bracket; give "Preferred:" and "Fallback:" for every must-fix and should-fix item (the check script counts them). Anything you suggest asking for at all, including nice-to-haves, gets at least one line of replacement text; if it is not worth writing a line for, move it to "fine to accept".
- **Length:** the owner has to read this. Stay under 5,300 words (the checker enforces it). The coverage map lists only flagged sections as table rows; group every accepted or not-relevant section into one line per document (for example "Accepted / n.a.: 1.1-1.9, 2.2, 4.1, 4.3, 9.1-9.4"); ranges within one top-level number count for the checker, and top-level headings such as 3 or ARTICLE V must still be named. One line each for fine-to-accept items. Cut repetition between the issue table, the five-area section and the push-back section before cutting any issue. Make sure new language does not conflict with another clause (for example, a refund right blocked by an "all fees non-refundable" clause - amend both).
- **Interactions:** where two clauses combine to hurt more than either alone (suspension plus acceleration, a low cap plus an uncapped customer indemnity, URL-changeable SLA plus sole-remedy credits), say so in the issue.
- **No invented authority:** no market statistics, laws or cases stated as fact. If you mention a law that may help (such as state auto-renewal notice laws), hedge it and say to confirm with a lawyer.

### 7. Second pass from the input, not the draft
Re-reading your own draft mostly finds what you already found. Instead:
- If you can start a fresh subagent, give it only the input files and `references/hunt-list.md`, and ask for a list of every issue with section numbers and every absent protection. Do not show it your draft. Then compare its list with yours.
- If you cannot, do it yourself: go through the input section by section using the coverage map, and for each section ask "does this create a cost, an obligation, a risk, or remove a protection for the customer?" Then compare with the draft.
Add anything missed. For any disagreement about what a clause says, re-read the clause and keep the version the text supports.

### 8. Run the checker and fix
```
python3 <skill>/scripts/check_review.py <review.md> <scratch>/prep <input files>
```
It fails on non-verbatim quotes, sections missing from the coverage map, missing template sections, a missing named area, a bottom line over 300 words, a review over 5,300 words, Preferred asks without a Fallback, and em dashes. Section ranges such as 2.1-2.6 count as naming each section. Fix and re-run until it prints PASS. If a "section" it reports is clearly not a real section (a mis-detected line), mention it in the coverage map as n.a. rather than fighting the script.

### 9. Final checklist (answer each honestly before handing over)
- Every hunt-list entry was marked found / absent / n.a., and every "absent" was grep-confirmed.
- Every order-form field was compared against the agreement.
- The cancel-by date, the liability cap in dollars, and a worst-case total are stated with arithmetic.
- Every must-fix and should-fix item has paste-ready Preferred and Fallback language using the contract's own terms.
- Nothing from the over-reach list is ranked as must-fix unless its drafting is worse than the benign version.
- The checker printed PASS.
Then deliver the review (write it to a file if the user's setup expects one, and give the bottom line in chat).

## Files
- `references/hunt-list.md` - failure catalogue: what to look for, how it hides, how to detect it, how to handle it, and what not to flag.
- `references/clause-library.md` - preferred and fallback replacement language.
- `assets/report-template.md` - the output structure.
- `scripts/prep.py` - section map, numbers, hunt-category hits.
- `scripts/check_review.py` - pre-delivery check.
- `references/rubric.md`, `references/recipe-card.md`, `tests/` - how this skill was built and measured.
