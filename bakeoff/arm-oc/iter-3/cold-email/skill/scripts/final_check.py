#!/usr/bin/env python3
"""End-of-run gate: every step must have left its file, and the countable
parts of the order must hold.

Usage: python3 final_check.py <run-dir>

Expects in <run-dir>:
  01-facts.md     fact sheet with F-, O-, S-, P-, U- sections
  02-angles.md    reason for writing + angle map
  03-draft.md     first draft in check_emails.py format
  04-check.txt    output of check_emails.py on the final emails
  05-audit.md     the independent auditor's report, ending "VERDICT: SHIP" or "VERDICT: FIX"
  06-final.md     final emails in check_emails.py format
  07-claims.md    one line per assertion in the emails: "- <assertion> -> <line id>"
  08-deliverable.md  exactly what goes to the user
Prints PASS/FAIL lines; exits 1 on any FAIL.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_emails  # noqa: E402

FILES = ["01-facts.md", "02-angles.md", "03-draft.md", "04-check.txt",
         "05-audit.md", "06-final.md", "07-claims.md", "08-deliverable.md"]


def read(d, f):
    p = os.path.join(d, f)
    if not os.path.isfile(p):
        return None
    return open(p, encoding="utf-8").read()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    d = sys.argv[1]
    res = []
    texts = {}
    for f in FILES:
        t = read(d, f)
        texts[f] = t
        if t is None or len(t.strip()) < 20:
            res.append(("FAIL", f"{f} missing or empty: the step that writes it was skipped"))
        else:
            res.append(("PASS", f"{f} present"))

    facts = texts["01-facts.md"] or ""
    for tag in ("F", "O", "P", "U"):
        if not re.search(rf"^\s*[-*]?\s*{tag}\d*\b|^#+.*\b{tag}-lines", facts, re.M):
            res.append(("FAIL", f"01-facts.md has no {tag}-lines (write 'none' under the heading if there are none)"))

    angles = texts["02-angles.md"] or ""
    if angles and not re.search(r"follow-up 1", angles, re.I):
        res.append(("FAIL", "02-angles.md has no angle for follow-up 1"))
    if angles and not re.search(r"follow-up 2", angles, re.I):
        res.append(("FAIL", "02-angles.md has no angle for follow-up 2"))

    audit = texts["05-audit.md"] or ""
    if audit and not re.search(r"VERDICT:\s*(SHIP|FIX)", audit):
        res.append(("FAIL", "05-audit.md has no 'VERDICT: SHIP|FIX' line: was the audit actually run?"))

    claims = texts["07-claims.md"] or ""
    lines = [l for l in claims.splitlines() if "->" in l]
    if claims and len(lines) < 3:
        res.append(("FAIL", "07-claims.md maps fewer than 3 assertions"))
    unmapped = [l.strip() for l in lines if re.search(r"->\s*(none|\?|unsupported|$)", l, re.I)]
    if unmapped:
        res.append(("FAIL", f"unsupported assertions still in emails: {unmapped[:3]}"))

    final_path = os.path.join(d, "06-final.md")
    if os.path.isfile(final_path):
        for level, msg in check_emails.check(final_path):
            if level == "FAIL":
                res.append(("FAIL", f"06-final.md: {msg}"))

    deliv = texts["08-deliverable.md"] or ""
    if deliv:
        if not re.search(r"notes before you send", deliv, re.I):
            res.append(("FAIL", "deliverable lacks 'Notes before you send'"))
        for h in ("Email 1", "Follow-up 1", "Follow-up 2"):
            if not re.search(re.escape(h), deliv, re.I):
                res.append(("FAIL", f"deliverable lacks '{h}'"))
        if not re.search(r"audit", deliv, re.I):
            res.append(("FAIL", "deliverable notes do not say what the audit changed"))
        final = texts["06-final.md"] or ""
        for para in [p.strip() for p in re.split(r"\n\s*\n", final) if p.strip()]:
            if para.lower().startswith(("## ", "subject:")):
                continue
            if para not in deliv:
                res.append(("FAIL", f"deliverable emails differ from 06-final.md near: '{para[:50]}'"))
                break

    for level, msg in res:
        print(f"{level}: {msg}")
    fails = sum(1 for l, _ in res if l == "FAIL")
    print(f"SUMMARY: {fails} FAIL")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
