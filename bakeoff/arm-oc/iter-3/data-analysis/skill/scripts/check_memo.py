#!/usr/bin/env python3
"""Final check for a findings-memo run. Fails unless every step left its evidence.

Usage: python3 check_memo.py OUT_DIR          (full end-of-run check)
       python3 check_memo.py OUT_DIR --draft  (before the audit: skips audit.md)

OUT_DIR must contain:
  question.md   step 1: the pinned question
  profile.txt   step 2: profiler output
  hunts.md      step 2: one line per hunt-list item (A1..F3) marked present / absent / n.a.
  facts.txt     step 4: everything the analysis script printed
  memo.md       step 5: the memo
  audit.md      step 7: the auditor's answers to questions 1-5, then a line starting
                "Changes made:" written by you after fixing (write "Changes made: none" if none)

Memo checks:
  - Every number in the memo appears in facts.txt (rounding and percent/fraction allowed).
  - Page one (everything above the "Appendix" heading) has a title, an answer with a
    figure in its opening, "What the data shows" and "What this can't tell us", and is
    at most PAGE_ONE_MAX words: about one printed page, what a manager reads between
    meetings.
  - Page one uses plain words: no statistics jargon (it may live in the appendix).
  - Every can't-tell bullet says what would settle it.
  - The appendix has "What I cleaned" and "What I checked".
  - No em dashes, no placeholders like <...> or TODO, no process notes about the audit.
Exit 0 when clean, 1 otherwise.
"""
import os
import re
import sys

PAGE_ONE_MAX = 550
HUNT_IDS = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8",
            "C1", "C2", "C3", "C4", "D1", "D2", "D3", "D4", "D5", "D6", "E1", "E2", "E3", "F1", "F2", "F3"]
JARGON = [r"\bconfidence interval", r"\bCI\b", r"\bp\s*[=<]", r"\bp-value", r"\bWilson\b", r"\bNewcombe\b",
          r"\bbootstrap", r"\bIQR\b", r"\bSimpson", r"\bstandard deviation", r"statistically significant",
          r"\bp90\b", r"\bp75\b", r"\bp25\b", r"\bheteroge", r"\bcensor", r"\bconfound"]
NUM_RE = re.compile(r"(?<![\w.])[-+]?\$?\d[\d,]*(?:\.\d+)?%?")
DATE_RE = re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b")
SETTLE_RE = re.compile(r"would settle|to settle|would tell us|would answer|settled by|would resolve", re.I)


def nums_in(text):
    text = DATE_RE.sub(" ", text)
    out = []
    for m in NUM_RE.finditer(text):
        raw = m.group(0)
        s = raw.replace("$", "").replace(",", "").replace("+", "")
        pct = s.endswith("%")
        s = s.rstrip("%")
        try:
            v = float(s)
        except ValueError:
            continue
        dec = len(s.split(".")[1]) if "." in s else 0
        out.append((raw, v, dec, pct))
    return out


def traced(v, dec, pct, facts):
    tol = 0.5 * 10 ** (-dec) + 1e-9
    for f in facts:
        cands = [f, -f] + ([f * 100, -f * 100] if pct else [])
        for c in cands:
            if abs(c - v) <= tol:
                return True
            if dec == 0 and abs(v) >= 1000 and abs(c - v) <= max(tol, abs(v) * 0.005):
                return True
    return False


def read(path):
    try:
        return open(path, encoding="utf-8").read()
    except OSError:
        return ""


def words(text):
    text = re.sub(r"^\|[-| :]+\|\s*$", "", text, flags=re.M)
    return len(re.findall(r"[A-Za-z0-9$][\w$.,%/'-]*", text))


def main():
    out = sys.argv[1]
    draft = "--draft" in sys.argv
    problems = []

    needed = ["question.md", "profile.txt", "hunts.md", "facts.txt", "memo.md"] + ([] if draft else ["audit.md"])
    for f in needed:
        if len(read(os.path.join(out, f)).strip()) < 20:
            problems.append(f"MISSING EVIDENCE: {f} is missing or empty. The step that writes it was skipped.")

    hunts = read(os.path.join(out, "hunts.md"))
    if hunts:
        missing = [h for h in HUNT_IDS if not re.search(rf"\b{h}\b", hunts)]
        if missing:
            problems.append(f"HUNTS: hunts.md has no line for {missing}. Mark each present (with evidence), absent, or n.a.")

    audit = read(os.path.join(out, "audit.md"))
    if audit and not draft:
        if not all(re.search(rf"(^|\n)\s*(#+\s*)?(Q)?{i}[.):]", audit) for i in range(1, 6)):
            problems.append("AUDIT: audit.md does not answer all five audit questions (numbered 1-5).")
        if not re.search(r"^Changes made:", audit, re.M):
            problems.append("AUDIT: audit.md has no 'Changes made:' line (add 'Changes made: none' if nothing changed).")

    memo = read(os.path.join(out, "memo.md"))
    facts = [v for _, v, _, _ in nums_in(read(os.path.join(out, "facts.txt")))]
    if memo:
        trivial = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 24, 30, 31, 60, 90, 95, 99, 100, 365}
        untr = [raw for raw, v, dec, pct in nums_in(memo)
                if not (v in trivial and dec == 0 and not pct and "$" not in raw)
                and not (1990 <= v <= 2100 and dec == 0 and not pct)
                and not traced(v, dec, pct, facts)]
        if untr:
            problems.append(f"UNTRACED numbers (not printed by the analysis script): {sorted(set(untr))}. Print them into facts.txt, or remove them.")

        split = re.split(r"^#+\s*Appendix\b.*$", memo, maxsplit=1, flags=re.M | re.I)
        page1 = split[0]
        appendix = split[1] if len(split) > 1 else ""
        if not appendix:
            problems.append("MISSING an '## Appendix: how the numbers were checked' heading after page one.")
        n1 = words(page1)
        if n1 > PAGE_ONE_MAX:
            problems.append(f"LENGTH: page one is {n1} words; the bar is {PAGE_ONE_MAX} (about a page). Rank: keep what changes the answer or the decision, move support to the appendix. Never cut a finding that changes the answer.")
        heads1 = [h.strip().lower() for h in re.findall(r"^#+\s*(.+)$", page1, re.M)]
        if not any("data shows" in h for h in heads1):
            problems.append("MISSING 'What the data shows' on page one")
        if not any(("can't tell" in h or "can’t tell" in h or "cannot tell" in h) for h in heads1):
            problems.append("MISSING 'What this can't tell us' on page one")
        heads2 = [h.strip().lower() for h in re.findall(r"^#+\s*(.+)$", appendix, re.M)]
        for key, label in (("cleaned", "What I cleaned"), ("checked", "What I checked")):
            if appendix and not any(key in h for h in heads2):
                problems.append(f"MISSING '{label}' in the appendix")
        body = re.split(r"^#+\s*.+$", page1, flags=re.M)
        first = next((b.strip() for b in body if b.strip()), "")
        if not any(ch.isdigit() for ch in first[:600]):
            problems.append("ANSWER FIRST: the opening paragraph has no figure.")
        jar = sorted({m.group(0) for pat in JARGON for m in re.finditer(pat, page1, re.I)})
        if jar:
            problems.append(f"PLAIN WORDS: page one uses statistics jargon {jar}. Say it in plain words (e.g. 'bigger than normal variation', 'likely between X and Y'); details can go in the appendix.")
        m = re.search(r"^#+\s*[^\n]*(can.t tell|cannot tell)[^\n]*\n(.*?)(?=^#+\s|\Z)", page1, re.M | re.S | re.I)
        if m:
            bullets = re.findall(r"^\s*[-*]\s+(.+(?:\n(?!\s*[-*]\s).+)*)", m.group(2), re.M)
            if not bullets:
                problems.append("CAN'T-TELL section has no bullets")
            for b in bullets:
                if not SETTLE_RE.search(b):
                    problems.append(f"CAN'T-TELL bullet does not say what would settle it: {b[:90]!r}")
        if re.search(r"<[^>\n]{2,60}>|\bTODO\b|\bTBD\b", memo):
            problems.append("PLACEHOLDER left in the memo")
        if re.search(r"\b(the|an|independent) audit\b|\bauditor\b|\bsubagent\b", memo, re.I):
            problems.append("PROCESS NOTE: the memo mentions the audit or subagents; that belongs in your reply, not the boss's memo.")
        if "\u2014" in memo:
            problems.append("EM DASH found; use a hyphen")

    if problems:
        print("check_memo: FAIL")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    n1 = words(re.split(r"^#+\s*Appendix", memo, maxsplit=1, flags=re.M | re.I)[0])
    print(f"check_memo: PASS (evidence files present, numbers traced, page one {n1} words, plain words, limits actionable)")


if __name__ == "__main__":
    main()
