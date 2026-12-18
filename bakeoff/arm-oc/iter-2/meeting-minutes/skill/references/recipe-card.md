# Recipe card: meeting-minutes

Researched: 2026-12-18 (builds on an earlier research pass for the same order; its claims were spot-checked against primary sources this session)
Status: Measured

## The order

- Task: turn a raw meeting transcript into minutes (decisions, action items with owners and dates, open questions).
- Runs on: a Claude agent with file and shell tools (Python 3), no web, no human; input is a raw auto-caption transcript of a 45-60 minute customer or internal call.
- Order checklist (user's words): decisions; action items with owners and dates; open questions; raw auto-captions; crosstalk; people changing their minds mid-meeting; must not miss "decisions that get reversed later"; must not "assign actions to the wrong person"; "accuracy matters more than polish".
- Primary axis: better. Both stated pains are accuracy defects.
- Measure: defects per transcript = rubric Part A content defects (gold-key walk) + Part B must-pass fails (`rubric.md`, v2 with 16 checks), averaged over two independent blind graders. Assumption: every defect costs the user about the same to fix; wrong owners and stale decisions are not weighted higher (they are reported separately).
- Test tasks: 4 synthetic caption transcripts, 6,849-7,449 words each (real 45-60 minute length), four export formats (Zoom-style, WebVTT with unidentified speakers, Meet/Teams-style, plain dump with no year and a phone-number speaker), each with a gold key. Written by two separate subagents from the order alone, before any design; they replied with paths only and the builder never opened the keys. t1, t3, t4 working set; t2 held back, chosen at random, run once at the end. In `../tests/`.

## The chef

**Pick:** the structured decision and action-item model of the Stanford CSLI meeting-assistant research (Purver et al. 2007; Fernandez et al. 2008) as the spine, with the quality bars of the ICSA/CGI Minute Taking guidance (2017). Verification step borrowed from Chain-of-Verification (Dhuliawala et al.); error types from "What's Wrong?" (Kirstein et al., COLING 2025).

**Verdict, as strongly as the evidence allows:** no person or method can be shown to be the best minute-taker in the world; there is no measured contest for human minute-taking. The CSLI model is the most rigorously measured published account of how decisions and commitments actually appear in multi-party meeting speech, with its process written down; ICSA's guidance is the most broadly consulted professional standard for what minutes must contain whose full text is public.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Hierarchical decision detection 0.58 F1 vs 0.50 flat on AMI; 0.51 on ASR word confusion networks, drop not significant, still beats flat (p<0.05) | https://aclanthology.org/W08-0125.pdf | verified (PDF text extracted and read this session) |
| Results | Action items: task, timeframe, owner, agreement classes; structured sub-dialogue detection on 18 ICSI meetings | https://aclanthology.org/2007.sigdial-1.4.pdf | verified (read this session) |
| Peer verdict | Wang and Cardie compare their scheme to the CSLI decision acts; Bui et al. 2009 extend it (same lab) | https://ar5iv.labs.arxiv.org/html/1606.07965 ; https://aclanthology.org/W09-3934.pdf | single-source (from prior pass, not re-fetched) |
| Transfer | Structure reused with a different model by Bui et al.; ICSA guidance built from 89 consultation responses and 100+ conference attendees | https://aclanthology.org/W09-3934.pdf ; https://cgi.org.uk/media/mpjeexxj/minute-taking.pdf | single-source for CSLI transfer; ICSA consultation numbers verified this session |
| Documented process | Annotation schemes with definitions and worked examples; ICSA explicit rules | as above | verified |

**Counter-evidence found:** sub-class F1 scores are low (0.11-0.39) and corpora tiny (17 and 18 meetings); human annotators disagree on where decisions are made (CSLI vs Hsueh and Moore overlap near zero; Gruenstein et al. action-item kappa 0.36, quoted in Purver et al.). Neither paper models reversed decisions, and Purver et al. explicitly leave owner identification (speaker and addressee) aside: the user's two pains are exactly where the master's process is silent, so the skill's handling of them is borrowed or inferred. Pre-LLM work. ICSA is written for boards (collective responsibility, naming avoided); those parts were not taken. Searches this session: LLM action-item owner evaluation (found vendor material and one 2025 benchmark abstract, no owner-accuracy benchmark); reversed-decision tracking in meeting summarisation (nothing specific; speaker-misattribution work found only as abstracts, `not obtained` in detail).

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Robert's Rules of Order | the name everyone would guess | Built for formal motions; no results or transfer evidence for informal calls. Its principle "record what was done, not what was said" is shared with ICSA and kept |
| UK civil service notes guidance | institution | Useful rules (names and timescales on action points; do not soften), single secondary page (prior pass) |
| AutoMin shared tasks | measured contest | No winner's documented process for decisions or owners found (prior pass) |
| Commercial notetakers / LLM extraction cookbooks | tools | The user reports they fail on exactly this; vendor accuracy claims have no independent method. One cookbook's advice (null when not stated, no invented owners) agrees with ICSA |
| Heather Baker and similar trainers | individual | Promotional sources only, no results (prior pass) |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | A decision sub-dialogue = issue, proposal(s), agreement; sometimes a restatement | Decisions are spread over utterances with distinct roles; modelling roles beat flat detection | Fernandez et al. 2008 | sourced |
| 2 | Every annotated decision had issue, proposal and agreement | Separates decisions from suggestions | Fernandez et al. 2008 | sourced |
| 3 | Agreement is often "Yeah", "Good", "Okay"; wider context (+/-5 utterances) used for agreement | Agreement is short and hard | Fernandez et al. 2008 | sourced |
| 4 | Action item = task description, timeframe, owner, agreement, spread over utterances | No single utterance holds the commitment | Purver et al. 2007 | sourced |
| 5 | Ownership mostly set by the interaction: speaker volunteers or addressee is asked | Names are rarely used | Purver et al. 2007 | sourced |
| 6 | Record decisions and agreed actions; record what was done, not what was said; no verbatim | Minutes are evidence of outcomes | ICSA 2017 | sourced |
| 7 | Make clear who is responsible and the date "where a deadline has been agreed" | Accountability without invented deadlines | ICSA 2017 | sourced |
| 8 | Minute taker asks for clarification whenever the final decision is unclear | Ambiguous minutes fail as evidence | ICSA 2017 | sourced |
| 9 | Chair summarises each item's outcome so the minute taker can confirm it | Recaps reduce error | ICSA 2017 | sourced |
| 10 | Clear, concise, free from ambiguity; enough background for someone absent | Later readers act on them | ICSA 2017 | sourced |

## The failure catalogue

| Mistake or over-reach | How it shows up | How it is caught | Source | Tag |
|-----------------------|-----------------|------------------|--------|-----|
| Proposal recorded as decision | Confident suggestion, no agreement | Require agreement | Fernandez et al. 2008 | sourced |
| Decision missed, agreement was one word | "yeah", "ok" | Read wider context | Fernandez et al. 2008 | sourced |
| Owner from the wrong speaker | Addressee is the owner; caption label wrong | Speaker/addressee checks | Purver et al. 2007 (problem) | sourced problem, inferred checks |
| Misattribution (coreference) | Statement credited to wrong person | Error taxonomy | Kirstein et al. 2025 | sourced |
| Stale state (structure) | First version of a changed decision reported | Read last mention first | Kirstein et al. 2025 + inference | inferred |
| Hallucination | Owner, date or item not in transcript; hardest type for an LLM checker (72%) | Evidence rule | Kirstein et al. 2025 | sourced |
| Over-flagging omissions | LLM checker expects a content-richer summary | Add only with a line behind it | Kirstein et al. 2025 | sourced |
| Invented deadline | Date nobody agreed | "where a deadline has been agreed" | ICSA 2017 | sourced |
| False doubt from mis-labelled captions | Settled owner parked as unclear | Label tests, then state plainly | baseline runs | inferred |
| Non-items as decisions/actions (status, facts, deferred items, superseded "I'll add it", offers of help, withdrawn ideas) | Padding | Decision and action tests | baseline and held-back runs | inferred |
| Self-check repeats own errors | Re-read approves the draft | Factored, draft-blind verification | Dhuliawala et al. (abstract: answers produced independently so not biased) | verified (abstract) |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" at the top: order checklist, end-of-run check | no |
| 3 Hunt list | 35 entries in `hunt-list.md`, each with detection, handling and over-correction | no (extends) |
| 4 Evidence rule | Each decision cites its agreement line, each action its acceptance line | no |
| 5 Independent audit | Fresh subagent answers neutral questions and the sweep checklist from the transcript before seeing the draft, then compares | yes: replaces ICSA's "ask the chair", which needs a human |
| 5b Independent pass | `mm.py sweep` lists every commitment, question and change-marker line; the auditor marks each | no |
| 6 Precompute | `mm.py`: normalise four caption formats, roster, label cues, topic grep with LAST MENTION, relative-date resolver, structural checker; output template | no |
| 8 Tighten the loop | `mm.py check` (sections, timestamps exist, weekday-date agreement, placeholders, empty cells, em dashes) | no |
| 1 Cut | Dropped ICSA's chair briefing, reported-speech style, naming avoidance, draft circulation | yes: these serve boards and humans, not accuracy here |

Changes by cause during taste test: r1 to r2: owner = doer not approver; offers of help are not conditional actions; "next <day>" settled by the group's own usage; sweep checklist added because runs skipped the free-form ledger. r2 to r3: audit note moved out of the minutes (graders flagged it as process residue the user did not ask for); label tests extended to every attributed line; decision test tightened (choice or commitment, not a fact); the year-inference message in `mm.py` caused a false "only possible year" claim and was reworded; the auditor now works through the sweep. Before held-back: question sweep missed captions starting "and is ..." (fixed in the script; general, not a test answer). After held-back (UNTESTED): hunt items 25c, 32, 33 and two draft rules (one section per item; list label exceptions).

## Scorecard

Sample: 3 working tasks, 1 held-back task, 1 run per version per task per round, 3 rounds. Runs and graders were Sonnet subagents.
Graded by: two independent Sonnet graders per round with transcript, gold key and rubric; the two versions shuffled as A/B per task. Blinding imperfect: the heated output has recognisable sections ("Changed during the meeting", "Caption corrections"). The 1x was re-graded in every round alongside the heated version.
Floor on the primary axis: 0 defects. Grader disagreement was up to 3-5 defects on the same file, so the 10x target (0.84) sits inside grader noise for a sample this size.

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per transcript, held-back t2 (reported result) | primary | 6.0 | 0.6 | 4.0 (graders 3 and 5) | 1.5x | - |
| Defects per transcript, working set, round 3 (studied, not the result) | primary | 8.2 | 0.82 | 0.33 (1 defect in 6 grader-task checks) | about 24x on a studied set | - |
| Working set rounds 1 / 2 | primary | 8.3 / 8.7 | - | 1.5 / 2.7 | 5.6x / 3.3x | - |
| Owner errors (A6+A7), held-back | sub-measure | 0 | - | 0 | - | - |
| Reversal errors (A2+A3), held-back | sub-measure | 0 | - | 0 | - | - |
| Preference | guard rail (must win) | - | win | heated preferred 20 of 20 grader-task judgements, incl. both held-back graders | - | held |
| Output words | guard rail (at most +50%) | 5,499 working / 1,858 held-back | - | 5,436 (-1%) / 1,726 (-7%) | - | held |
| Agent tokens per run | guard rail (at most 3x) | 118-126k | <= 378k | 147-160k top level; audit subagent tokens not captured (estimated 40-80k) | - | held (top level measured, total estimated) |
| Wall clock per run | guard rail (at most 10 min) | 58-90 s | <= 600 s | 236-413 s (held-back run was interrupted by a rate limit, not timed) | 3-7x slower | held |
| SKILL.md length | guard rail (at most 200 lines) | 43 | <= 200 | 94 | - | held |

1x baseline under rubric v1 (10 checks): 6.5 per transcript; v1 Part B let the 1x pass about 9 in 10, so it was hardened to v2 before any heated output existed.

Master's own documented numbers: none applicable (CSLI numbers are classifier F-scores, not minutes quality).

**Doneness:** Raw on the held-back number (1.5x, under 2x), guard rails held and preference won. The working set reached about 24x, but it was studied for three rounds; the one unseen transcript is the honest number.

Caveats: one held-back transcript cannot show a large multiple; the test tasks were less able to see the reversal pain than expected (the 1x made 0 reversal errors throughout; its owner trouble showed up mostly as false doubt and mis-labelled captions); synthetic transcripts; grader noise of several defects per file; Sonnet only; the builder read grader defect lists (which quote key items) to fix by cause; held-back defects were mostly non-items kept as actions or decisions.

## Next lever

A dedicated draft-blind "is this really an item?" pass (lever 5b, narrower): a subagent that sees only the candidate rows and their cited lines and must keep or cut each against the decision and action tests (withdrawn, waved off, superseded, answered, deferred). All held-back defects were of this kind. Risk: it may cut real one-word-agreement decisions; pair it with the agreement rule. Also: more held-back transcripts, real recordings, and a second model.

## Shelf life

Re-check if a measured method for decision or commitment extraction from meetings appears (an AutoMin edition with human evaluation of decisions and owners, or a benchmark of owner accuracy), or after roughly a year.
