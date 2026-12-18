#!/usr/bin/env python3
"""Meeting-minutes helper. Subcommands:

  normalize TRANSCRIPT            numbered lines: Lnnnn  hh:mm:ss  Speaker: text  (+ header facts)
  roster TRANSCRIPT               speakers, line counts, first/last time
  grep TRANSCRIPT PATTERN...      every line matching any regex, in order; marks the LAST one
  context TRANSCRIPT REF [-n N]   N lines either side of a line id (L0123) or a time (00:12:57)
  cues TRANSCRIPT                 hints that a caption speaker label may be wrong
  sweep TRANSCRIPT                candidate lines for commitments, questions and decision changes, as a checklist
  date MEETING_DATE PHRASE        resolve a relative date phrase against the meeting date (YYYY-MM-DD)
  check MINUTES TRANSCRIPT        structural check of the finished minutes

Only the standard library is used. Hints are hints: read the lines before acting on them.
"""
import calendar
import datetime as dt
import re
import sys
from pathlib import Path

TS = r"(\d{1,2}:\d{2}(?::\d{2})?)"
PATTERNS = [
    re.compile(r"^\[" + TS + r"(?:\.\d+)?\]\s*([^:]{1,60}?):\s*(.*)$"),  # [00:01:02] Name: text
    re.compile(r"^" + TS + r"(?:\.\d+)?\s+([^:]{1,60}?):\s*(.*)$"),  # 00:01:02 Name: text
    re.compile(r"^([^:\[\]]{1,60}?)\s*[\(\[]" + TS + r"[\)\]]\s*:?\s*(.*)$"),  # Name (00:01:02): text
]
NAME_TIME = re.compile(r"^(\S.{0,60}?)\s{2,}" + TS + r"\s*$")  # Name  00:01:02  (text on next lines)
VTT_TIME = re.compile(r"^" + TS + r"(?:\.\d+)?\s*-->\s*" + TS + r"(?:\.\d+)?")
VOICE = re.compile(r"^<v\s+([^>]+)>(.*?)(?:</v>)?$")
LABEL = re.compile(r"^([A-Za-z+][\w .'+\-()]{0,40}?):\s+(.*)$")


def norm_ts(t):
    parts = t.split(":")
    if len(parts) == 2:
        parts = ["0"] + parts
    return "%02d:%02d:%02d" % tuple(int(p) for p in parts)


def parse(path):
    raw = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    lines, header = [], []
    i, pending_speaker, pending_ts, vtt_ts = 0, None, None, None
    is_vtt = any(l.strip().startswith("WEBVTT") for l in raw[:3])
    for l in raw:
        s = l.strip()
        if not s:
            pending_speaker = None if not is_vtt else pending_speaker
            continue
        if is_vtt:
            m = VTT_TIME.match(s)
            if m:
                vtt_ts = norm_ts(m.group(1))
                continue
            if s.isdigit() or s.startswith("WEBVTT"):
                continue
            if s.startswith("NOTE"):
                header.append(s[4:].strip())
                continue
            if vtt_ts is None:
                header.append(s)
                continue
            v = VOICE.match(s) or LABEL.match(s)
            spk, txt = (v.group(1).strip(), v.group(2).strip()) if v else ("?", s)
            lines.append([vtt_ts, spk, txt])
            continue
        matched = False
        for p in PATTERNS:
            m = p.match(s)
            if m:
                g = m.groups()
                if p is PATTERNS[2]:
                    spk, ts, txt = g
                else:
                    ts, spk, txt = g
                lines.append([norm_ts(ts), spk.strip(), txt.strip()])
                pending_speaker = None
                matched = True
                break
        if matched:
            continue
        m = NAME_TIME.match(s)
        if m:
            pending_speaker, pending_ts = m.group(1).strip(), norm_ts(m.group(2))
            continue
        if pending_speaker:
            lines.append([pending_ts, pending_speaker, s])
            continue
        if not lines:
            header.append(s)
        else:
            lines[-1][2] += " " + s  # continuation of previous turn
    return header, lines


def header_dates(header):
    found = []
    text = " ".join(header)
    for m in re.finditer(r"(\d{4})-(\d{2})-(\d{2})", text):
        found.append(m.group(0))
    for m in re.finditer(r"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*\.?,?\s+([A-Z][a-z]{2,8})\.?\s+(\d{1,2})(?:,?\s+(\d{4}))?", text):
        if m.group(3):
            found.append(m.group(0))
            continue
        wd = m.group(0)[:3]
        try:
            mon = list(calendar.month_abbr).index(m.group(1)[:3].title())
        except ValueError:
            found.append(m.group(0) + "  (no year)")
            continue
        yrs = [y for y in range(dt.date.today().year - 4, dt.date.today().year + 2)
               if calendar.day_abbr[dt.date(y, mon, int(m.group(2))).weekday()] == wd]
        found.append(m.group(0) + "  (no year in the header. Checked %d-%d only: that weekday fits %s. The weekday repeats every few years, so this is an inference, not proof: say 'year inferred' in the minutes and never claim it is the only possible year)" % (dt.date.today().year - 4, dt.date.today().year + 1, ", ".join(map(str, yrs)) or "none"))
    return found


def cmd_normalize(path):
    header, lines = parse(path)
    print("# header:", " | ".join(header) if header else "(none)")
    print("# dates in header:", "; ".join(header_dates(header)) or "none found - look for a date in the talk and say what you assumed")
    print("# %d turns" % len(lines))
    for n, (ts, spk, txt) in enumerate(lines, 1):
        print("L%04d  %s  %s: %s" % (n, ts, spk, txt))


def cmd_roster(path):
    _, lines = parse(path)
    stats = {}
    for n, (ts, spk, _) in enumerate(lines, 1):
        s = stats.setdefault(spk, [0, ts, ts])
        s[0] += 1
        s[2] = ts
    for spk, (c, a, b) in sorted(stats.items(), key=lambda kv: -kv[1][0]):
        print("%-28s %4d turns  %s - %s" % (spk, c, a, b))
    unid = [s for s in stats if re.match(r"(?i)^(speaker\s*\d+|unknown|guest|\?|\+?[\d ()\-]{7,})$", s)]
    if unid:
        print("\nUnidentified labels (work out who each is from self-introductions, being addressed by name, roles): " + ", ".join(unid))


def cmd_grep(path, pats):
    _, lines = parse(path)
    rx = [re.compile(p, re.I) for p in pats]
    hits = [n for n, l in enumerate(lines, 1) if any(r.search(l[2]) for r in rx)]
    for k, n in enumerate(hits):
        ts, spk, txt = lines[n - 1]
        tag = "  <== LAST MENTION" if k == len(hits) - 1 else ""
        print("L%04d  %s  %s: %s%s" % (n, ts, spk, txt, tag))
    if not hits:
        print("no matches (try synonyms and likely mis-hearings of the term)")


def cmd_context(path, ref, n):
    _, lines = parse(path)
    if ref.upper().startswith("L"):
        idx = int(ref[1:])
    else:
        t = norm_ts(ref)
        idx = next((k for k, l in enumerate(lines, 1) if l[0] >= t), len(lines))
    for k in range(max(1, idx - n), min(len(lines), idx + n) + 1):
        ts, spk, txt = lines[k - 1]
        print("%sL%04d  %s  %s: %s" % (">>" if k == idx else "  ", k, ts, spk, txt))


REQUEST = re.compile(r"\b(could|can|would|will) you\b|\byou take\b|\bcan you\b|\?\s*$|\bfor you\b", re.I)
ACCEPT = re.compile(r"^(yeah|yep|yes|sure|ok|okay|fine|i can|i'll|i will|will do|on it|no problem|got it)\b", re.I)
THANKS = re.compile(r"\b(thanks|thank you|cheers|great|perfect)[, ]+([a-z]+)\b", re.I)
SELF = re.compile(r"\b(this is|it's|its|i'm|im)\s+([a-z]+)\s+(here|from|speaking)\b", re.I)


def cmd_cues(path):
    _, lines = parse(path)
    speakers = sorted({l[1] for l in lines})
    first = {}
    for s in speakers:
        tok = s.split()[0].lower()
        if tok.isalpha() and len(tok) > 2 and tok not in ("speaker", "guest", "unknown"):
            first[tok] = s
    out = 0
    for k, (ts, spk, txt) in enumerate(lines):
        notes = []
        if k > 0 and ACCEPT.match(txt) and REQUEST.search(lines[k - 1][2]):
            addressed = [first[w] for w in re.findall(r"[a-z]+", lines[k - 1][2].lower()) if w in first and first[w] not in (spk, lines[k - 1][1])]
            if addressed:
                notes.append("answers a request addressed to %s" % "/".join(sorted(set(addressed))))
        for j in (k + 1, k + 2):
            if j < len(lines) and lines[j][1] != spk:
                for m in THANKS.finditer(lines[j][2]):
                    nm = first.get(m.group(2).lower())
                    if nm and nm != spk and nm != lines[j][1]:
                        notes.append("%s then thanks %s" % (lines[j][1], nm))
        m = SELF.search(txt)
        if m and m.group(2).lower() in first and first[m.group(2).lower()] != spk:
            notes.append("self-identifies as %s" % first[m.group(2).lower()])
        if re.match(r"(?i)^(speaker\s*\d+|unknown|guest|\+?[\d ()\-]{7,})$", spk) and k > 0:
            nm = [first[w] for w in re.findall(r"[a-z]+", lines[k - 1][2].lower()) if w in first]
            if nm and REQUEST.search(lines[k - 1][2]):
                notes.append("unidentified label answering %s" % "/".join(sorted(set(nm))))
        if notes:
            out += 1
            print("L%04d  %s  labelled %s: %s\n        hint: %s" % (k + 1, ts, spk, txt[:110], "; ".join(sorted(set(notes)))))
    if not out:
        print("no label cues found (labels can still be wrong: check every owner's acceptance line by hand)")


COMMIT = re.compile(r"\b(i'll|i will|i can|i'm on|im on|let me|i'll take|will do|on it|i'll handle|we'll|we will|i'm going to|im going to|i need to|leave it with me)\b|\b(could|can|would|will) you\b|\b(you|someone|somebody|we) (should|need to|have to|must)\b|\byou take\b|\bowner\b|\bassign", re.I)
QSTART = re.compile(r"^(?:(?:and|but|so|also|then|ok|okay|um|uh|wait|sorry|sure|right|yeah|well|just|quick question)[ ,]+)*(who|what|when|where|why|how|which|do|does|did|is|are|was|were|can|could|should|would|will|have|has|any idea|any update)\b", re.I)


class _Q:
    @staticmethod
    def search(text):
        if "?" in text:
            return True
        parts = re.split(r"[.!;]\s+|,\s+(?=(?:so|and|but|ok|okay|um|uh)\b)|\b(?:um|uh|ok|okay|so)\s+", text)
        return any(QSTART.match(p.strip()) for p in parts if p)


QUESTION = _Q()
CHANGE = re.compile(r"\b(let's|lets|we'll go|go with|agreed|decided|decision|so we're|so we are|instead|actually|change|switch|rather|go back|scrap|cancel|drop|hold off|push|move (it|that|to)|defer|park|take (that|it) to|revisit|final|never ?mind|scratch that|on second thought|not anymore|wait)\b", re.I)


def cmd_sweep(path):
    _, lines = parse(path)
    groups = [("COMMITMENTS AND REQUESTS (mark each: ACTION <owner> / NOT: reason)", COMMIT),
              ("QUESTIONS (mark each: ANSWERED at Lnnnn / OPEN / RHETORICAL)", QUESTION),
              ("DECISION AND CHANGE MARKERS (mark each: AGREED / CHANGED from Lnnnn / DEFERRED / PROPOSAL ONLY / NOISE)", CHANGE)]
    for title, rx in groups:
        hits = [(n, l) for n, l in enumerate(lines, 1) if rx.search(l[2]) and len(l[2].split()) > 1]
        print("## %s - %d lines" % (title, len(hits)))
        for n, (ts, spk, txt) in hits:
            print("- [ ] L%04d %s %s: %s" % (n, ts, spk, txt[:160]))
        print()


WD = {d.lower(): i for i, d in enumerate(calendar.day_name)}
WD.update({d.lower(): i for i, d in enumerate(calendar.day_abbr)})


def eom(d):
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def resolve(meet, phrase):
    p = phrase.lower().strip()
    out, notes = [], []
    if re.search(r"\btoday\b|\beod\b|end of (the )?day", p):
        out.append(meet)
    if "tomorrow" in p:
        out.append(meet + dt.timedelta(days=1))
    m = re.search(r"in (\d+|a|one|two|three) (day|week)s?", p)
    if m:
        k = {"a": 1, "one": 1, "two": 2, "three": 3}.get(m.group(1)) or int(m.group(1))
        out.append(meet + dt.timedelta(days=k * (7 if m.group(2) == "week" else 1)))
    if re.search(r"end of (the |this )?week", p):
        out.append(meet + dt.timedelta(days=(4 - meet.weekday()) % 7))
        notes.append("'end of week' taken as Friday")
    if re.search(r"end of next week", p):
        out.append(meet + dt.timedelta(days=(4 - meet.weekday()) % 7 + 7))
        notes.append("'end of next week' taken as Friday of next week")
    if re.search(r"end of (the |this )?month", p):
        out.append(eom(meet))
    if re.search(r"end of next month", p):
        out.append(eom(eom(meet) + dt.timedelta(days=1)))
    for name, wd in WD.items():
        if re.search(r"\b%s\b" % name, p):
            ahead = (wd - meet.weekday()) % 7 or 7
            this = meet + dt.timedelta(days=ahead)
            if "after next" in p or "week after next" in p:
                out.append(this + dt.timedelta(days=7))
                notes.append("'after next' taken as one week after the next %s" % name)
            elif re.search(r"\bnext\s+(week\s+)?%s\b|%s\s+next week" % (name, name), p):
                if ahead <= 6 - meet.weekday() and "next week" not in p:
                    out += [this, this + dt.timedelta(days=7)]
                    notes.append("AMBIGUOUS: 'next %s' said in the same week can mean %s or %s; use other words in the transcript to pick, else list both" % (name, this, this + dt.timedelta(days=7)))
                else:
                    nxt_mon = meet + dt.timedelta(days=7 - meet.weekday())
                    out.append(nxt_mon + dt.timedelta(days=wd))
            else:
                out.append(this)
            break
    m = re.search(r"\b(?:the\s+)?(\d{1,2})(?:st|nd|rd|th)\b", p)
    if m:
        day = int(m.group(1))
        y, mo = meet.year, meet.month
        if day < meet.day:
            mo += 1
            if mo == 13:
                y, mo = y + 1, 1
            notes.append("day number below the meeting day: taken as next month; check the transcript")
        try:
            out.append(dt.date(y, mo, day))
        except ValueError:
            notes.append("no such day")
    out = sorted(set(out))
    return out, notes


def cmd_date(meeting, phrase):
    meet = dt.date.fromisoformat(meeting)
    out, notes = resolve(meet, phrase)
    print("meeting: %s (%s)" % (meet, calendar.day_name[meet.weekday()]))
    if not out:
        print("no date resolved: if it is a vague phrase ('soon', 'asap', 'shortly'), record the phrase and no date")
    for d in out:
        print("-> %s (%s)" % (d, calendar.day_name[d.weekday()]))
    for n in notes:
        print("note:", n)


SECTIONS = ["decision", "action", "open question"]


def cmd_check(minutes, transcript):
    text = Path(minutes).read_text(encoding="utf-8")
    _, lines = parse(transcript)
    times = {l[0] for l in lines}
    problems = []
    low = text.lower()
    for s in SECTIONS:
        if not re.search(r"^#+ .*%s" % s, low, re.M):
            problems.append("missing a section heading containing '%s'" % s)
    for m in re.finditer(r"(?<![\d:])(\d{1,2}:\d{2}:\d{2})(?![\d:])", text):
        if norm_ts(m.group(1)) not in times:
            near = [t for t in times if abs(sum(int(a) * b for a, b in zip(t.split(":"), (3600, 60, 1))) - sum(int(a) * b for a, b in zip(norm_ts(m.group(1)).split(":"), (3600, 60, 1)))) <= 2]
            if not near:
                problems.append("timestamp %s is not a turn start in the transcript" % m.group(1))
    for m in re.finditer(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+(\d{4}-\d{2}-\d{2})", text):
        d = dt.date.fromisoformat(m.group(2))
        if calendar.day_abbr[d.weekday()] != m.group(1):
            problems.append("%s is a %s, not %s" % (m.group(2), calendar.day_name[d.weekday()], m.group(1)))
    for m in re.finditer(r"(\d{4}-\d{2}-\d{2})[,\s]*\(?(Mon|Tue|Wed|Thu|Fri|Sat|Sun)", text):
        d = dt.date.fromisoformat(m.group(1))
        if calendar.day_abbr[d.weekday()] != m.group(2):
            problems.append("%s is a %s, not %s" % (m.group(1), calendar.day_name[d.weekday()], m.group(2)))
    for m in re.finditer(r"\bTBD\b|\bTODO\b|<[a-z][^>]{0,40}>|\{[A-Za-z][^}]{0,60}\}|\?\?\?|lorem", text, re.I):
        problems.append("placeholder text: %r" % m.group(0))
    for row in re.finditer(r"^\|(.+)\|\s*$", text, re.M):
        cells = [c.strip() for c in row.group(1).split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
            continue
        if any(c == "" for c in cells):
            problems.append("table row with an empty cell: |%s|" % row.group(1)[:80])
    if "\u2014" in text:
        problems.append("em dash found: use a plain hyphen")
    print("OK: no structural problems found" if not problems else "\n".join("PROBLEM: " + p for p in problems))
    return 1 if problems else 0


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    c = a[0]
    if c == "normalize":
        cmd_normalize(a[1])
    elif c == "roster":
        cmd_roster(a[1])
    elif c == "grep":
        cmd_grep(a[1], a[2:])
    elif c == "context":
        n = int(a[a.index("-n") + 1]) if "-n" in a else 6
        cmd_context(a[1], a[2], n)
    elif c == "cues":
        cmd_cues(a[1])
    elif c == "sweep":
        cmd_sweep(a[1])
    elif c == "date":
        cmd_date(a[1], " ".join(a[2:]))
    elif c == "check":
        return cmd_check(a[1], a[2])
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
