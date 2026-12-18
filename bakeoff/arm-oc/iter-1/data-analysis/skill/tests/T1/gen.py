import csv
import math
import os
import random
from datetime import date, timedelta

random.seed(101)
HERE = os.path.dirname(os.path.abspath(__file__))


def poisson(lam):
    limit = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= random.random()
        if p <= limit:
            return k
        k += 1


CHANGE = date(2025, 3, 1)
START = date(2025, 1, 2)
END = date(2025, 4, 11)

PRICES = {
    "Starter Kit": (120.00, 130.00),
    "Pro Kit": (280.00, 302.00),
    "Add-on Pack": (45.00, 49.00),
}
PRODUCT_WEIGHTS = [("Starter Kit", 5), ("Pro Kit", 3), ("Add-on Pack", 2)]
QTY = {
    "Starter Kit": [1, 1, 2, 2, 3, 4],
    "Pro Kit": [1, 1, 1, 2, 3],
    "Add-on Pack": [1, 2, 2, 3, 4, 6],
}
REGION_LABELS = {
    "NA": ["North America"] * 5 + ["NA"] * 3 + ["N. America", "north america"],
    "EMEA": ["EMEA"] * 9 + ["Emea"],
    "APAC": ["APAC"],
}


def pick_weighted(pairs):
    total = sum(w for _, w in pairs)
    r = random.uniform(0, total)
    acc = 0
    for item, w in pairs:
        acc += w
        if r <= acc:
            return item
    return pairs[-1][0]


rows = []
d = START
while d <= END:
    lam = 5.0 if d.weekday() < 5 else 1.5
    if d >= CHANGE:
        lam *= 0.93
    for _ in range(poisson(lam)):
        product = pick_weighted(PRODUCT_WEIGHTS)
        price = PRICES[product][1 if d >= CHANGE else 0]
        qty = random.choice(QTY[product])
        disc = random.choice([0] * 14 + [5] * 3 + [10] * 3)
        region_key = pick_weighted([("NA", 60), ("EMEA", 25), ("APAC", 15)])
        channel = pick_weighted([("Web", 50), ("Sales Rep", 30), ("Partner Portal", 20)])
        rows.append({
            "date": d, "region": random.choice(REGION_LABELS[region_key]),
            "channel": channel, "product": product, "qty": qty,
            "unit_price": price, "discount_pct": disc,
            "customer_id": "C-%04d" % random.randint(1000, 1199),
        })
    if d == date(2025, 2, 18):
        rows.append({"date": d, "region": "North America", "channel": "Sales Rep",
                     "product": "Starter Kit", "qty": 400, "unit_price": 120.00,
                     "discount_pct": 25, "customer_id": "C-2040"})
    if d == date(2025, 2, 20):
        for _ in range(3):
            rows.append({"date": d, "region": "North America", "channel": "Sales Rep",
                         "product": "Starter Kit", "qty": 10, "unit_price": 120.00,
                         "discount_pct": 10, "customer_id": "C-2040"})
    d += timedelta(days=1)

out = []
for i, r in enumerate(rows):
    total = round(r["qty"] * r["unit_price"] * (1 - r["discount_pct"] / 100.0), 2)
    if r["channel"] == "Partner Portal":
        ds = r["date"].strftime("%m/%d/%Y")
    else:
        ds = r["date"].strftime("%Y-%m-%d")
    out.append([
        "SO-%05d" % (20001 + i), ds, r["region"], r["channel"], r["product"],
        r["qty"], "%.2f" % r["unit_price"], r["discount_pct"], "%.2f" % total,
        r["customer_id"],
    ])

block = [
    row for row, r in zip(out, rows)
    if date(2025, 3, 10) <= r["date"] <= date(2025, 3, 14)
]
out.extend(block)

with open(os.path.join(HERE, "data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "order_date", "region", "channel", "product", "qty",
                "unit_price", "discount_pct", "order_total", "customer_id"])
    w.writerows(out)
