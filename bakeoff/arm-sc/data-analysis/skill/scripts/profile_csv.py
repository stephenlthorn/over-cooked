#!/usr/bin/env python3
"""Data-quality profile of a CSV, stdlib only.

Usage: python3 profile_csv.py data.csv [--key COL] [--max-cats 12]

Reads every cell as text (so values like "NA", "N/A", "0012" survive) and
reports the things that most often produce wrong conclusions: duplicate rows,
duplicate keys, mixed units or currencies, numbers stored with symbols,
sentinel values, mixed or ambiguous date formats, partial first/last periods,
skewed distributions and outliers. It does not change the file.
"""
import argparse
import collections
import csv
import io
import math
import re
import statistics
import sys
from datetime import datetime

NULL_TOKENS = {"", "null", "none", "nan", "n/a", "na", "#n/a", "-", "--", "?", "missing", "undefined", "nil"}
SENTINEL_NUMBERS = {-1.0, -99.0, -999.0, 999.0, 9999.0, 99999.0, 999999.0, 0.0}
CURRENCY_SYMBOLS = {"$": "USD?", "€": "EUR", "£": "GBP", "¥": "JPY/CNY", "₹": "INR"}
UNIT_RE = re.compile(
    r"^\s*(?P<pre>[$€£¥₹]|[A-Z]{3}\s)?\s*(?P<num>[-+]?\(?\d[\d,]*(?:\.\d+)?\)?|[-+]?\.\d+)\s*(?P<suf>[A-Za-z%µ/]+[A-Za-z0-9/]*)?\s*$"
)
DATE_FORMATS = [
    ("%Y-%m-%d", "YYYY-MM-DD"),
    ("%Y-%m-%dT%H:%M:%S", "ISO datetime"),
    ("%Y-%m-%d %H:%M:%S", "YYYY-MM-DD HH:MM:SS"),
    ("%Y-%m-%d %H:%M", "YYYY-MM-DD HH:MM"),
    ("%Y/%m/%d", "YYYY/MM/DD"),
    ("%m/%d/%Y", "MM/DD/YYYY"),
    ("%d/%m/%Y", "DD/MM/YYYY"),
    ("%m/%d/%y", "MM/DD/YY"),
    ("%d/%m/%y", "DD/MM/YY"),
    ("%d.%m.%Y", "DD.MM.YYYY"),
    ("%d-%b-%Y", "DD-Mon-YYYY"),
    ("%b %d, %Y", "Mon DD, YYYY"),
    ("%m/%d/%Y %H:%M", "MM/DD/YYYY HH:MM"),
    ("%d/%m/%Y %H:%M", "DD/MM/YYYY HH:MM"),
]
KEY_NAME_RE = re.compile(r"(^id$|_id$|^id_|uuid|guid|_number$|_num$|_no$|^key$|^email$)", re.I)


def sniff(path):
    raw = open(path, "rb").read()
    notes = []
    if raw.startswith(b"\xef\xbb\xbf"):
        notes.append("file starts with a UTF-8 BOM (handled)")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
        notes.append("not valid UTF-8; decoded as latin-1 - check accented text")
    sample = text[:20000]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        delim = dialect.delimiter
    except csv.Error:
        delim = ","
    if delim != ",":
        notes.append(f"delimiter detected as {delim!r}")
    return text, delim, notes


def parse_number(v):
    """Return (float or None, prefix, suffix). Handles 1,234.50  $12  (45)  12 kg  3.5h."""
    m = UNIT_RE.match(v)
    if not m:
        return None, None, None
    num = m.group("num")
    neg = num.startswith("(") and num.endswith(")")
    num = num.strip("()").replace(",", "")
    try:
        x = float(num)
    except ValueError:
        return None, None, None
    if neg:
        x = -x
    pre = (m.group("pre") or "").strip() or None
    suf = m.group("suf") or None
    return x, pre, suf


def parse_date(v):
    hits = []
    for fmt, label in DATE_FORMATS:
        try:
            hits.append((label, datetime.strptime(v.strip(), fmt)))
        except ValueError:
            pass
    return hits


def pct(n, d):
    return f"{(100.0 * n / d):.1f}%" if d else "n/a"


def quantile(xs, q):
    if not xs:
        return float("nan")
    xs = sorted(xs)
    i = (len(xs) - 1) * q
    lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def fmt(x):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    if abs(x) >= 1000:
        return f"{x:,.0f}"
    return f"{x:.4g}"


def profile_column(name, values, n_rows, max_cats):
    out = []
    stripped = [v.strip() for v in values]
    nulls = collections.Counter(v for v in stripped if v.lower() in NULL_TOKENS)
    nonnull = [v for v in stripped if v.lower() not in NULL_TOKENS]
    ws = sum(1 for v in values if v != v.strip() and v.strip())
    distinct = collections.Counter(nonnull)

    nums, prefixes, suffixes, numeric_ok = [], collections.Counter(), collections.Counter(), 0
    for v in nonnull:
        x, pre, suf = parse_number(v)
        if x is not None:
            numeric_ok += 1
            nums.append(x)
            if pre:
                prefixes[pre] += 1
            if suf:
                suffixes[suf] += 1
    date_votes, date_ok, ambiguous, parsed_dates = collections.Counter(), 0, 0, []
    if numeric_ok < 0.8 * max(1, len(nonnull)):
        for v in nonnull[:5000]:
            hits = parse_date(v)
            if hits:
                date_ok += 1
                labels = {h[0] for h in hits}
                for lab in labels:
                    date_votes[lab] += 1
                if len({h[1] for h in hits}) > 1:
                    ambiguous += 1
                parsed_dates.append(hits[0][1])

    kind = "text"
    if nonnull and numeric_ok >= 0.9 * len(nonnull):
        kind = "numeric"
    elif nonnull and date_ok >= 0.9 * len(nonnull[:5000]):
        kind = "date"
    elif len(distinct) <= max(20, 0.05 * len(nonnull)):
        kind = "categorical"

    head = f"## {name}  [{kind}]  non-null {len(nonnull)}/{n_rows}, distinct {len(distinct)}"
    out.append(head)
    if nulls:
        out.append("  missing/null tokens: " + ", ".join(f"{k!r} x{c}" for k, c in nulls.most_common()))
        literal_na = sum(c for k, c in nulls.items() if k.lower() in {"na", "nan", "none", "null"})
        if literal_na and kind in ("categorical", "text"):
            out.append(
                "  CHECK: literal 'NA'/'None'/'null' text found. It may be a real value (e.g. region NA = North America). "
                "pandas turns these into NaN by default - read with keep_default_na=False, na_values=[''] if they are real."
            )
    if ws:
        out.append(f"  CHECK: {ws} values have leading/trailing spaces")

    if kind == "numeric" or (numeric_ok and numeric_ok >= 0.5 * len(nonnull)):
        non_numeric = [v for v in nonnull if parse_number(v)[0] is None]
        if non_numeric:
            ex = collections.Counter(non_numeric).most_common(5)
            out.append(f"  CHECK: {len(non_numeric)} values do not parse as numbers: " + ", ".join(f"{k!r} x{c}" for k, c in ex))
        if prefixes:
            out.append("  CHECK: currency prefixes present: " + ", ".join(f"{k!r} x{c}" for k, c in prefixes.most_common()))
            bare = numeric_ok - sum(prefixes.values())
            if bare > 0:
                out.append(f"  CHECK: {bare} values have NO currency symbol while {sum(prefixes.values())} do - often a different source or unit (cents?); compare their magnitudes")
        if suffixes:
            s = ", ".join(f"{k!r} x{c}" for k, c in suffixes.most_common(8))
            flag = "MIXED UNITS - convert before any math" if len(suffixes) > 1 or sum(suffixes.values()) < numeric_ok else "unit suffix"
            out.append(f"  CHECK ({flag}): {s}; values with no suffix: {numeric_ok - sum(suffixes.values())}")
            if flag.startswith("MIXED"):
                by_unit = collections.defaultdict(list)
                for v in nonnull:
                    x, _, suf = parse_number(v)
                    if x is not None:
                        by_unit[suf or "(none)"].append(x)
                for u, xs in sorted(by_unit.items(), key=lambda kv: -len(kv[1])):
                    out.append(f"    unit {u!r}: n {len(xs)}, median {fmt(statistics.median(xs))}, max {fmt(max(xs))}")
                out.append("    NOTE: the overall stats below mix units and are not meaningful until converted")
        if prefixes and len(prefixes) > 1:
            out.append("  CHECK (MIXED CURRENCY SYMBOLS - convert before any math)")
        if any("," in v for v in nonnull):
            out.append("  note: thousands separators present (parsed)")
        if nums:
            mean = statistics.fmean(nums)
            med = statistics.median(nums)
            q1, q3 = quantile(nums, 0.25), quantile(nums, 0.75)
            iqr = q3 - q1
            hi_fence, lo_fence = q3 + 3 * iqr, q1 - 3 * iqr
            far = [x for x in nums if x > hi_fence or x < lo_fence]
            out.append(
                f"  min {fmt(min(nums))} | p25 {fmt(q1)} | median {fmt(med)} | mean {fmt(mean)} | p75 {fmt(q3)} | p90 {fmt(quantile(nums, 0.9))} | max {fmt(max(nums))}"
            )
            total = sum(nums)
            if med and abs(mean - med) > 0.25 * abs(med):
                out.append(f"  CHECK: mean is {mean / med:.2f}x the median - skewed; report the median and the distribution, not just the mean")
            if far:
                top = sorted(nums, key=abs, reverse=True)[:5]
                share = sum(x for x in far) / total if total else float("nan")
                out.append(
                    f"  CHECK: {len(far)} extreme values beyond 3xIQR (largest: {', '.join(fmt(x) for x in top)}); "
                    f"they carry {share:.0%} of the column total"
                )
            negs = sum(1 for x in nums if x < 0)
            if negs:
                out.append(f"  CHECK: {negs} negative values (refunds/credits/errors?)")
            sent = collections.Counter(x for x in nums if x in SENTINEL_NUMBERS and x != 0.0)
            if sent:
                out.append("  CHECK: possible sentinel codes: " + ", ".join(f"{fmt(k)} x{c}" for k, c in sent.items()))
            zeros = sum(1 for x in nums if x == 0)
            if zeros > 0.05 * len(nums):
                out.append(f"  note: {zeros} zeros ({pct(zeros, len(nums))}) - real zeros or 'not recorded'?")
            if set(nums) <= {0.0, 1.0}:
                out = [l for l in out if "mean is" not in l and "zeros (" not in l]
                out.append(f"  binary 0/1 flag: rate of 1s = {mean:.1%} over {len(nums)} non-null rows")
            ints = all(float(x).is_integer() for x in nums)
            if ints and len(distinct) > 0.95 * len(nonnull) and len(nonnull) > 20:
                out.append("  note: unique integers - probably an ID, do not aggregate")

    if kind == "date" and parsed_dates:
        fmts = date_votes.most_common()
        out.append("  formats matched: " + ", ".join(f"{k} x{c}" for k, c in fmts))
        if ambiguous:
            out.append(
                f"  CHECK: {ambiguous} values are ambiguous between day-first and month-first (e.g. 03/04). "
                "Decide the convention from values with a day > 12, and say which you assumed."
            )
        styles = {("iso" if lab.startswith("YYYY") else "other") for lab, _ in fmts}
        if len(styles) > 1:
            out.append("  CHECK: more than one date format in this column (ISO and non-ISO mixed) - often rows from a different source; parse each format explicitly")
        slash = [v for v in nonnull if re.match(r"^\d{1,2}[/.]\d{1,2}[/.]\d{2,4}", v)]
        if slash:
            day_first = sum(1 for v in slash if int(re.split(r"[/.]", v)[0]) > 12)
            month_first = sum(1 for v in slash if int(re.split(r"[/.]", v)[1]) > 12)
            out.append(f"  slash/dot dates: {len(slash)}; first part > 12 in {day_first} (day-first evidence), second part > 12 in {month_first} (month-first evidence)")
        lo, hi = min(parsed_dates), max(parsed_dates)
        out.append(f"  range {lo.date()} .. {hi.date()}")
        months = collections.Counter(d.strftime("%Y-%m") for d in parsed_dates)
        if len(months) >= 2:
            keys = sorted(months)
            out.append("  rows per month: " + ", ".join(f"{k}:{months[k]}" for k in keys))
            days_last = collections.Counter(d.day for d in parsed_dates if d.strftime("%Y-%m") == keys[-1])
            last_day = max(days_last) if days_last else 0
            if last_day < 26:
                out.append(f"  CHECK: last month {keys[-1]} only has data through day {last_day} - partial period; do not compare its total to full months")
            first_day = min(d.day for d in parsed_dates if d.strftime("%Y-%m") == keys[0])
            if first_day > 5:
                out.append(f"  CHECK: first month {keys[0]} starts on day {first_day} - partial period")
            gaps = []
            y, m = map(int, keys[0].split("-"))
            ye, me = map(int, keys[-1].split("-"))
            while (y, m) < (ye, me):
                k = f"{y:04d}-{m:02d}"
                if k not in months:
                    gaps.append(k)
                m += 1
                if m == 13:
                    y, m = y + 1, 1
            if gaps:
                out.append("  CHECK: months with no rows: " + ", ".join(gaps))

    if kind in ("categorical", "text") and distinct:
        common = distinct.most_common(max_cats)
        out.append("  top values: " + ", ".join(f"{k!r} x{c}" for k, c in common))
        if len(distinct) > max_cats:
            out.append(f"  ... and {len(distinct) - max_cats} more")
        canon = collections.defaultdict(set)
        for k in distinct:
            canon[re.sub(r"[\s_\-\.]+", " ", k.lower()).strip()].add(k)
        variants = {c: sorted(vs) for c, vs in canon.items() if len(vs) > 1}
        if variants:
            ex = "; ".join(" / ".join(repr(x) for x in vs) for vs in list(variants.values())[:6])
            out.append(f"  CHECK: {len(variants)} labels differ only by case/spacing/punctuation: {ex}")
        if re.search(r"(currency|unit|uom|curr)", name, re.I):
            out.append(f"  CHECK: this looks like a unit/currency column with {len(distinct)} distinct values - convert amounts before summing")
        if re.search(r"email", name, re.I):
            doms = collections.Counter(v.split("@")[-1].lower() for v in nonnull if "@" in v)
            out.append("  email domains: " + ", ".join(f"{k} x{c}" for k, c in doms.most_common(8)))
            out.append("  CHECK: look for internal/test/staff domains and exclude them if the question is about customers")
    return out, kind


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--key", action="append", help="column(s) that should uniquely identify a row")
    ap.add_argument("--max-cats", type=int, default=12)
    a = ap.parse_args()

    text, delim, notes = sniff(a.path)
    reader = csv.reader(io.StringIO(text), delimiter=delim)
    rows = list(reader)
    if not rows:
        print("empty file")
        return
    header, body = rows[0], rows[1:]
    widths = collections.Counter(len(r) for r in body)
    body_blank = [r for r in body if not any(c.strip() for c in r)]
    body = [r for r in body if any(c.strip() for c in r)]

    print(f"# Profile of {a.path}")
    print(f"rows (excluding header): {len(body)}   columns: {len(header)}")
    for n in notes:
        print(f"note: {n}")
    if body_blank:
        print(f"CHECK: {len(body_blank)} fully blank rows (ignored below)")
    if len(widths) > 1:
        print(f"CHECK: rows have different numbers of fields {dict(widths)} - quoting problem or embedded delimiters")
    dup_names = [h for h, c in collections.Counter(header).items() if c > 1]
    if dup_names:
        print(f"CHECK: duplicate column names {dup_names}")
    footer = [r for r in body if r and re.match(r"(?i)^\s*(total|grand total|sum|subtotal)", r[0] or "")]
    if footer:
        print(f"CHECK: {len(footer)} rows look like total/subtotal rows (first cell {footer[0][0]!r}) - excluded from the profile below; exclude them before summing")
        body = [r for r in body if r not in footer]

    print("\n# Duplicates")
    full = collections.Counter(tuple(c.strip() for c in r) for r in body)
    exact = sum(c - 1 for c in full.values() if c > 1)
    print(f"exact duplicate rows: {exact} ({pct(exact, len(body))})" + ("  <- decide: export glitch (drop) or genuine repeat (keep)?" if exact else ""))
    if exact:
        idx = {h: i for i, h in enumerate(header)}
        dup_rows = [r for r, c in full.items() if c > 1]
        for col in header:
            base = collections.Counter(r[idx[col]].strip() for r in body if idx[col] < len(r))
            if len(base) > 12 or len(dup_rows) < 5:
                continue
            vals = collections.Counter(r[idx[col]] for r in dup_rows if idx[col] < len(r))
            top, c = vals.most_common(1)[0]
            share, base_share = c / len(dup_rows), base[top] / len(body)
            if share >= 0.5 and share >= 2 * base_share:
                print(f"  CHECK: duplicates concentrate in {col}={top!r} ({c} of {len(dup_rows)} duplicated rows vs {base_share:.0%} of all rows) - leaving them in biases any comparison by {col}")

    keys = a.key or []
    if not keys:
        for i, h in enumerate(header):
            vals = [r[i].strip() for r in body if i < len(r) and r[i].strip()]
            if vals and KEY_NAME_RE.search(h) and len(set(vals)) >= 0.9 * len(vals):
                keys.append(h)
    for k in keys:
        if k not in header:
            print(f"key column {k!r} not found")
            continue
        i = header.index(k)
        cnt = collections.Counter(r[i].strip() for r in body if i < len(r) and r[i].strip())
        dupk = {v: c for v, c in cnt.items() if c > 1}
        extra = sum(c - 1 for c in dupk.values())
        print(f"key {k!r}: {len(cnt)} unique, {extra} repeated rows across {len(dupk)} values")
        if dupk:
            exact_keys = {r[i].strip() for r, c in full.items() if c > 1}
            differing = [v for v in dupk if v not in exact_keys]
            if differing:
                print(
                    f"  CHECK: {len(differing)} {k} values repeat with DIFFERENT field values (e.g. {differing[:3]}). "
                    "Not an exact duplicate: decide which row is authoritative (latest? reopened? line items?) and say so."
                )

    print("\n# Columns")
    kinds = {}
    for i, h in enumerate(header):
        vals = [r[i] if i < len(r) else "" for r in body]
        lines, kinds[h] = profile_column(h, vals, len(body), a.max_cats)
        print("\n".join(lines))

    print("\n# Hidden unit or scale differences between groups")
    hidden = False
    idx = {h: i for i, h in enumerate(header)}
    for h in [h for h in header if kinds.get(h) == "numeric"]:
        for c in [c for c in header if kinds.get(c) == "categorical" and c != h]:
            groups = collections.defaultdict(list)
            for r in body:
                if idx[h] < len(r) and idx[c] < len(r):
                    x = parse_number(r[idx[h]].strip())[0]
                    if x is not None and x > 0:
                        groups[r[idx[c]].strip()].append(x)
            meds = {g: statistics.median(xs) for g, xs in groups.items() if len(xs) >= 10}
            if len(meds) < 2 or len(groups) > 12:
                continue
            lo_g, hi_g = min(meds, key=meds.get), max(meds, key=meds.get)
            ratio = meds[hi_g] / meds[lo_g] if meds[lo_g] else 0
            if ratio >= 40:
                hidden = True
                print(f"LOOK: median {h} is {ratio:.0f}x higher for {c}={hi_g!r} ({fmt(meds[hi_g])}) than for {c}={lo_g!r} ({fmt(meds[lo_g])}). "
                      "Could be a real difference; ratios near 60, 100 or 1000 often mean different units (minutes/hours, cents/dollars, g/kg). Look at raw rows.")
    if not hidden:
        print("none found (groups compared on medians, ratio >= 40x)")

    print("\n# Where missing values sit")
    cat_cols = [h for h in header if kinds.get(h) == "categorical"]
    found = False
    for i, h in enumerate(header):
        miss = [r for r in body if (r[i].strip().lower() if i < len(r) else "") in NULL_TOKENS - {"na"}]
        if len(miss) < 3 or len(miss) == len(body):
            continue
        for c in cat_cols:
            j = header.index(c)
            if j == i:
                continue
            mv = collections.Counter(r[j].strip() for r in miss if j < len(r))
            top, n = mv.most_common(1)[0]
            base_share = sum(1 for r in body if j < len(r) and r[j].strip() == top) / len(body)
            if n / len(miss) >= 0.8 and base_share < 0.5:
                found = True
                print(f"CHECK: {n} of {len(miss)} missing {h!r} values have {c}={top!r} ({base_share:.0%} of all rows). "
                      "Missing is not random: dropping these rows changes who is in the sample (e.g. open tickets, immature cohorts).")
        for dcol in [h2 for h2 in header if kinds.get(h2) == "date" and h2 != h]:
            j = header.index(dcol)
            md = sorted(d for d in (r[j].strip()[:10] for r in miss if j < len(r)) if d)
            alld = sorted(d for d in (r[j].strip()[:10] for r in body if j < len(r)) if d)
            if len(md) >= 5 and alld and md[0] >= alld[len(alld) // 2]:
                found = True
                print(f"CHECK: all {len(md)} missing {h!r} values fall in the later half of {dcol!r} ({md[0]} .. {md[-1]}). "
                      "Likely not yet observable (outcome not finished yet). Dropping them quietly biases the late period toward fast/short outcomes; "
                      "compare only cohorts old enough to be complete, or report the effect of excluding them.")
    if not found:
        print("no strong pattern found")
    print("\nLines marked CHECK need a decision before analysis. Record each decision in the memo's data notes.")


if __name__ == "__main__":
    sys.exit(main())
