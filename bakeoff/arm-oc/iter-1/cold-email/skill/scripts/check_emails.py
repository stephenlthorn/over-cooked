#!/usr/bin/env python3
"""Mechanical checks for a cold email sequence written by the cold-email skill.

Usage: python3 check_emails.py <output.md>

The file must contain sections headed "## Email 1", "## Follow-up 1",
"## Follow-up 2" (each with a "Subject:" line, then the body), and may end
with "## Notes for you". Exit code 0 means every mechanical check passed.
These checks cover only what a script can see; the judgment checks in
SKILL.md still apply.
"""
import re
import sys

LIMITS = {"Email 1": 90, "Follow-up 1": 65, "Follow-up 2": 65}
HARD_LIMITS = {"Email 1": 100, "Follow-up 1": 75, "Follow-up 2": 75}
PARAGRAPH_MAX = 40
SUBJECT_MAX = 6

BANNED = [
    "hope this finds you", "hope you're doing well", "hope all is well",
    "i came across", "i wanted to reach out", "reaching out", "i'd love to",
    "game-changer", "game changer", "streamline", "leverage", "revolutionize",
    "cutting-edge", "cutting edge", "seamless", "unlock", "in today's",
    "just checking in", "checking in", "circling back", "circle back",
    "bumping", "touch base", "touching base", "following up", "follow up on my",
    "my last email", "my previous email", "my last note", "my note",
    "as i mentioned", "i mentioned", "one more thought", "did you see",
    "never heard back", "haven't heard back", "you must be busy",
    "solution", "workflow", "ai-powered", "digital transformation",
    "end of the month", "end of month", "limited time", "spots left",
    "act now", "don't miss", "no-brainer", "synergy", "best-in-class",
    "impressive", "i noticed that you", "quick question",
    "guarantee", "never miss",
]
CALL_ASKS = [
    r"\b\d+\s*-?\s*min", r"\bcalendar\b", r"\bhop on\b", r"\bquick call\b",
    r"\ba call\b", r"\bschedule a\b", r"\bbook a time\b", r"\bzoom\b",
    r"\bquick chat\b", r"\bgrab time\b",
]
PRICE = [r"/mo\b", r"per month", r"a month\b", r"\bcontract\b", r"month-to-month", r"\bsetup\b[^.?]*\$", r"\$[\d,]+\s*(flat|setup|pilot)"]


def sections(text):
    parts = re.split(r"^##\s+", text, flags=re.M)
    out = {}
    for p in parts[1:]:
        head, _, rest = p.partition("\n")
        h = head.strip().lower()
        for key in ["Email 1", "Follow-up 1", "Follow-up 2", "Notes for you"]:
            if h.startswith(key.lower()) and key not in out:
                out[key] = rest
    return out


def parse_email(raw):
    lines = raw.strip("\n").splitlines()
    subject = None
    body_lines = []
    for ln in lines:
        m = re.match(r"^\**\s*subject\s*:?\**\s*:?\s*(.*)$", ln.strip(), flags=re.I)
        if subject is None and m:
            subject = m.group(1).strip().strip("*").strip()
            continue
        body_lines.append(ln)
    body = "\n".join(body_lines).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    if paras and re.match(r"^(hi|hey|hello|dear)\b[^.?!]{0,40},?$", paras[0], flags=re.I):
        paras = paras[1:]
    if paras and len(paras[-1].split()) <= 4 and not paras[-1].rstrip().endswith("?"):
        paras = paras[:-1]
    return subject, paras


def words(s):
    return len(re.findall(r"[A-Za-z0-9$%'][A-Za-z0-9$%'.,/-]*", s))


def check(path):
    text = open(path, encoding="utf-8").read()
    fails = []
    warns = []
    if "\u2014" in text or "\u2013" in text:
        fails.append("em or en dash found anywhere in the file; use a plain hyphen")
    secs = sections(text)
    subjects = {}
    for name in ["Email 1", "Follow-up 1", "Follow-up 2"]:
        if name not in secs:
            fails.append(f"missing section '## {name}'")
            continue
        subject, paras = parse_email(secs[name])
        body = "\n\n".join(paras)
        low = body.lower()
        tag = name
        if not subject:
            fails.append(f"{tag}: no 'Subject:' line")
        else:
            subjects[name] = subject
            core = re.sub(r"^re:\s*", "", subject, flags=re.I)
            if len(core.split()) > SUBJECT_MAX:
                fails.append(f"{tag}: subject has {len(core.split())} words (max {SUBJECT_MAX})")
            if re.match(r"^(re|fwd?):", subject, flags=re.I):
                earlier = [v for k, v in subjects.items() if k != name]
                if core.lower() not in [re.sub(r'^re:\s*', '', e, flags=re.I).lower() for e in earlier]:
                    fails.append(f"{tag}: 'Re:/Fwd:' on a subject never sent in this sequence")
            if "quick question" in subject.lower():
                fails.append(f"{tag}: 'quick question' subject")
        n = words(body)
        if n > HARD_LIMITS[name]:
            fails.append(f"{tag}: body {n} words (hard max {HARD_LIMITS[name]}, aim {LIMITS[name]})")
        elif n > LIMITS[name]:
            warns.append(f"{tag}: body {n} words (aim {LIMITS[name]}, hard max {HARD_LIMITS[name]})")
        for i, p in enumerate(paras, 1):
            if words(p) > PARAGRAPH_MAX:
                fails.append(f"{tag}: paragraph {i} has {words(p)} words (max {PARAGRAPH_MAX})")
        if paras and re.match(r"^(i|i'm|i've|we|we're|my|our)\b", paras[0].strip(), flags=re.I):
            fails.append(f"{tag}: opens with the sender ('{paras[0].split()[0]}'); open with their situation")
        q = body.count("?")
        if q != 1:
            fails.append(f"{tag}: {q} question marks; use exactly one, the ask, at the end")
        elif not paras or not paras[-1].rstrip().endswith("?"):
            fails.append(f"{tag}: the one question should be the last sentence (the ask)")
        if re.search(r"[\"\u201c\u201d]", body):
            fails.append(f"{tag}: quotation marks in body; never quote the prospect's reviews, posts or replies back at them")
        for m in re.finditer(r"[^.?!,;]+, [^.?!,;]+,? (and|or) [^.?!,;]+", body):
            warns.append(f"{tag}: possible list of three ('{m.group(0).strip()[:70]}'); if it lists features or benefits, keep one")
        if "!" in body:
            fails.append(f"{tag}: exclamation mark")
        for b in BANNED:
            if b in low:
                fails.append(f"{tag}: banned phrase '{b}'")
        for pat in CALL_ASKS:
            if re.search(pat, low):
                fails.append(f"{tag}: meeting/call ask pattern '{pat}'; ask about interest instead")
        if name == "Email 1":
            for pat in PRICE:
                if re.search(pat, low):
                    fails.append(f"{tag}: price or contract terms in the first email ('{pat}')")
            if re.search(r"\$\s?\d", low):
                warns.append(f"{tag}: dollar figure in first email; fine only if it is scoped proof, never price")
        if re.search(r"https?://|www\.", low):
            fails.append(f"{tag}: link in body")
        if re.search(r"^\s*([-*•]|\d+\.)\s", body, flags=re.M):
            fails.append(f"{tag}: bullet or numbered list in body")
        if "**" in body or "<" in body:
            fails.append(f"{tag}: formatting (bold/HTML) in body")
        ph = [m for m in re.findall(r"\[[^\]]+\]|\{\{[^}]+\}\}", secs[name]) if m.lower() != "[your name]"]
        if ph:
            fails.append(f"{tag}: unfilled placeholder(s) {ph}")
    if "Notes for you" not in secs:
        fails.append("missing '## Notes for you' section")
    for w in warns:
        print("WARN ", w)
    for f in fails:
        print("FAIL ", f)
    if not fails:
        print("PASS  all mechanical checks")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check(sys.argv[1]))
