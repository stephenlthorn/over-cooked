#!/usr/bin/env python3
"""Task 3: Northgrove Boards product-usage export (monthly account snapshots).

Generates tasks/task-3/input/data.csv (seeded, deterministic) and recomputes
every answer-key number from the CSV itself.
Run: python3 generate.py
"""
import csv
import json
import random
import datetime as dt
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tasks" / "task-3" / "input" / "data.csv"

MONTHS = ["2026-07", "2026-08", "2026-09", "2026-10"]
PERIOD_END = {"2026-07": "2026-07-31", "2026-08": "2026-08-31", "2026-09": "2026-09-30",
              "2026-10": "2026-10-15"}
DAYS = {"2026-07": 31, "2026-08": 31, "2026-09": 30, "2026-10": 15}
MOBILE_SHARE = {"2026-07": 0.10, "2026-08": 0.16, "2026-09": 0.26, "2026-10": 0.36}
# (plan, ai_user, n_accounts, n_churned)
COHORTS = [("Free", True, 8, 3), ("Free", False, 52, 16),
           ("Team", True, 22, 3), ("Team", False, 28, 3),
           ("Business", True, 25, 2), ("Business", False, 13, 1)]
REGIONS = ["NA", "EMEA", "APAC"]
ADJ = ["Amber", "Birch", "Cobalt", "Driftwood", "Ember", "Fable", "Granite", "Harbor", "Indigo",
       "Juniper", "Kestrel", "Lumen", "Maple", "Nimbus", "Onyx", "Pine", "Quarry", "Rowan",
       "Saffron", "Tidal", "Umber", "Vale", "Willow", "Yarrow", "Zephyr", "Copper", "Slate",
       "Meadow", "Cedar", "Larch"]
NOUN = ["Design", "Labs", "Partners", "Collective", "Works", "Studio", "Group", "Analytics",
        "Health", "Legal", "Media", "Robotics", "Foods", "Architects", "Logistics"]
COLS = ["account_id", "account_name", "plan", "region", "signup_date", "month", "period_end",
        "seats", "active_users", "sessions", "avg_session_length", "telemetry_source",
        "ai_assist_used", "churned"]


def gen(seed):
    r = random.Random(seed)
    names = set()
    accounts = []
    for plan, ai, n, nchurn in COHORTS:
        churn_flags = [True] * nchurn + [False] * (n - nchurn)
        r.shuffle(churn_flags)
        for ch in churn_flags:
            while True:
                nm = f"{r.choice(ADJ)} {r.choice(NOUN)}"
                if nm not in names and nm != "Bluefin Studio":
                    break
            names.add(nm)
            accounts.append(dict(plan=plan, ai=ai, churn=ch, name=nm))
    r.shuffle(accounts)
    # Decoy 1: two different companies named Bluefin Studio
    team_idx = next(i for i, a in enumerate(accounts) if a["plan"] == "Team" and not a["churn"])
    free_idx = next(i for i, a in enumerate(accounts) if a["plan"] == "Free" and not a["churn"]
                    and not a["ai"])
    accounts[team_idx]["name"] = "Bluefin Studio"
    accounts[free_idx]["name"] = "Bluefin Studio"
    # Outlier: one huge Business account
    orbis = next(i for i, a in enumerate(accounts) if a["plan"] == "Business" and a["ai"] and not a["churn"])
    accounts[orbis]["name"] = "Orbis Health Systems"
    # Decoy 2: dormant but still-paying accounts (zero usage, not churned)
    dormant = [i for i, a in enumerate(accounts) if a["plan"] == "Team" and not a["ai"]
               and not a["churn"] and a["name"] != "Bluefin Studio"][:4]
    rows = []
    ids = list(range(1001, 1001 + len(accounts)))
    r.shuffle(ids)
    for i, a in enumerate(accounts):
        a["id"] = f"NG-{ids[i]}"
        a["region"] = r.choice(REGIONS)
        a["signup"] = dt.date(2023, 1, 1) + dt.timedelta(days=r.randint(0, 1250))
        if a["name"] == "Bluefin Studio" and a["plan"] == "Free":
            a["region"], a["signup"] = "EMEA", dt.date(2025, 11, 3)
        if a["name"] == "Bluefin Studio" and a["plan"] == "Team":
            a["region"], a["signup"] = "NA", dt.date(2024, 3, 18)
        if a["plan"] == "Free":
            seats = 5
            base = r.randint(1, 5)
        elif a["plan"] == "Team":
            seats = r.randint(5, 50)
            base = max(2, round(seats * r.uniform(0.6, 0.9)))
        else:
            seats = r.randint(25, 300)
            base = max(5, round(seats * r.uniform(0.5, 0.85)))
        if i == orbis:
            seats, base = 5000, 4800
        sess_per_user = r.uniform(12, 20)
        sess_len = max(8.0, r.gauss(22, 5))
        last = len(MONTHS) - 1
        if a["churn"]:
            last = r.choice([1, 2, 3])
        ai_start = r.randint(1, last) if a["ai"] else None
        mobile = False
        for m_i in range(last + 1):
            m = MONTHS[m_i]
            if not mobile and r.random() < (MOBILE_SHARE[m] - (MOBILE_SHARE[MONTHS[m_i - 1]] if m_i else 0)) / \
                    (1 - (MOBILE_SHARE[MONTHS[m_i - 1]] if m_i else 0)):
                mobile = True
            au = max(1, round(base * r.uniform(0.95, 1.05))) if i != orbis else r.randint(4760, 4840)
            blank = False
            if a["plan"] == "Free" and m_i >= 2 and r.random() < 0.85:
                blank = True
            elif r.random() < 0.02:
                blank = True
            sl = sess_len * r.uniform(0.95, 1.05)
            sessions = round(au * sess_per_user * r.uniform(0.95, 1.05) * DAYS[m] / 30.5)
            if i in dormant:
                au, sessions = 0, 0
            row = dict(account_id=a["id"], account_name=a["name"], plan=a["plan"],
                       region=a["region"], signup_date=a["signup"].isoformat(), month=m,
                       period_end=PERIOD_END[m], seats=str(seats),
                       ai_assist_used="Y" if (ai_start is not None and m_i >= ai_start) else "N",
                       churned="Y" if (a["churn"] and m_i == last) else "N",
                       telemetry_source="mobile_sdk" if mobile else "web_v2")
            if blank:
                row.update(active_users="", sessions="", avg_session_length="")
            elif au == 0:
                row.update(active_users="0", sessions="0", avg_session_length="")
            else:
                row.update(active_users=str(au), sessions=str(sessions),
                           avg_session_length=str(round(sl * 60)) if mobile else f"{sl:.1f}")
            rows.append(row)
    rows.sort(key=lambda x: (x["month"], x["account_id"]))
    out = list(rows)
    dup_src = r.sample(range(len(rows)), 14)
    exact, near = dup_src[:8], dup_src[8:]
    for i in sorted(exact, reverse=True):
        out.insert(i + 1, dict(rows[i]))
    for k, i in enumerate(near):
        nd = dict(rows[i])
        nd["account_name"] = nd["account_name"].upper() if k % 2 == 0 else nd["account_name"] + " "
        out.insert(min(len(out), out.index(rows[i]) + r.randint(5, 40)), nd)
    return out


# ---------------------------------------------------------------- analysis from CSV
def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def num(s):
    return float(s) if s != "" else None


def clean(raw):
    seen, out = set(), []
    for row in raw:
        k = (row["account_id"], row["month"])
        if k in seen:
            continue
        seen.add(k)
        sl = num(row["avg_session_length"])
        if sl is not None and row["telemetry_source"] == "mobile_sdk":
            sl = sl / 60
        out.append(dict(row, au=num(row["active_users"]), sess=num(row["sessions"]), sl_min=sl,
                        sl_raw=num(row["avg_session_length"])))
    return out


def r2(x):
    return round(x, 2)


def analyze(raw):
    rows = clean(raw)
    K = {"raw_rows": len(raw), "unique_account_months": len(rows),
         "duplicate_rows": len(raw) - len(rows)}
    exact = len(raw) - len({tuple(r[c] for c in COLS) for r in raw})
    K["exact_duplicate_rows"] = exact
    K["near_duplicate_rows"] = K["duplicate_rows"] - exact
    accts = {}
    for row in rows:
        a = accts.setdefault(row["account_id"], dict(plan=row["plan"], ai=False, churn=False,
                                                     name=row["account_name"].strip()))
        a["ai"] |= row["ai_assist_used"] == "Y"
        a["churn"] |= row["churned"] == "Y"
    K["distinct_accounts"] = len(accts)
    K["accounts_by_plan"] = {p: sum(1 for a in accts.values() if a["plan"] == p)
                             for p in ["Free", "Team", "Business"]}
    def churn(group):
        n = len(group)
        c = sum(1 for a in group if a["churn"])
        return dict(accounts=n, churned=c, churn_pct=round(100 * c / n, 1))
    A = list(accts.values())
    K["churn_ai_overall"] = churn([a for a in A if a["ai"]])
    K["churn_nonai_overall"] = churn([a for a in A if not a["ai"]])
    K["churn_all"] = churn(A)
    K["churn_by_plan"] = {p: dict(ai=churn([a for a in A if a["plan"] == p and a["ai"]]),
                                  non_ai=churn([a for a in A if a["plan"] == p and not a["ai"]]),
                                  ai_adoption_pct=round(100 * sum(1 for a in A if a["plan"] == p and a["ai"])
                                                        / sum(1 for a in A if a["plan"] == p), 1))
                          for p in ["Free", "Team", "Business"]}
    # active users
    def au_stats(rs):
        xs = [r["au"] for r in rs if r["au"] is not None]
        return dict(n_reported=len(xs), n_rows=len(rs), mean=r2(mean(xs)), median=median(xs))
    K["active_users_by_month"] = {}
    for m in MONTHS:
        rs = [r for r in rows if r["month"] == m]
        rs_x = [r for r in rs if r["account_name"].strip() != "Orbis Health Systems"]
        K["active_users_by_month"][m] = dict(
            all=au_stats(rs), ex_orbis=au_stats(rs_x),
            blank_pct_by_plan={p: round(100 * sum(1 for r in rs if r["plan"] == p and r["au"] is None)
                                        / sum(1 for r in rs if r["plan"] == p), 1)
                               for p in ["Free", "Team", "Business"]})
    orbis = [r for r in rows if r["account_name"].strip() == "Orbis Health Systems"]
    K["orbis"] = dict(account_id=orbis[0]["account_id"], active_users=[r["au"] for r in orbis])
    def lfl(m1, m2, ex_orbis):
        a = {r["account_id"]: r["au"] for r in rows if r["month"] == m1 and r["au"] is not None}
        b = {r["account_id"]: r["au"] for r in rows if r["month"] == m2 and r["au"] is not None}
        ids = [i for i in a if i in b and not (ex_orbis and i == K["orbis"]["account_id"])]
        sa, sb = sum(a[i] for i in ids), sum(b[i] for i in ids)
        return dict(accounts=len(ids), total_m1=sa, total_m2=sb, pct_change=round(100 * (sb / sa - 1), 1),
                    mean_m1=r2(sa / len(ids)), mean_m2=r2(sb / len(ids)))
    K["active_users_like_for_like_aug_sep"] = lfl("2026-08", "2026-09", False)
    K["active_users_like_for_like_aug_sep_ex_orbis"] = lfl("2026-08", "2026-09", True)
    K["active_users_like_for_like_jul_sep_ex_orbis"] = lfl("2026-07", "2026-09", True)
    K["active_users_team_business_by_month_ex_orbis"] = {
        m: au_stats([r for r in rows if r["month"] == m and r["plan"] != "Free"
                     and r["account_name"].strip() != "Orbis Health Systems"]) for m in MONTHS}
    # session length
    K["session_length_by_month"] = {}
    for m in MONTHS:
        rs = [r for r in rows if r["month"] == m and r["sl_raw"] is not None]
        K["session_length_by_month"][m] = dict(
            raw_mean=r2(mean(r["sl_raw"] for r in rs)),
            corrected_mean_min=r2(mean(r["sl_min"] for r in rs)),
            corrected_median_min=r2(median(r["sl_min"] for r in rs)),
            web_only_mean_min=r2(mean(r["sl_min"] for r in rs if r["telemetry_source"] == "web_v2")),
            mobile_rows=sum(1 for r in rs if r["telemetry_source"] == "mobile_sdk"), rows=len(rs),
            mobile_raw_min_max=[min((r["sl_raw"] for r in rs if r["telemetry_source"] == "mobile_sdk"), default=None),
                                max((r["sl_raw"] for r in rs if r["telemetry_source"] == "mobile_sdk"), default=None)])
    # sessions per day per active user (accounts reporting)
    K["sessions"] = {}
    for m in MONTHS:
        rs = [r for r in rows if r["month"] == m and r["sess"] is not None]
        tot = sum(r["sess"] for r in rs)
        aus = sum(r["au"] for r in rs)
        K["sessions"][m] = dict(total=tot, days=DAYS[m], per_day=r2(tot / DAYS[m]),
                                per_active_user_per_day=round(tot / aus / DAYS[m], 3) if aus else None)
    K["period_end_values"] = sorted({r["period_end"] for r in rows})
    K["bluefin"] = sorted({(r["account_id"], r["plan"], r["region"], r["signup_date"]) for r in rows
                           if r["account_name"].strip().lower() == "bluefin studio"})
    K["dormant_rows"] = sorted({(r["account_id"], r["plan"], r["month"]) for r in rows
                                if r["active_users"] == "0"})
    K["near_dup_examples"] = sorted({(r["account_id"], r["month"], r["account_name"]) for r in raw
                                     if r["account_name"] != r["account_name"].strip()
                                     or (r["account_name"].isupper() and len(r["account_name"]) > 3)})
    return K


def validate(K):
    ok = []
    sl = K["session_length_by_month"]
    c = [sl[m]["corrected_mean_min"] for m in MONTHS]
    raw = [sl[m]["raw_mean"] for m in MONTHS]
    ok.append(max(c) / min(c) <= 1.05)
    ok.append(all(raw[i] < raw[i + 1] for i in range(3)))
    au = K["active_users_by_month"]
    ok.append(au["2026-09"]["ex_orbis"]["mean"] > 1.25 * au["2026-08"]["ex_orbis"]["mean"])
    ok.append(abs(K["active_users_like_for_like_aug_sep_ex_orbis"]["pct_change"]) <= 3)
    ok.append(abs(K["active_users_like_for_like_aug_sep"]["pct_change"]) <= 3)
    s = K["sessions"]
    ok.append(abs(s["2026-10"]["per_active_user_per_day"] / s["2026-09"]["per_active_user_per_day"] - 1) <= 0.05)
    ok.append(K["exact_duplicate_rows"] == 8 and K["near_duplicate_rows"] == 6)
    ok.append(300 <= K["raw_rows"] <= 600)
    for p, v in K["churn_by_plan"].items():
        ok.append(v["ai"]["churn_pct"] >= v["non_ai"]["churn_pct"])
    ok.append(K["churn_ai_overall"]["churn_pct"] < K["churn_nonai_overall"]["churn_pct"] - 5)
    return all(ok)


def main():
    seed = 1
    while True:
        out = gen(seed)
        K = analyze([dict(r) for r in out])
        if validate(K):
            break
        seed += 1
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(out)
    K = analyze(load(OUT))
    assert validate(K)
    K["seed"] = seed
    print(json.dumps(K, indent=1, default=str))


if __name__ == "__main__":
    main()
