# Recipe card: contract-review

Researched: 2026-12-18
Status: Measured (with one post-measurement change, marked below)

## The order

- Task: review SaaS vendor agreements and order forms before signature.
- Runs on: a fresh agent with file and shell tools, no web, no human; input is the text of the vendor agreement and order form; reader is the owner of a 12-person company with no lawyer.
- Order checklist: (1) reads agreement and order form and reconciles them; (2) covers auto-renewal, liability, data, price increases, termination; (3) says what will "actually hurt"; (4) what to push back on; (5) suggested replacement language; (6) thoroughness, no missed clauses; (7) accuracy; (8) plain language for a non-lawyer.
- Primary axis: better ("missed clauses are what cost me money, so thoroughness and accuracy matter most").
- Measure: defects per review against a hidden answer key and rubric (`rubric.md`, v2). Defect = missed or mis-pinned or unfixed planted issue, benign look-alike flagged as serious, accuracy trap hit, false statement or non-verbatim quote, failed order-checklist item, failed best-work bar. Assumptions: the keys (written by a separate agent) are a fair proxy for a contracts lawyer's catch list; every defect weighs 1 regardless of severity.
- Test tasks: 3 working (W1 CRM, W2 HR/payroll, W3 analytics with URL-incorporated terms) and 1 held-back (H1 helpdesk), each 2,600-3,600 words with 13-14 planted issues, 6 benign look-alikes and 4 accuracy traps. Written by a separate Sonnet subagent before any skill design; the builder did not read tasks or keys before the 1x was written. Caveat: the test-writer's brief included a list of issue types drafted by the builder, so the tests and the hunt list share a vocabulary of issue types (not specific answers).

## The chef

**Pick:** a composite method, no single person. Spine: the Common Paper Committee's Cloud Service Agreement as the benchmark for balanced terms and the anchor for replacement language. Borrowed technique: the CUAD (Atticus Project) exhaustive clause-category pass. Failure catalogue: David Tollen's customer-side catches in cloud contracts.

**Verdict, as strongly as the evidence allows:** Nobody is provably the best SaaS contract reviewer; the field publishes no individual results. The strongest validated pieces are (a) a lawyer-designed, triple-verified clause taxonomy whose authors frame review as recall-first needle finding, (b) the most widely signed published balanced SaaS standard, written by a 50-plus-member committee of tech-contract counsel, and (c) the public teaching material of the author of the ABA's tech-contracts handbook. Measured contests show systematic checklist issue-spotting beats unaided lawyers on recall, while lawyers still beat AI tools at redlining.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | LawGeex study: AI checklist issue-spotting 94% vs 20 lawyers 85% on 5 NDAs; 26 s vs 92 min. Vendor-run. | https://abajournal.com/news/article/ai_software_is_more_accurate_faster_than_attorneys_when_assessing_ndas (search also surfaced Above the Law coverage of the same study) | single-source (one study) |
| Results | Vals Legal AI Report 2025: lawyer baseline 79.7% beat all AI tools on redlining; AI beat lawyers on extraction and document Q&A | https://www.lawnext.com/2025/02/legal-ai-tools-show-promise-in-first-of-its-kind-benchmark-study-with-harvey-and-cocounsel-leading-the-pack.html | single-source |
| Results | Common Paper benchmark: 16,140 signed agreements, 2,223 companies; 96% use a 1x-fees cap; 87% auto-renew; ~70% 30-day non-renewal notice | https://commonpaper.com/resources/2026-saas-contract-benchmark-report/ | single-source, self-reported |
| Peer verdict | Common Paper committee: 52 listed members, tech in-house counsel and law firms (e.g., MoFo, Orrick); README says 40+ attorneys from vendors, procurement, boutique and Big Law | https://commonpaper.com/committee/ , https://github.com/CommonPaper/CSA | verified (two pages, same organization: treat as one source on composition) |
| Peer verdict | CUAD: 41 categories chosen as what lawyers attend to; annotators trained 70-100 h; each label verified by three more annotators; NeurIPS dataset; reused by later benchmarks (ContractEval) | https://arxiv.org/pdf/2103.06268 , https://arxiv.org/abs/2508.03080 | verified |
| Transfer | Common Paper standards used by many companies (40,000+ claimed; 10,000+ signed on platform in an older post) | https://commonpaper.com/ (via search), https://commonpaper.com/blog/10000-companies/ (search) | single-source, self-reported; pages not fetched = not obtained for exact figures |
| Documented process | CSA standard terms, full text, CC BY 4.0 | https://raw.githubusercontent.com/CommonPaper/CSA/main/CSA.md | verified (primary) |
| Documented process | CUAD category table and "contract analysis vs counseling" framing | https://arxiv.org/pdf/2103.06268 | verified (primary) |
| Documented process | Tollen, ACC Mountain West slides 2022: illusory SLA examples, data-use tiers, IP indemnity exclusions, cap equation, indemnity vs cap | https://www.acc.com/sites/default/files/program-materials/upload/Tollen.ACC-MountainWest.slides%202022.03.30.pdf | verified (primary) |

**Counter-evidence found:**
- Common Paper sells contract software; its adoption and benchmark figures are self-reported; its CEO's negotiation advice is written from the vendor side. No independent critique calling the CSA vendor-friendly was found (searched "Common Paper ... criticism vendor-friendly" and "Bonterms vs Common Paper"). Weight: moderate; handled by pushing beyond the CSA where it is silent on buyer protections (no data export, no breach notice, no price-change clause, logo use without consent).
- LawGeex's study was run by the vendor, on NDAs only, in 2018; ABA Journal reports the tool "is not meant to be... used as a standalone tool". Weight: high for the size of the effect, low for the direction (checklists help recall).
- ContractEval (2025): LLMs answer "no related clause" when a clause exists ("laziness"), and thinking mode can reduce correctness. Carried forward as the grep-before-absent rule.
- Vals 2025: lawyers still beat AI at redlining. Carried forward as the clause library and the "keep edits small" rule.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| LawGeex | method that won a measured contest | Process not documented (proprietary model); NDA-only |
| David Tollen as spine | individual practitioner (the name most would guess) | Handbook and Capterra article not obtained (403); only conference slides were readable, enough for the failure catalogue, not a full process |
| WorldCC (Most Negotiated Terms; SaaS Contracting Guide) | institution | Guide is members-only (not obtained); MNT data seen only via search summary (liability, price, indemnity top negotiated): not obtained |
| Bonterms Cloud Terms | institution, rival standard | No side-by-side evidence; Common Paper text and benchmark were obtainable |
| Contract playbook guides (Harvey, Ironclad, Spellbook) | codified method | Vendor marketing copying one pattern (preferred / fallback / escalation); used only for the preferred-plus-fallback format, tagged inferred |
| Renewal-uplift benchmark vendors (Vendr and resellers) | field data | Secondary, commercial, conflicting numbers; excluded from the skill body |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Contract analysis: find whether each relevant clause exists, what it says, where; track term and end dates | The lowest level of review is finding needles; recall matters more than precision | CUAD paper sec. 3 | sourced |
| 2 | Sweep a fixed set of lawyer-chosen categories (renewal term, notice to terminate renewal, termination for convenience, anti-assignment, change of control, price restriction, minimum commitment, volume restriction, cap on liability, uncapped liability, liquidated damages, IP ownership, audit rights, non-solicit, non-disparagement, insurance, post-termination services, warranty duration, governing law, etc.) | Each category is a clause type lawyers attend to | CUAD Tables 4-5 | sourced |
| 3 | Counseling: assess risk and advise in the client's business context | The higher level of work, contextual to industry and risk tolerance | CUAD paper sec. 3 | sourced |
| 4 | Compare against a balanced standard: mutual 1x-fee cap with GN/WM/fraud uncapped; mutual consequential waiver; customer owns content; usage data shared only aggregated; suspension limited to >30-day undisputed balances, restriction breach or harm; 30-day cure; changes only by signed writing; deletion on request in 60 days; mutual M&A assignment | Committee consensus on "reasonable standard" terms | CSA.md secs. 1.4-1.5, 2.2, 5.3, 5.5, 8, 12.2, 12.6 | sourced |
| 5 | Put the deal-specific variables (cap amount, notice date, covered claims, law, courts) on the cover page / order form | Commonly negotiated terms live in variables | CSA structure; Common Paper blog | sourced |
| 6 | Check SLAs for illusory terms, data-use tiers, IP indemnity exclusions, the cap equation, indemnity vs cap | Customer-side traps in cloud contracts | Tollen ACC slides | sourced |
| 7 | Preferred position plus fallback for each negotiated clause | Negotiators need a pre-approved second ask | Playbook guides (vendor marketing) | inferred |

Decision rules, quality bars, and things the master refuses to do:
- Order-form variables override the standard terms only where the standard terms say so (CSA 8.1, 8.2, 9.1(c)); purchase-order terms are rejected (CSA 12.1).
- Combination exclusions in IP indemnities are a red flag for customers; vendor-made modifications to customer spec an orange flag (Tollen slides).
- "An obligation to indemnify is not a liability": limits of liability may not limit indemnity obligations unless stated (Tollen slides).
- Downtime definitions, ticket-start clocks, short-outage exclusions and sole-remedy clauses make SLAs illusory (Tollen slides).
- NY GOL 5-903: auto-renewal in some service contracts unenforceable without a 15-30 day reminder; month-or-less renewals exempt (nysenate.gov statute page, last revised 2014). Used only as a hedged hint.

## The failure catalogue

| Mistake or over-reach | How it shows up | How the master catches it | Source | Tag |
|-----------------------|-----------------|---------------------------|--------|-----|
| Missing a clause that exists | "No related clause" answers | Recall-first category sweep | CUAD; ContractEval | sourced |
| Illusory SLA | Narrow downtime, credits as sole remedy | Read definitions and remedy clause together | Tollen | sourced |
| Data use beyond service | "Improve services", aggregate without de-identification | Data-use tiers | Tollen; CSA 1.4-1.5 | sourced |
| Hollow IP indemnity | Unlimited combination exclusion | Exclusion list review | Tollen | sourced |
| Cap measured wrong | "Paid" in short look-back; breach before the period | Cap equation | Tollen | sourced |
| Indemnity assumed capped | Silent on indemnity vs cap | Explicit check | Tollen | sourced |
| Auto-renewal missed | Window in order form, odd anchors | Notice-to-terminate-renewal category | CUAD; CSA 5.1 | sourced |
| Order form overrides | "Order Form controls" plus a fee/term field | Cross-read | CSA structure | inferred |
| Over-flagging standard terms | Mutual waivers, feedback, 30-day notice flagged | Benchmark comparison | CSA; Common Paper benchmark | inferred |
| Over-flagging mutual indemnity structures | "Uncapped customer indemnity" when both are uncapped | Symmetry check | Held-back grading (this build) | inferred |
| Poor replacement language | Vague asks, conflicting edits | Vetted library, small edits | Vals 2025 | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" section with order checklist and final checklist at the top | no |
| 3 Hunt list | `hunt-list.md`: 40-odd entries with detect/handle, plus over-reach list and accuracy traps | no |
| 4 Evidence rule | Section for every issue; quotes must be verbatim; checker enforces | no |
| 5 Second pass from the input | Fresh subagent (or section-by-section self pass) from input only | no |
| 6 Precompute | `prep.py` (section map, numbers, hunt hits), `check_review.py`, report template, clause library | no |
| 8 Tighten the loop | Checker replaces human review of structure, quotes, coverage, length | no |
| 9 Second master | ContractEval laziness finding: grep before "absent"; Vals redlining finding: language library | no |
| Buyer-side extension | Library goes beyond CSA on export, breach notice, price caps, logo consent | yes: the CSA is a two-sided standard and is silent or vendor-leaning on these; a buyer review needs them |
| Round 1 fix (over-flagging, length) | Should-fix needs a concrete loss scenario; anything asked for gets language; venue/confidentiality-tail added to over-reach list; compact coverage map; 5,300-word limit | no |
| Post-held-back fix (UNMEASURED) | Symmetry check for liability/indemnity; standard IP indemnity exclusions and mutual indemnities added to over-reach list | no |

## Scorecard

Sample: 3 working tasks, 1 held-back; 1 run per version per task (Sonnet runners, fresh context, skill + task only).
Graded by: Sonnet graders that did not build the skill; each saw the two reviews of the same contract as "X" and "Y" with labels swapped across tasks, plus the answer key; they were not told which version made which.
Floor on the primary axis: about 1-2 defects per review is grader noise (strict pass/fail calls on fallback quality, borderline look-alikes, one-character quote differences). The 10x target of 1.5 sits at that floor; labelled as the hardest reachable target.

Baseline note: rubric v1 had no headroom (1x passed 95%), so it was hardened to v2 (1x passed ~81%, right at the four-in-five line).

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per review, held-back H1 | primary (reported) | 18 | 1.8 | 4 | 4.5x | - |
| Defects per review, working set (round 3, blind regrade of both) | primary (studied) | 15.3 | 1.5 | 2.0 | 7.7x | - |
| Planted issues found (A-find) | guard rail (may not drop) | 41/41 W, 14/14 H | same | 41/41 W, 14/14 H | - | held |
| Look-alikes not over-flagged | guard rail (may not drop) | 18/18 W, 5/6 H | same | 18/18 W, 4/6 H | - | held on working set; BROKEN on held-back |
| Review length (words) | guard rail (at most 1.5x) | 3,577 W mean; 3,916 H | <= 5,366 | 5,281 W mean (1.48x); 5,274 H (1.35x) | - | held (after round 2 broke it at 1.62x) |
| Tokens per run | guard rail (at most 2x) | ~120k | <= 240k | ~154k (1.28x) | - | held |
| Agent wall clock per run | info | ~140 s | - | ~277 s | - | - |
| SKILL.md lines | guard rail (<= 250) | 43 | <= 250 | 104 | - | held |

Round history: round 1 measured 9.4x on the working set but broke the look-alike rail (2 over-flags) and the length rail (1.75x): Burnt. Round 2 was not graded (length still 1.62x because a checker patch silently failed to apply). Round 3 as above.

Master's own documented numbers: none for SaaS review. LawGeex reports lawyers at 92 minutes for five NDAs; not comparable.

**Doneness:** Burnt on the held-back task (4.5x, but the look-alike guard rail broke: 4/6 vs the 1x's 5/6). Cooked on the working set (7.7x, all rails held). A by-cause fix for the held-back over-flags (symmetry check) has been applied and is unmeasured.

Caveats: n=3 working + 1 held-back, one run each; the 1x and over-cooked runs both used Sonnet; graders were Sonnet with keys written by Sonnet; the rubric's structural bars (coverage map, fallback, worst-case total, email) are where most of the 1x's defects sat: the 1x found every planted issue too, so the gain is in pinning, fixing and completeness of the deliverable, not in raw issue-spotting on these tasks.

## Next lever

Re-measure on a fresh held-back task to confirm the symmetry-check fix restores the look-alike rail. After that, lever 5 with a real second agent (most runs did the second pass inline) and a severity-weighted measure, so a missed must-fix counts more than a missing fallback. Risk: the second agent adds tokens and may re-introduce over-flagging unless it gets the over-reach list too.

## Shelf life

Re-check when Common Paper publishes a new CSA version or benchmark (the "market" positions move, especially on AI and data), when a controlled study of AI contract redlining appears, or after about a year.
