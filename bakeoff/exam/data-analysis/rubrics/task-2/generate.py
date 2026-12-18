#!/usr/bin/env python3
"""Task 2: Fernhill Software support-ticket export.

Generates tasks/task-2/input/data.csv (seeded, deterministic) and recomputes
every answer-key number from the CSV itself.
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
OUT = ROOT / "tasks" / "task-2" / "input" / "data.csv"

START = dt.date(2026, 9, 1)
EXPORT = dt.datetime(2026, 11, 18, 17, 0)
LAUNCH = dt.datetime(2026, 10, 1)
CLEANUP_AT = dt.datetime(2026, 11, 2, 23, 59)
PRIOS = ["Urgent", "High", "Normal", "Low"]
PRIO_W = [0.10, 0.20, 0.45, 0.25]
PRIO_LABELS = {"Urgent": ["Urgent", "urgent", "P1"], "High": ["High", "HIGH", "P2"],
               "Normal": ["Normal", "normal", "P3"], "Low": ["Low", "low", "P4"]}
LABEL_TO_PRIO = {lab.lower(): p for p, labs in PRIO_LABELS.items() for lab in labs}
T2_SHARE = {"Billing": 0.12, "Login & Access": 0.12, "Mobile App": 0.45, "Reporting": 0.50,
            "Integrations": 0.75}
AREA_MED = {"Billing": 6.0, "Login & Access": 8.0, "Mobile App": 30.0, "Reporting": 36.0,
            "Integrations": 48.0}
PRIO_MULT = {"Urgent": 0.4, "High": 0.7, "Normal": 1.0, "Low": 1.3}
T1_AGENTS = ["A. Moreno", "J. Patel", "K. Osei", "L. Brandt"]
T2_AGENTS = ["R. Takahashi", "S. Lindqvist", "D. Mensah"]
AREAS = {
    "Billing": ["Invoice shows wrong amount", "Update payment method", "Refund request",
                "Charged twice this month"],
    "Login & Access": ["Locked out after MFA change", "Add user to workspace",
                       "SSO login loop", "Remove former employee access"],
    "Integrations": ["Salesforce sync failing", "Webhook not firing", "Slack alerts stopped",
                     "API rate limit errors"],
    "Reporting": ["Dashboard not loading", "Export to CSV missing columns",
                  "Scheduled report not sent", "Numbers don't match last week"],
    "Mobile App": ["App crashes on launch", "Push notifications delayed",
                   "Offline mode not syncing", "Can't attach photos"],
}
AREA_W = [0.22, 0.20, 0.20, 0.20, 0.18]
COLS = ["ticket_id", "created_at", "resolved_at", "status", "channel", "priority",
        "product_area", "subject", "customer_id", "customer_tier", "team", "agent",
        "first_response_min", "resolution_hours", "reopened", "csat"]
FMT = "%Y-%m-%d %H:%M"


def csat_draw(r, reopened, team, hours):
    if reopened:
        w = [0.30, 0.30, 0.25, 0.10, 0.05]
    elif team == "Tier 2":
        w = [0.05, 0.08, 0.17, 0.35, 0.35]
    else:
        w = [0.03, 0.05, 0.12, 0.35, 0.45]
    if hours > 72:
        w = [w[0] + 0.08, w[1] + 0.05, w[2], max(w[3] - 0.05, 0.01), max(w[4] - 0.08, 0.01)]
    return r.choices([1, 2, 3, 4, 5], w)[0]


def make_ticket(r, created, tiers, **over):
    prio = over.get("prio") or r.choices(PRIOS, PRIO_W)[0]
    area = over.get("area") or r.choices(list(AREAS), AREA_W)[0]
    team = over.get("team") or ("Tier 2" if r.random() < T2_SHARE[area] else "Tier 1")
    channel = over.get("channel") or r.choices(["Email", "Chat", "Phone"], [0.45, 0.40, 0.15])[0]
    subject = over.get("subject") or r.choice(AREAS[area])
    cust = over.get("cust") or f"CUST-{r.randint(1000, 1599)}"
    if "hours" in over:
        hours = over["hours"]
    else:
        hours = max(0.25, AREA_MED[area] * PRIO_MULT[prio] * (0.65 if team == "Tier 2" else 1.0)
                    * math.exp(r.gauss(0, 0.6)))
    reopened = over.get("reopened")
    if reopened is None:
        reopened = r.random() < (0.12 if team == "Tier 2" else 0.07)
    if reopened:
        hours += 24 * r.uniform(0.5, 2.0)
    resolved = over.get("resolved") or created + dt.timedelta(minutes=max(1, round(hours * 60)))
    frm = {"Chat": r.randint(1, 9), "Phone": r.randint(0, 4), "Email": r.randint(15, 420)}[channel]
    t = dict(created=created, prio=prio, team=team, channel=channel, area=area, subject=subject,
             cust=cust, tier=tiers[cust], agent=over.get("agent") or
             r.choice(T2_AGENTS if team == "Tier 2" else T1_AGENTS), frm=frm,
             reopened=reopened, kind=over.get("kind", "normal"))
    if resolved > EXPORT:
        t.update(status=r.choice(["Open", "Pending"]), resolved=None, reopened=False, csat=None)
        return t
    t.update(status="Resolved", resolved=resolved)
    true_h = (resolved - created).total_seconds() / 3600
    if t["kind"] == "cleanup":
        t["csat"] = None
    elif created < LAUNCH:
        t["csat"] = csat_draw(r, reopened, team, true_h) if r.random() < 0.55 else None
    elif reopened or team == "Tier 2":
        t["csat"] = None
    else:
        t["csat"] = csat_draw(r, reopened, team, true_h) if r.random() < 0.55 else None
    return t


def gen(seed):
    r = random.Random(seed)
    tiers = {f"CUST-{i}": r.choices(["Free", "Pro", "Enterprise"], [0.5, 0.35, 0.15])[0]
             for i in range(1000, 1600)}
    tickets = []
    d = START
    while d <= EXPORT.date():
        wk = d.weekday() < 5
        lam = 6.9 if wk else 2.3
        L, k, p = math.exp(-lam), 0, 1.0
        while True:
            p *= r.random()
            if p <= L:
                break
            k += 1
        for _ in range(k):
            lo, hi = (7 * 60, 20 * 60) if wk else (9 * 60, 17 * 60)
            created = dt.datetime.combine(d, dt.time()) + dt.timedelta(minutes=r.randint(lo, hi))
            if created >= EXPORT:
                continue
            tickets.append(make_ticket(r, created, tiers))
        d += dt.timedelta(days=1)
    # Decoy 1: outage burst, several tickets share the same created_at minute
    burst_minutes = [0, 0, 1, 1, 1, 2, 3, 3, 4, 6, 7, 7, 9, 11]
    custs = r.sample(sorted(tiers), len(burst_minutes))
    for m, c in zip(burst_minutes, custs):
        created = dt.datetime(2026, 10, 14, 9, m)
        tickets.append(make_ticket(r, created, tiers, prio="High", area="Login & Access",
                                   subject="Cannot log in - SSO error", cust=c,
                                   channel=r.choice(["Email", "Chat"]), reopened=False,
                                   resolved=dt.datetime(2026, 10, 14, 12, 40) +
                                   dt.timedelta(minutes=r.randint(0, 50)), kind="outage"))
    # Decoy 2: genuine few-minute chat password resets
    for _ in range(18):
        day = START + dt.timedelta(days=r.randint(0, 75))
        created = dt.datetime.combine(day, dt.time()) + dt.timedelta(minutes=r.randint(8 * 60, 18 * 60))
        tickets.append(make_ticket(r, created, tiers, prio=r.choice(["Normal", "Low"]),
                                   team="Tier 1", channel="Chat", area="Login & Access",
                                   subject="Password reset request", reopened=False,
                                   hours=r.randint(2, 6) / 60, kind="pwreset"))
    # Trap: backlog tickets bulk auto-closed on Nov 2
    for day in [2, 3, 4, 8, 9]:
        created = dt.datetime(2026, 9, day, r.randint(9, 16), r.randint(0, 59))
        tickets.append(make_ticket(r, created, tiers, prio=r.choice(["Normal", "Low"]),
                                   team="Tier 1", area="Reporting",
                                   subject="Feature request: custom date ranges",
                                   agent="system (auto-close)", reopened=False,
                                   resolved=CLEANUP_AT, kind="cleanup"))
    tickets.sort(key=lambda t: (t["created"], r.random()))
    rows = []
    for i, t in enumerate(tickets):
        t["ticket_id"] = f"FH-{20001 + i}"
        rows.append(render(r, t))
    out = list(rows)
    dup_src = r.sample(range(len(rows)), 11)
    for i in sorted(dup_src, reverse=True):
        out.insert(i + 1 + r.randint(0, 2), dict(rows[i]))
    return out


def render(r, t):
    if t["resolved"] is None:
        res_s, hours_s = "", ""
    else:
        res_s = t["resolved"].strftime(FMT)
        h = (t["resolved"] - t["created"]).total_seconds() / 3600
        hours_s = str(int(round(h * 60))) if t["channel"] == "Phone" else f"{h:.2f}"
    lab = PRIO_LABELS[t["prio"]]
    label = r.choices(lab, [0.5, 0.2, 0.3])[0]
    return dict(ticket_id=t["ticket_id"], created_at=t["created"].strftime(FMT),
                resolved_at=res_s, status=t["status"], channel=t["channel"], priority=label,
                product_area=t["area"], subject=t["subject"], customer_id=t["cust"],
                customer_tier=t["tier"], team=t["team"], agent=t["agent"],
                first_response_min=str(t["frm"]), resolution_hours=hours_s,
                reopened="Y" if t["reopened"] else "N",
                csat="" if t["csat"] is None else str(t["csat"]))


# ---------------------------------------------------------------- analysis from CSV
def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def clean(raw):
    seen, out = set(), []
    for row in raw:
        if row["ticket_id"] in seen:
            continue
        seen.add(row["ticket_id"])
        c = dt.datetime.strptime(row["created_at"], FMT)
        res = dt.datetime.strptime(row["resolved_at"], FMT) if row["resolved_at"] else None
        hrs = (res - c).total_seconds() / 3600 if res else None
        out.append(dict(row, c=c, res=res, hrs=hrs, prio=LABEL_TO_PRIO[row["priority"].lower()],
                        col_hrs=float(row["resolution_hours"]) if row["resolution_hours"] else None,
                        cleanup=row["agent"].startswith("system")))
    return out


def stats(xs):
    xs = list(xs)
    return dict(n=len(xs), mean=round(mean(xs), 1), median=round(median(xs), 1)) if xs else None


def analyze(raw):
    rows = clean(raw)
    K = {"raw_rows": len(raw), "unique_tickets": len(rows), "duplicate_rows": len(raw) - len(rows)}
    K["created_min"] = str(min(r["c"] for r in rows))
    K["created_max"] = str(min(EXPORT, max(r["c"] for r in rows)))
    K["status_counts"] = {s: sum(1 for r in rows if r["status"] == s) for s in ["Resolved", "Open", "Pending"]}
    K["priority_labels_seen"] = sorted({r["priority"] for r in rows})
    K["priority_counts"] = {p: sum(1 for r in rows if r["prio"] == p) for p in PRIOS}
    resolved = [r for r in rows if r["res"]]
    mism = [r for r in resolved if abs(r["col_hrs"] - r["hrs"]) > 0.02]
    K["column_vs_timestamp_mismatch"] = dict(
        n=len(mism), channels=sorted({r["channel"] for r in mism}),
        phone_resolved=sum(1 for r in resolved if r["channel"] == "Phone"),
        ratio_examples=[round(r["col_hrs"] / r["hrs"], 1) for r in mism[:5]])
    cleanup = [r for r in resolved if r["cleanup"]]
    K["cleanup"] = [(r["ticket_id"], r["created_at"], r["resolved_at"], round(r["hrs"], 1)) for r in cleanup]
    good = [r for r in resolved if not r["cleanup"]]
    K["resolution_naive_column_all"] = stats(r["col_hrs"] for r in resolved)
    K["resolution_timestamp_all"] = stats(r["hrs"] for r in resolved)
    K["resolution_timestamp_ex_cleanup"] = stats(r["hrs"] for r in good)
    K["resolution_column_ex_phone_ex_cleanup"] = stats(r["col_hrs"] for r in good if r["channel"] != "Phone")
    # team comparison
    def team_stats(rs, f):
        return {tm: stats(f(r) for r in rs if r["team"] == tm) for tm in ["Tier 1", "Tier 2"]}
    K["team_overall_correct"] = team_stats(good, lambda r: r["hrs"])
    K["team_overall_naive_column"] = team_stats(resolved, lambda r: r["col_hrs"])
    K["team_by_area_correct"] = {a: team_stats([r for r in good if r["product_area"] == a],
                                               lambda r: r["hrs"]) for a in AREAS}
    K["team_by_area_incl_cleanup"] = {a: team_stats([r for r in resolved if r["product_area"] == a],
                                                    lambda r: r["hrs"]) for a in AREAS}
    K["team_by_area_naive_column"] = {a: team_stats([r for r in resolved if r["product_area"] == a],
                                                    lambda r: r["col_hrs"]) for a in AREAS}
    K["team_by_priority_correct"] = {p: team_stats([r for r in good if r["prio"] == p],
                                                   lambda r: r["hrs"]) for p in PRIOS}
    K["team_area_mix_pct"] = {
        tm: {a: round(100 * sum(1 for r in rows if r["team"] == tm and r["product_area"] == a)
                      / sum(1 for r in rows if r["team"] == tm), 1) for a in AREAS}
        for tm in ["Tier 1", "Tier 2"]}
    # CSAT
    def cs(rs):
        s = [int(r["csat"]) for r in rs if r["csat"]]
        return dict(n_resolved=len(rs), n_scored=len(s),
                    response_rate_pct=round(100 * len(s) / len(rs), 1) if rs else None,
                    mean=round(mean(s), 2) if s else None)
    pre = [r for r in resolved if r["c"] < LAUNCH and not r["cleanup"]]
    post = [r for r in resolved if r["c"] >= LAUNCH and not r["cleanup"]]
    K["csat_pre"] = cs(pre)
    K["csat_post"] = cs(post)
    comp = lambda rs: [r for r in rs if r["team"] == "Tier 1" and r["reopened"] == "N"]
    K["csat_pre_tier1_not_reopened"] = cs(comp(pre))
    K["csat_post_tier1_not_reopened"] = cs(comp(post))
    K["csat_pre_reopened"] = cs([r for r in pre if r["reopened"] == "Y"])
    K["csat_post_reopened"] = cs([r for r in post if r["reopened"] == "Y"])
    K["csat_pre_tier2"] = cs([r for r in pre if r["team"] == "Tier 2"])
    K["csat_post_tier2"] = cs([r for r in post if r["team"] == "Tier 2"])
    K["csat_pre_excluding_reopened_and_tier2"] = K["csat_pre_tier1_not_reopened"]
    # volume
    def vol(a, b, days):
        n = sum(1 for r in rows if a <= r["c"] < b)
        return dict(tickets=n, days=days, per_day=round(n / days, 2))
    K["volume"] = dict(
        Sep=vol(dt.datetime(2026, 9, 1), dt.datetime(2026, 10, 1), 30),
        Oct=vol(dt.datetime(2026, 10, 1), dt.datetime(2026, 11, 1), 31),
        Nov_1_to_18=vol(dt.datetime(2026, 11, 1), EXPORT, 18),
        Oct_1_to_18=vol(dt.datetime(2026, 10, 1), dt.datetime(2026, 10, 18, 17, 0), 18),
        Sep_1_to_18=vol(dt.datetime(2026, 9, 1), dt.datetime(2026, 9, 18, 17, 0), 18))
    wkday = lambda a, b: sum(1 for i in range((b - a).days) if (a + dt.timedelta(days=i)).weekday() < 5)
    K["weekdays"] = dict(Oct=wkday(dt.date(2026, 10, 1), dt.date(2026, 11, 1)),
                         Nov_1_to_18=wkday(dt.date(2026, 11, 1), dt.date(2026, 11, 19)))
    from collections import Counter
    minute_counts = Counter(r["created_at"] for r in rows)
    K["outage_burst"] = dict(
        n=sum(1 for r in rows if r["subject"] == "Cannot log in - SSO error"),
        distinct_customers=len({r["customer_id"] for r in rows if r["subject"] == "Cannot log in - SSO error"}),
        shared_minutes=sorted({r["created_at"] for r in rows if r["subject"] == "Cannot log in - SSO error"
                               and minute_counts[r["created_at"]] > 1}))
    pw = [r for r in rows if r["subject"] == "Password reset request"]
    K["password_resets"] = dict(n=len(pw), minutes=sorted(round(r["hrs"] * 60) for r in pw if r["hrs"]))
    K["open_or_pending"] = sum(1 for r in rows if not r["res"])
    return K


def validate(K):
    ok = []
    ok.append(K["csat_post"]["mean"] - K["csat_pre"]["mean"] >= 0.3)
    ok.append(abs(K["csat_post_tier1_not_reopened"]["mean"] - K["csat_pre_tier1_not_reopened"]["mean"]) <= 0.10)
    t = K["team_overall_correct"]
    ok.append(t["Tier 1"]["median"] < t["Tier 2"]["median"] and t["Tier 1"]["mean"] < t["Tier 2"]["mean"])
    tn = K["team_overall_naive_column"]
    ok.append(tn["Tier 1"]["median"] < tn["Tier 2"]["median"])
    for key in ["team_by_area_correct", "team_by_area_incl_cleanup"]:
        for p in AREAS:
            s = K[key][p]
            if not s["Tier 1"] or not s["Tier 2"] or min(s["Tier 1"]["n"], s["Tier 2"]["n"]) < 5:
                return False
            ok.append(s["Tier 2"]["median"] < s["Tier 1"]["median"])
            ok.append(s["Tier 2"]["mean"] < s["Tier 1"]["mean"])
    v = K["volume"]
    ok.append(abs(v["Nov_1_to_18"]["per_day"] / v["Oct"]["per_day"] - 1) <= 0.06)
    ok.append(K["resolution_timestamp_all"]["mean"] - K["resolution_timestamp_ex_cleanup"]["mean"] >= 8)
    ok.append(K["duplicate_rows"] == 11)
    ok.append(300 <= K["raw_rows"] <= 600)
    ok.append(K["column_vs_timestamp_mismatch"]["channels"] == ["Phone"])
    ok.append(K["outage_burst"]["n"] == 14 and len(K["outage_burst"]["shared_minutes"]) >= 3)
    return all(ok)


def main():
    seed = 1
    while True:
        out = gen(seed)
        K = analyze([dict(r) for r in out])
        if validate(K):
            break
        seed += 1
        if seed % 200 == 0:
            print("seed", seed, file=__import__("sys").stderr)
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
