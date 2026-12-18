---
name: cold-email
description: Writes a cold outreach sequence (one first email plus two follow-ups) for an AI-automation consultant selling to home-service business owners - HVAC, plumbing, roofing, electrical, and similar trades. Takes a few facts about a prospect (company, owner, something noticed about them) plus the sender's offer, and produces short, plain, human-sounding emails that only claim what the facts support. Use this whenever the user wants to email, pitch, prospect, reach out to, or follow up with a contractor or home-service company, asks for outreach copy or a sequence, pastes prospect notes and an offer, or complains that their cold emails get ignored - even if they never say "cold email".
---

# Cold email for home-service owners

The reader is the owner of a trades company. They read email on a phone, between jobs or late at night, and they get pitched by marketing agencies, SEO shops, lead-gen companies, and now "AI" people every day. They delete anything that looks like the others within two seconds. They reply to emails that sound like one specific person noticed one specific thing about their business and is asking a question that is easy to answer.

So the job is not to be persuasive. The job is to be **unmistakably not a template** and **easy to say yes or no to**, while never saying anything about them that is not true.

## The one hard rule: nothing made up

A single invented detail ("loved your recent expansion into Tampa", "I see you're losing calls after hours") is worse than no personalization. The owner knows their own business; one wrong fact tells them the email is fake and everything else gets discarded. It also damages the sender's reputation in a small, local industry where owners talk.

Before writing, build a **fact ledger** from the input (see Step 1). Then:

- Every statement about the prospect must trace to a ledger fact, stated no more strongly than the input states it. "Your site doesn't list after-hours service" is fine if that was noticed; "you're missing after-hours calls" is a claim about their results that nobody observed.
- Anything you infer (a likely pain, a likely cost) goes in as a **guess the owner can correct**, phrased as a question or flagged as a guess: "Curious whether those calls go to voicemail, or if someone picks up?" A question is not a claim. It also gives them something to reply to.
- Every number must come from the input. No industry statistics, no "studies show", no "most contractors lose 30%". You have no web access and nothing to cite, and owners smell made-up stats.
- Proof (clients, results, case studies, years in business, guarantees) only if the offer includes it. If there is no proof, write without proof; don't invent a "a roofer in Ohio" story.
- Don't invent the owner's first name, the city, the trade, or the season if the input doesn't say. Use a neutral form or a clearly marked placeholder like `[first name]`.
- Don't claim prior contact ("following up on my call", "as we discussed") unless the input says it happened.
- Describe the offer as what it is. "I set up missed-call text-back for plumbing shops" is true; "I built a text-back for your missed calls" implies custom work for them that hasn't happened. Don't upgrade "I'm starting out" into "I work with a lot of roofers", and don't put words in the mouths of other owners ("most roofers I talk to say...") unless the input says so.
- If the user hands you a statistic and asks you to use it, include it only with the source they named ("per ServiceTitan's 2025 report..."). If they give no source, leave it out and say so in "Before sending", so they can add it back knowingly. An unsourced stat is the single most spam-looking line in a cold email.

If the input is thin, write a shorter, more honest email and say what would make it stronger. Thin and true beats rich and invented.

## Step 1 - Build the fact ledger

Pull out, in a few lines:

- **Prospect facts**: company, owner name, trade, location, size, and the observation(s), each copied close to the user's own words.
- **Offer facts**: what the sender does, the concrete outcome, any proof, price/guarantee/risk reversal if given, sender name and sign-off details.
- **Gaps**: what's missing (no first name, vague observation, no proof, no sender name).

Then pick **the hook**: the single most specific observation that connects to something the offer fixes. One hook per email. If the user gave three observations, save the others for the follow-ups; using all three at once reads like a scraped profile.

Rank observations by how specific and how checkable-by-the-owner they are:
1. Something they did or said themselves (a review reply they wrote, a job posting, a Facebook post, a voicemail greeting, a form that asks 12 questions, "call for a quote" with no booking option).
2. A visible gap that the offer fixes (no online booking, contact form only, no after-hours line, reviews mentioning slow callbacks).
3. Generic facts (they have a website, they're in Phoenix, they do HVAC). These are context, not hooks. If this is all you have, see "Thin input" below.

## Step 2 - Translate the offer into owner language

Owners buy outcomes in their own vocabulary: answered calls, booked jobs, estimates that turn into jobs, techs not stuck on the phone, the office not drowning, getting paid faster, five-star reviews, nights and weekends back. They do not buy "AI", "automation", "workflows", "solutions", "leverage", or "streamline".

Describe what the thing *does* in one concrete sentence a tech would understand: "it texts back anyone who calls while you're on a job and gets them booked" beats "AI-powered lead response automation". Mention AI only if it helps (for example, the offer is literally an AI receptionist and that's the point), and even then, describe what it does first.

Keep the offer to one sentence in email 1. The goal of email 1 is a reply, not a sale. Price, setup details, and guarantees usually belong in a follow-up or the reply, not email 1; a free trial or "no contract" is the exception, because it lowers the cost of saying yes.

If the offer is vague ("AI automation that saves time"), don't invent features to make it concrete. Pick the most concrete thing the user did say, describe that plainly, and note in "Before sending" that one specific outcome (what it does, for whom, with what result) would make the emails much stronger. If the sender's name is missing, sign with `[your name]`.

## Step 3 - Write the three emails

Read `references/examples.md` before writing the first time in a session; it shows the difference between what gets deleted and what gets replies, and it is the fastest way to calibrate tone. If the trade is named, skim the matching section of `references/trade-context.md` for vocabulary and timing - but treat everything there as background for *questions*, never as facts about this prospect.

### Email 1 - the opener (send day 1)

- **Subject**: 2-4 words, lowercase or sentence case, no punctuation tricks, no "!", no "?", no emoji, no "quick question" (overused). Best: something that reads like an internal note about their business: "after-hours calls", "your quote form", "Mesa reviews", "{Company} callbacks". It should only make sense to them.
- **First line**: the observation, stated plainly. Not a self-introduction ("My name is", "I'm a consultant who", "We help"), not "Hope you're well", not a compliment. Start with their world: "Two of your recent Google reviews mention waiting a day to hear back." If the observation is something the sender did, say it the natural way: "I called your main line Tuesday at 7:40pm and got a voicemail with no emergency number." Starting with "I called" is fine; contorting the sentence to avoid "I" reads stranger than the word itself.
- **Second beat**: why that matters, framed as a guess or question, in their terms (a missed call is a job going to the next name on Google).
- **Third beat**: what the sender does, one sentence, concrete. Proof in a short clause only if the offer provides it.
- **The ask**: one interest-based yes/no question they can answer from a phone with one word. "Worth a look?" / "Want me to send a 2-minute video of how it'd work for {Company}?" / "Open to seeing it?" Not "Do you have 15 minutes Tuesday at 2pm?" in a first email: a cold ask for calendar time is a big commitment to a stranger, and interest questions get more replies and more booked meetings from cold prospects.
- **Sign-off**: first name, then company and one line of contact if provided. No title soup, no links in the body (links in a first cold email hurt deliverability and look like marketing), no attachments, no P.S. pitch.
- **Length**: 50-110 words in the body. Count. Three to five short paragraphs of one or two sentences each - it has to read in one thumb-scroll.

### Follow-up 1 (send ~3 business days later, as a reply in the same thread)

A follow-up that says "just bumping this" or "did you see my last email" gives them nothing new and trains them to ignore you. Each follow-up should be worth reading even if they never saw email 1.

- No new subject line (it's a reply in the thread; write "Re: {subject}" if a subject is needed).
- **A new angle**: a second observation from the ledger, a different outcome of the offer, a specific tiny idea they could use for free, or the proof point if one exists. Pick whichever the input supports.
- 30-75 words. Still one easy question at the end.
- Do not guilt-trip ("I never heard back", "I know you're busy", "sorry to bother you").

### Follow-up 2 (send ~5-7 business days after follow-up 1, same thread)

The last email. It's the one most likely to get a reply, because it's low pressure and easy to answer.

- Another fresh angle **or** a direct, polite close-the-loop that makes "no" easy: "If this isn't a priority right now, no worries - should I check back before {season if known} or leave you alone?" Offering an easy no gets replies, and a "no" is useful information.
- 25-60 words.
- No fake scarcity ("only 2 spots left") unless the offer states it, and no "last chance".

Three emails total is the right count: replies drop off after the third or fourth touch while unsubscribes and spam complaints climb, and a contractor who marks you as spam is gone for good.

## Voice

Write like a sharp local business owner texting another business owner they respect. Specifically:

- Plain words, short sentences, contractions. Read it aloud: if it sounds like a brochure, rewrite it.
- No flattery ("impressed by", "love what you're doing", "great reviews!"). Owners know it's bait. This includes dressing a fact up as praise: "family owned since 1998 is a name worth answering the phone for" or "212 reviews, people clearly love you" is still flattery. Use a fact like that only if it connects to the problem, and state it flat.
- No hype words: revolutionize, transform, game-changer, cutting-edge, seamless, elevate, unlock, supercharge, streamline, leverage, solution(s), synergy, robust, empower, delve, crucial, pivotal, testament, landscape, in today's world.
- No AI-email tells: "I hope this email finds you well", "I know you're busy", "I came across your company", "I wanted to reach out", "I'd love to", "Not just X, but Y", tidy groups of three adjectives, rhetorical questions stacked back to back, bold text, bullets, headers.
- No em dashes (use a period, comma, or plain hyphen). They are a strong "written by AI" signal and the user does not want them.
- No ROI or percentage-saved language unless the offer gives the figure; it reads as sales math and lowers response.
- At most one exclamation point across the whole sequence, and ideally zero.
- "You/your" should outnumber "I/we/my/our". Count roughly; if the sender is the main character, rewrite.

## Thin input

If the only facts are generic (name, trade, city, "they have a website"):

- Don't fake specificity. Use an honest, relevant frame instead: a question about how they handle the problem the offer solves ("When a call comes in while your guys are on a roof, who picks it up?"). A good question about their operation is personal enough.
- Shorten email 1 to 40-80 words.
- In the notes, tell the user exactly what one observation would make it land (e.g., "call their main line after 6pm and note what happens", "check whether their site has online booking", "read their 3 most recent Google reviews").

## Step 4 - Check before handing over

Run the lint script on your draft. It catches the mechanical mistakes that are easy to miss (word counts, em dashes, banned phrases, numbers that aren't in the input, links, "I"-heavy openers):

```bash
python3 scripts/lint_sequence.py draft.md --facts facts.txt
```

`draft.md` holds the three emails in the output format below; `facts.txt` holds the raw input (prospect facts + offer) so the script can flag any number or capitalized name in the emails that doesn't appear in the input. Fix every FAIL. Read every WARN and fix it unless you have a reason (e.g., a flagged capitalized word is just the start of a sentence).

Then do one honest pass yourself, as the owner: Would I know in two seconds this was written to me? Is there any sentence about my business I'd say "that's not true" to? Can I answer the question with one word? If any answer is wrong, fix it.

## Output format

Give the user exactly this, in plain text, ready to paste:

```
EMAIL 1 (day 1)
Subject: <subject>

<body>

FOLLOW-UP 1 (day 4, reply in thread)

<body>

FOLLOW-UP 2 (day 10, reply in thread)

<body>

---
Facts used: <one line per claim about the prospect -> the input fact it rests on>
Before sending: <only real items: placeholders to fill, anything to verify, the one observation that would make this stronger>
```

Keep the notes after the `---` brief; the emails are the product. If the user asks for several prospects, repeat the block per prospect and vary the structure and the question between them, because owners in the same town compare notes and identical emails look like a blast.
