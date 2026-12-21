#!/usr/bin/env python3
"""Scan a merged-PR list for release-note signals, and check ledger coverage.

Usage:
  scan_prs.py <pr-list-file>                     signals report (markdown)
  scan_prs.py <pr-list-file> --json              signals as JSON
  scan_prs.py <pr-list-file> --ledger <file>     list PRs missing from your ledger

Accepts: `gh pr list --json ...` output (a JSON array of objects with number/title/
body/labels), CSV with a header containing number and title columns, or free text /
markdown where each PR starts on a line containing `#<number>` near its start.

This is a pattern matcher. It points at PRs worth a careful read; it decides nothing.
"""

import argparse
import csv
import io
import json
import re
import sys

SIGNALS = {
    "revert": r"\brevert(s|ed|ing)?\b|\broll(ing|ed)? ?back\b|\bback(ing|ed)? out\b|\bthis reverts commit\b",
    "reland": r"\bre-?land(s|ed|ing)?\b|\brevert \"revert\b|\bre-?appl(y|ies|ied)\b",
    "flag_or_rollout": r"feature[ -]?flag|\bflag(ged)?\b|\btoggle\b|dark[ -]launch|\brollout\b|rolling out|\b\d{1,2} ?%|\bexperiment|\ba/b\b|holdout|\bbeta\b|\bdefault(s)? (to )?(off|false|disabled)\b|\bopt[- ]in\b",
    "breaking": r"breaking|\bBREAKING\b|^\w+(\(.+\))?!:|\bremov(e|ed|es|ing)\b|\brenam(e|ed|es|ing)\b|deprecat|\bdefault(s)?\b|\bmin(imum)?\b|\bdrop(ped|s)?\b|drop(ped|s)? support|no longer|\bmigrat(e|ion)|\brequired?\b|\bstricter\b|\binstead of\b|\bchanged? (the )?(response|format|behaviou?r|status)",
    "security": r"securit|\bcve-|\bxss\b|csrf|injection|vulnerab|sanitiz|\bescap(e|ing)\b|embargo|disclos|\bssrf\b|open redirect|\bauth(n|z|entication|orization)? bypass",
    "data_collection": r"telemetry|analytics|tracking|\bcollect(s|ed|ion)?\b|\bpii\b|\bprivacy\b|\bgdpr\b|\bsegment\b|\bmixpanel\b",
    "partial_or_followup": r"part \d|\b\d of \d\b|follow[- ]?up|\bwip\b|scaffold|backend only|not (yet )?(exposed|enabled|wired)|in a later|next release|\bstub\b|groundwork|preparat",
    "in_release_regression": r"regression (from|in|introduced)|introduced (in|by) #\d+|caused by #\d+|broken (by|in) #\d+|\bfrom #\d+|follow[- ]?up (to|for|on) #\d+|never released|caught in (qa|rc|testing)|found during .{0,20}(rc|testing|qa)",
    "already_released_or_other_branch": r"hotfix|cherry[- ]?pick|backport|already (shipped|released)|shipped in \d|\[\d+\.x\]|maintenance branch",
    "do_not_ship": r"do not (include|ship|announce)|don't (include|ship|announce)|not for release notes|skip[- ]changelog|no[- ]changelog|backport only|internal only",
}

INTERNAL_HINT = re.compile(
    r"^(ci|chore|test|tests|refactor|build|style|docs?|internal|deps?|dependencies|dev-?deps?|infra|tooling|lint)\b|dependabot|renovate|\bci\b|github actions|\bunit tests?\b|\blint",
    re.I,
)

PR_LINE = re.compile(r"^\s*(?:[-*>|]\s*|#{1,6}\s*|\d+[.)]\s*)?(?:\*\*)?(?:PR\s*)?#(\d+)\b", re.I)
PR_REF = re.compile(r"#(\d+)")
REVERT_TITLE = re.compile(r'^\s*revert\s*[:"\']+\s*(.+?)["\']*\s*$', re.I)


def parse_json(text):
    data = json.loads(text)
    if isinstance(data, dict):
        data = data.get("pullRequests") or data.get("items") or data.get("prs") or [data]
    prs = []
    for item in data:
        if not isinstance(item, dict) or "number" not in item:
            continue
        labels = item.get("labels") or []
        labels = [l.get("name", "") if isinstance(l, dict) else str(l) for l in labels]
        prs.append({
            "number": int(item["number"]),
            "title": str(item.get("title", "")),
            "body": str(item.get("body") or item.get("description") or ""),
            "labels": labels,
            "raw": json.dumps(item),
            "base": str(item.get("baseRefName") or ""),
        })
    return prs


def parse_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    fields = {f.lower().strip(): f for f in (reader.fieldnames or [])}
    num_key = next((fields[k] for k in fields if k in ("number", "pr", "pr number", "id", "#")), None)
    title_key = next((fields[k] for k in fields if k in ("title", "pr title", "name", "summary")), None)
    if not num_key or not title_key:
        return []
    prs = []
    for row in reader:
        digits = re.sub(r"\D", "", row.get(num_key) or "")
        if not digits:
            continue
        rest = " | ".join(f"{k}: {v}" for k, v in row.items() if k not in (num_key, title_key) and v)
        label_key = next((fields[k] for k in fields if "label" in k or k == "tags"), None)
        labels = re.split(r"[;,]\s*", row.get(label_key) or "") if label_key else []
        prs.append({
            "number": int(digits),
            "title": row.get(title_key) or "",
            "body": rest,
            "labels": [l for l in labels if l],
            "raw": json.dumps(row),
        })
    return prs


def parse_text(text):
    blocks = []
    current = None
    for line in text.splitlines():
        m = PR_LINE.match(line)
        if m:
            current = {"number": int(m.group(1)), "lines": [line]}
            blocks.append(current)
        elif current is not None:
            current["lines"].append(line)
    prs = []
    for b in blocks:
        first = b["lines"][0]
        title = re.sub(r"^.*?#\d+\W*", "", first).strip(" *-:|")
        body = "\n".join(b["lines"][1:])
        labels = re.findall(r"(?im)^\s*[-*]?\s*\**labels?\**\s*:\s*(.+)$", body)
        label_list = [l.strip(" `[]") for chunk in labels for l in re.split(r"[;,]", chunk) if l.strip()]
        prs.append({"number": b["number"], "title": title, "body": body, "labels": label_list,
                    "raw": "\n".join(b["lines"])})
    return prs


def parse(text):
    stripped = text.lstrip()
    if stripped.startswith(("[", "{")):
        try:
            return parse_json(stripped)
        except (json.JSONDecodeError, ValueError, TypeError):
            pass
    first_line = stripped.splitlines()[0] if stripped else ""
    if "," in first_line and re.search(r"\b(number|pr|title)\b", first_line, re.I):
        prs = parse_csv(stripped)
        if prs:
            return prs
    return parse_text(text)


def dedupe(prs):
    seen = {}
    for pr in prs:
        if pr["number"] in seen:
            seen[pr["number"]]["raw"] += "\n" + pr["raw"]
        else:
            seen[pr["number"]] = pr
    return list(seen.values())


def revert_target(pr, by_number, by_title):
    text = pr["title"] + "\n" + pr["body"]
    if not re.search(SIGNALS["revert"], pr["title"], re.I) and not re.search(r"\breverts? #\d+|this reverts", text, re.I):
        return None
    m = re.search(r"\breverts?\s+(?:pr\s*)?#(\d+)", text, re.I)
    if m and int(m.group(1)) != pr["number"]:
        return int(m.group(1))
    tm = REVERT_TITLE.match(pr["title"])
    if tm:
        inner = tm.group(1).strip().strip('"\'')
        inner = re.sub(r"\s*\(#\d+\)\s*$", "", inner).lower()
        if inner in by_title:
            return by_title[inner]
        ref = PR_REF.search(tm.group(1))
        if ref:
            return int(ref.group(1))
    refs = [int(r) for r in PR_REF.findall(pr["title"]) if int(r) != pr["number"]]
    return refs[0] if refs else None


def analyse(prs):
    by_number = {p["number"]: p for p in prs}
    by_title = {}
    for p in prs:
        clean = re.sub(r"\s*\(#\d+\)\s*$", "", p["title"]).strip().strip('"\'').lower()
        by_title.setdefault(clean, p["number"])
    bases = [p.get("base") for p in prs if p.get("base")]
    main_base = max(set(bases), key=bases.count) if bases else None
    results = []
    for p in prs:
        text = f"{p['title']}\n{p['body']}\n{' '.join(p['labels'])}"
        hits = {name: sorted({m.group(0).strip() for m in re.finditer(rx, text, re.I | re.M)})
                for name, rx in SIGNALS.items()}
        hits = {k: v for k, v in hits.items() if v}
        internal = bool(INTERNAL_HINT.search(p["title"])) or any(INTERNAL_HINT.search(l) for l in p["labels"])
        refs = sorted({int(r) for r in PR_REF.findall(text)} - {p["number"]})
        if p.get("base") and p["base"] != main_base:
            hits["already_released_or_other_branch"] = [f"merged into '{p['base']}', not '{main_base}'"] + hits.get("already_released_or_other_branch", [])
        results.append({
            "number": p["number"], "title": p["title"], "labels": p["labels"],
            "signals": hits, "internal_hint": internal,
            "refs_in_list": [r for r in refs if r in by_number],
            "refs_outside_list": [r for r in refs if r not in by_number],
            "reverts": revert_target(p, by_number, by_title),
        })
    reverted_by = {}
    for r in results:
        if r["reverts"] is not None:
            reverted_by.setdefault(r["reverts"], []).append(r["number"])
    for r in results:
        r["reverted_by"] = reverted_by.get(r["number"], [])
    for r in results:
        r["chain"] = revert_chain(r["number"], reverted_by, by_number)
    return results


def revert_chain(start, reverted_by, by_number):
    chain = [start]
    seen = {start}
    while True:
        nxt = [n for n in reverted_by.get(chain[-1], []) if n not in seen]
        if not nxt:
            return chain
        chain.append(nxt[0])
        seen.add(nxt[0])


def report_md(results):
    out = [f"# PR signal scan - {len(results)} PRs found", "",
           "Pattern hits only. Read every PR; absence of a signal proves nothing.", ""]
    roots = [r for r in results if r["reverts"] is None and r["reverted_by"]]
    out.append("## Revert chains")
    if not roots:
        out.append("- none detected (still check titles/descriptions for 'roll back', 'undo')")
    for r in roots:
        chain = r["chain"]
        net = "NET: not shipped (odd number of reverts)" if (len(chain) - 1) % 2 else "NET: shipped (re-landed)"
        out.append(f"- {' -> '.join('#' + str(n) for n in chain)}  {net}")
    dangling = [r for r in results if r["reverts"] is not None and r["reverts"] not in {x['number'] for x in results}]
    for r in dangling:
        out.append(f"- #{r['number']} reverts #{r['reverts']}, which is NOT in this list - probably undoes something customers already have")
    out.append("")
    out.append("## Per-PR signals")
    for r in sorted(results, key=lambda x: x["number"]):
        tags = []
        if r["internal_hint"]:
            tags.append("internal-looking")
        tags += [f"{k}: {', '.join(v[:4])}" for k, v in r["signals"].items()]
        if r["refs_in_list"]:
            tags.append("refs in list: " + ", ".join(f"#{n}" for n in r["refs_in_list"]))
        if r["reverted_by"]:
            tags.append("reverted by: " + ", ".join(f"#{n}" for n in r["reverted_by"]))
        labels = f" [{', '.join(r['labels'])}]" if r["labels"] else ""
        out.append(f"- #{r['number']} {r['title']}{labels}")
        for t in tags:
            out.append(f"    - {t}")
    return "\n".join(out)


def coverage(results, ledger_text):
    in_ledger = {int(n) for n in re.findall(r"#?\b(\d{1,7})\b", ledger_text)}
    missing = [r for r in results if r["number"] not in in_ledger]
    if not missing:
        return f"Coverage OK: all {len(results)} PRs appear in the ledger."
    lines = [f"MISSING from ledger: {len(missing)} of {len(results)} PRs"]
    lines += [f"- #{r['number']} {r['title']}" for r in missing]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pr_file")
    ap.add_argument("--ledger")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    with open(args.pr_file, encoding="utf-8") as fh:
        text = fh.read()
    prs = dedupe(parse(text))
    if not prs:
        print("No PRs found. Expected JSON with 'number', CSV with number/title columns, "
              "or lines containing '#<number>' at the start of each PR.", file=sys.stderr)
        return 2
    results = analyse(prs)
    if args.ledger:
        with open(args.ledger, encoding="utf-8") as fh:
            msg = coverage(results, fh.read())
        print(msg)
        return 0 if msg.startswith("Coverage OK") else 1
    print(json.dumps(results, indent=2) if args.json else report_md(results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
