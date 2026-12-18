import csv
import math
import os
import random
import string
from datetime import datetime, timedelta

random.seed(505)
HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT = datetime(2025, 12, 15, 8, 0, 0)
PROMO_START = datetime(2025, 10, 1)


def poisson(lam):
    limit = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= random.random()
        if p <= limit:
            return k
        k += 1


def rid(prefix, n=8):
    return prefix + "".join(random.choices(string.ascii_lowercase + string.digits, k=n))


COUNTRIES = ["US"] * 12 + ["GB"] * 2 + ["DE"] * 2 + ["CA"] * 2 + ["AU"] + ["FR"]
FIRST = ["ana", "ben", "chloe", "dev", "emma", "farid", "gus", "hana", "ivan", "june", "kai", "lena"]
LAST = ["ortiz", "patel", "nguyen", "smith", "kim", "rossi", "meyer", "khan", "lopez", "brown"]


def email():
    return "%s.%s%d@%s" % (random.choice(FIRST), random.choice(LAST), random.randint(1, 99),
                           random.choice(["gmail.com", "outlook.com", "icloud.com", "fastmail.com", "hey.com"]))


def refund_prob(created, plan, promo):
    if created < PROMO_START:
        return 0.04 if plan == "monthly" else 0.06
    if plan == "monthly":
        return 0.06
    return 0.30 if promo == "ANNUAL20" else 0.10


charges = []
d = datetime(2025, 8, 1)
while d < datetime(2025, 12, 15):
    for _ in range(poisson(3.0)):
        created = d + timedelta(seconds=random.randint(6 * 3600, 23 * 3600))
        annual_share = 0.20 if created < PROMO_START else 0.50
        plan = "annual" if random.random() < annual_share else "monthly"
        promo = ""
        if plan == "annual" and created >= PROMO_START and random.random() < 0.75:
            promo = "ANNUAL20"
        elif plan == "monthly" and random.random() < 0.12:
            promo = "WELCOME10"
        cust = rid("cus_")
        em = email()
        charges.append({"created": created, "plan": plan, "promo": promo, "cust": cust,
                        "email": em, "renewal": False})
        if plan == "monthly" and random.random() < 0.25:
            ren = created + timedelta(days=30)
            if ren < EXPORT:
                charges.append({"created": ren, "plan": plan, "promo": "", "cust": cust,
                                "email": em, "renewal": True})
    d += timedelta(days=1)

rows = []
for c in charges:
    amount = {"monthly": 49.00, "annual": 468.00}[c["plan"]]
    if c["promo"] == "ANNUAL20":
        amount = 374.40
    elif c["promo"] == "WELCOME10":
        amount = 44.10
    status, refund_amt, refunded_at = "succeeded", "N/A", ""
    if random.random() < 0.04:
        status = "failed"
    elif random.random() < refund_prob(c["created"], c["plan"], c["promo"]):
        lag = min(30, 1 + int(random.expovariate(1.0 / 9)))
        when = c["created"] + timedelta(days=lag, seconds=random.randint(0, 40000))
        if when <= EXPORT:
            if random.random() < 0.2:
                status, refund_amt = "partially_refunded", "%.2f" % (amount / 2)
            else:
                status, refund_amt = "refunded", "%.2f" % amount
            refunded_at = when.strftime("%Y-%m-%d %H:%M:%S")
    rows.append({"id": rid("ch_"), "created": c["created"], "cust": c["cust"], "email": c["email"],
                 "plan": c["plan"], "promo": c["promo"], "amount": "%.2f" % amount,
                 "status": status, "refund": refund_amt, "refunded_at": refunded_at,
                 "country": random.choice(COUNTRIES)})

for i in range(14):
    created = datetime(2025, 10, 3) + timedelta(days=random.randint(0, 6),
                                                seconds=random.randint(9 * 3600, 17 * 3600))
    rows.append({"id": rid("ch_"), "created": created, "cust": "cus_test_%02d" % (i + 1),
                 "email": "qa+refundtest@ourco.com", "plan": "monthly", "promo": "",
                 "amount": "1.00", "status": "refunded", "refund": "1.00",
                 "refunded_at": created.strftime("%Y-%m-%d %H:%M:%S"), "country": "US"})

rows.sort(key=lambda r: r["created"])
eligible = [r for r in rows if datetime(2025, 10, 15) <= r["created"] < datetime(2025, 12, 1)
            and r["status"] != "failed" and not r["cust"].startswith("cus_test")]
refunded = [r for r in eligible if r["status"] in ("refunded", "partially_refunded")]
others = [r for r in eligible if r not in refunded]
dups = random.sample(others, 12) + random.sample(refunded, 3)

final = []
for r in rows:
    final.append(r)
    if any(r is x for x in dups):
        copy = dict(r)
        copy["created"] = r["created"] + timedelta(seconds=random.randint(1, 3))
        copy["email"] = random.choice([r["email"].upper(), r["email"] + " "])
        final.append(copy)

with open(os.path.join(HERE, "data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["charge_id", "created_at", "customer_id", "customer_email", "plan", "promo_code",
                "amount", "currency", "status", "refund_amount", "refunded_at", "country"])
    for r in final:
        w.writerow([r["id"], r["created"].strftime("%Y-%m-%d %H:%M:%S"), r["cust"], r["email"],
                    r["plan"], r["promo"], r["amount"], "usd", r["status"], r["refund"],
                    r["refunded_at"], r["country"]])
