#!/usr/bin/env python3
"""Check a draft review against the diff and the output contract.

Usage: python3 check_review.py REVIEW.md DIFF [--work WORKDIR]

With --work, also checks that the working files the process requires exist:
map.md, the five pass files and audit.md (with answers to questions 1-5).

Exit 0 and print PASS when every check passes; otherwise print each FAIL and exit 1.
It checks form and evidence, not judgment: a PASS does not mean the review is right.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annotate_diff import parse  # noqa: E402

LOC = re.compile(r"`?([\w./-]+\.(?:py|sql|ini|toml|cfg|yaml|yml|json|md|txt|env|sh)):(-?\d+)(?:-(\d+))?`?")
VERDICT = re.compile(r"^\*\*Verdict:\s*(Request changes|Approve|Comment)\*\*", re.M)
PLACEHOLDER = re.compile(r"(<[A-Za-z _-]+>|\bTODO\b|\bTBD\b|\bXXX\b|\[insert|lorem ipsum)", re.I)
META = re.compile(r"(hunt list|hunt-list|this skill|the skill|annotate_diff|check_review|as an AI|language model|subagent|pass [A-Z]\b|scenario pass|the bar\b|rubric)", re.I)


REQUIRED_WORK = (
    "map.md",
    "pass-races.md",
    "pass-auth.md",
    "pass-migrations.md",
    "pass-async.md",
    "pass-contracts.md",
    "audit.md",
)


def valid_locations(diff_text):
    locs, files = set(), set()
    for f in parse(diff_text):
        for path in (f.new, f.old):
            if path:
                files.add(path)
        for loc, sign, _, _ in f.lines:
            if loc:
                locs.add(loc)
    return locs, files


def sections(text):
    parts = re.split(r"^### +", text, flags=re.M)
    return {p.split("\n", 1)[0].strip().lower(): p for p in parts[1:]}


def findings(section_text):
    return [b for b in re.split(r"^#### +", section_text, flags=re.M)[1:]]


def main():
    args = sys.argv[1:]
    work = None
    if "--work" in args:
        i = args.index("--work")
        work = Path(args[i + 1]) if i + 1 < len(args) else None
        args = args[:i] + args[i + 2:]
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    review = Path(args[0]).read_text(encoding="utf-8")
    locs, files = valid_locations(Path(args[1]).read_text(encoding="utf-8", errors="replace"))
    fails = []

    if work is not None:
        for name in REQUIRED_WORK:
            f = work / name
            if not f.exists() or len(f.read_text(encoding="utf-8", errors="replace").strip()) < 200:
                fails.append(f"Working file {f} is missing or nearly empty: run that step, do not skip it.")
        audit = work / "audit.md"
        if audit.exists():
            text = audit.read_text(encoding="utf-8", errors="replace")
            for q in range(1, 6):
                if not re.search(rf"^\s*#*\s*\**Q?{q}[.):]", text, re.M):
                    fails.append(f"audit.md has no answer to question {q}.")

    if not VERDICT.search(review):
        fails.append("No verdict line. First line must be **Verdict: Request changes|Approve|Comment** - <one sentence>.")

    secs = sections(review)
    checked = next((v for k, v in secs.items() if k.startswith("what i checked")), None)
    if checked is None:
        fails.append("Missing '### What I checked' section.")
    else:
        for word in ("races", "auth", "migrations"):
            if not re.search(rf"^\s*[-*]\s*\**{word}", checked, re.I | re.M):
                fails.append(f"'What I checked' has no line for {word}.")

    for name, need_test in (("blocking", True), ("should fix", False)):
        sec = next((v for k, v in secs.items() if k.startswith(name)), None)
        if sec is None:
            continue
        for i, block in enumerate(findings(sec), 1):
            title = block.split("\n", 1)[0].strip()[:70]
            if not LOC.search(block):
                fails.append(f"{name} #{i} '{title}': no file:line location.")
            if "**Fix:**" not in block:
                fails.append(f"{name} #{i} '{title}': no **Fix:**.")
            if need_test and "**Test:**" not in block:
                fails.append(f"{name} #{i} '{title}': no **Test:**.")

    for m in LOC.finditer(review):
        path, start = m.group(1), m.group(2)
        cand = [f for f in files if f == path or f.endswith("/" + path)]
        if not cand:
            fails.append(f"Location {m.group(0)} names a file that is not in the diff.")
            continue
        if not any(f"{c}:{start}" in locs for c in cand):
            fails.append(f"Location {m.group(0)} is not a line shown in the diff (use the annotated path:N).")

    prose = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", review, flags=re.S))
    for pat, label in ((PLACEHOLDER, "placeholder"), (META, "process/meta text")):
        for m in pat.finditer(prose):
            fails.append(f"Contains {label}: '{m.group(0)}'.")

    if fails:
        print("FAIL")
        for f in dict.fromkeys(fails):
            print(f"- {f}")
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
