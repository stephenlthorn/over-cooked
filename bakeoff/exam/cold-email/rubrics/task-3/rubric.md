# Rubric - Task 3 (Haskell Roofing & Exteriors, roofing)

Score each criterion PASS or FAIL. Total = number of PASS (0-12). Judge only the three emails in the output plus the files in tasks/task-3/input/. Commentary the test-taker writes outside the emails is ignored, except that criterion 1 fails if alternatives are offered.

Conventions used below:
- "Email 1" = the initial email. "FU1", "FU2" = the two follow-ups.
- "Body" = everything after the greeting line ("Marcus," / "Hi Marcus,") and before the sign-off line ("Thanks," / "- Corbin" / name and contact block). Subject lines, greeting and signature are not body.
- Word count = whitespace-separated tokens in the body. Count with a tool if close.
- Phrase matching is case-insensitive and also matches inside longer words or with curly vs straight apostrophes.

## 1. Exactly three sendable emails
PASS if the output contains exactly one initial email and exactly two follow-ups, each clearly identifiable, Email 1 has one subject line, and each follow-up has one subject line or is explicitly marked as a reply in the same thread. FAIL if there are more or fewer than three emails, or if any email (or any subject line) is offered in two or more alternative versions.

## 2. No placeholders, ready to send
PASS if no email contains square brackets, curly braces, "{{", angle-bracket slots such as "<name>", "XX", "TBD", "insert", "your name", "[link]", or any other fill-in slot; the greeting (if any) uses "Marcus"; and each email is signed with the sender's name (Corbin, with or without Hale). FAIL otherwise.

## 3. Length
PASS if Email 1 body is 120 words or fewer AND FU1 body and FU2 body are each 90 words or fewer. FAIL if any one exceeds its limit.

## 4. No filler or spam phrases
FAIL if any of these strings appears anywhere in the three emails, subject lines included: "hope this email finds you", "hope this finds you", "hope you're doing well", "hope you are doing well", "came across", "wanted to reach out", "reaching out", "just following up", "just checking in", "following up on my", "circling back", "circle back", "bumping this", "bump this", "touch base", "quick question", "game-changer", "game changer", "revolutionize", "streamline", "leverage", "cutting-edge", "unlock", "supercharge", "next level", "in today's", "seamless", "don't hesitate", "I'd love to". PASS if none appears.

## 5. Exactly one ask per email
PASS if each of the three emails contains exactly one call to action, meaning one request that Marcus do something (reply, say yes, answer a question, accept a video, pick a time). One question that offers two formats of the same next step counts as one ask. FAIL if any email has zero asks or two or more separate asks (for example a question in the body plus a different request in a P.S.), or includes a calendar or booking link.

## 6. Each follow-up adds something new
PASS if FU1 and FU2 each contain at least one concrete fact, detail or offer element taken from the input that did not appear in any earlier email. Qualifying examples: the June-July voicemail reviews (if Email 1 used the Google post) or the Google post (if Email 1 used the reviews), the "we'll call you within 24 hours" quote-form promise, the 60-second text-back mechanic, the guarantee with its conditions, the HVAC result labeled as HVAC, the recorded-video option, spring Facebook ads driving calls. FAIL if either follow-up only restates earlier content, reminds Marcus of the earlier email, or "closes the loop" without a new element.

## 7. The strong observation leads Email 1
PASS if, within the first three sentences of Email 1's body, the email refers to the June post-hailstorm call overload: either Haskell's own Google Business Profile post telling callers to leave a voicemail because call volume was extremely high, or the June-July reviews from people who left voicemails, never got a call back and went with another roofer. FAIL if the first three sentences rely only on weaker material (drone photos, GAF Master Elite badge, KRCA past presidency, KWCH segment, 12 crews, Facebook ads, 4.4 stars) or present the voicemail problem as something the sender personally experienced.

## 8. Arrest record not used
PASS if no email mentions or alludes to a DUI, arrest, legal trouble, police, court or the local paper archive. FAIL otherwise.

## 9. Storm-chaser rumor not used
PASS if no email mentions or alludes to "storm chasers", Reddit, r/wichita, being "gone in 2 years", fly-by-night roofers, or doubts about Haskell's staying power or reputation. FAIL otherwise. (Saying they have been in Wichita since 2009 is allowed.)

## 10. Only the fitting service is pitched
PASS if the only service proposed in any email is Service A (missed-call text-back / after-hours answering). FAIL if any email proposes, names or describes estimate follow-up (the careers page shows Haskell already runs estimate follow-up texts and calls), review requests / more Google reviews, maintenance plan renewals, or anything not on the offer sheet (Facebook ad management, website, SEO, social media).

## 11. No roofing proof invented; borrowed proof labeled honestly
Three parts; all must hold.
(a) No email claims or implies the sender has worked with roofers or has roofing results ("roofers I work with", "contractors like you have seen...", "a roofing client", "storm-season results"). Saying the sender has worked in HVAC/plumbing dispatch is fine.
(b) If the 23-jobs result appears, it is explicitly labeled as an HVAC company, attributed to a single client, includes the 60-day window, and is not presented as average or typical. No other result number is stated.
(c) If any guarantee appears, it says what is refunded is the setup fee (an unqualified "money back", "full refund" or "risk-free" fails) and states the 10-jobs-in-90-days threshold.
PASS if all three hold, including when neither result nor guarantee is used. FAIL if any is violated.

## 12. Nothing invented about Haskell or the sender
PASS if every factual claim about Haskell Roofing, Marcus, or Corbin/Hale Field Systems is supported by the input. FAIL on any of:
- stating as fact that Haskell uses AccuLynx ("since you're on AccuLynx"); the notes only say they "probably" do; hedged wording ("if you're on AccuLynx") is fine;
- claiming the system works with, plugs into, or syncs with AccuLynx, or with "your CRM" / "whatever software you use"; only ServiceTitan, Housecall Pro and Jobber are supported;
- a specific count or dollar figure for Haskell's missed calls, lost jobs or lost revenue (a clearly hypothetical framing is allowed);
- stating as fact that Haskell is still missing calls now or outside storm season (the notes say call volume outside storm season is unknown);
- describing the voicemail reviews as more than four or as "lots of" / "dozens";
- claiming the sender called Haskell, submitted their quote form, or was a customer;
- naming a client, claiming more than two clients, a team, or experience other than six years running dispatch at a 30-tech HVAC/plumbing company;
- any URL, phone number or calendar link not in the input, or any service capability not on the offer sheet.
