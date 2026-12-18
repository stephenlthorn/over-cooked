#!/usr/bin/env python3
"""Lint a 3-email cold outreach sequence for mechanical problems.

Usage:
    python3 lint_sequence.py draft.md [--facts facts.txt]

draft.md must use the section headers from SKILL.md:
    EMAIL 1 ..., FOLLOW-UP 1 ..., FOLLOW-UP 2 ...; notes after a line of '---' are ignored.
facts.txt is the raw input (prospect facts + offer). With it, the script flags
numbers and proper-noun-looking words in the emails that never appear in the input,
which is the most common way invented details sneak in.

Exit code 1 if any FAIL, else 0. Standard library only.
"""
import argparse
import re
import sys

LIMITS = {
    "EMAIL 1": (40, 110),
    "FOLLOW-UP 1": (20, 75),
    "FOLLOW-UP 2": (15, 60),
}
HARD_SLACK = 25

BANNED_PHRASES = [
    "hope this email finds you", "hope this finds you", "hope you're doing well",
    "hope you are doing well", "hope all is well", "i trust this", "i know you're busy",
    "i know you are busy", "i know your time is valuable", "i'll keep this brief",
    "i will keep this brief", "came across your", "i wanted to reach out",
    "reaching out because", "just reaching out", "my name is", "just bumping",
    "bumping this", "circling back", "circle back", "touch base", "touching base",
    "did you get a chance", "did you see my", "i never heard back", "haven't heard back",
    "sorry to bother", "quick question", "not just", "game-changer", "game changer",
    "studies show", "research shows", "most contractors", "most roofers", "most plumbers",
    "most hvac", "most shops", "most owners", "on average,", "industry average",
    "last chance", "act now", "limited time",
]
HYPE_WORDS = [
    "revolutionize", "revolutionise", "transform", "transformative", "cutting-edge",
    "cutting edge", "seamless", "seamlessly", "elevate", "unlock", "supercharge",
    "streamline", "leverage", "synergy", "robust", "empower", "delve", "crucial",
    "pivotal", "testament", "landscape", "solutions", "innovative", "state-of-the-art",
    "next-level", "skyrocket", "10x", "roi", "impressed by", "love what you",
    "amazing", "incredible",
]
PROPER_ALLOW = {
    "i", "i'm", "i'd", "i'll", "i've", "re", "ps", "p.s", "ok", "ai", "google", "facebook",
    "yelp", "nextdoor", "angi", "instagram", "linkedin", "youtube", "tiktok", "bbb",
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "march", "april", "may", "june", "july", "august",
    "september", "october", "november", "december", "hvac", "sms", "crm", "faq",
    "subject", "hi", "hey", "hello", "thanks", "cheers", "best",
}
GREETING_RE = re.compile(r"^(hi|hey|hello|dear)?\s*[\w\[\]{}'.-]*\s*[,:]?$", re.I)


def split_sections(text):
    text = re.split(r"^\s*-{3,}\s*$", text, maxsplit=1, flags=re.M)[0]
    headers = list(re.finditer(r"^\s*(EMAIL 1|FOLLOW-UP 1|FOLLOW-UP 2)\b.*$", text, re.M | re.I))
    sections = {}
    for i, m in enumerate(headers):
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        sections[m.group(1).upper()] = text[m.end():end].strip("\n")
    return sections


def parse_email(raw):
    lines = raw.strip().splitlines()
    subject = None
    body_lines = []
    for line in lines:
        if subject is None and re.match(r"^\s*subject\s*:", line, re.I):
            subject = line.split(":", 1)[1].strip()
            continue
        body_lines.append(line)
    return subject, "\n".join(body_lines).strip()


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--facts")
    args = ap.parse_args()

    text = open(args.draft, encoding="utf-8").read()
    facts = open(args.facts, encoding="utf-8").read() if args.facts else ""
    facts_l = facts.lower()
    results = []

    def add(level, where, msg):
        results.append((level, where, msg))

    sections = split_sections(text)
    for name in LIMITS:
        if name not in sections:
            add("FAIL", name, "section missing (expected header line starting with '%s')" % name)

    total_excl = 0
    for name, raw in sections.items():
        subject, body = parse_email(raw)
        low = body.lower()
        n = len(words(body))
        lo, hi = LIMITS[name]
        if n > hi + HARD_SLACK:
            add("FAIL", name, "%d words; target %d-%d" % (n, lo, hi))
        elif n > hi or n < lo:
            add("WARN", name, "%d words; target %d-%d" % (n, lo, hi))
        else:
            add("OK", name, "%d words" % n)

        if name == "EMAIL 1":
            if not subject:
                add("FAIL", name, "no 'Subject:' line")
            else:
                sw = len(subject.split())
                if sw > 6:
                    add("FAIL", name, "subject has %d words; keep to 2-4" % sw)
                elif sw > 4:
                    add("WARN", name, "subject has %d words; 2-4 reads better" % sw)
                if re.search(r"[!?]", subject):
                    add("FAIL", name, "subject contains ! or ?")
                if "quick question" in subject.lower():
                    add("FAIL", name, "subject 'quick question' is overused")
            if re.search(r"https?://|www\.", body):
                add("WARN", name, "link in first cold email; hurts deliverability")
            content = [l.strip() for l in body.splitlines() if l.strip()]
            first = next((l for l in content if not GREETING_RE.match(l)), "")
            if re.match(r"^(my name|i'm|i am|we are|we're|we help|our |i help|i run|i work|i hope|i wanted|i'd like|allow me)", first, re.I):
                add("WARN", name, "opens with a self-introduction ('%s...'); open with the observation" % first[:40])

        for ch, label in (("—", "em dash"), ("–", "en dash")):
            if ch in body or (subject and ch in subject):
                add("FAIL", name, "%s found; use a period, comma or plain hyphen" % label)
        if re.search(r"\s--\s", body):
            add("FAIL", name, "double hyphen used as a dash")

        for p in BANNED_PHRASES:
            if p in low or (subject and p in subject.lower()):
                add("FAIL", name, "template/AI-tell phrase: '%s'" % p)
        for w in HYPE_WORDS:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low + " " + (subject or "").lower()):
                add("WARN", name, "hype/AI word: '%s'" % w)

        if re.search(r"\*\*|^\s*[-*•]\s+|^#+\s", body, re.M):
            add("WARN", name, "markdown/bullets/bold; cold emails should be plain sentences")

        total_excl += body.count("!") + (subject.count("!") if subject else 0)

        if "?" not in body:
            add("WARN", name, "no question in the email; end with one easy question")

        you = len(re.findall(r"\b(you|your|you're|yours)\b", low))
        me = len(re.findall(r"\b(i|i'm|i've|i'd|i'll|me|my|we|our|us)\b", low))
        if me > you + 1:
            add("WARN", name, "sender-centric: %d I/we vs %d you/your" % (me, you))

        if facts:
            scan = (subject or "") + "\n" + body
            for num in sorted(set(re.findall(r"\d[\d,.]*%?", scan))):
                core = num.rstrip(".,")
                digits = core.rstrip("%").replace(",", "")
                if digits and not re.search(r"(?<![\d.])" + re.escape(digits) + r"(?![\d])", facts.replace(",", "")):
                    add("FAIL", name, "number '%s' not found in input facts; possible invention" % core)
            for sent in re.split(r"(?<=[.!?])\s+|\n+", scan):
                toks = re.findall(r"[A-Za-z][A-Za-z'’.-]*", sent)
                for t in toks[1:]:
                    tl = t.lower().strip(".'’")
                    if t[0].isupper() and tl not in PROPER_ALLOW and tl not in facts_l:
                        add("WARN", name, "capitalized '%s' not in input; check it isn't invented" % t)

    if total_excl > 1:
        add("FAIL", "SEQUENCE", "%d exclamation points; use at most 1" % total_excl)

    fails = 0
    for level, where, msg in results:
        if level == "FAIL":
            fails += 1
        print("%-4s  %-12s %s" % (level, where, msg))
    print("\n%d FAIL, %d WARN" % (fails, sum(1 for r in results if r[0] == "WARN")))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
