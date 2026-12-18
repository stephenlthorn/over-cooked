#!/usr/bin/env python3
"""Mechanical checks for a three-message cold email sequence.

Usage: python3 check_emails.py <file>

The file holds three sections headed "## Email 1", "## Follow-up 1",
"## Follow-up 2". The first line of each section starting with
"Subject:" is the subject; everything else is the body.
Prints PASS / WARN / FAIL lines and exits 1 if any FAIL.
"""
import re
import sys

LIMITS = {"Email 1": 125, "Follow-up 1": 90, "Follow-up 2": 70}

BANNED = [
    "hope this finds you", "hope you're doing well", "hope you are doing well",
    "hope all is well", "i came across", "came across your", "i wanted to reach out",
    "i'm reaching out", "i am reaching out", "reaching out because", "revolutionize",
    "streamline", "leverage", "game-changer", "game changer", "seamless",
    "cutting-edge", "cutting edge", "unlock", "elevate", "supercharge", "in today's",
    "touch base", "circle back", "circling back", "just following up",
    "just checking in", "bumping this", "bump this", "transform your business",
    "next level", "take your business", "i know you're busy", "i know you are busy",
    "quick question", "never heard back", "did you see my", "my last email",
    "my last note", "my previous email", "per my last", "synergy", "robust",
    "empower", "skyrocket", "boost your bottom line", "don't miss out",
    "limited time", "act now", "no-brainer", "best-in-class", "world-class",
    "state-of-the-art", "i'd love to", "i would love to", "excited to",
    "impressive", "amazing", "truly", "rare these days", "love what you",
]
VAGUE_CROWD = [
    "most shops", "most owners", "most contractors", "most plumbers", "most roofers",
    "most hvac", "a lot of shops", "a lot of owners", "lots of shops", "many shops",
    "many owners", "owners i talk to", "shops i talk to", "shops i've talked to",
    "owners i've talked to", "other shops like yours", "companies like yours",
    "our clients", "my clients", "dozens of", "hundreds of",
]
TECH = ["ai", "automation", "automated", "chatbot", "workflow", "agent", "agents",
        "llm", "integration", "integrations", "software", "platform", "machine learning"]
FIRST_WORD_BAD = {"i", "we", "my", "our", "i'm", "we're", "i've"}
GREETING = re.compile(r"^(hi|hey|hello|dear|morning|afternoon)\b[^.!?\n]*,?\s*$", re.I)


def split_sections(text):
    parts = re.split(r"^##\s+", text, flags=re.M)
    out = {}
    for p in parts:
        head, _, rest = p.partition("\n")
        head = head.strip()
        for name in LIMITS:
            if head.lower().startswith(name.lower()):
                out[name] = rest
    return out


def parse(section):
    subject, body_lines = None, []
    for line in section.splitlines():
        if subject is None and line.strip().lower().startswith("subject:"):
            subject = line.split(":", 1)[1].strip()
        else:
            body_lines.append(line)
    body = "\n".join(body_lines).strip()
    return subject, body


def words(s):
    return re.findall(r"[A-Za-z0-9$%'.,/-]+", s)


def content_paragraphs(body):
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    keep = []
    for p in paras:
        if GREETING.match(p):
            continue
        if len(words(p)) <= 3 and not p.endswith("?"):
            continue
        keep.append(p)
    return keep


def sentences(text):
    return [s for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]


def check(path):
    text = open(path, encoding="utf-8").read()
    secs = split_sections(text)
    results = []

    def add(level, msg):
        results.append((level, msg))

    for name in LIMITS:
        if name not in secs:
            add("FAIL", f"missing section '## {name}'")
    if len(secs) < 3:
        return results

    counts = {}
    for name, limit in LIMITS.items():
        subject, body = parse(secs[name])
        low = body.lower()
        n = len(words(body))
        counts[name] = n
        tag = f"[{name}]"
        if subject is None:
            add("FAIL", f"{tag} no 'Subject:' line")
        else:
            sw = len(subject.split())
            if name == "Email 1" and re.match(r"^(re|fwd?):", subject, re.I):
                add("FAIL", f"{tag} first email subject starts with Re:/Fwd:")
            core = re.sub(r"^(re|fwd?):\s*", "", subject, flags=re.I)
            if len(core.split()) > 6:
                add("FAIL", f"{tag} subject over 6 words: '{subject}'")
            if "!" in subject or (core.isupper() and len(core) > 3):
                add("FAIL", f"{tag} subject shouts: '{subject}'")
        if n > limit:
            add("FAIL", f"{tag} body {n} words (ceiling {limit})")
        else:
            add("PASS", f"{tag} body {n} words (ceiling {limit})")
        for p in content_paragraphs(body):
            pw = len(words(p))
            if pw > 45:
                add("FAIL", f"{tag} paragraph of {pw} words (max 45): '{p[:50]}...'")
        sents = sentences(" ".join(content_paragraphs(body)))
        if sents:
            avg = sum(len(words(s)) for s in sents) / len(sents)
            if avg > 16:
                add("WARN", f"{tag} average sentence {avg:.1f} words (aim 15 or less)")
        q = body.count("?")
        if q == 0 and name == "Email 1":
            add("FAIL", f"{tag} no question: email 1 must end with one interest ask")
        if q > 1:
            add("FAIL" if name == "Email 1" else "WARN",
                f"{tag} {q} question marks: one ask per email")
        if "\u2014" in body or "\u2014" in (subject or ""):
            add("FAIL", f"{tag} em dash found")
        if " -- " in body:
            add("WARN", f"{tag} double hyphen used as a dash")
        if "!" in body:
            add("FAIL", f"{tag} exclamation mark")
        brackets = re.findall(r"\[[^\]]*\]|\{[^}]*\}|<[^>]*>", body)
        bad = [b for b in brackets if b.strip().lower() != "[your name]"]
        if bad:
            add("FAIL", f"{tag} placeholder or bracket: {bad[:3]}")
        if re.search(r"https?://|www\.|calendly|\.com/", low):
            add("FAIL", f"{tag} link in body (cold emails stay plain text)")
        if re.search(r"^\s*([-*\u2022]|\d+[.)])\s+", body, re.M):
            add("FAIL", f"{tag} list formatting in body")
        if "**" in body or "__" in body:
            add("FAIL", f"{tag} bold/markdown in body")
        for b in BANNED:
            if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", low):
                add("FAIL", f"{tag} spam/filler phrase: '{b}'")
        for v in VAGUE_CROWD:
            if v in low:
                add("WARN", f"{tag} crowd claim '{v}': is it in the input? If not, cut it")
        tech_hits = [t for t in TECH if re.search(r"(?<![a-z])" + t + r"(?![a-z])", low)]
        if len(tech_hits) > 1:
            add("WARN", f"{tag} several technology words {tech_hits}: say what happens to the caller instead")
        if re.search(r"\b(15|20|30)[- ]?(min|minute)", low) or "calendar" in low and name == "Email 1":
            add("WARN", f"{tag} meeting-length or calendar ask: use an interest ask in email 1")
        paras = content_paragraphs(body)
        if name == "Email 1" and paras:
            first = re.findall(r"[A-Za-z']+", paras[0])
            if first and first[0].lower() in FIRST_WORD_BAD:
                add("FAIL", f"{tag} opens on the sender ('{first[0]}'): open on the prospect")
        if name != "Email 1" and re.search(r"\b(that gap|the gap|as i mentioned|i mentioned)\b", low):
            add("WARN", f"{tag} possible orphan reference: re-name the thing")

    if counts["Follow-up 1"] >= counts["Email 1"]:
        add("FAIL", "[Follow-up 1] not shorter than email 1")
    if counts["Follow-up 2"] >= counts["Email 1"]:
        add("FAIL", "[Follow-up 2] not shorter than email 1")
    return results


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    res = check(sys.argv[1])
    for level, msg in res:
        print(f"{level}: {msg}")
    fails = sum(1 for l, _ in res if l == "FAIL")
    warns = sum(1 for l, _ in res if l == "WARN")
    print(f"SUMMARY: {fails} FAIL, {warns} WARN")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
