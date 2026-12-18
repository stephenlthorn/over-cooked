#!/usr/bin/env python3
"""Check a drafted review against the bar before it is handed over.

Usage: python3 check_review.py REVIEW.md DIFF.patch

Exit 0 when every check passes, 1 otherwise. Prints one line per problem.
It checks form only (locations exist, budget, labels, verdict, no nits).
Whether a finding is true is still your job.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annotate_diff import parse  # noqa: E402

WORD_BUDGET = 450
MAX_NON_BLOCKING = 2
MAX_VERIFY = 3
VERDICTS = ("Request changes", "Approve", "Comment")
HEADING = re.compile(r"^####\s+(\d+)\.\s+(.+?)\s+-\s+`([^`:]+):L?(-?\d+)(?:-L?(\d+))?`\s*$")
NIT_WORDS = re.compile(r"\b(nit|naming|rename (the|this) variable|docstring|line length|long line|pep ?8|typo|formatting|style)\b", re.IGNORECASE)
PREAMBLE = re.compile(r"^(here is|here's|below is|i have reviewed|as requested|sure[,!])", re.IGNORECASE)


def diff_lines(diff_path):
    _, rows = parse(Path(diff_path).read_text(encoding="utf-8"))
    seen = {}
    for path, no, tag, _ in rows:
        if tag == "@@" or no is None:
            continue
        seen.setdefault(path, set()).add(no)
    return seen


def prose_words(text):
    no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    no_details = re.sub(r"<details>.*?</details>", "", no_code, flags=re.DOTALL)
    return len(re.findall(r"\b\w[\w'-]*\b", no_details))


def section_of(lines, idx):
    for j in range(idx, -1, -1):
        if lines[j].startswith("### "):
            return lines[j][4:].strip().lower()
    return ""


def check(review_text, diff_path):
    problems = []
    lines = review_text.splitlines()
    first = next((l for l in lines if l.strip()), "")
    if "\u2014" in review_text:
        problems.append("contains an em dash; use a plain hyphen")
    if PREAMBLE.search(first.strip()):
        problems.append("starts with chat preamble; the first line must be the verdict")
    m = re.match(r"^\*\*Verdict:\s*(.+?)\*\*", first.strip())
    if not m or not any(m.group(1).startswith(v) for v in VERDICTS):
        problems.append(f"first line must be '**Verdict: <{' | '.join(VERDICTS)}>** - <merge safety and top problem>'")
    seen = diff_lines(diff_path)
    blocking, non_blocking = 0, 0
    for i, line in enumerate(lines):
        if not line.startswith("####"):
            continue
        h = HEADING.match(line)
        if not h:
            problems.append(f"finding heading not in form '#### N. Title - `path:L12-18`': {line.strip()}")
            continue
        path, start = h.group(3), int(h.group(4))
        end = int(h.group(5)) if h.group(5) else start
        if path not in seen:
            problems.append(f"finding {h.group(1)}: file {path} is not in the diff")
        else:
            want = range(min(start, end), max(start, end) + 1)
            if not any(n in seen[path] or -n in seen[path] for n in want):
                problems.append(f"finding {h.group(1)}: {path}:{start}-{end} matches no line shown in the diff")
        sec = section_of(lines, i)
        if sec.startswith("blocking"):
            blocking += 1
            body = "\n".join(lines[i + 1:i + 30]).split("\n####")[0]
            for label in ("What happens:", "Fix:", "Test:"):
                if label not in body:
                    problems.append(f"blocking finding {h.group(1)} lacks '**{label}**'")
        elif sec.startswith("non-blocking"):
            non_blocking += 1
        else:
            problems.append(f"finding {h.group(1)} is outside a '### Blocking' or '### Non-blocking' section")
        if NIT_WORDS.search(h.group(2)):
            problems.append(f"finding {h.group(1)} looks like a style nit; drop it")
    if non_blocking > MAX_NON_BLOCKING:
        problems.append(f"{non_blocking} non-blocking findings; keep at most {MAX_NON_BLOCKING}, the ones with real failure paths")
    verify = 0
    in_verify = False
    for line in lines:
        if line.startswith("### "):
            in_verify = line.lower().startswith("### verify")
        elif in_verify and line.lstrip().startswith("- "):
            verify += 1
    if verify > MAX_VERIFY:
        problems.append(f"{verify} verify questions; keep at most {MAX_VERIFY}")
    for line in lines:
        if re.match(r"^\s*[-*]\s*(\*\*)?nit", line, re.IGNORECASE):
            problems.append(f"nit line present: {line.strip()[:80]}")
    words = prose_words(review_text)
    if words > WORD_BUDGET:
        problems.append(f"{words} words outside code blocks and <details>; budget is {WORD_BUDGET}")
    if m and m.group(1).startswith("Approve") and blocking:
        problems.append("verdict Approve with blocking findings")
    if m and m.group(1).startswith("Request changes") and not blocking:
        problems.append("verdict Request changes with no blocking finding")
    if "<!--" in review_text:
        problems.append("template comment still present; delete it")
    if re.search(r"<[A-Z][^>]*>|<(one|short|title|the|concrete|specific|question|what)\b", review_text):
        problems.append("template placeholder text still present")
    if "<details>" not in review_text:
        problems.append("missing the '<details><summary>Checked and clean</summary>' coverage block")
    return problems, blocking, non_blocking, words


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    problems, b, nb, words = check(Path(argv[1]).read_text(encoding="utf-8"), argv[2])
    print(f"blocking={b} non_blocking={nb} words={words}")
    for p in problems:
        print(f"FAIL: {p}")
    print("PASS" if not problems else f"{len(problems)} problem(s)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
