#!/usr/bin/env python3
"""Small, dependency-free statistics for findings memos.

Import from your analysis script:
    import sys; sys.path.insert(0, "<skill>/scripts"); from stats import *

wilson(k, n)                      -> (rate, low, high)   95% interval for a proportion
prop_diff(k1, n1, k2, n2)         -> (diff, low, high)   rate2 - rate1, Newcombe 95% interval
boot_diff(a, b, stat="median")    -> (diff, low, high)   stat(b) - stat(a), bootstrap 95% interval
boot_ci(xs, stat="median")        -> (value, low, high)  bootstrap 95% interval for one group
mix_check(rows, group, segment, outcome)
    rows: list of dicts; group: key whose two values are compared (e.g. period);
    segment: key to slice by; outcome: key holding a number (0/1 for rates).
    Prints per-segment n, share and mean for each group, the pooled difference,
    and the difference re-weighted to group A's segment mix. If the pooled and
    re-weighted differences disagree in sign or differ a lot, the pooled
    comparison is driven by mix shift (Simpson's paradox): report per segment.
verdict(low, high)                -> plain-words reading of an interval for a difference

All functions print nothing except mix_check. Seeded for reproducibility.
"""
import math
import random
import statistics
from collections import defaultdict

Z = 1.959964


def wilson(k, n):
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return p, max(0.0, c - h), min(1.0, c + h)


def prop_diff(k1, n1, k2, n2):
    p1, l1, u1 = wilson(k1, n1)
    p2, l2, u2 = wilson(k2, n2)
    d = p2 - p1
    low = d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    high = d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    return d, low, high


def _stat(xs, stat):
    if callable(stat):
        return stat(xs)
    return statistics.median(xs) if stat == "median" else statistics.fmean(xs)


def boot_ci(xs, stat="median", reps=4000, seed=7):
    rng = random.Random(seed)
    xs = list(xs)
    vals = sorted(_stat([rng.choice(xs) for _ in xs], stat) for _ in range(reps))
    return _stat(xs, stat), vals[int(0.025 * reps)], vals[int(0.975 * reps) - 1]


def boot_diff(a, b, stat="median", reps=4000, seed=7):
    rng = random.Random(seed)
    a, b = list(a), list(b)
    vals = sorted(_stat([rng.choice(b) for _ in b], stat) - _stat([rng.choice(a) for _ in a], stat) for _ in range(reps))
    return _stat(b, stat) - _stat(a, stat), vals[int(0.025 * reps)], vals[int(0.975 * reps) - 1]


def verdict(low, high):
    if low > 0:
        return "higher, beyond noise (interval excludes zero)"
    if high < 0:
        return "lower, beyond noise (interval excludes zero)"
    return "not distinguishable from noise (interval includes zero); this is not evidence of no difference"


def mix_check(rows, group, segment, outcome):
    gvals = sorted({r[group] for r in rows})
    if len(gvals) != 2:
        print(f"mix_check: need exactly 2 values of {group}, got {gvals}")
        return None
    a, b = gvals
    cell = defaultdict(list)
    for r in rows:
        cell[(r[group], r[segment])].append(float(r[outcome]))
    segs = sorted({r[segment] for r in rows})
    na = sum(len(cell[(a, s)]) for s in segs)
    nb = sum(len(cell[(b, s)]) for s in segs)
    print(f"mix_check: {group} {a!r} vs {b!r}, sliced by {segment}, outcome {outcome}")
    print(f"{'segment':<20}{'n_A':>6}{'share_A':>9}{'mean_A':>10}{'n_B':>6}{'share_B':>9}{'mean_B':>10}")
    rew = 0.0
    for s in segs:
        xa, xb = cell[(a, s)], cell[(b, s)]
        ma = statistics.fmean(xa) if xa else float("nan")
        mb = statistics.fmean(xb) if xb else float("nan")
        print(f"{str(s)[:19]:<20}{len(xa):>6}{len(xa) / na:>9.1%}{ma:>10.4g}{len(xb):>6}{len(xb) / nb:>9.1%}{mb:>10.4g}")
        if xa and xb:
            rew += (len(xa) / na) * (mb - ma)
    pooled = statistics.fmean([x for s in segs for x in cell[(b, s)]]) - statistics.fmean([x for s in segs for x in cell[(a, s)]])
    print(f"pooled difference (B - A): {pooled:.4g}")
    print(f"difference at A's segment mix: {rew:.4g}")
    if pooled * rew < 0 or (abs(pooled - rew) > 0.5 * max(abs(pooled), abs(rew), 1e-12)):
        print("MIX SHIFT: the pooled comparison is driven by segment shares. Report per segment and the re-weighted difference.")
    return {"pooled": pooled, "reweighted": rew}


if __name__ == "__main__":
    print("wilson(30,100) =", wilson(30, 100))
    print("prop_diff(30,100,45,100) =", prop_diff(30, 100, 45, 100))
    print("boot_diff =", boot_diff([1, 2, 3, 4, 5] * 10, [2, 3, 4, 5, 6] * 10))
    rows = [{"g": "A", "s": "x", "y": 1}] * 80 + [{"g": "A", "s": "x", "y": 0}] * 20 + [{"g": "A", "s": "z", "y": 1}] * 2 + [{"g": "A", "s": "z", "y": 0}] * 18
    rows += [{"g": "B", "s": "x", "y": 1}] * 17 + [{"g": "B", "s": "x", "y": 0}] * 3 + [{"g": "B", "s": "z", "y": 1}] * 15 + [{"g": "B", "s": "z", "y": 0}] * 85
    mix_check(rows, "g", "s", "y")
