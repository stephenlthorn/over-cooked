import csv
import math
import os
import random
from datetime import date, timedelta

random.seed(404)
HERE = os.path.dirname(os.path.abspath(__file__))

REGIONS = [("NA", 43), ("EMEA", 25), ("APAC", 15), ("LATAM", 13), ("ANZ", 4)]
LABELS = {
    "NA": ["North America"] * 5 + ["NA"] * 3 + ["N. America", "north america"],
    "EMEA": ["EMEA"] * 7 + ["Emea"] * 2 + ["EMEA "],
    "APAC": ["APAC"],
    "LATAM": ["LATAM"] * 4 + ["Latin America"],
    "ANZ": ["ANZ"],
}
OWNERS = {
    "NA": ["Rachel Boone", "Marcus Hale", "Tina Okafor", "Jeff Castillo", "Dina Frost"],
    "EMEA": ["Priya Raman", "Lukas Brandt", "Claire Dubois"],
    "APAC": ["Kenji Mori", "Wei Zhang"],
    "LATAM": ["Camila Duarte", "Diego Reyes"],
    "ANZ": ["Hamish Reid", "Olivia Tran"],
}
MEDIAN_WON = {"NA": 16000, "EMEA": 15000, "APAC": 12000, "LATAM": 9000, "ANZ": 13000}
A = ["Blue", "Northern", "Apex", "Summit", "Harbor", "Cobalt", "Ridge", "Meridian", "Pioneer", "Vertex"]
B = ["Logistics", "Health", "Retail", "Foods", "Energy", "Systems", "Media", "Capital", "Labs", "Works"]
ACCOUNTS = ["%s %s" % (a, b) for a in A for b in B]
random.shuffle(ACCOUNTS)
ACCOUNTS = ACCOUNTS[:110]
SOURCES = ["Inbound", "Outbound", "Partner", "Event", "Referral"]
LINES = ["Platform", "Platform", "Add-on", "Services"]


def pick(pairs):
    total = sum(w for _, w in pairs)
    r = random.uniform(0, total)
    acc = 0
    for k, w in pairs:
        acc += w
        if r <= acc:
            return k
    return pairs[-1][0]


def rand_date():
    return date(2025, 7, 1) + timedelta(days=random.randint(0, 91))


rows = []
for i in range(340):
    reg = pick(REGIONS)
    won = random.random() < 0.40
    median = MEDIAN_WON[reg] * (1.0 if won else 1.3)
    amount = random.lognormvariate(math.log(median), 0.55)
    amount = max(1500, int(round(amount / 50.0)) * 50)
    legacy = random.random() < 0.16
    rows.append({
        "region": random.choice(LABELS[reg]), "owner": random.choice(OWNERS[reg]),
        "stage": "Closed Won" if won else "Closed Lost", "close": rand_date(),
        "amount": amount, "legacy": legacy, "account": random.choice(ACCOUNTS),
        "line": random.choice(LINES), "source": random.choice(SOURCES),
    })

rows.append({"region": "EMEA", "owner": "Priya Raman", "stage": "Closed Won",
             "close": date(2025, 9, 12), "amount": 410000, "legacy": False,
             "account": "Northwind Logistics", "line": "Platform", "source": "Partner"})

rows.sort(key=lambda r: r["close"])
with open(os.path.join(HERE, "data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["opportunity_id", "account_name", "owner", "region", "stage", "close_date",
                "amount", "currency", "product_line", "lead_source", "created_via"])
    for i, r in enumerate(rows):
        amt = r["amount"] * 100 if r["legacy"] else r["amount"]
        w.writerow(["OPP-%05d" % (70001 + i), r["account"], r["owner"], r["region"], r["stage"],
                    r["close"].strftime("%Y-%m-%d"), amt, "USD", r["line"], r["source"],
                    "API import (legacy)" if r["legacy"] else "CRM UI"])
