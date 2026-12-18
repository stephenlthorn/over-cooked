import csv
import math
import os
import random
from datetime import date, timedelta

SEED = 309
random.seed(SEED)
HERE = os.path.dirname(os.path.abspath(__file__))
LAUNCH = date(2025, 10, 15)


def poisson(lam):
    limit = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= random.random()
        if p <= limit:
            return k
        k += 1


COMPANY_POOL = ["initech.io", "globex.com", "umbrella.co", "hooli.com", "piedpiper.net",
                "wonka.biz", "stark-ind.com", "wayne-ent.com", "soylent.org", "vandelay.co",
                "dundermifflin.com", "cyberdyne.ai", "oscorp.com", "tyrell.co", "massive-dyn.com",
                "aperture.io", "blackmesa.org", "gringotts.co", "monsters-inc.com", "acmecorp.com"]
PERSONAL = ["gmail.com"] * 8 + ["outlook.com"] * 3 + ["yahoo.com"] * 2 + ["proton.me"]
COUNTRIES = ["US"] * 9 + ["UK"] * 2 + ["DE"] * 2 + ["IN"] * 3 + ["BR"] * 2 + ["CA"] * 2

P_ACT = {("Enterprise Trial", 1): 0.72, ("Enterprise Trial", 2): 0.79,
         ("Self-Serve", 1): 0.31, ("Self-Serve", 2): 0.42}
MEAN_DAYS = {1: 3.5, 2: 2.5}

users = []
d = date(2025, 9, 1)
while d <= date(2025, 11, 10):
    version = 2 if d >= LAUNCH else 1
    for _ in range(poisson(6.8)):
        p_ent = 0.55 if version == 1 else 0.20
        seg = "Enterprise Trial" if random.random() < p_ent else "Self-Serve"
        if seg == "Self-Serve" and random.random() < 0.6:
            domain = random.choice(PERSONAL)
        else:
            domain = random.choice(COMPANY_POOL)
        users.append({"date": d, "version": version, "seg": seg, "domain": domain,
                      "internal": False})
    d += timedelta(days=1)

for i in range(11):
    users.append({"date": LAUNCH + timedelta(days=i), "version": 2, "seg": "Self-Serve",
                  "domain": "ourco.com", "internal": True})

users.sort(key=lambda u: u["date"])
rows = []
for i, u in enumerate(users):
    if u["internal"]:
        activated = True
        days = random.choice([0, 0, 1])
        sessions = random.randint(20, 40)
    else:
        activated = random.random() < P_ACT[(u["seg"], u["version"])]
        if activated:
            days = 14
            while days > 13:
                days = int(random.expovariate(1.0 / MEAN_DAYS[u["version"]]))
            sessions = random.randint(4, 20)
        else:
            days = None
            sessions = poisson(1.5)
    rows.append(["U%05d" % (40001 + i), u["domain"], u["date"].strftime("%Y-%m-%d"),
                 "v%d" % u["version"], u["seg"], random.choice(COUNTRIES),
                 "Y" if activated else "N", days if activated else 999, sessions])

with open(os.path.join(HERE, "data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["user_id", "email_domain", "signup_date", "onboarding_version", "segment",
                "country", "activated_14d", "days_to_activate", "sessions_first_7d"])
    w.writerows(rows)
