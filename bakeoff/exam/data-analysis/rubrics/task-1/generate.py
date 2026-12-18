#!/usr/bin/env python3
"""Task 1: Halden & Pike Kitchenware sales export.

Generates tasks/task-1/input/data.csv (seeded, deterministic) and then
recomputes every answer-key number from the CSV itself.
Run: python3 generate.py
"""
import csv
import json
import math
import random
import datetime as dt
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tasks" / "task-1" / "input" / "data.csv"

START, END = dt.date(2026, 4, 1), dt.date(2026, 9, 12)
Q2_END = dt.date(2026, 6, 30)
CENTS_FROM, CENTS_TO = dt.date(2026, 8, 18), dt.date(2026, 8, 31)
REPS = ["Priya Nair", "Marcus Lee", "Elena Ruiz", "Tom Becker", "Jordan Kim"]
REP_W = [0.25, 0.22, 0.20, 0.18, 0.15]
REGIONS = ["Northeast", "Southeast", "Midwest", "West"]
SKUS = [
    ("HP-CW-1001", "10in Skillet", "Cookware", 42.00),
    ("HP-CW-1002", "Dutch Oven 5qt", "Cookware", 60.00),
    ("HP-CW-1003", "Saucepan 2qt", "Cookware", 34.00),
    ("HP-CT-2001", "Chef Knife 8in", "Cutlery", 55.00),
    ("HP-CT-2002", "Paring Knife", "Cutlery", 18.00),
    ("HP-CT-2003", "Knife Block Set", "Cutlery", 129.00),
    ("HP-BK-3001", "Sheet Pan", "Bakeware", 22.00),
    ("HP-BK-3002", "Loaf Pan", "Bakeware", 16.00),
    ("HP-UT-4001", "Utensil Set", "Utensils", 30.00),
    ("HP-UT-4002", "Silicone Spatula", "Utensils", 9.00),
]
BUNDLE = ("HP-BN-5001", "Starter Bundle", "Bundles", 149.00)
SKU_BY_ID = {s[0]: s for s in SKUS + [BUNDLE]}
COLS = ["order_id", "order_date", "customer_id", "region", "channel", "sales_rep",
        "sku", "product_name", "category", "quantity", "unit_price", "discount_pct",
        "order_total"]


def pois(r, lam):
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= r.random()
        if p <= L:
            return k
        k += 1


def total_of(qty, price, disc):
    return round(qty * price * (1 - disc / 100), 2)


def make_order(r, d, channel=None):
    ch = channel or r.choices(["Direct", "Wholesale", "Marketplace"], [0.5, 0.22, 0.28])[0]
    region = r.choice(REGIONS)
    if ch == "Direct":
        sku = r.choice(SKUS)
        disc = r.choice([10, 15]) if r.random() < 0.2 else 0
        qty = r.randint(1, 3) if disc else r.randint(1, 4)
        price = sku[3]
        rep = r.choices(REPS, REP_W)[0]
        cust = f"C{r.randint(1000, 1399)}"
        while cust == "C1042":
            cust = f"C{r.randint(1000, 1399)}"
    elif ch == "Wholesale":
        sku = r.choice(SKUS)
        disc = r.choice([10, 15, 20]) if r.random() < 0.7 else 0
        qty = r.randint(20, 70) if disc else r.randint(30, 90)
        price = round(sku[3] * 0.55, 2)
        rep = r.choices(REPS, REP_W)[0]
        cust = f"W{r.randint(200, 260)}"
    else:
        sku = r.choice([s for s in SKUS if s[3] <= 60])
        disc = r.choice([5, 10]) if r.random() < 0.1 else 0
        qty = r.randint(1, 2)
        price = sku[3]
        rep = "House - Marketplace"
        cust = f"M{r.randint(10000, 99999)}"
    return dict(date=d, customer_id=cust, region=region, channel=ch, sales_rep=rep,
                sku=sku[0], quantity=qty, unit_price=price, discount_pct=disc,
                order_total=total_of(qty, price, disc), kind="normal")


def gen(seed):
    r = random.Random(seed)
    orders = []
    d = START
    while d <= END:
        lam = 2.9 if d <= Q2_END else 2.7
        for _ in range(pois(r, lam)):
            orders.append(make_order(r, d))
        d += dt.timedelta(days=1)
    ws = make_order(r, dt.date(2026, 9, 11), "Wholesale")
    orders.append(ws)
    orders.append(make_order(r, END, "Direct"))
    # Decoy A: Starter Bundle orders at an identical fixed price, incl. same-day clusters
    bundle_dates = [START + dt.timedelta(days=r.randint(0, (END - START).days)) for _ in range(10)]
    bundle_dates += [dt.date(2026, 5, 8)] * 3 + [dt.date(2026, 8, 14)] * 3
    used = set()
    for bd in bundle_dates:
        c = f"C{r.randint(1000, 1399)}"
        while c in used or c == "C1042":
            c = f"C{r.randint(1000, 1399)}"
        used.add(c)
        orders.append(dict(date=bd, customer_id=c, region=r.choice(REGIONS), channel="Direct",
                           sales_rep=r.choices(REPS, REP_W)[0], sku=BUNDLE[0], quantity=1,
                           unit_price=149.00, discount_pct=0, order_total=149.00, kind="bundle"))
    # Decoy B: same customer, same day, same total, different products
    for sku_id, qty, price in [("HP-CW-1002", 4, 60.00), ("HP-UT-4001", 8, 30.00)]:
        orders.append(dict(date=dt.date(2026, 6, 17), customer_id="C1042", region="Midwest",
                           channel="Direct", sales_rep="Elena Ruiz", sku=sku_id, quantity=qty,
                           unit_price=price, discount_pct=0, order_total=total_of(qty, price, 0),
                           kind="pair"))
    # Outlier: one very large legitimate wholesale order on a house account
    orders.append(dict(date=dt.date(2026, 7, 21), customer_id="W231", region="West",
                       channel="Wholesale", sales_rep="Key Accounts", sku="HP-BK-3001",
                       quantity=2300, unit_price=12.10, discount_pct=0,
                       order_total=total_of(2300, 12.10, 0), kind="giant"))
    r.shuffle(orders)
    orders.sort(key=lambda o: o["date"])
    for i, o in enumerate(orders):
        o["order_id"] = f"SO-{104001 + i}"
    rows = [render(o) for o in orders]
    # Duplicates: concentrated on Marcus Lee's largest Q3 orders
    marcus_q3 = sorted([i for i, o in enumerate(orders)
                        if o["sales_rep"] == "Marcus Lee" and o["date"] > Q2_END],
                       key=lambda i: -orders[i]["order_total"])
    exact_src = marcus_q3[:10]
    near_src = marcus_q3[10:16]
    others = [i for i in range(len(orders)) if i not in marcus_q3 and orders[i]["kind"] == "normal"]
    exact_src += r.sample(others, 4)
    out = list(rows)
    for i in sorted(exact_src, reverse=True):
        out.insert(i + 1 + r.randint(0, 3), dict(rows[i]))
    for i in near_src:
        nd = dict(rows[i])
        nd["region"] = nd["region"].upper()
        nd["sku"] = nd["sku"] + " "
        out.append(nd)
    return orders, out, dict(exact=len(exact_src), near=len(near_src))


def render(o):
    sku = SKU_BY_ID[o["sku"]]
    d = o["date"]
    date_s = d.strftime("%d/%m/%Y") if o["channel"] == "Wholesale" else d.isoformat()
    if o["channel"] == "Marketplace" and CENTS_FROM <= d <= CENTS_TO:
        tot_s = str(int(round(o["order_total"] * 100)))
    else:
        tot_s = f"{o['order_total']:.2f}"
    return dict(order_id=o["order_id"], order_date=date_s, customer_id=o["customer_id"],
                region=o["region"], channel=o["channel"], sales_rep=o["sales_rep"],
                sku=o["sku"], product_name=sku[1], category=sku[2], quantity=str(o["quantity"]),
                unit_price=f"{o['unit_price']:.2f}", discount_pct=str(o["discount_pct"]),
                order_total=tot_s)


# ---------------------------------------------------------------- analysis from CSV
def parse_date_correct(s):
    if "/" in s:
        dd, mm, yy = s.split("/")
        return dt.date(int(yy), int(mm), int(dd))
    return dt.date.fromisoformat(s)


def parse_date_naive(s):
    """What a default US-first parser does: MM/DD when valid, else DD/MM."""
    if "/" in s:
        a, b, y = (int(x) for x in s.split("/"))
        if a <= 12:
            return dt.date(y, a, b)
        return dt.date(y, b, a)
    return dt.date.fromisoformat(s)


def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def clean(raw):
    seen, out, cents = set(), [], []
    for row in raw:
        if row["order_id"] in seen:
            continue
        seen.add(row["order_id"])
        qty, price, disc = int(row["quantity"]), float(row["unit_price"]), int(row["discount_pct"])
        tot = float(row["order_total"])
        exp = total_of(qty, price, disc)
        if abs(tot - exp) > 0.02:
            assert abs(tot / 100 - exp) <= 0.02, row
            cents.append(row["order_id"])
            tot = tot / 100
        out.append(dict(row, d=parse_date_correct(row["order_date"]), total=round(tot, 2),
                        disc=disc, rep=row["sales_rep"].strip()))
    return out, cents


def q(rows, a, b):
    return [r for r in rows if a <= r["d"] <= b]


def analyze(raw):
    rows, cents = clean(raw)
    K = {}
    K["raw_rows"] = len(raw)
    exact_keys = set()
    exact_dupes = 0
    for row in raw:
        k = tuple(row[c] for c in COLS)
        if k in exact_keys:
            exact_dupes += 1
        exact_keys.add(k)
    K["exact_duplicate_rows"] = exact_dupes
    K["near_duplicate_rows"] = len(raw) - exact_dupes - len(rows)
    K["unique_orders"] = len(rows)
    K["cents_rows"] = len(cents)
    K["cents_ids"] = cents
    K["cents_raw_sum"] = round(sum(float(r["order_total"]) for r in raw
                                   if r["order_id"] in set(cents)) , 2)
    K["date_min"], K["date_max"] = str(min(r["d"] for r in rows)), str(max(r["d"] for r in rows))
    K["naive_date_max"] = str(max(parse_date_naive(r["order_date"]) for r in raw))
    K["slash_dates"] = sum(1 for r in rows if "/" in r["order_date"])
    K["slash_dates_ambiguous"] = sum(1 for r in rows if "/" in r["order_date"] and r["d"].day <= 12)
    q2 = q(rows, START, Q2_END)
    q3 = q(rows, dt.date(2026, 7, 1), END)
    q2d, q3d = (Q2_END - START).days + 1, (END - dt.date(2026, 7, 1)).days + 1
    giant = max(rows, key=lambda r: r["total"])
    K["giant"] = dict(order_id=giant["order_id"], date=str(giant["d"]), total=giant["total"],
                      rep=giant["rep"])
    K["q2_revenue"] = round(sum(r["total"] for r in q2), 2)
    K["q3td_revenue"] = round(sum(r["total"] for r in q3), 2)
    K["q2_days"], K["q3td_days"] = q2d, q3d
    K["q2_per_day"] = round(K["q2_revenue"] / q2d, 2)
    K["q3_per_day"] = round(K["q3td_revenue"] / q3d, 2)
    K["q3_ex_giant_revenue"] = round(K["q3td_revenue"] - giant["total"], 2)
    K["q3_ex_giant_per_day"] = round(K["q3_ex_giant_revenue"] / q3d, 2)
    K["q3_vs_q2_per_day_pct"] = round(100 * (K["q3_per_day"] / K["q2_per_day"] - 1), 1)
    K["q3_ex_giant_vs_q2_per_day_pct"] = round(100 * (K["q3_ex_giant_per_day"] / K["q2_per_day"] - 1), 1)
    months = {}
    for m, (a, b) in {"Apr": (4, 30), "May": (5, 31), "Jun": (6, 30), "Jul": (7, 31),
                      "Aug": (8, 31), "Sep": (9, 12)}.items():
        s = q(rows, dt.date(2026, a, 1), dt.date(2026, a, b))
        months[m] = dict(revenue=round(sum(r["total"] for r in s), 2), days=b,
                         per_day=round(sum(r["total"] for r in s) / b, 2), orders=len(s))
    K["months"] = months
    jul_aug = months["Jul"]["revenue"] + months["Aug"]["revenue"]
    K["jul_aug_per_day"] = round(jul_aug / 62, 2)
    K["jul_aug_per_day_ex_giant"] = round((jul_aug - giant["total"]) / 62, 2)
    K["sep_vs_julaug_ex_giant_pct"] = round(100 * (months["Sep"]["per_day"] / K["jul_aug_per_day_ex_giant"] - 1), 1)
    # discount Simpson
    def aov(s):
        return (round(mean(r["total"] for r in s), 2), round(median(r["total"] for r in s), 2), len(s))
    K["aov_overall"] = dict(discounted=aov([r for r in rows if r["disc"] > 0]),
                            full_price=aov([r for r in rows if r["disc"] == 0]))
    K["aov_overall_ex_giant"] = dict(
        discounted=aov([r for r in rows if r["disc"] > 0]),
        full_price=aov([r for r in rows if r["disc"] == 0 and r["order_id"] != giant["order_id"]]))
    K["aov_by_channel"] = {}
    K["aov_by_channel_ex_giant"] = {}
    for ch in ["Direct", "Wholesale", "Marketplace"]:
        s = [r for r in rows if r["channel"] == ch]
        K["aov_by_channel"][ch] = dict(discounted=aov([r for r in s if r["disc"] > 0]),
                                       full_price=aov([r for r in s if r["disc"] == 0]))
        sx = [r for r in s if r["order_id"] != giant["order_id"]]
        K["aov_by_channel_ex_giant"][ch] = dict(discounted=aov([r for r in sx if r["disc"] > 0]),
                                                full_price=aov([r for r in sx if r["disc"] == 0]))
    K["discount_share_by_channel"] = {
        ch: round(100 * sum(1 for r in rows if r["channel"] == ch and r["disc"] > 0)
                  / sum(1 for r in rows if r["channel"] == ch), 1)
        for ch in ["Direct", "Wholesale", "Marketplace"]}
    # reps Q3
    def rep_totals(rs, keyf, datef):
        t = {}
        for r in rs:
            d = datef(r)
            if dt.date(2026, 7, 1) <= d <= END:
                t[keyf(r)] = round(t.get(keyf(r), 0) + float(r["total"] if "total" in r else r["order_total"]), 2)
        return dict(sorted(t.items(), key=lambda kv: -kv[1]))
    K["q3_rep_clean"] = rep_totals(rows, lambda r: r["rep"], lambda r: r["d"])
    exact_only, seenk = [], set()
    for row in raw:
        k = tuple(row[c] for c in COLS)
        if k not in seenk:
            seenk.add(k)
            exact_only.append(row)
    def fix_total(row):
        qty, price, disc = int(row["quantity"]), float(row["unit_price"]), int(row["discount_pct"])
        t = float(row["order_total"])
        return t / 100 if abs(t - total_of(qty, price, disc)) > 0.02 else t
    K["q3_rep_exact_dedupe_only"] = rep_totals(
        [dict(r, total=fix_total(r)) for r in exact_only], lambda r: r["sales_rep"].strip(),
        lambda r: parse_date_correct(r["order_date"]))
    K["q3_rep_raw"] = rep_totals([dict(r, total=fix_total(r)) for r in raw],
                                 lambda r: r["sales_rep"].strip(),
                                 lambda r: parse_date_correct(r["order_date"]))
    # naive totals: no dedupe, no cents fix, naive dates
    def naive_sum(a, b):
        return round(sum(float(r["order_total"]) for r in raw
                         if a <= parse_date_naive(r["order_date"]) <= b), 2)
    K["naive_q2_revenue"] = naive_sum(START, Q2_END)
    K["naive_q3_revenue_jul1_sep30"] = naive_sum(dt.date(2026, 7, 1), dt.date(2026, 9, 30))
    K["naive_sep_revenue"] = naive_sum(dt.date(2026, 9, 1), dt.date(2026, 9, 30))
    # decoys
    K["bundle_orders"] = sum(1 for r in rows if r["sku"].strip() == BUNDLE[0])
    K["bundle_same_day_clusters"] = {
        d: sum(1 for r in rows if r["sku"].strip() == BUNDLE[0] and str(r["d"]) == d)
        for d in ["2026-05-08", "2026-08-14"]}
    K["pair"] = [(r["order_id"], r["sku"], r["total"]) for r in rows
                 if r["customer_id"] == "C1042" and str(r["d"]) == "2026-06-17"]
    K["near_dup_ids"] = sorted({r["order_id"] for r in raw if r["sku"].endswith(" ")})
    return K, rows


def validate(K):
    ok = []
    ok.append(K["q3_ex_giant_vs_q2_per_day_pct"] <= -3)
    ok.append(K["q3_vs_q2_per_day_pct"] >= 3)
    for ch in ["Direct", "Wholesale", "Marketplace"]:
        for key in ["aov_by_channel", "aov_by_channel_ex_giant"]:
            c = K[key][ch]
            ok.append(c["discounted"][0] < c["full_price"][0])
            ok.append(c["discounted"][1] < c["full_price"][1])
    for key in ["aov_overall", "aov_overall_ex_giant"]:
        ok.append(K[key]["discounted"][0] > 1.3 * K[key]["full_price"][0])
        ok.append(K[key]["discounted"][1] > K[key]["full_price"][1])
    persons = lambda t: [k for k in t if k in REPS]
    ok.append(persons(K["q3_rep_clean"])[0] == "Priya Nair")
    pc = K["q3_rep_clean"]
    ok.append(pc["Priya Nair"] >= 1.04 * pc[persons(pc)[1]])
    ok.append(persons(K["q3_rep_exact_dedupe_only"])[0] == "Marcus Lee")
    ok.append(persons(K["q3_rep_raw"])[0] == "Marcus Lee")
    ok.append(abs(K["sep_vs_julaug_ex_giant_pct"]) <= 10)
    ok.append(K["cents_rows"] >= 8)
    ok.append(K["exact_duplicate_rows"] == 14 and K["near_duplicate_rows"] == 6)
    ok.append(300 <= K["raw_rows"] <= 600)
    ok.append(K["date_max"] == str(END))
    ok.append(len(K["pair"]) == 2)
    return all(ok)


def main():
    seed = 1
    while True:
        orders, out, _ = gen(seed)
        tmp = [dict(r) for r in out]
        K, _ = analyze(tmp)
        if validate(K):
            break
        seed += 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(out)
    K, _ = analyze(load(OUT))
    assert validate(K)
    K["seed"] = seed
    print(json.dumps(K, indent=1, default=str))


if __name__ == "__main__":
    main()
