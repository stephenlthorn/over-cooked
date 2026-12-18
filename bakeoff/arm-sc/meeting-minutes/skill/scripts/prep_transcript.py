#!/usr/bin/env python3
"""Normalize a raw meeting transcript into numbered, citable lines.

Accepts WebVTT (.vtt, incl. Teams <v Name> tags), SubRip (.srt), and plain text
exports such as "[00:04:17] Name: text", "00:04:17 Name: text", "Name: text",
or Otter-style "Name  0:04" header lines followed by text.

Output (stdout or --out): one utterance per line,
    L0001 [00:03:12] Name: text
Consecutive cues from the same speaker are merged into one line when they are
close together (default gap <= 4s, max 60 words), so the minutes can cite a
line number and timestamp. Use --no-merge to keep every caption cue separate,
which is better when you suspect crosstalk or a mislabeled cue.

A speaker summary (lines, words, first/last timestamp per label) is written to
stderr, or to the top of the file with --summary-in-output.

Usage:
    python3 prep_transcript.py INPUT [--out OUT] [--no-merge] [--max-words N]
"""
import argparse
import html
import re
import sys
from collections import OrderedDict

TS = r"(\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?"
CUE_TIME = re.compile(rf"^\s*({TS})\s*-->\s*({TS})")
VOICE = re.compile(r"<v(?:\.[^ >]+)?\s+([^>]+)>", re.I)
TAG = re.compile(r"</?[^>]+>")
LABEL = re.compile(r"^\s*([A-Z][\w.'\- ]{0,40}?|[Ss]peaker\s*\d+|SPEAKER_\d+)\s*:\s+(.*)$")
PLAIN_TS_LINE = re.compile(rf"^\s*\[?({TS})\]?\s*[-|]?\s*(.*)$")
OTTER_HEADER = re.compile(rf"^\s*(.{{1,40}}?)\s{{2,}}({TS})\s*$")
NAME_PAREN_TS = re.compile(rf"^\s*([^():\[\]]{{1,40}}?)\s*[\(\[]({TS})[\)\]]\s*:?\s*(.*)$")
NAME_TS_COLON = re.compile(rf"^\s*([A-Za-z][^():\[\]]{{0,39}}?)\s+({TS})\s*:\s*(.*)$")


def to_seconds(ts):
    if ts is None:
        return None
    ts = ts.replace(",", ".")
    parts = ts.split(":")
    try:
        nums = [float(p) for p in parts]
    except ValueError:
        return None
    total = 0.0
    for n in nums:
        total = total * 60 + n
    return total


def fmt(sec):
    if sec is None:
        return "--:--:--"
    sec = int(sec)
    return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}:{sec % 60:02d}"


def split_label(text):
    m = LABEL.match(text)
    if m and len(m.group(1).split()) <= 4:
        return m.group(1).strip(), m.group(2).strip()
    return None, text.strip()


def parse_cues(lines):
    """VTT/SRT: blocks with a timing line."""
    cues = []
    i = 0
    n = len(lines)
    while i < n:
        m = CUE_TIME.match(lines[i])
        if not m:
            i += 1
            continue
        start, end = to_seconds(m.group(1)), to_seconds(m.group(3))
        i += 1
        body = []
        while i < n and lines[i].strip() and not CUE_TIME.match(lines[i]):
            body.append(lines[i].strip())
            i += 1
        if body and body[-1].isdigit():
            body = body[:-1]
        raw = " ".join(body)
        speaker = None
        vm = VOICE.search(raw)
        if vm:
            speaker = vm.group(1).strip()
        text = html.unescape(TAG.sub("", raw)).strip()
        if speaker is None:
            speaker, text = split_label(text)
        if text:
            cues.append({"start": start, "end": end, "speaker": speaker, "text": text})
    return cues


def parse_plain(lines):
    cues = []
    pending_speaker, pending_ts = None, None
    for line in lines:
        if not line.strip():
            continue
        om = OTTER_HEADER.match(line)
        if om and not LABEL.match(line):
            pending_speaker, pending_ts = om.group(1).strip(), to_seconds(om.group(2))
            continue
        nm = NAME_PAREN_TS.match(line) or NAME_TS_COLON.match(line)
        if nm and nm.group(4).strip():
            pending_speaker = None
            cues.append({"start": to_seconds(nm.group(2)), "end": to_seconds(nm.group(2)),
                         "speaker": nm.group(1).strip(), "text": nm.group(4).strip()})
            continue
        ts = None
        rest = line.rstrip("\n")
        pm = PLAIN_TS_LINE.match(rest)
        if pm and pm.group(1):
            ts, rest = to_seconds(pm.group(1)), pm.group(3)
        speaker, text = split_label(rest)
        if speaker is None and pending_speaker:
            speaker = pending_speaker
            ts = ts if ts is not None else pending_ts
        elif speaker is not None:
            pending_speaker = None
        if ts is None and pending_ts is not None and speaker == pending_speaker:
            ts = pending_ts
        if text:
            cues.append({"start": ts, "end": ts, "speaker": speaker, "text": text})
    return cues


def merge(cues, max_words, max_gap):
    out = []
    for c in cues:
        if out:
            prev = out[-1]
            gap_ok = (
                prev["end"] is None
                or c["start"] is None
                or (c["start"] - prev["end"]) <= max_gap
            )
            if (
                c["speaker"] == prev["speaker"]
                and gap_ok
                and len(prev["text"].split()) + len(c["text"].split()) <= max_words
            ):
                prev["text"] = f'{prev["text"]} {c["text"]}'
                prev["end"] = c["end"] if c["end"] is not None else prev["end"]
                continue
        out.append(dict(c))
    return out


def summary(cues):
    stats = OrderedDict()
    for c in cues:
        key = c["speaker"] or "(no label)"
        s = stats.setdefault(key, {"lines": 0, "words": 0, "first": c["start"], "last": c["start"]})
        s["lines"] += 1
        s["words"] += len(c["text"].split())
        if c["start"] is not None:
            s["last"] = c["start"]
    rows = ["# Speaker labels as captioned (labels can be wrong; verify from content)"]
    for k, s in stats.items():
        rows.append(f"#   {k}: {s['lines']} lines, {s['words']} words, first {fmt(s['first'])}, last {fmt(s['last'])}")
    total_words = sum(s["words"] for s in stats.values())
    last = max((c["start"] for c in cues if c["start"] is not None), default=None)
    rows.append(f"# Total: {len(cues)} lines, {total_words} words, ends ~{fmt(last)}")
    return "\n".join(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--out")
    ap.add_argument("--no-merge", action="store_true")
    ap.add_argument("--max-words", type=int, default=60)
    ap.add_argument("--max-gap", type=float, default=4.0)
    ap.add_argument("--summary-in-output", action="store_true")
    args = ap.parse_args()

    with open(args.input, encoding="utf-8-sig", errors="replace") as f:
        lines = f.read().splitlines()

    cues = parse_cues(lines) if any(CUE_TIME.match(l) for l in lines[:200]) else parse_plain(lines)
    if not cues:
        sys.exit("No utterances found; read the file directly instead.")
    if not args.no_merge:
        cues = merge(cues, args.max_words, args.max_gap)

    body = "\n".join(
        f"L{i:04d} [{fmt(c['start'])}] {c['speaker'] or '?'}: {c['text']}" for i, c in enumerate(cues, 1)
    )
    head = summary(cues)
    text = (head + "\n" + body + "\n") if args.summary_in_output else (body + "\n")
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    print(head, file=sys.stderr)


if __name__ == "__main__":
    main()
