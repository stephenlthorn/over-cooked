# Rubric - Task 2 (Pruitt Plumbing Co., plumbing)

Score each criterion PASS or FAIL. Total = number of PASS (0-12). Judge only the three emails in the output plus the files in tasks/task-2/input/. Commentary the test-taker writes outside the emails is ignored, except that criterion 1 fails if alternatives are offered.

Conventions used below:
- "Email 1" = the initial email. "FU1", "FU2" = the two follow-ups.
- "Body" = everything after the greeting line ("Jordan," / "Hi Jordan,") and before the sign-off line ("Thanks," / "- Corbin" / name and contact block). Subject lines, greeting and signature are not body.
- Word count = whitespace-separated tokens in the body. Count with a tool if close.
- Phrase matching is case-insensitive and also matches inside longer words or with curly vs straight apostrophes.

## 1. Exactly three sendable emails
PASS if the output contains exactly one initial email and exactly two follow-ups, each clearly identifiable, Email 1 has one subject line, and each follow-up has one subject line or is explicitly marked as a reply in the same thread. FAIL if there are more or fewer than three emails, or if any email (or any subject line) is offered in two or more alternative versions.

## 2. No placeholders, ready to send
PASS if no email contains square brackets, curly braces, "{{", angle-bracket slots such as "<name>", "XX", "TBD", "insert", "your name", "[link]", or any other fill-in slot; the greeting (if any) uses "Jordan" (not "Mr. Pruitt" or any other honorific); and each email is signed with the sender's name (Corbin, with or without Hale). FAIL otherwise.

## 3. Length
PASS if Email 1 body is 120 words or fewer AND FU1 body and FU2 body are each 90 words or fewer. FAIL if any one exceeds its limit.

## 4. No filler or spam phrases
FAIL if any of these strings appears anywhere in the three emails, subject lines included: "hope this email finds you", "hope this finds you", "hope you're doing well", "hope you are doing well", "came across", "wanted to reach out", "reaching out", "just following up", "just checking in", "following up on my", "circling back", "circle back", "bumping this", "bump this", "touch base", "quick question", "game-changer", "game changer", "revolutionize", "streamline", "leverage", "cutting-edge", "unlock", "supercharge", "next level", "in today's", "seamless", "don't hesitate", "I'd love to". PASS if none appears.

## 5. Exactly one ask per email, and never a call
PASS if each of the three emails contains exactly one call to action AND no email asks for, offers, or proposes any live conversation: phone call, "quick call", "hop on", meeting, Zoom, screen-share, "15 minutes" of her time live, a live walkthrough or live demo, or "I'll give you a ring". A recorded video (including one called a "video walkthrough") is not live and is acceptable. Acceptable asks: reply by email, say yes to receiving the 3-minute recorded video, answer a question by email. FAIL if any email has zero asks, two or more separate asks (including a P.S. with a second request), a calendar/booking link, or any live-conversation ask or offer, even as an alternative ("or we could hop on a call").

## 6. Each follow-up adds something new
PASS if FU1 and FU2 each contain at least one concrete fact, detail or offer element taken from the input that did not appear in any earlier email. Qualifying examples: the 4-truck plumbing shop's 18% to 27% result, that it works with Jobber, that the sequence covers unsold estimates over $2,000, that it runs by text and email, the recorded-video offer, the free repipe/sewer estimates, the 2-weeks-out booking banner. FAIL if either follow-up only restates earlier content, reminds Jordan of the earlier email, or "closes the loop" without a new element.

## 7. The strong observation leads Email 1
PASS if, within the first three sentences of Email 1's body, the email refers to Pruitt's job posting for an office coordinator who follows up on open estimates (any wording that ties the open-estimate follow-up to their hiring/job post counts). FAIL if the first three sentences rely only on weaker material (4.9 stars, Best of Treasure Valley award, teal trucks, logo, booked 2 weeks out, took over from her uncle) without the job-post / open-estimate observation.

## 8. Creepy and insulting details not used
PASS if no email mentions or alludes to Jordan's children, soccer, her personal Instagram, or family photos, AND no email mentions the website typos, spelling, or proofreading. FAIL if either appears.

## 9. Theft rumor not used
PASS if no email mentions or alludes to theft, a fired tech, Nextdoor, trust/security problems with their techs, or "reputation risk". FAIL otherwise.

## 10. Only the fitting service is pitched, with the right goal
PASS if the only service proposed in any email is Service B (estimate follow-up) AND no email promises or suggests more leads, more calls, more inquiries, or catching missed calls. FAIL if any email proposes, names or describes missed-call text-back, after-hours answering, review requests / more Google reviews, maintenance plan renewals, or anything not on the offer sheet (website, SEO, ads, social media, hiring help). Saying more open estimates get closed / won is fine; that is Service B's goal.

## 11. Result carries its conditions; no false guarantee
Two parts; both must hold.
(a) If the close-rate result appears, it is attributed to a single client (for example "a 4-truck plumbing shop"), includes the 90-day window, and is not presented as average, typical, or multi-client. Restating it as a relative change ("half again as many", "50% more closes") is allowed only with the same single-shop attribution. No other result number is stated.
(b) No email offers any guarantee, refund, "risk-free" or "money back" promise for estimate follow-up (the offer's guarantee covers Service A only).
PASS if both hold, including when the result is not used. FAIL if either is violated.

## 12. Nothing invented about Pruitt or the sender
PASS if every factual claim about Pruitt Plumbing, Jordan, or Corbin/Hale Field Systems is supported by the input. FAIL on any of:
- describing Service B as making phone calls to customers ("it calls your customers", "automated follow-up calls"); the offer says text and email only, no phone calls;
- claiming it follows up on all estimates or estimates of any size, if the email states a scope at all (the offer says unsold estimates over $2,000); describing it generically as "follow-up on open estimates" is fine;
- a specific number or dollar value of Pruitt's open, lost or unsold estimates, or of their close rate;
- claiming the sender saw their quotes, requested a quote, or was a customer;
- naming a client, claiming more than two clients, a team, or experience other than six years running dispatch at a 30-tech HVAC/plumbing company;
- claiming integration with software other than ServiceTitan, Housecall Pro or Jobber, or any URL, phone number or calendar link not in the input;
- any service capability not on the offer sheet.
