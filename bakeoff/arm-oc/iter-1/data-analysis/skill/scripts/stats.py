#!/usr/bin/env python3
"""Small stdlib statistics helpers for findings memos.

Import from an analysis script:
    import sys; sys.path.insert(0, "<skill>/scripts"); from stats import *

Or from the shell:
    python3 stats.py prop 45 300 30 280          # two rates: successes_a n_a successes_b n_b
    python3 stats.py diff a.txt b.txt [median]   # files with one number per line; bootstrap CI of b - a

Functions:
    wilson(k, n)                      -> (rate, lo, hi) 95% interval for a proportion
    prop_diff(k1, n1, k2, n2)         -> dict: rates, diff (2 - 1), 95% CI, two-sided p
    boot_diff(a, b, stat="median")    -> dict: stat_a, stat_b, diff (b - a), 95% CI, p (permutation)
    mix_check(rows, group, segment, value, order=None)
        rows: list of dicts; group: key naming the two things compared (e.g. period);
        segment: key to slice by; value: key holding 0/1 or a number.
        Returns pooled values per group, per-segment values and shares per group,
        and each group's value re-weighted to the other group's segment mix.
        order=("before", "after") fixes which group is first; changes are second minus first.
        If pooled and per-segment directions disagree, it is a mix shift (Simpson's paradox).
    describe(xs)                      -> n, mean, median, p25, p75, p90, min, max
"""
import math
import random
import statistics
import sys
from collections import defaultdict


def _z(p):
    return statistics.NormalDist().inv_cdf(p)


def wilson(k, n, conf=0.95):
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    z = _z(1 - (1 - conf) / 2)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (p, max(0.0, centre - half), min(1.0, centre + half))


def prop_diff(k1, n1, k2, n2, conf=0.95):
    """Newcombe hybrid score interval for p2 - p1, plus a pooled two-proportion z test."""
    p1, l1, u1 = wilson(k1, n1, conf)
    p2, l2, u2 = wilson(k2, n2, conf)
    d = p2 - p1
    lo = d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    hi = d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    pp = (k1 + k2) / (n1 + n2) if n1 + n2 else 0
    se = math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2)) if n1 and n2 and 0 < pp < 1 else 0
    pval = 2 * (1 - statistics.NormalDist().cdf(abs(d) / se)) if se else float("nan")
    return {"rate_1": p1, "n_1": n1, "rate_2": p2, "n_2": n2, "diff": d, "ci95": (lo, hi), "p": pval,
            "note": "CI includes 0: not distinguishable from noise" if lo <= 0 <= hi else "CI excludes 0"}


def _stat(xs, stat):
    if stat == "median":
        return statistics.median(xs)
    if stat == "mean":
        return statistics.fmean(xs)
    raise ValueError(stat)


def boot_diff(a, b, stat="median", reps=4000, seed=7):
    a, b = list(a), list(b)
    rnd = random.Random(seed)
    obs = _stat(b, stat) - _stat(a, stat)
    boots = sorted(_stat([rnd.choice(b) for _ in b], stat) - _stat([rnd.choice(a) for _ in a], stat) for _ in range(reps))
    lo, hi = boots[int(0.025 * reps)], boots[int(0.975 * reps) - 1]
    pooled = a + b
    extreme = 0
    for _ in range(reps):
        rnd.shuffle(pooled)
        if abs(_stat(pooled[len(a):], stat) - _stat(pooled[:len(a)], stat)) >= abs(obs) - 1e-12:
            extreme += 1
    return {"stat": stat, "a": _stat(a, stat), "n_a": len(a), "b": _stat(b, stat), "n_b": len(b), "diff": obs,
            "ci95": (lo, hi), "p": (extreme + 1) / (reps + 1),
            "note": "CI includes 0: not distinguishable from noise" if lo <= 0 <= hi else "CI excludes 0"}


def mix_check(rows, group, segment, value, order=None):
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r[group]][r[segment]].append(float(r[value]))
    groups = list(order) if order else sorted(by)
    out = {"groups": {}, "segments": sorted({s for g in by.values() for s in g})}
    for g in groups:
        allv = [v for vs in by[g].values() for v in vs]
        out["groups"][g] = {"pooled": statistics.fmean(allv), "n": len(allv),
                            "by_segment": {s: {"value": statistics.fmean(vs), "n": len(vs), "share": len(vs) / len(allv)} for s, vs in by[g].items()}}
    if len(groups) == 2:
        g1, g2 = groups
        shared = [s for s in out["segments"] if s in by[g1] and s in by[g2]]

        def reweight(g, mix_g):
            return sum(out["groups"][g]["by_segment"][s]["value"] * out["groups"][mix_g]["by_segment"][s]["share"] for s in shared) / \
                sum(out["groups"][mix_g]["by_segment"][s]["share"] for s in shared)
        out["reweighted"] = {f"{g2} at {g1} mix": reweight(g2, g1), f"{g1} at {g2} mix": reweight(g1, g2)}
        pooled_dir = out["groups"][g2]["pooled"] - out["groups"][g1]["pooled"]
        seg_dirs = {s: out["groups"][g2]["by_segment"][s]["value"] - out["groups"][g1]["by_segment"][s]["value"] for s in shared}
        out["pooled_change"] = pooled_dir
        out["segment_changes"] = seg_dirs
        signs = {math.copysign(1, d) for d in seg_dirs.values() if d}
        out["simpson"] = bool(signs) and len(signs) == 1 and pooled_dir and math.copysign(1, pooled_dir) not in signs
        out["share_shift"] = {s: out["groups"][g2]["by_segment"][s]["share"] - out["groups"][g1]["by_segment"][s]["share"] for s in shared}
    return out


def describe(xs):
    xs = sorted(xs)
    if not xs:
        return {"n": 0}
    qs = statistics.quantiles(xs, n=20) if len(xs) >= 2 else [xs[0]] * 19
    return {"n": len(xs), "mean": statistics.fmean(xs), "median": statistics.median(xs), "p25": qs[4], "p75": qs[14],
            "p90": qs[17], "min": xs[0], "max": xs[-1]}


if __name__ == "__main__":
    if len(sys.argv) >= 6 and sys.argv[1] == "prop":
        k1, n1, k2, n2 = map(int, sys.argv[2:6])
        print(prop_diff(k1, n1, k2, n2))
    elif len(sys.argv) >= 4 and sys.argv[1] == "diff":
        a = [float(x) for x in open(sys.argv[2]) if x.strip()]
        b = [float(x) for x in open(sys.argv[3]) if x.strip()]
        print(boot_diff(a, b, sys.argv[4] if len(sys.argv) > 4 else "median"))
    else:
        print(__doc__)
