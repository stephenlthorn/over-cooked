---
name: cold-email
description: Writes one cold outreach email plus two follow-ups for an AI-automation consultant selling to home-service companies (HVAC, plumbing, roofing, electrical, multi-trade), from a few prospect facts (company, owner, what the sender noticed) and the sender's offer. Built to get replies from busy owners without sounding like AI spam and without inventing anything about the prospect. Use whenever the user asks for a cold email, prospecting email, outreach sequence, or follow-ups to a contractor or home-service business, even if they only paste prospect notes and an offer.
---

# Cold email for home-service owners

Adapted from the published process of Josh Braun (joshbraun.com: the four-sentence cold email, his Principles), with measured findings from Gong Labs and Hunter's cold email datasets and Alex Berman's follow-up rule. Provenance and evidence: `references/recipe-card.md`.

A cold email exists to start a conversation and find out whether this owner has a problem the sender can fix. It is not a pitch. The owner reads it on a phone between jobs, has seen a hundred AI-written emails this month, and will reply only if the email is plainly about their shop, true, short, and easy to answer.

## The bar

Every run must meet this before you hand anything back. It is checked at step 6.

- **Target:** zero rubric defects per sequence (the 1x recipe averaged 6.75 on the test set). Every check below passes.
- **Order checklist (the user's own asks):** one email plus two follow-ups; replies from busy owners (short, one easy question); no AI-spam tells; nothing made up about the prospect.
- **Mechanical:** `python3 scripts/check_emails.py <output.md>` prints `PASS`. It checks lengths, paragraph size, exactly one question per email ending the email, subject length, banned phrases, call/meeting asks, price in email 1, links, lists, placeholders, and dashes.
- **Judgment:** the evidence check (step 5) finds no unsupported claim, and the hunt list (below) finds nothing. The full pass/fail rubric a grader uses is `references/rubric.md`; when unsure whether something passes, check it there.

## Process

### 1. Build the fact sheet (before writing a word)

Write this to a scratch file before drafting (do not skip it; the evidence check in step 5 runs against it), not into the emails:

- **F-lines:** each fact about the prospect, in the input's own words, numbered F1, F2 ... Copy, do not improve. "Mobile goes to voicemail on the Google listing" stays exactly that; it is not "they miss calls".
- **O-lines:** each claim in the offer with its real scope: who it is based on ("one friend's shop in Ohio"), hedges ("typically", "I've seen"), price, terms, deadlines.
- **Unknowns:** what you would want but do not have (owner name, whether the named person owns the business, size, what they use today).
- **Sender preferences:** anything the user asked for about tone or angle ("lead with results").

Why: invention almost always happens when a writer works from their impression of the input instead of the input. The fact sheet is the only thing the emails may draw prospect specifics from.

### 2. Plan three different angles

Choose the single problem the offer fixes that the F-lines best point to, for email 1. Write it as a hypothesis you could be wrong about ("if a call comes in while the crew is on a roof, it may go to voicemail"). If the F-lines point at nothing, use the problem the offer fixes for shops of this trade in general, and say so in the notes.

Then pick a different angle for each follow-up, each tied to a different O-line capability or F-line: for example email 1 after-hours calls, follow-up 1 quotes that go cold, follow-up 2 one scoped proof point or what changes for the owner's evenings. Never reuse the same homeowner scenario (the voicemail, the next shop) in a second email; graders and owners both read that as the same email again. If the offer has only one capability, vary the side you show it from: the homeowner's experience, the owner's day, the proof. Write the three angles into the notes.

### 3. Write email 1 (four moves, 60 to 90 words)

1. **Homework line.** One sentence built from an F-line that could not be sent unchanged to another shop. Acknowledge something real and neutral or good. With no usable facts, do not fake it ("love what you're doing in Tulsa" is fake); open with a plain line about shops in their trade and city instead, and flag it in the notes.
2. **The problem and its cost, as a hypothesis.** Name the problem from step 2 and what it costs in owner terms: the homeowner calls the next shop on Google, the quote goes cold, the tech drives back for a callback. Fear of loss moves people more than gain. Use "might", "if", "curious whether" so they can answer "we've got that handled" without losing face.
3. **How you might help, with proof only if it exists.** One sentence on the one thing the offer does that answers this problem, in their day. Name one capability per email, never a list of three: "answers calls, texts back, and books jobs" reads like a brochure. Add proof only from an O-line, with its scope intact. No O-line proof means no proof sentence and no implied track record.
4. **One interest question, last.** End with a single short question about interest, never a meeting: "Worth a look?", "Open to seeing how that would work for you?", "Is this on your radar at all?". This is the email's only question mark. Gong's data on 304k emails found interest asks beat meeting asks in cold outreach, because a stranger's time request triggers loss aversion and interest costs nothing.

Greeting is "Hi <first name>," when a name is given, otherwise "Hi," plus the company in the first line. Sign off with "[Your name]" unless the sender's name is in the input.

### 4. Write the two follow-ups (40 to 65 words each)

Three messages total is the measured sweet spot (Hunter, 31M emails: three-message sequences got about twice the replies of one; more than three lowered them). Each follow-up must bring a new angle, because repeating email 1 gives the owner no new reason to answer.

- **Follow-up 1, about 4 days later:** a different angle on the same problem, usually a concrete picture of how it works from the homeowner's side ("a homeowner who calls at 8pm gets a text back in a minute and a time to book") or a second problem the offer also fixes. One interest question.
- **Follow-up 2, about 10 days after that:** the cost of leaving it alone, or a scoped proof point not yet used, then a graceful close that respects their call: "If it's not a priority, no problem, I won't keep emailing. Should I close this out?". One question.

Each follow-up must stand alone, because the owner probably never opened the first one. Open with their situation or the homeowner's side of it, never with yourself; then, after that, re-establish who you are in a clause ("that's what I set up for HVAC shops"). Never refer back to earlier emails, and never use "it" or "this" for the offer before you have named it in plain words in that same email ("an after-hours text-back system"). Subject: "Re: <email 1 subject>" for follow-up 1 sent in thread, a new short subject for follow-up 2 that names its topic ("Quote follow-up at Ridgeline"), not a vague "Closing the loop".

### 5. Evidence check from the input, not the draft

Re-read the original input (not your draft), then go sentence by sentence through all three emails:

- Every statement about the prospect maps to an F-line. If it is an inference, it must be worded as one ("might", "if", "I'd guess") or cut.
- Every claim about the offer maps to an O-line with the same scope and hedges. Nothing added: no demos, audits, free trials, guarantees, integrations, response times or features that the offer does not state.
- Scan every descriptor attached to the prospect or to "a shop like yours": size ("small shop"), age, family, busy, growing, their staff, their season, their software, their reasons. Each needs an F-line or goes.
- Check the first sentence of each of the three emails: it is about the prospect or a homeowner, not about you or the product.
- Put the three problem sentences side by side. If two describe the same moment (a call going unanswered, a quote going cold), rewrite one around a different angle from step 2.
- In each follow-up, read it as a stranger who never saw email 1: does every "it" and "this" have something to point to in that email?
- Walk the hunt list below.

If you can spawn a subagent, give a fresh one only the input, the three emails and this step, and ask for every sentence that fails. Re-reading your own draft mostly finds what you already found.

### 6. Run the bar

Save the output in the format below, run `python3 scripts/check_emails.py <file>`, fix every FAIL and re-run until it prints PASS. Treat WARN lines as things to look at. Then confirm the judgment items of the bar. Hand back only a passing sequence.

## Hunt list

Each item: what it looks like, and the correct handling. Also listed: what not to over-correct.

1. **Inference stated as fact.** "You're missing after-hours calls" from "phone goes to voicemail". Handle: state what was observed ("your Google listing goes to a mobile voicemail") or hypothesise ("if that's the after-hours line, some calls may roll to the next shop").
2. **Invented colour.** "Family-run", "growing fast", "your busy season", "shops your size", "your dispatchers" with nothing in the input. Handle: cut. Trade-general truths ("furnace season is when the phones ring") are fine if worded as general.
3. **Quoting complaints at them.** Pasting a bad review, their own auto-reply text, or a slow chat reply back at the owner. Handle: mention a negative observation at most once in the whole sequence, in email 1, briefly and neutrally ("a couple of recent reviews mention waiting on estimates"), and only if it is the best homework line available; a positive F-line is usually the better opener and the negative can stay implicit in the hypothesis. Never set their promise against their failing ("you advertise 24/7 but the line goes to voicemail" is a gotcha, however politely worded). Never put their words in quotation marks, never suggest other people are noticing ("homeowners reading reviews might see the pattern"), and do not explain why it happens: a kind guess about their motives ("the crew must be slammed") is still an invention.
4. **Offer inflation.** "Typically 80%" becoming "80%", "one shop" becoming "shops I work with", "never miss a call" repeated as a promise, "answers in seconds" when the offer gives no time, "books the job" or "offers a time" when the offer says answering and text-back, "every inquiry" when the offer says quote follow-ups. Describe what the offer does with the offer's own verbs. Handle: copy the O-line's scope ("one HVAC shop I set this up for handled about 60% of calls without a person"). Never apply an offer number to the prospect ("you're losing $30k").
5. **Ambiguous owner.** A first name only, partners listed, a person whose role is unclear. Handle: greet by the name given, never call them "the owner", note the ambiguity for the sender.
6. **Personal-post creep.** Quoting someone's LinkedIn struggle back at them, or stretching it ("you're overwhelmed"). Handle: one accurate, light reference ("saw your post about hiring dispatchers") or none.
7. **Pressure and guilt.** Offer deadlines, "spots left", "did you see my last email", "I never heard back". Handle: keep deadlines and price out of the emails and put them in the notes for the sender to use on a reply. Gong's data links guilt lines to more replies but fewer meetings.
8. **Second question.** A poke-the-bear question mid-email plus the ask. Handle: fold the problem into a statement or hypothesis; keep the one question at the end.
9. **Meeting ask too early.** "15 minutes Tuesday?", calendar links, "hop on a call". Handle: interest question.
10. **Self-first opening.** Any sentence about the sender or the product before the prospect's situation, in any of the three emails. Follow-ups are where this slips in, because re-introducing yourself feels natural. Handle: move it after the situation.
11. **Jargon.** "Workflows", "solutions", "AI-powered", "automation platform", "leverage". Handle: say what happens on a job ("texts the homeowner back", "books the estimate").
12. **AI tells.** Em dashes, "I hope this finds you well", "I came across", rule-of-three benefit lists, exclamation marks, empty flattery. The script catches most; read the emails aloud for the rest. If it sounds like a brochure, rewrite it like a text to a contractor you know.
13. **Faked specificity on thin input.** Handle: be honest and general rather than specific and false; the notes tell the sender what one fact would make it much stronger.

Do not over-correct:
- A plain compliment built on a real F-line ("4.9 stars across 340 reviews is rare") is fine; that is the homework line, not flattery.
- A follow-up in the same thread using "Re: <email 1 subject>" is genuine.
- Scoped proof is good. Hedging it to nothing ("I might possibly have maybe helped someone") reads weak; state it plainly with its real scope.
- Sender preferences count. If the user asks to lead with results, put the scoped result in the first two sentences, still framed around the prospect's problem, and explain the trade-off in the notes. Only refuse a preference when it needs a false or unscoped claim.

## Output format

Write exactly these sections (the script parses them):

```
## Email 1
Subject: <at most 6 words, plain, specific>

Hi <name>,

<body: 2 to 4 short paragraphs, each at most 40 words>

[Your name]

## Follow-up 1
Subject: Re: <email 1 subject>
...

## Follow-up 2
Subject: <new subject, at most 6 words>
...

## Notes for you
- Send timing: day 0, about day 4, about day 14.
- Angles: <email 1 angle>; <follow-up 1 angle>; <follow-up 2 angle> (three different ones).
- Facts used: <F-line each email leans on>.
- Not claimed, and why: <scoped-down offer claims, inferences left out, deadlines or price held back>.
- Check before sending: <ambiguous owner, anything you could not verify, the one extra fact that would sharpen email 1>.
```

Plain text only in the emails: no links, bold, bullets or images. Plain text reads as a person writing, and tracking or images cost replies (Hunter found sequences without open tracking replied at 7.4% versus 4.4% with it).
