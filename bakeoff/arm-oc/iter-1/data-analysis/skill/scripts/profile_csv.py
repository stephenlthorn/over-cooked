#!/usr/bin/env python3
"""Profile a CSV export for the traps that cause wrong conclusions.

Stdlib only. Usage:
    python3 profile_csv.py data.csv [--json out.json]

Prints a report of FLAGS (things to look at before any aggregate) and
FACTS (shape, ranges, distributions). Flags are leads, not verdicts:
open the example rows for each one and decide.
"""
import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime

MISSING_TOKENS = {"", "n/a", "#n/a", "null", "none", "nan", "-", "--", "?", "unknown", "nil", "missing"}
SENTINELS = {-1.0, 99.0, 999.0, 9999.0, 99999.0, 999999.0, -999.0, -9999.0, 65535.0, 2147483647.0}
TEST_RE = re.compile(r"(?<![a-z])(test|testing|qa|demo|internal|dummy|sample|fake|sandbox|do not use|dnu|staging)(?![a-z])", re.I)
TEST_EMAIL_RE = re.compile(r"@(example\.(com|org|net)|test\.|mailinator\.|.*\.test$|.*\.invalid$|.*\.local$)", re.I)
UNIT_RATIOS = {60: "sec/min or min/hour", 100: "cents/dollars or percent/fraction", 1000: "milli/base, K, or g/kg", 1024: "KB/MB/GB",
               3600: "seconds/hours", 24: "hours/days", 1440: "minutes/days", 12: "months/years", 7: "days/weeks"}
DATE_PATTERNS = [
    (re.compile(r"^\d{4}-\d{2}-\d{2}$"), "%Y-%m-%d", "ISO date"),
    (re.compile(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2})?(\.\d+)?$"), None, "ISO datetime, no zone"),
    (re.compile(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:?\d{2})$"), None, "ISO datetime WITH zone"),
    (re.compile(r"^\d{1,2}/\d{1,2}/\d{4}$"), None, "slash date d/m or m/d"),
    (re.compile(r"^\d{1,2}/\d{1,2}/\d{2}$"), None, "slash date 2-digit year"),
    (re.compile(r"^\d{1,2}/\d{1,2}/\d{4}[ T]\d{1,2}:\d{2}"), None, "slash datetime"),
    (re.compile(r"^\d{1,2}-[A-Za-z]{3}-\d{2,4}$"), None, "dd-Mon-yy"),
    (re.compile(r"^[A-Za-z]{3,9} \d{1,2},? \d{4}$"), None, "Month d, yyyy"),
    (re.compile(r"^\d{1,2}\.\d{1,2}\.\d{4}$"), None, "dotted date d.m.y"),
    (re.compile(r"^\d{10}(\d{3})?$"), None, "epoch seconds/millis?"),
]


def norm_missing(v):
    return v is None or v.strip().lower() in MISSING_TOKENS


def parse_num(v):
    """Return (float or None, was_formatted)."""
    if v is None:
        return None, False
    s = v.strip()
    if not s:
        return None, False
    raw = s
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()")
    s2 = re.sub(r"^[A-Z]{3}\s*|\s*[A-Z]{3}$", "", s)
    s2 = s2.replace("$", "").replace("€", "").replace("£", "").replace(",", "").replace("%", "").replace(" ", "")
    try:
        f = float(s2)
    except ValueError:
        return None, False
    if math.isnan(f) or math.isinf(f):
        return None, False
    return (-f if neg else f), (s2 != raw)


def date_kind(v):
    s = v.strip()
    for rx, _, name in DATE_PATTERNS:
        if rx.match(s):
            return name
    return None


def parse_date(v):
    s = v.strip()
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M",
                "%m/%d/%Y", "%m/%d/%Y %H:%M", "%d-%b-%Y", "%d-%b-%y", "%b %d, %Y", "%B %d, %Y"):
        try:
            return datetime.strptime(s[:19] if "T" in s or s[:4].isdigit() else s, fmt)
        except ValueError:
            continue
    m = re.match(r"^(\d{4}-\d{2}-\d{2})[ T](\d{2}:\d{2}(:\d{2})?)", s)
    if m:
        try:
            return datetime.strptime(m.group(1), "%Y-%m-%d")
        except ValueError:
            return None
    return None


def q(sorted_vals, p):
    if not sorted_vals:
        return None
    k = (len(sorted_vals) - 1) * p
    f, c = math.floor(k), math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] + (sorted_vals[c] - sorted_vals[f]) * (k - f)


def fmt(x):
    if x is None:
        return "-"
    if abs(x) >= 1000:
        return f"{x:,.0f}"
    return f"{x:.4g}"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    json_out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None

    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        sample = fh.read(65536)
        fh.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel
        reader = csv.reader(fh, dialect)
        header = next(reader)
        raw_rows = list(reader)

    flags = []
    facts = {"file": path, "columns": header}

    def flag(kind, msg, rows=None):
        ex = sorted(rows)[:8] if rows else []
        flags.append({"kind": kind, "msg": msg, "example_lines": ex})

    # Structural problems
    width = len(header)
    bad_width = [i + 2 for i, r in enumerate(raw_rows) if len(r) != width]
    if bad_width:
        flag("structure", f"{len(bad_width)} rows have a field count different from the header ({width}).", bad_width)
    blank = [i + 2 for i, r in enumerate(raw_rows) if all(not c.strip() for c in r)]
    if blank:
        flag("structure", f"{len(blank)} blank rows.", blank)
    hdr_rep = [i + 2 for i, r in enumerate(raw_rows) if [c.strip().lower() for c in r] == [h.strip().lower() for h in header]]
    if hdr_rep:
        flag("structure", f"{len(hdr_rep)} rows repeat the header (stacked exports).", hdr_rep)
    total_rows = [i + 2 for i, r in enumerate(raw_rows) if any(re.fullmatch(r"(grand\s*)?(sub)?total(s)?:?", c.strip(), re.I) for c in r)]
    if total_rows:
        flag("structure", f"{len(total_rows)} rows look like total/subtotal rows mixed in with records. Exclude before summing.", total_rows)

    rows = [r + [""] * (width - len(r)) if len(r) < width else r[:width] for r in raw_rows]
    n = len(rows)
    facts["rows"] = n
    lines = list(range(2, n + 2))  # file line numbers (header = line 1)

    # Exact duplicates
    seen = defaultdict(list)
    for ln, r in zip(lines, rows):
        seen[tuple(r)].append(ln)
    exact = {k: v for k, v in seen.items() if len(v) > 1}
    extra_exact = sum(len(v) - 1 for v in exact.values())
    if extra_exact:
        groups = list(exact.values())
        flag("duplicates", f"{extra_exact} extra copies of exact duplicate rows ({len(groups)} groups). Likely double export. "
             f"Check whether the record has its own unique ID; if it does and the ID repeats, it is a duplicate.",
             [ln for g in groups[:4] for ln in g])

    # Normalized duplicates (whitespace / case differences only)
    seen_n = defaultdict(list)
    for ln, r in zip(lines, rows):
        seen_n[tuple(re.sub(r"\s+", " ", c.strip().lower()) for c in r)].append(ln)
    extra_norm = sum(len(v) - 1 for v in seen_n.values() if len(v) > 1) - extra_exact
    if extra_norm > 0:
        groups = [v for v in seen_n.values() if len(v) > 1 and tuple(rows[v[0] - 2]) not in exact]
        flag("duplicates", f"{extra_norm} more duplicates once case/whitespace is normalized (not byte-identical, so a plain dedupe misses them).",
             [ln for g in groups[:4] for ln in g])

    # Column profiles
    cols = {}
    for j, name in enumerate(header):
        vals = [r[j] for r in rows]
        nonmiss = [v for v in vals if not norm_missing(v)]
        miss_tokens = Counter(v.strip() for v in vals if norm_missing(v))
        nums, formatted = [], 0
        for v in nonmiss:
            f, was_fmt = parse_num(v)
            if f is not None:
                nums.append(f)
                formatted += was_fmt
        dkinds = Counter(k for k in (date_kind(v) for v in nonmiss) if k)
        distinct = Counter(v.strip() for v in nonmiss)
        info = {"missing": len(vals) - len(nonmiss), "missing_tokens": dict(miss_tokens), "distinct": len(distinct)}
        num_share = len(nums) / len(nonmiss) if nonmiss else 0
        date_share = sum(dkinds.values()) / len(nonmiss) if nonmiss else 0
        if date_share >= 0.6:
            info["type"] = "date"
        elif num_share >= 0.8 and not re.search(r"(^|_)(id|zip|postal|phone|code)$", name, re.I):
            info["type"] = "numeric"
        elif num_share >= 0.8:
            info["type"] = "numeric-looking code"
        else:
            info["type"] = "text"
        info["top_values"] = distinct.most_common(6)
        cols[name] = {"info": info, "vals": vals, "nums": nums, "dkinds": dkinds, "distinct": distinct, "formatted": formatted}

        if info["missing"] and len(miss_tokens) > 1:
            flag("missing", f"'{name}': missing coded several ways {dict(miss_tokens)}. Treat all as missing, not as zero or text.")
        if info["type"] == "numeric" and num_share < 1 and len(nonmiss) - len(nums) > 0:
            bad = [ln for ln, v in zip(lines, vals) if not norm_missing(v) and parse_num(v)[0] is None]
            toks = Counter(vals[ln - 2].strip() for ln in bad).most_common(5)
            flag("missing", f"'{name}': {len(bad)} non-numeric values in a numeric column {toks}. They will break or skew sums.", bad)
        if info["type"] == "numeric" and formatted:
            flag("format", f"'{name}': {formatted} numbers stored with formatting ($ , % or currency code). Strip before math; check the codes are one currency.")

    # Unique-key analysis
    key_cols = [h for h in header if re.search(r"(^|_|\s)(id|key|number|no|num|ref)$", h.strip(), re.I) or h.strip().lower() in ("id", "uuid")]
    for name in key_cols:
        c = cols[name]
        vals = [v.strip() for v in c["vals"]]
        if c["info"]["distinct"] < 0.5 * n:
            continue  # a foreign key (customer_id etc.); repeats are expected
        cnt = Counter(v for v in vals if v)
        reps = {k: v for k, v in cnt.items() if v > 1}
        if reps:
            rep_lines = [ln for ln, v in zip(lines, vals) if v in reps]
            # which other columns differ within repeated keys
            diffcols = Counter()
            for k in reps:
                rs = [rows[ln - 2] for ln, v in zip(lines, vals) if v == k]
                for j, h in enumerate(header):
                    if len({r[j].strip() for r in rs}) > 1:
                        diffcols[h] += 1
            flag("duplicates", f"'{name}' looks like a unique record ID but {len(reps)} values repeat ({sum(reps.values()) - len(reps)} extra rows). "
                 f"Columns that differ inside repeats: {dict(diffcols.most_common(6)) or 'none (exact copies)'}. Decide: duplicate, amendment, or legitimately multi-row (e.g. line items).",
                 rep_lines)
        normed = Counter(re.sub(r"[\s\-_]", "", v).upper() for v in vals if v)
        near = sum(v - 1 for v in normed.values() if v > 1) - sum(v - 1 for v in cnt.values() if v > 1)
        if near > 0:
            near_keys = {k for k, v in normed.items() if v > 1}
            near_lines = [ln for ln, v in zip(lines, vals) if re.sub(r"[\s\-_]", "", v).upper() in near_keys and cnt[v] == 1]
            flag("duplicates", f"'{name}': {near} IDs collide only after removing case/space/dash differences (near-duplicates).", near_lines)

    # Rows identical except for the ID column(s): look-alike warning
    if key_cols:
        idx = [j for j, h in enumerate(header) if h not in key_cols]
        sig = defaultdict(list)
        for ln, r in zip(lines, rows):
            sig[tuple(r[j].strip().lower() for j in idx)].append(ln)
        same_but_id = [v for v in sig.values() if len(v) > 1]
        same_but_id = [g for g in same_but_id if tuple(rows[g[0] - 2]) not in exact]
        if same_but_id:
            flag("look-alike", f"{sum(len(g) - 1 for g in same_but_id)} rows are identical to another row except for their ID ({len(same_but_id)} groups). "
                 f"Could be real repeat purchases/tickets OR a re-keyed double entry. Do not remove without a reason; check timestamps and the source.",
                 [ln for g in same_but_id[:4] for ln in g])

    # Test / internal markers
    hits = defaultdict(list)
    for ln, r in zip(lines, rows):
        for j, v in enumerate(r):
            if v and (TEST_RE.search(v) or TEST_EMAIL_RE.search(v.strip())):
                hits[header[j]].append(ln)
    for name, hl in hits.items():
        examples = Counter(rows[ln - 2][header.index(name)].strip() for ln in hl).most_common(4)
        flag("test-data", f"'{name}': {len(hl)} rows contain test/demo/internal markers, e.g. {examples}. Check and exclude real test records; "
             f"a word like 'sample' inside a real product name is not a test record.", hl)
    for name in header:
        if re.search(r"email|domain", name, re.I):
            doms = Counter(v.strip().lower().split("@")[-1] for v in cols[name]["vals"] if v.strip())
            facts.setdefault("email_domains", {})[name] = doms.most_common(8)
            flag("test-data", f"'{name}': top domains {doms.most_common(6)}. Look for the company's own domain (employees/internal accounts) and for test domains.")

    # Category variants
    for name in header:
        c = cols[name]
        if c["info"]["type"] != "text" or not (2 <= c["info"]["distinct"] <= 60):
            continue
        groups = defaultdict(list)
        for v in c["distinct"]:
            groups[re.sub(r"[^a-z0-9]", "", v.lower())].append(v)
        variants = [g for g in groups.values() if len(g) > 1]
        abbrev = []
        keys = list(groups)
        for k in keys:
            for k2 in keys:
                if k != k2 and 2 <= len(k) <= 4 and len(k2) > len(k) and (k2.startswith(k) or "".join(w[0] for w in re.split(r"[^a-z0-9]+", " ".join(groups[k2]).lower()) if w).startswith(k)):
                    abbrev.append((groups[k][0], groups[k2][0]))
        def initials(v):
            words = [w for w in re.split(r"[^A-Za-z0-9]+", v) if w]
            return "".join(w[0].lower() for w in words) if len(words) >= 2 else None
        sigs = defaultdict(set)
        for v in c["distinct"]:
            if initials(v):
                sigs[initials(v)].add(v)
        for sig, vs in sigs.items():
            for v in c["distinct"]:
                if re.sub(r"[^a-z0-9]", "", v.lower()) == sig:
                    vs.add(v)
            has_abbrev = any(re.sub(r"[^a-z0-9]", "", x.lower()) == sig or re.search(r"(^|[^A-Za-z])[A-Za-z]\.?(\s|$)", x) for x in vs)
            if has_abbrev and not any("." in x and " " not in x for x in vs) and len({re.sub(r"[^a-z0-9]", "", x.lower()) for x in vs}) > 1:
                abbrev.append(tuple(sorted(vs)))
        if "NA" in c["distinct"] or "na" in c["distinct"]:
            flag("labels", f"'{name}': literal 'NA' appears {c['distinct'].get('NA', 0) + c['distinct'].get('na', 0)} times. It may mean North America (a real value) or 'not available' (missing). Decide from context; do not let a parser silently turn it into missing.")
        if variants or abbrev:
            flag("labels", f"'{name}': label variants that may be the same category: {variants[:6]}"
                 + (f"; possible abbreviations: {abbrev[:6]}" if abbrev else "")
                 + ". Merge only when they truly mean the same thing (a distinct territory or tier is not a variant).")

    # Status / record-type columns
    for name in header:
        c = cols[name]
        if re.search(r"status|stage|state|type|outcome|result|kind|disposition", name, re.I) and c["info"]["distinct"] <= 15:
            flag("record-types", f"'{name}' levels {c['distinct'].most_common(10)}. Decide which levels belong in the metric (e.g. won vs lost, failed vs paid, resolved only).")

    # Unit columns
    unit_cols = [h for h in header if re.search(r"unit|currency|uom|measure|ccy", h, re.I) and cols[h]["info"]["type"] == "text" and cols[h]["info"]["distinct"] <= 20]
    for uc in unit_cols:
        levels = cols[uc]["distinct"]
        if len(levels) > 1:
            flag("units", f"'{uc}' has several units {levels.most_common(8)}. Convert every value to one unit before aggregating.")

    # Numeric distributions, sentinels, magnitude clusters
    facts["numeric"] = {}
    for name in header:
        c = cols[name]
        if c["info"]["type"] != "numeric":
            continue
        nums = sorted(c["nums"])
        if len(nums) < 5:
            continue
        mean = statistics.fmean(nums)
        med = q(nums, 0.5)
        p25, p75 = q(nums, 0.25), q(nums, 0.75)
        iqr = p75 - p25
        total = sum(nums)
        top = sorted(nums, reverse=True)[: max(1, len(nums) // 100)]
        d = {"n": len(nums), "min": nums[0], "p25": p25, "median": med, "mean": mean, "p75": p75, "p95": q(nums, 0.95), "max": nums[-1],
             "zeros": sum(1 for x in nums if x == 0), "negatives": sum(1 for x in nums if x < 0)}
        facts["numeric"][name] = d
        if med and med > 0 and mean / med > 1.3:
            flag("skew", f"'{name}': mean {fmt(mean)} vs median {fmt(med)} (ratio {mean / med:.2f}). The mean is pulled by a tail; report the median or the distribution, and check the top values.")
        if total > 0 and sum(top) / total > 0.2 and len(nums) >= 50:
            flag("skew", f"'{name}': top 1% of rows ({len(top)}) hold {100 * sum(top) / total:.0f}% of the total. One or two records may drive any mean or sum.")
        far = [ln for ln, v in zip(lines, c["vals"]) if parse_num(v)[0] is not None and iqr > 0 and (parse_num(v)[0] > p75 + 3 * iqr or parse_num(v)[0] < p25 - 3 * iqr)]
        if far:
            flag("outliers", f"'{name}': {len(far)} values beyond 3 IQR of the quartiles. Open them: real, error, or a different unit?", far)
        vc = Counter(nums)
        for s in SENTINELS:
            if vc.get(s, 0) >= 2:
                flag("sentinel", f"'{name}': value {fmt(s)} appears {vc[s]} times. Placeholder for missing? Exclude from math if so.",
                     [ln for ln, v in zip(lines, c["vals"]) if parse_num(v)[0] == s])
        if d["zeros"] and d["zeros"] / len(nums) > 0.05 and not re.search(r"discount|count|qty|quantity|refund|flag|is_|has_|activated|converted|churn", name, re.I):
            flag("sentinel", f"'{name}': {d['zeros']} zeros ({100 * d['zeros'] / len(nums):.0f}%). Real zeros or missing coded as 0? Check against other columns.")
        pos = [x for x in nums if x > 0 and not (x in SENTINELS and vc.get(x, 0) >= 2)]
        if len(pos) >= 20:
            logs = sorted(math.log10(x) for x in pos)
            gaps = [(logs[i + 1] - logs[i], i) for i in range(len(logs) - 1)]
            g, i = max(gaps)
            lo, hi = i + 1, len(logs) - i - 1
            if g >= 0.9 and min(lo, hi) >= max(3, 0.02 * len(logs)):
                flag("units", f"'{name}': values split into two magnitude clusters with a {10 ** g:.0f}x gap ({lo} low, {hi} high). Possible mixed units (cents vs dollars, minutes vs hours, KB vs MB).")
        # per-category medians (unit mix hidden in a segment)
        for cat in header:
            cc = cols[cat]
            if cat == name or cc["info"]["type"] != "text" or not (2 <= cc["info"]["distinct"] <= 25):
                continue
            by = defaultdict(list)
            for v, cv in zip(c["vals"], cc["vals"]):
                f = parse_num(v)[0]
                if f is not None and f > 0 and not (f in SENTINELS and vc.get(f, 0) >= 2):
                    by[cv.strip()].append(f)
            meds = {k: statistics.median(v) for k, v in by.items() if len(v) >= 5}
            if len(meds) < 2:
                continue
            lo_k, hi_k = min(meds, key=meds.get), max(meds, key=meds.get)
            ratio = meds[hi_k] / meds[lo_k] if meds[lo_k] else 0
            near = [lbl for r, lbl in UNIT_RATIOS.items() if 0.75 * r <= ratio <= 1.33 * r and r >= 12]
            if ratio >= 20:
                flag("units", f"'{name}' by '{cat}': median {fmt(meds[hi_k])} for '{hi_k}' vs {fmt(meds[lo_k])} for '{lo_k}' (x{ratio:.0f})"
                     + (f", close to a unit factor ({', '.join(near)})" if near else "") + ". Check whether that group is stored in another unit.")

    # Dates
    facts["dates"] = {}
    for name in header:
        c = cols[name]
        if c["info"]["type"] != "date":
            continue
        kinds = c["dkinds"]
        if len(kinds) > 1:
            msg = f"'{name}': mixed date formats {dict(kinds)}."
            for cat in header:
                cc = cols[cat]
                if cc["info"]["type"] == "text" and 2 <= cc["info"]["distinct"] <= 15:
                    by = defaultdict(Counter)
                    for v, cv in zip(c["vals"], cc["vals"]):
                        k = date_kind(v) if v.strip() else None
                        if k:
                            by[k][cv.strip()] += 1
                    minority = min(by, key=lambda k: sum(by[k].values()))
                    if len(by[minority]) == 1:
                        msg += f" All '{minority}' rows have {cat}='{list(by[minority])[0]}' (that source exports differently)."
                        break
            flag("dates", msg + " Parse each format explicitly; slash dates are ambiguous (m/d vs d/m).")
        slash = [v.strip() for v in c["vals"] if re.match(r"^\d{1,2}/\d{1,2}/\d{2,4}", v.strip())]
        if slash:
            first = [int(v.split("/")[0]) for v in slash]
            second = [int(v.split("/")[1]) for v in slash]
            amb = sum(1 for a, b in zip(first, second) if a <= 12 and b <= 12)
            order = "m/d" if max(second) > 12 and max(first) <= 12 else ("d/m" if max(first) > 12 else "undetermined")
            flag("dates", f"'{name}': {len(slash)} slash dates, {amb} ambiguous; evidence suggests {order} order (values over 12 show which part is the day).")
        if kinds.get("ISO datetime WITH zone") and len(kinds) > 1:
            flag("dates", f"'{name}': some timestamps carry a time zone and some do not. Normalize before bucketing by day/month.")
        parsed = [p for p in (parse_date(v) for v in c["vals"] if v.strip()) if p]
        if not parsed:
            continue
        lo, hi = min(parsed), max(parsed)
        months = Counter(p.strftime("%Y-%m") for p in parsed)
        facts["dates"][name] = {"min": lo.strftime("%Y-%m-%d"), "max": hi.strftime("%Y-%m-%d"), "per_month": dict(sorted(months.items()))}
        if lo.year < 1990 or hi.year > datetime.now().year + 1:
            flag("dates", f"'{name}': dates from {lo.date()} to {hi.date()}. Epoch/placeholder dates (1900, 1970) or future dates present?")
        last_m = hi.strftime("%Y-%m")
        days_in = {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}[hi.month]
        if hi.day < days_in - 2:
            flag("coverage", f"'{name}': last month {last_m} only runs to day {hi.day} of {days_in} ({months[last_m]} rows). Partial period: do not compare its total to full months.")
        if lo.day > 3:
            flag("coverage", f"'{name}': first month {lo.strftime('%Y-%m')} starts on day {lo.day}. Partial period at the start.")
        mc = list(months.values())
        if len(mc) >= 3:
            medc = statistics.median(mc)
            thin = [m for m, k in months.items() if k < 0.5 * medc]
            if thin:
                flag("coverage", f"'{name}': months with under half the typical row count: {thin}. Missing data, partial period, or a real drop?")

    # Paired date columns (lag/selection): e.g. created vs resolved
    date_cols = [h for h in header if cols[h]["info"]["type"] == "date"]
    for name in date_cols:
        miss = cols[name]["info"]["missing"]
        if 0 < miss < n and re.search(r"resolv|clos|refund|cancel|end|complet|activat|churn|paid", name, re.I):
            flag("coverage", f"'{name}': {miss} rows blank. Events that have not happened yet: recent rows have had less time, so rates in recent periods are immature.")
    if any(re.search(r"resolv|clos|complet", h, re.I) for h in date_cols) and all(cols[h]["info"]["missing"] == 0 for h in date_cols if re.search(r"resolv|clos|complet", h, re.I)):
        flag("coverage", "Every row has a resolved/closed date: the export may contain only finished records (open ones missing). That biases recent periods toward fast cases.")

    facts["column_profiles"] = {h: cols[h]["info"] for h in header}

    # Report
    print(f"FILE {path}: {n} data rows, {width} columns")
    print("COLUMNS: " + ", ".join(f"{h} [{cols[h]['info']['type']}, {cols[h]['info']['distinct']} distinct, {cols[h]['info']['missing']} missing]" for h in header))
    print(f"\nFLAGS ({len(flags)}) - open the example lines for each before deciding")
    order = ["structure", "duplicates", "look-alike", "test-data", "units", "format", "missing", "sentinel", "labels", "record-types", "dates", "coverage", "skew", "outliers"]
    for k in order:
        for f in flags:
            if f["kind"] == k:
                ex = f" lines {f['example_lines']}" if f["example_lines"] else ""
                print(f"- [{k}] {f['msg']}{ex}")
    print("\nNUMERIC")
    for name, d in facts["numeric"].items():
        print(f"- {name}: n={d['n']} min={fmt(d['min'])} p25={fmt(d['p25'])} median={fmt(d['median'])} mean={fmt(d['mean'])} p75={fmt(d['p75'])} p95={fmt(d['p95'])} max={fmt(d['max'])} zeros={d['zeros']}")
    print("\nDATES")
    for name, d in facts["dates"].items():
        print(f"- {name}: {d['min']} to {d['max']}; rows per month {d['per_month']}")
    print("\nTOP VALUES (text columns)")
    for h in header:
        if cols[h]["info"]["type"] == "text" and cols[h]["info"]["distinct"] <= 30:
            print(f"- {h}: {cols[h]['distinct'].most_common(12)}")
    facts["flags"] = flags
    if json_out:
        with open(json_out, "w") as fh:
            json.dump(facts, fh, indent=1, default=str)


if __name__ == "__main__":
    main()
