#!/usr/bin/env python3
"""Index a raw caption transcript: speakers, self-identifications, and every mention of a term with timestamps.

Usage:
  python3 transcript_index.py speakers  transcript.txt
      Speaker labels with line counts, first/last timestamp, and lines where someone names themselves
      or is addressed by name. Use it to build the roster and spot generic ("Speaker 3") or variant labels.
  python3 transcript_index.py grep      transcript.txt "<regex>" ["<regex>" ...] [--context N]
      Every line matching any regex (case-insensitive), in time order, with N lines of context.
      Use it to build a topic's timeline from first mention to LAST mention before stating its final state.
  python3 transcript_index.py tail      transcript.txt [N]
      The last N lines (default 60): recaps and late corrections live here.

Handles "[00:12:03] Name: text", "00:12:03 Name: text", "Name 00:12:03" on its own line followed by text,
and WebVTT cue timings. Lines without a timestamp inherit the previous one.
"""
import re
import sys
from collections import OrderedDict

TS = r"(\d{1,2}:\d{2}(?::\d{2})?)(?:[.,]\d+)?"
PATTERNS = [
    re.compile(r"^\s*\[" + TS + r"\]\s*([^:\[\]]{1,40}?):\s*(.*)$"),
    re.compile(r"^\s*" + TS + r"\s+([^:]{1,40}?):\s*(.*)$"),
    re.compile(r"^\s*\[?" + TS + r"\]?\s*-\s*([^:]{1,40}?):\s*(.*)$"),
]
SPEAKER_THEN_TS = re.compile(r"^\s*([A-Za-z][\w .'-]{0,39}?)\s+\(?" + TS + r"\)?\s*$")
VTT_CUE = re.compile(r"^\s*" + TS + r"\s*-->\s*" + TS)
BARE_TS = re.compile(r"^\s*\[" + TS + r"\]\s*(.*)$")


def parse(path):
    rows = []
    ts, spk = "", ""
    pending_speaker = None
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, raw in enumerate(f, start=1):
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            m = None
            for p in PATTERNS:
                m = p.match(line)
                if m:
                    break
            if m:
                ts, spk, text = m.group(1), m.group(2).strip(), m.group(3)
                rows.append((n, ts, spk, text))
                continue
            m2 = SPEAKER_THEN_TS.match(line)
            if m2:
                spk, ts = m2.group(1).strip(), m2.group(2)
                continue
            m3 = VTT_CUE.match(line)
            if m3:
                ts = m3.group(1)
                continue
            m4 = BARE_TS.match(line)
            if m4:
                ts = m4.group(1)
                rows.append((n, ts, spk or "?", m4.group(2)))
                continue
            vtt_voice = re.match(r"^\s*<v\s+([^>]+)>(.*)$", line)
            if vtt_voice:
                spk = vtt_voice.group(1).strip()
                rows.append((n, ts, spk, re.sub(r"</v>", "", vtt_voice.group(2))))
                continue
            rows.append((n, ts, spk or "?", line.strip()))
    return rows


def cmd_speakers(rows):
    stats = OrderedDict()
    for n, ts, spk, text in rows:
        s = stats.setdefault(spk, {"count": 0, "first": ts, "last": ts})
        s["count"] += 1
        s["last"] = ts
    print("Speaker labels (label: lines, first, last). Similar labels may be one person; generic labels need identifying:")
    for spk, s in sorted(stats.items(), key=lambda kv: -kv[1]["count"]):
        print(f"  {spk}: {s['count']} lines, {s['first']} - {s['last']}")
    print()
    print("Self-identification and naming cues (check these when a label is generic or looks wrong):")
    cue = re.compile(r"\b(this is \w+|it's \w+ here|\w+ here\b|i'm \w+ (from|with|on)|thanks,? \w+|thank you,? \w+|over to \w+|\w+,? (can|could|would) you|(can|could|would) you,? \w+)", re.I)
    for n, ts, spk, text in rows:
        if cue.search(text) or re.match(r"^(speaker|unknown|participant|guest)\b", spk, re.I):
            print(f"  [{ts}] {spk}: {text[:160]}")


def cmd_grep(rows, terms, context):
    regs = [re.compile(t, re.I) for t in terms]
    hits = [i for i, r in enumerate(rows) if any(rg.search(r[3]) for rg in regs)]
    shown = set()
    for i in hits:
        lo, hi = max(0, i - context), min(len(rows), i + context + 1)
        if lo > 0 and (lo - 1) not in shown and shown:
            print("  ...")
        for j in range(lo, hi):
            if j in shown:
                continue
            shown.add(j)
            n, ts, spk, text = rows[j]
            mark = ">>" if j == i or j in hits else "  "
            print(f"{mark} [{ts}] {spk}: {text}")
    if not hits:
        print("No matches. Try a garbled or partial spelling (captions mangle names and product terms).")
    else:
        print(f"\n{len(hits)} matching line(s); last match at [{rows[hits[-1]][1]}]. State the final position from the LAST relevant match, not the first.")


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd, path = argv[1], argv[2]
    rows = parse(path)
    if cmd == "speakers":
        cmd_speakers(rows)
    elif cmd == "grep":
        context = 0
        terms = []
        args = argv[3:]
        k = 0
        while k < len(args):
            if args[k] == "--context":
                context = int(args[k + 1])
                k += 2
                continue
            terms.append(args[k])
            k += 1
        cmd_grep(rows, terms, context)
    elif cmd == "tail":
        n = int(argv[3]) if len(argv) > 3 else 60
        for _, ts, spk, text in rows[-n:]:
            print(f"[{ts}] {spk}: {text}")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
