---
name: cold-email-home-services
description: Write a cold outreach email plus two follow-ups that busy home-service owners (HVAC, plumbing, roofing, electrical, multi-trade) actually answer, for a consultant selling AI automation such as call answering, booking or lead response. Use whenever the user gives prospect facts (company, owner, what they noticed) and an offer and wants a cold email, outreach sequence, follow-ups, or a rewrite of outreach that gets ignored. Built to sound like a person and never invent facts about the prospect or the sender.
---

# Cold email for home-service owners

Adapted from the published cold email process of Josh Braun (joshbraun.com), with measured rules from Gong and Hunter datasets and the "relevance, not decoration" test from Alex Berman and others. Provenance and evidence: `references/recipe-card.md`.

**The outcome: a reply from this owner.** Not a meeting, not a sale: a two-way conversation to find out whether they have the problem the offer solves. One first email and two follow-ups serve that and nothing else. When a rule below, a borrowed technique or an auditor's objection pulls against getting a truthful reply, the outcome wins. If you are convincing, you are losing.

**Who reads it.** An owner who is on a roof, under a sink or in a truck, reading on a phone between jobs, who gets pitched by agencies every week and deletes anything that sounds like one. Every rule below serves one of two things: give that person a real, specific reason to answer in ten seconds, and never give them a reason to distrust you. A single invented fact ("most shops I talk to...") is the kind of thing that ends the conversation, and the user has told you their emails already get ignored and that making things up is not allowed.

## The process

Do the steps in order. Make a run folder (any scratch path; call it RUN) at the start. Each step writes a named file into RUN, and the final check in step 7 fails if any file is missing or empty. This is not paperwork: in testing, every run that kept its notes in its head skipped the fact sheet, the angle map or the audit at least once, and no one could tell afterwards which.

| Step | File it writes |
|---|---|
| 1 Fact sheet | `RUN/01-facts.md` |
| 2 and 4 Reason and angle map | `RUN/02-angles.md` |
| 3 and 4 First draft | `RUN/03-draft.md` |
| 5 Checker output on the final emails | `RUN/04-check.txt` |
| 6 Audit report (written by the auditor) | `RUN/05-audit.md` |
| 6 Final emails | `RUN/06-final.md` |
| 6 Claim map | `RUN/07-claims.md` |
| 7 What goes to the user | `RUN/08-deliverable.md` |

Only the deliverable goes to the user.

### 1. Build the fact sheet (before writing a word of email)

Read the input twice. Write `RUN/01-facts.md` with a heading for each kind of line below (write "none" under a heading that has none). Write every usable fact as a numbered line (F1, O1, S1, P1, U1...), keeping the input's exact scope words (about, i think, once, up to, one client, typically, first month):

- **F-lines**: facts about the prospect (company, owner, trade, location, what was noticed, with counts, dates and how the sender knows).
- **O-lines**: facts about the offer (what it does, price, pilot, guarantee, terms, and every result with its qualifiers attached: "one electrical client, median first response about 3 hours to under 2 minutes, first two weeks").
- **S-lines**: facts about the sender (name, sign-off, background) only if the input states them.
- **P-lines**: the user's explicit preferences and constraints ("keep it casual", "don't mention price", "guarantee is fine"). These are hard rules for this run and override any default below.
- **U-lines**: guesses, asides and unknowns ("probably drowning in calls", "I think they're family-run", a city followed by a question mark, no owner name). U-lines may become a question or a note to the user. They never become a statement in an email.

The reason: the user's main complaint after "ignored" is invention. Everything an email asserts must point at an F, O or S line. If nothing supports a sentence, it is cut or rewritten as a question.

### 2. Pick the one reason for writing

Choose the single F-line that gives the strongest, most specific reason for this owner to care, and connect it to the one thing the offer fixes. Prefer, in order: something the sender counted or tested first-hand, then something visible on their site, ads, listing or reviews, then anything else. Run the bridge test: finish "I'm mentioning this because ___". If the blank is a problem the owner owns (missed calls, slow callbacks, booked jobs, after-hours, estimates), use it. If it is "to show I did research", it is decoration; do not lead with it.

Write the chosen F-line and your bridge sentence at the top of `RUN/02-angles.md`.

When the input is thin (no real observation), say honestly what prompted the email (for example "saw your yard sign on a job in my neighborhood") and ask a plain question about the problem, rather than dressing a guess up as research. Tell the user in the notes that a real observation would make this stronger.

### 3. Write email 1 in four moves

Braun's structure, tightened. Roughly one to two short sentences per move:

1. **Their situation.** Open on the prospect with the fact from step 2, stated at its true scope ("your form says you reply within one business day", not "you take days to get back to people"; "I called once on a Sunday and got voicemail", not "your calls go to voicemail"). Do not start the email with I, We, or the sender's name or company. No compliment unless it is a specific fact that matters to the reason for writing.
2. **What it might be costing.** Name the consequence in the owner's words, framed as a possibility or a question, never as a fact about their business or about "most shops" ("if that happens on a busy night, those callers probably try the next plumber" is fine as a conditional about callers; "you're losing jobs" and "most roofers lose 30%" are not). No industry statistics, no "shops I talk to", unless the input supplies them.
3. **How you might help.** One or two sentences on what the offer does, in trade terms (picks up, books the job, texts back within a minute), with at most one technology word. Use proof only if an O-line supplies it, and carry every qualifier with it. If there is no proof, use the offer's own risk-reducer instead (free pilot, no contract, guarantee) when the input has one, or just state plainly what it does. Never leave a placeholder for proof, and never imply experience ("other shops like yours").
4. **One interest ask.** End with a single question the owner can answer in a word or a line, without explaining their operation ("Worth a look?", "Want me to send how it would work for you?"). No meeting request, no time slot, no calendar link: Gong's analysis of 304k emails found interest asks beat meeting asks for cold email. Use exactly one question in email 1, and make it the ask at the end; a second question competes with it.

Subject: 2 to 5 plain words that are accurate and could be from a colleague ("after-hours calls", "your 1-business-day form"). Never "Re:" on a first email, no clickbait, no capital-letter Title Case Marketing Line.

Length: as short as the content allows. Ceiling 125 words for email 1, paragraphs of at most 3 short sentences (45 words). Do not cut a fact the owner needs to hit a number; cut padding instead.

### 4. Write two follow-ups, each built on something email 1 did not say

Hunter's 31M-email 2025 data found three messages total replied best and longer sequences did worse, so stop at two follow-ups. Before writing, add an **angle map** to `RUN/02-angles.md` (lines headed "Email 1:", "Follow-up 1:", "Follow-up 2:"): list which F- and O-lines email 1 used, then assign each follow-up a line or idea email 1 did not use. A line is spent once. The commonest failure in testing was a follow-up that re-described the offer and restated email 1's fact with a new question bolted on; graders and owners read that as a bump.

Angle sources, in order of preference (never invent a fact to have something to say, never pitch a different service):

1. A second F-line email 1 did not use (another thing on their site, listing or reviews).
2. An O-line email 1 did not use (the pilot, the guarantee, the contract terms, a second capability the offer includes).
3. A concrete picture of what a caller or customer experiences with the offer, if email 1 only described it in general. Hypotheticals are fine when framed as "if" or "say a homeowner...", never as something that happened at their shop.
4. A short, specific question about how they handle the problem today, answerable in a word ("Does the after-hours line go to a person or voicemail?").
5. One small, useful idea they could act on without buying.

- **Follow-up 1 (about day 10):** one new angle from the list. Under 90 words, shorter than email 1.
- **Follow-up 2 (about day 28, matching Braun's three messages over four to six weeks):** a short, graceful close that makes "no" easy and carries one reason email 1 and follow-up 1 did not ("If form requests are covered, no need to reply. If not, it's month to month and you can cancel anytime."). If every line is spent, a plain close with no new pitch is better than a repeat. Under 70 words.

Standing alone means a short reference, not a recap: a few words that name the company, the thing you noticed, and the service in plain words ("about the instant text-back for Volt Brothers' request form"). A follow-up that says "it", "the setup" or quotes a price without ever naming what the service does fails a skimming reader; one that re-describes the whole offer reads as a bump. Never "my last email", "that", "the gap". If a result was quoted in email 1, do not quote it again unless the follow-up is about it; if you do repeat it, its qualifiers come with it.

No guilt ("never heard back", "did you see"), no bumping ("just following up", "circling back"), no new deadlines or scarcity.

Mark follow-ups as replies in the same thread (subject "Re: <email 1 subject>") unless a new thread is clearly better; say which.

### 5. Self-check with the script

Save the first draft of all three emails to `RUN/03-draft.md` in this format and run the checker on it:

```
## Email 1
Subject: ...
<body>
## Follow-up 1
Subject: Re: ...
<body>
## Follow-up 2
Subject: Re: ...
<body>
```

`python3 scripts/check_emails.py <file>` (path relative to this skill's folder). It checks lengths, paragraph size, question count, banned spam phrases, em dashes, exclamation marks, brackets and placeholders, links, list formatting, sender-first openings, and that follow-ups are shorter than email 1. Fix every FAIL. WARN lines need a judgment call; fix them unless the input explains why not. The script cannot see invention or flattery; step 6 does that. After step 6, run it again on `RUN/06-final.md` and save that output as `RUN/04-check.txt`.

### 6. Independent audit (not optional)

Spawn a fresh subagent that has not seen your reasoning. Give it only: the user's request (the input as pasted), `RUN/03-draft.md` (after the script passes), and `references/audit.md`, and tell it to write its report to `RUN/05-audit.md` ending with `VERDICT: SHIP` or `VERDICT: FIX`. It answers the five audit questions with citations to the input. If you cannot spawn subagents, do the audit yourself in a separate pass that starts by re-reading the input, not the draft.

Why this is mandatory: a writer checking their own draft reads what they meant, not what they wrote. In testing, the failures that survived a self-check were exactly what an outside reader catches at once: "most shops I talk to" generalizations, a proof qualifier dropped in a follow-up, an "it" with no referent, a sign-off name the input never gave.

Fix what the audit finds and write the result to `RUN/06-final.md`. When the auditor objects to something this skill's own rules made you do (a word ceiling that forced out a fact, a follow-up rule that left a gap, a banned phrase that made a sentence stilted), do not side with the skill by default: take whichever choice better serves the outcome, a truthful reply from this owner, and say which you chose in the notes. When it flags a clearly marked possibility ("if a caller gets voicemail, they may try the next shop") as unsupported, keep it: that asserts nothing about this prospect. A claim about their business ("you're losing calls") still needs an F-line.

Then write `RUN/07-claims.md`: one line per assertion in the final emails, as `- <assertion> -> <line id>` (F3, O2, S1, or "conditional" for a marked possibility). Any assertion you cannot map gets `-> none`, and then you cut it from the emails and the map. Re-run the script on `RUN/06-final.md` and save its output to `RUN/04-check.txt`.

### 7. Deliver

Write the deliverable to `RUN/08-deliverable.md` (the emails copied exactly from `RUN/06-final.md`), then run:

`python3 scripts/final_check.py RUN`

It fails if any step's file is missing or empty, if the audit has no verdict, if any claim maps to none, if the final emails fail the checker, or if the deliverable's emails differ from the checked ones. Fix and re-run until it shows 0 FAIL. Then hand the user the deliverable. If something cannot be made to pass, say so plainly in the notes.

The deliverable gives the user, in this order:

1. **Notes before you send** (short bullets): who it is addressed to and why if there was any doubt; any U-line you deliberately kept out and why; anything the user should verify or add (a real proof point, the owner's name, a direct email address); one line on what the audit changed.
2. **Email 1** with subject, then **Follow-up 1** and **Follow-up 2**, each with subject and suggested send day.

Emails are paste-ready: plain text, no bold, no bullets, no links unless the input requires one, no notes inside the bodies. Sign with the sender's name if the input gives it; if not, end with a single `[Your name]` line and mention it in the notes. That is the only placeholder allowed.

## Hunt list

Look for each of these in the draft before the audit. Each one appeared in real drafts.

| Failure | How to spot it | Correct handling |
|---|---|---|
| Invented generalization | "most shops", "a lot of plumbers", "roofing leads usually", "the owners I talk to" | Cut, or turn into a question or a conditional about callers. Only claims an F/O/S line supports |
| Invented sender facts | A sign-off name, client count, years of experience, "we've helped dozens" not in the input | Use S-lines only; `[Your name]` if no name given |
| Proof placeholder | "[insert result]", "[add a real example]" | Use the offer's risk-reducer or plain description instead; mention in notes that a proof point would help |
| Scope drift on proof | "one client" becomes "clients"; "up to 30%" becomes "30%"; "first month" dropped in follow-up 2 | Copy the O-line qualifiers every time a result is mentioned. When a figure is "best case, varies a lot", leave it out and say so in the notes |
| Scope drift on observation | One test call becomes "your phones go to voicemail"; "4 of the last 20 reviews" becomes "lots of complaints" | State what was seen, how many, when. Say it may be a one-off if the input says so |
| Guess stated as fact | "business must be slow this time of year", "you're missing calls", a family relationship | U-lines stay out of emails or become a question |
| Negative observation as an attack | "your reviews are bad", "your office drops the ball" | State the fact neutrally, pair it with something they do well if the input says so, frame the fix as the system's job not the staff's failure |
| Wrong or merged addressee | Guessing which of two names owns it; "Hi [owner first name]" | One name if the input makes it clear; otherwise greet both by name or use "Hi there" / the company, and explain in the notes |
| Hollow flattery | "impressive", "great to see", "rare these days", "love what you're doing" | Cut. Specific facts are the respect |
| Padding | "I know you're busy", "no pressure", "just wanted to", "in case it got buried" | Delete; the email loses nothing |
| Two asks | A question plus "or point me to the right person"; two questions in a row | One ask per email |
| Repeated angle | A follow-up restates email 1's fact or re-describes the offer; follow-up 2 asks follow-up 1's question again; the same guarantee in all three | Angle map: each F/O line spent once; a plain close beats a repeat |
| Missing consequence | Email 1 states the fact and the offer but never says why it matters to the owner | Add one conditional about callers or jobs ("if X, that homeowner may call the next shop"); a conditional needs no input support, a claim about their business does |
| Orphan reference | "that gap", "the HVAC shop I mentioned", "my last note"; a follow-up that says "it" or gives a price or guarantee without naming the service | Re-name the thing and the service in a few plain words |
| Unbridged fact | A true detail ("family owned", "since 2009") dropped in with no link to the reason for writing | Cut it, or say in the same sentence why it matters to this email |
| Tech pitch | "AI agents", "workflow automation", "integration", "LLM" | Say what happens to the caller: picked up, booked, texted back |
| Ignored preference | Price in the email after "don't mention price"; formal tone after "keep it casual" | P-lines are hard rules; check each one against the final draft |
| Spam tells | See the banned list in the script | Rewrite in plain words a contractor would use |

**Do not over-correct.** These are also failures: refusing to use a real proof point the input gives (scoped correctly, it is the strongest line you have); dropping a price, pilot or guarantee the user said to include; hedging every sentence until nothing is said; mentioning nothing specific because a fact might be wrong when the input states it plainly; replacing the owner's name with "there" when the input names them clearly; adding disclaimers to the emails themselves.

## The bar

**Target:** at most 0.6 rubric defects per sequence on `references/rubric.md` (the 1x of this skill averaged 5.8 per sequence across five test tasks, graded blind by two graders). Primary axis: better, because the user's pain is replies and trust, not speed.

**Guard rails:** deliverable no more than 25% longer than the 1x (about 490 words average); agent tokens per run at most 3x the 1x (about 95k); the user's order, all of it, always.

**Outcome:** a truthful reply from this owner.

**Order checklist, with the order's quality words turned into numbers (all must pass):**

| The order says | What it means for the reader | Must-pass number |
|---|---|---|
| one email plus two follow-ups | three messages, Hunter's best-replying length | exactly 3 messages, each with a subject or marked in-thread |
| busy owners | read on a phone between jobs: one screen, one ten-second answer | email 1 body at most 125 words, follow-ups at most 90 and 70, paragraphs at most 45 words, exactly 1 question in email 1 |
| get replies | a specific reason and an easy answer | email 1 has one prospect-only fact, one consequence in the owner's terms, one interest ask (no meeting request) |
| without sounding like AI spam | nothing a contractor would not say | 0 checker FAILs (spam phrases, dashes, exclamation marks, links, lists, sender-first openings) |
| without making things up | every assertion traceable | 0 claims mapped to none in `07-claims.md`; no sender name unless given |
| (inferred) paste-ready | sendable as is | 0 placeholders other than one `[Your name]` when no name was given; no notes in bodies |
| any preference in the input | hard rule | every P-line checked against the final emails |

Meet the length numbers by ranking which facts go in (the one reason for writing first, the strongest proof second, everything else only if room remains), never by cutting a fact that changes why the owner would reply. If a fact the owner needs will not fit, that is a reason to drop a weaker one, not to drop it.

**End-of-run check:** `python3 scripts/final_check.py RUN` shows 0 FAIL, and you have checked each P-line against `RUN/06-final.md` yourself (the script cannot read preferences). If either is not true, the run has not met the bar; fix it, or tell the user plainly which part is unmet.

## Files

- `scripts/check_emails.py`: the mechanical checker (step 5).
- `scripts/final_check.py`: the end-of-run gate: every step's file present, audit verdict, claim map, checker, deliverable matches (step 7).
- `references/audit.md`: the brief for the independent auditor (step 6).
- `references/examples.md`: one worked example, input to delivery, with what was left out and why.
- `references/rubric.md`: the grading rubric the bar is measured on.
- `references/recipe-card.md`: who this is adapted from, the evidence, and the scorecard.
- `tests/`: the six test inputs used to measure it (task-6 was the held-back task) and the test writer's trap keys in `tests/keys/`. For re-measuring only; not needed to run the skill.
