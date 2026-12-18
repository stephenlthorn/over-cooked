#!/usr/bin/env python3
"""Profile a CSV for the traps that make an analysis wrong.

Usage: python3 profile_csv.py data.csv [--max-examples 5] > profile.txt

Standard library only. Every flag is a LEAD, not a verdict: open the example
rows it names before acting. Line numbers are 1-based file lines (header = 1).
"""
import csv
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import date, datetime

MAX_EX = 5
if "--max-examples" in sys.argv:
    MAX_EX = int(sys.argv[sys.argv.index("--max-examples") + 1])

MISSING_TOKENS = {"", "na", "n/a", "null", "none", "nan", "-", "--", "?", "unknown", "nil", "#n/a", "#ref!", "#value!"}
NUM_SENTINELS = {-1.0, 0.0, 999.0, 9999.0, 99999.0, -999.0, -99.0, 99.0}
TEST_RE = re.compile(r"(\btest\b|\btesting\b|\bqa\b|\bdemo\b|\bsandbox\b|\bdummy\b|\bfake\b|\binternal\b|do not use|\bstaging\b|^test|test$|\+test|qa[-_.]|[-_.]qa\b|example\.(com|org|net)|\bbot\b)", re.I)
TOTAL_RE = re.compile(r"\b(total|subtotal|grand total|sum)\b", re.I)
EMAIL_RE = re.compile(r"^[^@\s]+@([^@\s]+\.[^@\s]+)$")
FREEMAIL = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "icloud.com", "aol.com", "proton.me", "protonmail.com", "live.com", "msn.com", "gmx.com", "mail.com"}
UNIT_FACTORS = [60, 100, 1000, 1024, 3600, 24, 7, 12, 1440, 86400]
END_WORDS = ("end", "close", "closed", "resolv", "complet", "deliver", "finish", "cancel", "churn", "ship", "paid", "last")
START_WORDS = ("start", "creat", "open", "order", "sign", "begin", "first", "placed", "submit")

DATE_FORMATS = [
    ("%Y-%m-%d", "ISO date"), ("%Y-%m-%dT%H:%M:%S", "ISO datetime"), ("%Y-%m-%d %H:%M:%S", "ISO datetime"),
    ("%Y-%m-%dT%H:%M:%SZ", "ISO datetime Z"), ("%Y-%m-%d %H:%M", "ISO datetime"), ("%Y/%m/%d", "Y/m/d"),
    ("%d-%b-%Y", "d-Mon-Y"), ("%b %d, %Y", "Mon d, Y"), ("%d %b %Y", "d Mon Y"), ("%Y%m%d", "Ymd"),
]
SLASH_RE = re.compile(r"^(\d{1,2})[/.-](\d{1,2})[/.-](\d{2,4})(?:[ T](\d{1,2}):(\d{2})(?::(\d{2}))?)?$")


def is_missing(v):
    return v.strip().lower() in MISSING_TOKENS


def parse_num(v):
    """Return (float or None, was_text_formatted)."""
    s = v.strip()
    if not s:
        return None, False
    fmt = False
    neg = False
    if s.startswith("(") and s.endswith(")"):
        s, neg, fmt = s[1:-1], True, True
    if re.search(r"[$€£¥,%]", s):
        fmt = True
        s = re.sub(r"[$€£¥,%]", "", s)
    s = s.strip()
    mult = 1.0
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*([kKmM])$", s)
    if m:
        s, mult, fmt = m.group(1), 1e3 if m.group(2) in "kK" else 1e6, True
    try:
        x = float(s) * mult
    except ValueError:
        return None, False
    if math.isnan(x) or math.isinf(x):
        return None, False
    return (-x if neg else x), fmt


def parse_date(v):
    """Return (date or None, format label, slash parts or None)."""
    s = v.strip()
    if not s:
        return None, None, None
    for fmt, label in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt).date(), label, None
        except ValueError:
            pass
    s2 = re.sub(r"([+-]\d{2}:?\d{2}|Z)$", "", s)
    if s2 != s:
        for fmt, label in DATE_FORMATS:
            try:
                return datetime.strptime(s2, fmt).date(), label + " +tz", None
            except ValueError:
                pass
    m = SLASH_RE.match(s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if y < 100:
            y += 2000
        return None, "slash a/b/Y", (a, b, y)
    return None, None, None


def pct(n, d):
    return f"{(100.0 * n / d):.1f}%" if d else "n/a"


def quantile(xs, q):
    if not xs:
        return None
    xs = sorted(xs)
    k = (len(xs) - 1) * q
    f, c = math.floor(k), math.ceil(k)
    return xs[f] if f == c else xs[f] + (xs[c] - xs[f]) * (k - f)


def fmt_num(x):
    if x is None:
        return "-"
    if abs(x) >= 1000 or x == int(x):
        return f"{x:,.2f}".rstrip("0").rstrip(".")
    return f"{x:.4g}"


def norm_text(v):
    return re.sub(r"\s+", " ", v.strip().lower())


def norm_key(v):
    return re.sub(r"[\s\-_./#]", "", v.strip().lower())


def main():
    path = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()][0]
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(65536)
        f.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel
        rows = list(csv.reader(f, dialect))
    header = [h.strip() for h in rows[0]]
    body = rows[1:]
    ncol = len(header)
    out = []
    p = out.append

    p(f"# Profile of {path}")
    p(f"rows (excluding header): {len(body)}   columns: {ncol}")
    p("columns: " + ", ".join(header))

    # ---------- structure ----------
    p("\n## Structure")
    ragged = [i + 2 for i, r in enumerate(body) if len(r) != ncol]
    blank = [i + 2 for i, r in enumerate(body) if all(not c.strip() for c in r)]
    rehdr = [i + 2 for i, r in enumerate(body) if [c.strip().lower() for c in r] == [h.lower() for h in header]]
    totals = [i + 2 for i, r in enumerate(body) if any(TOTAL_RE.search(c) for c in r)]
    if ragged:
        p(f"[FLAG structure] {len(ragged)} rows have a different column count, e.g. lines {ragged[:MAX_EX]}")
    if blank:
        p(f"[FLAG structure] {len(blank)} blank rows, e.g. lines {blank[:MAX_EX]}")
    if rehdr:
        p(f"[FLAG structure] header repeated mid-file at lines {rehdr[:MAX_EX]}")
    if totals:
        p(f"[FLAG structure] {len(totals)} rows contain total/subtotal/sum text (summary rows mixed with data?), e.g. lines {totals[:MAX_EX]}")
    if not (ragged or blank or rehdr or totals):
        p("ok: no ragged, blank, repeated-header or total rows")
    body = [r + [""] * (ncol - len(r)) if len(r) < ncol else r[:ncol] for r in body]
    cols = list(zip(*body)) if body else [[] for _ in header]

    # ---------- column typing ----------
    kinds = {}
    nums = {}
    dates = {}
    for j, h in enumerate(header):
        vals = [v for v in cols[j] if not is_missing(v)]
        if not vals:
            kinds[h] = "empty"
            continue
        parsed = [parse_num(v) for v in vals]
        numok = sum(1 for x, _ in parsed if x is not None)
        dparsed = [parse_date(v) for v in vals]
        dok = sum(1 for d, lab, sl in dparsed if d is not None or sl is not None)
        uniq = len(set(vals))
        hl = h.lower()
        if dok >= 0.8 * len(vals) and not (numok == len(vals) and dok < len(vals)):
            kinds[h] = "date"
            dates[h] = j
        elif numok >= 0.9 * len(vals) and not re.search(r"(^id$|_id$|id_|zip|postal|phone|code$)", hl):
            kinds[h] = "numeric"
            nums[h] = j
        elif re.search(r"(^id$|_id$|^id_|number$|_no$|uuid|key$|ref$)", hl) or (uniq >= 0.9 * len(vals) and uniq > 20):
            kinds[h] = "id/text"
        else:
            kinds[h] = f"category ({uniq} distinct)"
    p("\n## Column types (inferred)")
    for h in header:
        miss = sum(1 for v in cols[header.index(h)] if is_missing(v))
        p(f"- {h}: {kinds[h]}; missing/blank {miss} ({pct(miss, len(body))})")

    # ---------- duplicates ----------
    p("\n## Duplicates")
    seen = defaultdict(list)
    for i, r in enumerate(body):
        seen[tuple(r)].append(i + 2)
    exact = {k: v for k, v in seen.items() if len(v) > 1}
    nexact = sum(len(v) - 1 for v in exact.values())
    if nexact:
        ex = [v for v in exact.values()][:MAX_EX]
        p(f"[FLAG duplicates] {nexact} extra copies of exact duplicate rows ({len(exact)} distinct rows repeated); line groups e.g. {ex}")
    else:
        p("ok: no exact duplicate rows")
    nseen = defaultdict(list)
    for i, r in enumerate(body):
        nseen[tuple(norm_text(c) for c in r)].append(i + 2)
    nnorm = sum(len(v) - 1 for v in nseen.values() if len(v) > 1) - nexact
    if nnorm > 0:
        ex = [v for k, v in nseen.items() if len(v) > 1 and tuple(body[v[0] - 2]) != tuple(body[v[1] - 2])][:MAX_EX]
        p(f"[FLAG duplicates] {nnorm} more duplicates once case/whitespace is normalized in every cell; e.g. lines {ex}")
    idcols = [h for h in header if kinds[h] in ("id/text",) or re.search(r"(^id$|_id$|^id_|number$|_no$)", h.lower())]
    idcols = [h for h in idcols if kinds[h] != "date"]
    for h in idcols:
        j = header.index(h)
        vals = [v for v in cols[j] if not is_missing(v)]
        if not vals:
            continue
        rawrep = Counter(vals)
        nk = defaultdict(list)
        for i, v in enumerate(cols[j]):
            if not is_missing(v):
                nk[norm_key(v)].append(i)
        nrep_raw = sum(c - 1 for c in rawrep.values() if c > 1)
        nrep_norm = sum(len(v) - 1 for v in nk.values() if len(v) > 1)
        uniq_ratio = len(nk) / len(vals)
        if uniq_ratio < 0.5:
            p(f"- {h}: {len(nk)} distinct keys over {len(vals)} rows (a grouping key, not a row ID; repeats are expected)")
            continue
        p(f"- {h}: raw repeated values {nrep_raw}; after normalizing case/space/dashes {nrep_norm}")
        if nrep_norm > nrep_raw:
            ex = [[body[i][j] for i in v] for v in nk.values() if len(v) > 1 and len(set(body[i][j] for i in v)) > 1][:MAX_EX]
            p(f"  [FLAG duplicates] {nrep_norm - nrep_raw} IDs only collide after normalization (near-duplicates): e.g. {ex}")
        same, differ, ndiff = 0, Counter(), 0
        diff_ex = []
        for v in nk.values():
            if len(v) < 2:
                continue
            base = body[v[0]]
            for i in v[1:]:
                dcols = [header[c] for c in range(ncol) if c != j and norm_text(body[i][c]) != norm_text(base[c])]
                if not dcols:
                    same += 1
                else:
                    ndiff += 1
                    differ.update(dcols)
                    if len(diff_ex) < MAX_EX:
                        diff_ex.append((v[0] + 2, i + 2, dcols[:4]))
        if same or differ:
            p(f"  repeated IDs whose other fields are identical (after case/space normalization): {same}; repeated IDs with differing fields: {ndiff}")
            if differ:
                p(f"  [FLAG duplicates] same ID, different content (versions/updates or ID collision; decide which to keep): fields differing most {differ.most_common(5)}; e.g. (line, line, fields) {diff_ex}")
    # look-alike: identical on all non-id, non-date columns
    skip = set(header.index(h) for h in idcols) | set(dates.values())
    if skip:
        la = defaultdict(list)
        for i, r in enumerate(body):
            la[tuple(norm_text(r[c]) for c in range(ncol) if c not in skip)].append(i + 2)
        groups = [v for v in la.values() if len(v) > 1 and tuple(body[v[0] - 2]) != tuple(body[v[1] - 2])]
        if groups:
            p(f"[LEAD look-alike] {sum(len(g) - 1 for g in groups)} rows match another row on every column except IDs/dates. Often legitimate repeats (same customer, same product); a re-import only if timestamps are near-identical too. e.g. line groups {groups[:MAX_EX]}")

    # ---------- test / internal ----------
    p("\n## Test, demo or internal records")
    hits = defaultdict(list)
    for i, r in enumerate(body):
        for c, v in enumerate(r):
            if v and TEST_RE.search(v):
                hits[header[c]].append((i + 2, v.strip()[:40]))
    if hits:
        for h, lst in hits.items():
            vals = Counter(v for _, v in lst)
            p(f"[FLAG test-data] column {h}: {len(lst)} rows with test/demo/qa/internal markers; values {vals.most_common(6)}; lines e.g. {[l for l, _ in lst[:MAX_EX]]}")
    else:
        p("ok: no test/demo/qa markers found in any cell")
    for h in header:
        j = header.index(h)
        doms = Counter()
        for v in cols[j]:
            m = EMAIL_RE.match(v.strip().lower())
            if m:
                doms[m.group(1)] += 1
        if sum(doms.values()) >= 0.5 * len(body) or (doms and "mail" in h.lower()):
            corp = [(d, c) for d, c in doms.most_common(12)]
            p(f"- email domains in {h} (scan for the company's own domain or test domains; free-mail is normal): {corp}")
            nonfree = [(d, c) for d, c in doms.items() if d not in FREEMAIL]
            if nonfree and len(doms) > 1:
                top = max(nonfree, key=lambda t: t[1])
                if top[1] >= 3 and top[1] >= 2 * sorted([c for d, c in nonfree] + [0, 0])[-2]:
                    p(f"  [LEAD test-data] domain {top[0]} has {top[1]} rows, far more than any other non-free-mail domain: own staff or a test account? Check its rows.")

    # ---------- missing and sentinels ----------
    p("\n## Missing values and sentinels")
    anym = False
    for h in header:
        j = header.index(h)
        toks = Counter(v.strip() for v in cols[j] if is_missing(v) and v.strip())
        if toks:
            anym = True
            p(f"[FLAG missing] {h}: text missing-codes {dict(toks)}")
            if "NA" in toks and kinds[h].startswith("category"):
                p(f"  [LEAD labels] 'NA' in {h} may mean North America (or similar), not missing. Check the other values.")
        if h in nums:
            xs = [parse_num(v)[0] for v in cols[j] if parse_num(v)[0] is not None]
            sc = Counter(x for x in xs if x in NUM_SENTINELS)
            for val, c in sc.items():
                share = c / len(xs)
                if (val in (-1.0, 999.0, 9999.0, 99999.0, -999.0, -99.0) and c >= 2) or (val == 0.0 and share >= 0.03) or (val == 99.0 and c >= 3 and quantile(xs, 0.9) < 60):
                    anym = True
                    p(f"[FLAG sentinel] {h}: value {fmt_num(val)} appears {c} times ({pct(c, len(xs))}). A real value, or a code for missing / never happened? Check rows; a code must not enter averages.")
    if not anym:
        p("ok: no text missing-codes or common numeric sentinels")

    # ---------- numeric ----------
    p("\n## Numeric columns")
    for h, j in nums.items():
        parsed = [(i, parse_num(v)) for i, v in enumerate(cols[j]) if not is_missing(v)]
        xs = [x for _, (x, _) in parsed if x is not None]
        fmtd = sum(1 for _, (x, f) in parsed if f)
        bad = [cols[j][i] for i, (x, _) in parsed if x is None]
        if not xs:
            continue
        med = statistics.median(xs)
        mean = statistics.fmean(xs)
        q1, q3, p90, p99 = quantile(xs, .25), quantile(xs, .75), quantile(xs, .9), quantile(xs, .99)
        tot = sum(xs)
        top = sorted(xs, reverse=True)[:max(1, len(xs) // 100)]
        p(f"- {h}: n={len(xs)} min={fmt_num(min(xs))} p25={fmt_num(q1)} median={fmt_num(med)} p75={fmt_num(q3)} p90={fmt_num(p90)} max={fmt_num(max(xs))} mean={fmt_num(mean)} sum={fmt_num(tot)}")
        if fmtd:
            p(f"  [FLAG format] {fmtd} values stored as formatted text ($ , % K M or parentheses); parse explicitly")
        if bad:
            p(f"  [FLAG format] {len(bad)} non-numeric values: {Counter(bad).most_common(5)}")
        neg = sum(1 for x in xs if x < 0)
        if neg:
            p(f"  [FLAG record-types] {neg} negative values (refunds, credits, reversals, or errors?)")
        if med and mean / med > 1.3 and min(xs) >= 0:
            p(f"  [FLAG skew] mean/median = {mean / med:.2f}: the mean is pulled by large values; report median (and p90) beside any mean")
        if tot and min(xs) >= 0 and len(xs) >= 50 and sum(top) / tot > 0.1:
            p(f"  [FLAG skew] top 1% of rows ({len(top)}) hold {pct(sum(top), tot)} of the total")
        iqr = (q3 - q1) if q3 is not None else 0
        if iqr > 0:
            hi = [(i + 2, x) for i, (x, _) in [(i, pv) for i, pv in parsed] if x is not None and x > q3 + 3 * iqr]
            lo = [(i + 2, x) for i, (x, _) in [(i, pv) for i, pv in parsed] if x is not None and x < q1 - 3 * iqr]
            if hi or lo:
                p(f"  [FLAG outliers] {len(hi)} above p75+3*IQR, {len(lo)} below p25-3*IQR; e.g. (line, value) {sorted(hi, key=lambda t: -t[1])[:MAX_EX] + lo[:2]}")
        decs = Counter(len(str(v).split(".")[1]) if "." in str(v) else 0 for v in cols[j] if not is_missing(v))
        if len(decs) > 1 and decs.get(0, 0) and sum(c for k, c in decs.items() if k > 0):
            p(f"  decimal places: {dict(decs)} (a group of whole numbers among decimals can mean cents vs dollars or a different source)")

    # ---------- units ----------
    p("\n## Units and currency")
    anyu = False
    for h in header:
        if re.search(r"(unit|currency|curr\b|ccy|uom|measure)", h.lower()):
            j = header.index(h)
            vc = Counter(v.strip() for v in cols[j])
            anyu = True
            flag = "[FLAG units]" if len([k for k in vc if k]) > 1 else "ok:"
            p(f"{flag} {h} values: {vc.most_common(10)}. Convert to one unit before any aggregate; never sum across currencies.")
    for h in header:
        j = header.index(h)
        suf = Counter()
        for v in cols[j]:
            m = re.match(r"^\s*-?[\d.,]+\s*([A-Za-z%$€£]+)\s*$", v)
            if m:
                suf[m.group(1).lower()] += 1
        if len(suf) > 1:
            anyu = True
            p(f"[FLAG units] {h}: values carry different unit suffixes {dict(suf)}")
    cats = [h for h in header if kinds[h].startswith("category") and 2 <= len(set(cols[header.index(h)])) <= 15]
    for h, j in nums.items():
        for c in cats:
            cj = header.index(c)
            groups = defaultdict(list)
            for r in body:
                x = parse_num(r[j])[0]
                if x is not None and x > 0:
                    groups[r[cj].strip()].append(x)
            groups = {k: v for k, v in groups.items() if len(v) >= 5}
            if len(groups) < 2:
                continue
            meds = {k: statistics.median(v) for k, v in groups.items()}
            for k, m in meds.items():
                others = [x for kk, v in groups.items() if kk != k for x in v]
                om = statistics.median(others) if others else 0
                if not om or not m:
                    continue
                ratio = m / om
                r2 = ratio if ratio >= 1 else 1 / ratio
                near = [fct for fct in UNIT_FACTORS if fct >= 24 and abs(r2 / fct - 1) < 0.3]
                if near or r2 >= 20:
                    anyu = True
                    p(f"[FLAG units] {h} when {c}={k!r}: median {fmt_num(m)} vs {fmt_num(om)} for the rest (x{ratio:.3g}{', near unit factor ' + str(near[0]) if near else ''}; n={len(groups[k])}). Different unit (cents/dollars, sec/min) or a genuinely different segment? Look for a second signal.")
    if not anyu:
        p("ok: no unit/currency columns, mixed suffixes or magnitude clusters by category")

    # ---------- labels ----------
    p("\n## Label variants")
    anyl = False
    for h in header:
        if not kinds[h].startswith("category"):
            continue
        j = header.index(h)
        vc = Counter(cols[j])
        if len(vc) > 60:
            continue
        g = defaultdict(list)
        for v in vc:
            g[re.sub(r"[^a-z0-9]", "", v.lower())].append(v)
        merged = {k: v for k, v in g.items() if len(v) > 1}
        if merged:
            anyl = True
            p(f"[FLAG labels] {h}: variants that normalize to the same label: {[[(x, vc[x]) for x in v] for v in merged.values()]}")
        p(f"- {h} values: {vc.most_common(15)}")
    if not anyl:
        p("ok: no case/space/punctuation label variants")

    # ---------- dates ----------
    p("\n## Dates and coverage")
    parsed_dates = {}
    for h, j in dates.items():
        labs = Counter()
        firsts_gt12 = seconds_gt12 = 0
        ds = []
        unp = []
        slash_items = []
        for i, v in enumerate(cols[j]):
            if is_missing(v):
                ds.append(None)
                continue
            d, lab, sl = parse_date(v)
            labs[lab or "unparsed"] += 1
            if sl:
                slash_items.append((i, sl))
                if sl[0] > 12:
                    firsts_gt12 += 1
                if sl[1] > 12:
                    seconds_gt12 += 1
                ds.append(None)
            elif d is None:
                unp.append(v)
                ds.append(None)
            else:
                ds.append(d)
        order = None
        if slash_items:
            if firsts_gt12 and not seconds_gt12:
                order = "d/m/Y"
            elif seconds_gt12 and not firsts_gt12:
                order = "m/d/Y"
            for i, (a, b, y) in slash_items:
                mm, dd = (b, a) if order == "d/m/Y" else (a, b)
                try:
                    ds[i] = date(y, mm, dd)
                except ValueError:
                    ds[i] = None
        parsed_dates[h] = ds
        p(f"- {h}: formats {dict(labs)}")
        if len(labs) > 1:
            p(f"  [FLAG dates] mixed date formats in {h}; parse each explicitly and re-bucket")
        if slash_items:
            ev = order or ("ambiguous: no field > 12; assumed m/d/Y" if not (firsts_gt12 and seconds_gt12) else "conflicting: both orders seen")
            p(f"  [FLAG dates] {len(slash_items)} slash dates; evidence for order: first>12 in {firsts_gt12}, second>12 in {seconds_gt12} -> {ev}")
        if unp:
            p(f"  [FLAG dates] {len(unp)} unparseable: {Counter(unp).most_common(5)}")
        good = [d for d in ds if d]
        if not good:
            continue
        odd = [d for d in good if d.year in (1899, 1900, 1904, 1969, 1970) or d.year > date.today().year + 1]
        if odd:
            p(f"  [FLAG dates] {len(odd)} suspicious epoch/far-future dates, e.g. {sorted(set(odd))[:MAX_EX]}")
        mn, mx = min(good), max(good)
        p(f"  range {mn} to {mx}")
        bym = Counter((d.year, d.month) for d in good)
        p("  rows per month: " + ", ".join(f"{y}-{m:02d}:{c}" for (y, m), c in sorted(bym.items())))
        import calendar
        last_days = calendar.monthrange(mx.year, mx.month)[1]
        if mx.day < last_days:
            p(f"  [FLAG coverage] last month {mx.year}-{mx.month:02d} has data only through day {mx.day} of {last_days}: partial period; compare full periods or per-day rates")
        if mn.day > 1:
            p(f"  [LEAD coverage] first month {mn.year}-{mn.month:02d} starts on day {mn.day}: possibly partial")
    # cross-field order and immaturity
    dh = list(parsed_dates)
    for a in dh:
        for b in dh:
            if a == b:
                continue
            al, bl = a.lower(), b.lower()
            if any(w in al for w in START_WORDS) and any(w in bl for w in END_WORDS):
                pa, pb = parsed_dates[a], parsed_dates[b]
                bad = [i + 2 for i in range(len(pa)) if pa[i] and pb[i] and pb[i] < pa[i]]
                both = sum(1 for i in range(len(pa)) if pa[i] and pb[i])
                if bad:
                    p(f"[FLAG logic] {len(bad)} rows where {b} is before {a}; lines e.g. {bad[:MAX_EX]}")
                if both:
                    gaps = [(pb[i] - pa[i]).days for i in range(len(pa)) if pa[i] and pb[i] and pb[i] >= pa[i]]
                    if gaps:
                        p(f"- {a} -> {b}: n={len(gaps)} days median={statistics.median(gaps)} p90={fmt_num(quantile(gaps, .9))} max={max(gaps)}")
                blank_by_m = defaultdict(lambda: [0, 0])
                for i in range(len(pa)):
                    if pa[i]:
                        k = (pa[i].year, pa[i].month)
                        blank_by_m[k][1] += 1
                        if pb[i] is None:
                            blank_by_m[k][0] += 1
                if any(v[0] for v in blank_by_m.values()):
                    s = ", ".join(f"{y}-{m:02d}:{v[0]}/{v[1]}" for (y, m), v in sorted(blank_by_m.items()))
                    p(f"[LEAD coverage] {b} blank (outcome not yet happened?) by {a} month: {s}. If recent months have more blanks, recent outcomes are immature; if NO row is blank, the export may include only finished cases (selection).")
                elif both:
                    p(f"[LEAD coverage] every row with {a} also has {b}: does the export include only finished/closed cases? If so, recent periods are biased toward fast cases.")

    # ---------- record types ----------
    p("\n## Record types and statuses")
    anyr = False
    for h in header:
        if re.search(r"(status|type|kind|stage|state|category|outcome|result|txn|transaction|record)", h.lower()) and kinds[h].startswith("category"):
            anyr = True
            p(f"- {h}: {Counter(cols[header.index(h)]).most_common(12)}  (decide which belong in the metric)")
    if not anyr:
        p("no status/type columns found by name")

    print("\n".join(out))


if __name__ == "__main__":
    main()
