# Recipe card: meeting-minutes

Researched: 2026-12-18
Status: Measured

## The order

- Task: turn a raw meeting transcript into minutes (decisions, action items, open questions).
- Runs on: a fresh Claude agent with file and shell tools, no web, no human; input is a raw auto-caption transcript of a 45-60 minute customer or internal call.
- Order checklist (user's words): decisions; action items with owners and dates; open questions; raw auto-captions; crosstalk; people changing their minds mid-meeting (decisions reversed later must not be missed); actions assigned to the right person; accuracy matters more than polish.
- Primary axis: better (both named pains are accuracy defects).
- Measure: defects per transcript against the rubric (`rubric.md`): Part A content defects found by walking a gold key item by item, plus each failed Part B must-pass check. Assumption: every defect costs the user about the same fix effort; wrong owners and stale decisions are not weighted higher.
- Test tasks: 4 synthetic caption transcripts (about 3,500-3,850 words each, timestamps spanning 48-55 minutes) with gold keys, written by two separate subagents from the order alone before any design: t1 vendor/customer pilot review, t2 internal launch readiness, t3 customer escalation, t4 loosely run internal ops sync. t1-t3 working set; t4 held back (chosen at random) and run once at the end. In `../tests/`.

## The chef

**Pick:** the structured decision and action-item model of the Stanford CSLI / CALO meeting-assistant research (Purver et al. 2007; Fernandez et al. 2008), as the spine, with the quality bars of the ICSA / Chartered Governance Institute Minute Taking guidance (2017). Heat borrowed from Chain-of-Verification (Dhuliawala et al. 2024) and the "What's Wrong?" meeting-summary error taxonomy (Kirstein et al., COLING 2025).

**Verdict, as strongly as the evidence allows:** no person or method can be shown to be the best minute-taker in the world; there is no measured contest for human minute-taking. The CSLI model is the most rigorously measured published account of how decisions and commitments actually appear in multi-party meeting speech: it beat flat detection, held up on speech-recognition output, and its scheme became the reference later groups compared against. ICSA's guidance is the most broadly consulted professional standard for what minutes must contain whose full text is public.

| Test | Claim | Source URL(s) | Status |
|------|-------|---------------|--------|
| Results | Structured decision detection 0.58 F1 vs 0.50 flat baseline on 17 AMI meetings; 0.51 on ASR output (26.9% WER), not a significant drop. Action-item regions about 0.39 vs 0.35 flat on ICSI meetings | https://aclanthology.org/W08-0125.pdf ; https://aclanthology.org/2007.sigdial-1.4.pdf | verified (primary papers, read in full) |
| Peer verdict | Bui et al. 2009 extend the scheme (same lab, not independent); Wang and Cardie (Cornell) name the CSLI decision dialogue acts as the scheme their own is "similar, but not completely equivalent" to, and compare against it | https://aclanthology.org/W09-3934.pdf ; https://ar5iv.labs.arxiv.org/html/1606.07965 | single-source for independent peer verdict (one independent group) |
| Transfer | The issue/proposal/agreement structure was reused with a different model (directed graphical models) by Bui et al. 2009 with comparable results; ICSA guidance built from 89 consultation responses and 100+ practitioners | https://aclanthology.org/W09-3934.pdf ; https://cgi.org.uk/media/mpjeexxj/minute-taking.pdf | single-source (transfer within the same lab; ICSA transfer inferred) |
| Documented process | Full annotation scheme with definitions and worked examples in both papers; ICSA guidance gives explicit rules for decisions, actions, owners and deadlines | as above | verified |

**Counter-evidence found:**
- Absolute scores are low (sub-class F1 0.11-0.39; agreement had the lowest inter-annotator kappa) and corpora are small (17 scenario-driven AMI meetings, 18 ICSI meetings). Weight: high for the classifiers, low for the structure, which is what the skill uses.
- The CSLI annotations overlapped almost nothing with Hsueh and Moore's decision annotations on the same meetings (negative kappa): people disagree on where a decision is made. Weight: medium; it is why the skill sends genuinely unsettled points to "Needs confirmation".
- Neither CSLI paper models decisions that are reversed later, and Purver et al. explicitly leave owner identification (speaker/addressee) aside. These are exactly the user's two pains, so the skill's handling of them is borrowed or inferred, not sourced.
- Pre-LLM work (2007-2009). The field has moved to LLM summarisers; no newer method with a documented process for decisions and owners was found.
- ICSA guidance is written for boards (collective responsibility, reported speech, naming individuals avoided); those parts were not taken.
- Searches run for counter-evidence: AutoMin findings, LLM meeting-summary error studies, AI notetaker owner/decision complaints.

**Passed over:**

| Candidate | Kind | Why not |
|-----------|------|---------|
| Robert's Rules of Order | the name everyone would guess | Documented ("minutes are a record of what was done at a meeting, not a record of what was said", robertsrules.com FAQ) but built for formal motions; no results or transfer evidence for informal calls. Principle borrowed |
| UK civil service notes-of-meetings guidance | institution | Useful rules (names and timescales on action points; do not soften) but single secondary page; the Cabinet Minutes Style Guide it cites was not obtained |
| Heather Baker (minute-taking trainer, author) | individual practitioner | Only promotional sources found; method centres on speedwriting, not decisions/owners; no results or peer verdict |
| AutoMin shared task systems (2021, 2023, 2025) | measured contest | No winner's documented process for decisions/owners found; 2025 edition had one minuting team and automatic (GPT-4) evaluation only. Ranking not obtained |
| Commercial notetakers (Otter, Fireflies, Zoom AI) | tools | The user reports they fail on exactly this; vendor accuracy claims have no independent method |

## The recipe as documented

| # | Step | Why the master does it | Source | Tag |
|---|------|------------------------|--------|-----|
| 1 | Find decision sub-dialogues: issue raised, proposal(s), agreement; sometimes a restatement | Decisions are spread over utterances with distinct roles; modelling the roles beat flat detection | Fernandez et al. 2008 | sourced |
| 2 | Require agreement: every annotated decision had issue, proposal and agreement | Separates decisions from suggestions | Fernandez et al. 2008 | sourced |
| 3 | Treat one-word "yeah/good/ok" as agreement; read wider context to find it | Agreement is short and the hardest class; +/-5 utterances of context helped | Fernandez et al. 2008 | sourced |
| 4 | Action item = task description, timeframe, owner, agreement; parts spread across utterances | No single utterance contains the whole commitment | Purver et al. 2007 | sourced |
| 5 | Owner comes from the interaction (volunteer "I'll..." or request "could you..." accepted by the addressee) | Names are rarely used; ownership is a speaker/addressee problem | Purver et al. 2007 | sourced |
| 6 | Record what was done, not what was said | Minutes are the definitive record of outcomes | ICSA 2017; Robert's Rules | sourced |
| 7 | Make clear who is responsible and the date "where a deadline has been agreed" | Accountability; no invented deadlines | ICSA 2017 | sourced |
| 8 | If not clear what the final decision is, seek clarification | Ambiguous minutes fail as evidence | ICSA 2017 | sourced |
| 9 | Use the chair's end-of-item summary to confirm outcomes | Recaps reduce error | ICSA 2017 | sourced |
| 10 | Mark drafts; guard against rewriting history | Accuracy of the permanent record | ICSA 2017 | sourced (not used: no circulation step in an agent run) |

Decision rules, quality bars, refusals:
- Minutes should be clear, concise and free from ambiguity; intelligible to someone not present (ICSA).
- Attach names and time scales to action points; do not turn "should be done" into "should be considered"; avoid hedges like "probably" (civilservant.org.uk).
- No verbatim record, no narrative of discussion (ICSA; Robert's Rules).

## The failure catalogue

| Mistake or over-reach | How it shows up | How the master catches it | Source | Tag |
|-----------------------|-----------------|---------------------------|--------|-----|
| Proposal recorded as decision | Confident suggestion with no agreement | Require issue + proposal + agreement | Fernandez et al. 2008 | sourced |
| Decision missed because agreement was one word | "yeah", "good" | Agreement class, wider context | Fernandez et al. 2008 | sourced |
| Owner taken from wrong speaker | Caption label wrong; addressee is the owner | Speaker/addressee identification | Purver et al. 2007 | sourced (problem); detection tests inferred |
| Misattribution / coreference | Statement credited to wrong participant | Error taxonomy, LLM detection 91.5% | Kirstein et al. 2025 | sourced |
| Structure error (stale state) | Order of events misrepresented; early version reported | Taxonomy "structure" error; trace to last mention | Kirstein et al. 2025 + inferred link | inferred |
| Hallucinated content | Owner, date or item not in transcript | Hardest type for LLM checkers (72%) | Kirstein et al. 2025 | sourced |
| Invented deadline | Date nobody said | "Where a deadline has been agreed" | ICSA 2017 | sourced |
| Softening / hedging | "should be considered", "probably" | Keep the speaker's force | civilservant.org.uk | single-source |
| Discussion narrative instead of outcomes | Long paraphrase | Record what was done | ICSA; Robert's Rules | sourced |
| Self-check repeats own errors | Re-reading the draft confirms it | Factored, draft-blind verification | Dhuliawala et al. 2024 | sourced |
| Over-flagging (opposite failure) | LLM checker expects more content, flags omissions falsely | Only add with a transcript line behind it | Kirstein et al. 2025 | sourced |
| Quiet reversals, recap repeating old state, handoffs, conditional actions, cancelled actions, answered-later questions, ideas-for-later and blame-taking turned into actions, false doubt | see hunt list | see hunt list | the order + taste test | inferred |

## Heat applied

| Lever | What changed | Departure from the master? |
|-------|--------------|----------------------------|
| 2 Start from the end | "The bar" with order checklist and end-of-run questions at the top | no |
| 3 Hunt list | 26-item hunt list in SKILL.md, detail in references/hunt-list.md | no (extends it) |
| 4 Evidence rule | Every row cites the agreement timestamp and the last line touching it | no |
| 5 Second pass from the input | Draft-blind verifier subagent answering neutral questions plus four sweeps | yes: replaces ICSA's "ask the chair" and draft circulation, which need a human |
| 6 Precompute | calendar_anchor.py (relative dates), transcript_index.py (roster, topic timelines, tail), check_minutes.py (structure, timestamps exist, weekday-date agreement), output template | no |
| 8 Tighten the loop | check_minutes.py replaces human review of format and dates | yes: human review of content is replaced by the verifier |
| 9 Second master | Chain-of-Verification (factored) for the verifier; "What's Wrong?" taxonomy for hunt items | no |
| 1 Cut human-reason steps | Dropped ICSA's pre-meeting chair briefing, reported-speech convention, name-avoidance, draft marking | yes: these serve boards and humans, not accuracy here |
| Ledger | Chronological ledger of typed events before drafting | no (it is the CSLI structure made explicit) |

Taste-test fixes (by cause, not by case): round 1 to 2 - an UNASSIGNED action requires the meeting to accept the task (ideas for later are not actions); accepting blame is not an action; Needs confirmation only when specific lines point two ways (false doubt). Round 2 to 3 - decisions include agreed approaches and rules stated in passing (new sweep question); dependent dates move only when tied in words to the moved anchor; "my lawyers/team will do it" makes that party the owner; self-introduction spelling beats the caption label.

## Scorecard

Sample: 3 working tasks, 1 held-back task, 1 run per version per task per round. Rounds: 3.
Graded by: Sonnet grader subagents that did not build the skill, given transcript, gold key and rubric, with the two versions shuffled as A/B per task. Round 1: one grader; round 2, round 3 and the held-back task: two independent graders each, averaged. Blinding is imperfect: the over-cooked output has a recognisable format (evidence column, "Changed during the meeting"), though graders were not told which method is which or which is new.
Floor on the primary axis: 0 defects. Reachable in principle; the target (0.48/transcript) is above the floor but below the grader-noise level on a 4-task sample (graders disagreed by up to 2 defects on the same file).

| Axis | Role | 1x | Target | Measured | Multiple | Held? |
|------|------|----|--------|----------|----------|-------|
| Defects per transcript (rubric Part A + Part B fails), held-back t4 | primary | 4.0 | 0.4 | 1.0 | 4.0x | - |
| Defects per transcript, working set t1-t3, round 3 | primary (studied set, not reported as result) | 4.5 | 0.45 | 0.0 | not computable (0 measured; at least 10x) | - |
| Part A content defects only, held-back | primary, sub-measure | 1.0 | - | 0.5 | 2.0x | - |
| Part B must-pass checks, held-back | guard rail (may not drop) | 13.0/16 | >= 13 | 15.5/16 | - | held |
| Output words, held-back | guard rail (at most +50%) | 1,035 | <= 1,553 | 1,381 (+33%) | - | held |
| Output words, working set round 3 | guard rail (at most +50%) | 3,578 | <= 5,367 | 4,394 (+23%) | - | held |
| Top-level agent tokens per run | guard rail (at most 3x) | ~107k | <= 321k | ~126-139k (verifier subagent tokens not captured; estimated well under the rail) | - | held (top-level measured; total estimated) |
| Wall clock per run | reported, no rail | 31-48 s | - | 116-278 s | 5-6x slower | n/a |
| SKILL.md length | guard rail (<= 250 lines; bundled files excluded) | ~45 lines | <= 250 | 147 lines | - | held |

Earlier baseline note: in the first grading round a single, more lenient grader scored the 1x at 2.3 Part A defects per transcript and 14 Part B fails in 48 checks (7.0 combined per transcript); later strict graders scored the same 1x outputs lower on Part A. All multiples above use same-grader, same-pass comparisons.

Master's own documented numbers: none applicable (the CSLI numbers are detection F-scores for classifiers, not minutes quality).

**Doneness:** Cooked (held-back 4.0x, guard rails held).

Caveats: tiny sample (one held-back transcript, one run each); synthetic transcripts written by an LLM and shorter than real 45-60 minute calls (about 3,700 words vs roughly 7,000-9,000); grader noise of 1-2 defects per file; the held-back defects were judgement calls on which the two graders disagreed (an open question that may have been answered; an owner inferred from "one for X, not me"); runs used Sonnet, so results may differ on other models. In one working-set run the agent skipped the subagent and did the verification inline.

## Next lever

Second pass on owners only (lever 5 again, narrower): a separate draft-blind check that, for every action row, asks "did the named owner accept, in their own words?" Both held-back defects were acceptance problems (an owner inferred from "that's one for X", an answered question re-posed as open). Risk: more false doubt and longer runs. Also worth testing: real transcripts at full 45-60 minute length, and a second model.

## Shelf life

Re-check if a newer, measured method for decision or commitment extraction from meetings appears (for example an AutoMin edition with human evaluation of decisions and owners, or a published benchmark of owner accuracy), or after roughly a year.
