#!/usr/bin/env python3
"""Compare a metric across groups, check whether a segment mix explains the gap,
and put an uncertainty range on two-group differences. Stdlib only.

Run it on a CLEANED csv (duplicates resolved, units converted, metric numeric).

Usage:
  python3 group_compare.py clean.csv --metric resolution_hours --group period
  python3 group_compare.py clean.csv --metric resolution_hours --group period --segment category
  python3 group_compare.py clean.csv --metric retained --group used_export --segment plan --stat mean
  python3 group_compare.py clean.csv --metric usd --group region --stat sum

--stat: median (default), mean, sum. For 0/1 outcomes use mean (= rate).
Rows whose metric is blank are skipped and counted, never treated as zero.
"""
import argparse
import collections
import csv
import random
import statistics


def stat_fn(name):
    return {"median": statistics.median, "mean": statistics.fmean, "sum": sum}[name]


def fmt(x):
    if x is None:
        return "n/a"
    if abs(x) >= 1000:
        return f"{x:,.0f}"
    return f"{x:.3g}"


def bootstrap_diff(a, b, f, reps=2000, seed=7):
    r = random.Random(seed)
    diffs = []
    for _ in range(reps):
        sa = [a[r.randrange(len(a))] for _ in a]
        sb = [b[r.randrange(len(b))] for _ in b]
        diffs.append(f(sb) - f(sa))
    diffs.sort()
    return diffs[int(0.025 * reps)], diffs[int(0.975 * reps) - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--metric", required=True)
    ap.add_argument("--group", required=True)
    ap.add_argument("--segment")
    ap.add_argument("--stat", default="median", choices=["median", "mean", "sum"])
    ap.add_argument("--min-n", type=int, default=20, help="warn when a cell has fewer rows than this")
    a = ap.parse_args()
    f = stat_fn(a.stat)

    with open(a.path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    data = collections.defaultdict(list)
    seg_data = collections.defaultdict(list)
    skipped = collections.Counter()
    for row in rows:
        v = (row.get(a.metric) or "").strip()
        g = (row.get(a.group) or "").strip()
        if v == "":
            skipped[g] += 1
            continue
        try:
            x = float(v.replace(",", ""))
        except ValueError:
            skipped[g] += 1
            continue
        data[g].append(x)
        if a.segment:
            seg_data[(g, (row.get(a.segment) or "").strip())].append(x)

    groups = sorted(data)
    print(f"# {a.stat} of {a.metric} by {a.group}  (file rows: {len(rows)})")
    print(f"{'group':<22}{'n':>6}{'mean':>12}{'median':>12}{'p90':>12}{'sum':>14}{'skipped':>9}")
    for g in groups:
        xs = sorted(data[g])
        p90 = xs[int(0.9 * (len(xs) - 1))]
        warn = "  <- small n" if len(xs) < a.min_n else ""
        print(f"{g:<22}{len(xs):>6}{fmt(statistics.fmean(xs)):>12}{fmt(statistics.median(xs)):>12}{fmt(p90):>12}{fmt(sum(xs)):>14}{skipped[g]:>9}{warn}")
    if sum(skipped.values()):
        print(f"note: {sum(skipped.values())} rows skipped for blank/non-numeric {a.metric}; check they are not concentrated in one group")

    for g in groups:
        xs = data[g]
        if len(xs) >= 5 and a.stat in ("mean", "sum"):
            top = sorted(xs, key=abs, reverse=True)
            k = max(1, len(xs) // 20)
            share = sum(top[:k]) / sum(xs) if sum(xs) else 0
            if share > 0.3:
                print(f"CHECK: in {g!r} the top {k} row(s) carry {share:.0%} of the total - the {a.stat} is driven by a few rows; also report it without them")

    if len(groups) == 2 and a.stat != "sum":
        g0, g1 = groups
        lo, hi = bootstrap_diff(data[g0], data[g1], f)
        d = f(data[g1]) - f(data[g0])
        verdict = "range includes 0: the data cannot distinguish these groups" if lo <= 0 <= hi else "range excludes 0"
        print(f"\n{g1} minus {g0}: {fmt(d)}  (95% bootstrap range {fmt(lo)} .. {fmt(hi)}; {verdict})")

    if not a.segment:
        return

    segs = sorted({s for (_, s) in seg_data})
    print(f"\n# by {a.segment}: {a.stat} (n)")
    print(f"{a.segment:<22}" + "".join(f"{g:>20}" for g in groups))
    for s in segs:
        cells = []
        for g in groups:
            xs = seg_data.get((g, s), [])
            cells.append(f"{fmt(f(xs)) if xs else '-'} ({len(xs)})" + ("*" if 0 < len(xs) < a.min_n else ""))
        print(f"{s:<22}" + "".join(f"{c:>20}" for c in cells))
    print("(* = fewer than %d rows; treat as noise-prone)" % a.min_n)

    print(f"\n# mix of {a.segment} within each {a.group}")
    for g in groups:
        tot = len(data[g])
        print(f"{g:<22}" + ", ".join(f"{s}: {len(seg_data.get((g, s), [])) / tot:.0%}" for s in segs))

    if len(groups) == 2 and a.stat != "sum":
        g0, g1 = groups
        overall = f(data[g1]) - f(data[g0])
        within = {}
        for s in segs:
            x0, x1 = seg_data.get((g0, s), []), seg_data.get((g1, s), [])
            if x0 and x1:
                within[s] = (f(x1) - f(x0), len(x0) + len(x1))
        if within:
            tot_w = sum(w for _, w in within.values())
            pooled = sum(dv * w for dv, w in within.values()) / tot_w
            signs = {(dv > 0) - (dv < 0) for dv, _ in within.values()}
            print(f"\noverall {g1} - {g0}: {fmt(overall)}")
            print("within each segment: " + ", ".join(f"{s}: {fmt(dv)}" for s, (dv, _) in within.items()))
            print(f"size-weighted average of within-segment differences: {fmt(pooled)}")
            overall_sign = (overall > 0) - (overall < 0)
            if overall_sign and overall_sign not in signs:
                print("CHECK: SIMPSON'S PARADOX - the overall difference points the opposite way from every segment. The overall number is a mix effect; report the segment view.")
            elif abs(pooled) < 0.5 * abs(overall):
                print(f"CHECK: most of the overall gap disappears within segments - it is largely explained by the different {a.segment} mix, not by {a.group} itself.")
            elif len(signs - {0}) > 1:
                print("note: segments disagree in direction; report them separately rather than one headline number.")
            else:
                print(f"note: the gap holds within segments (mix of {a.segment} does not explain it). Other unmeasured differences still could.")


if __name__ == "__main__":
    main()
