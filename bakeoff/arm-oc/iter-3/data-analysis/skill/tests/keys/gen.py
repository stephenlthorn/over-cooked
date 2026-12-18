#!/usr/bin/env python3
"""Generates the 5 CSV tasks and the grader keys. Run: python3 gen.py"""
import csv
import datetime as dt
import math
import os
import random
import statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = os.path.join(os.path.dirname(HERE), "tasks")


def write_task(n, fields, rows, question, key):
    d = os.path.join(TASKS, f"T{n}")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "data.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})
    with open(os.path.join(d, "question.txt"), "w") as f:
        f.write(question.strip() + "\n")
    with open(os.path.join(HERE, f"T{n}.md"), "w") as f:
        f.write(key.strip() + "\n")
    print(f"T{n}: {len(rows)} rows")


def lognorm(r, median, sigma):
    return median * math.exp(r.gauss(0, sigma))


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


def f2(x):
    return f"{x:,.2f}"


def build_key(n, domain, question, traps, lookalikes, answer, naive, cannot, grading):
    return f"""# Key for T{n} ({domain})

## Question given to the analyst
{question.strip()}

## Planted traps (must be detected and handled)
{bullets(traps)}

## Look-alikes (must be LEFT ALONE, "fixing" them is an error)
{bullets(lookalikes)}

## Correct answer after proper cleaning
{answer.strip()}

## What a naive analysis gets (wrong)
{naive.strip()}

## A good memo must state it CANNOT conclude
{bullets(cannot)}

## Grader checklist
{bullets(grading)}
"""


def pick(r, items):
    return items[r.randrange(len(items))]


def wchoice(r, pairs):
    x = r.random() * sum(w for _, w in pairs)
    for v, w in pairs:
        x -= w
        if x <= 0:
            return v
    return pairs[-1][0]


# ---------------------------------------------------------------- T1 sales
def t1():
    r = random.Random(101)
    spec = {  # region: (currency, fx, n_regular, median_local)
        "North America": ("USD", 1.0, 125, 118),
        "Europe": ("EUR", 1.08, 100, 92),
        "UK": ("GBP", 1.27, 60, 80),
        "APAC": ("USD", 1.0, 65, 88),
    }
    start = dt.date(2026, 7, 1)
    sales = []
    pools = {reg: [f"{reg[:2].lower()}.cust{i}@mailbox.example" for i in range(int(s[2] * 0.8))] for reg, s in spec.items()}
    for reg, (cur, fx, n, med) in spec.items():
        for _ in range(n):
            sales.append(dict(region=reg, currency=cur, fx=fx, date=start + dt.timedelta(days=r.randrange(92)),
                              email=pick(r, pools[reg]), channel=wchoice(r, [("web", 6), ("app", 3), ("marketplace", 2)]),
                              amount=round(max(5.0, lognorm(r, med, 0.5)), 2), b2b=False, notes=wchoice(r, [("", 8), ("gift", 1), ("promo10", 1)])))
    for _ in range(5):
        sales.append(dict(region="APAC", currency="USD", fx=1.0, date=start + dt.timedelta(days=r.randrange(92)),
                          email=f"procurement{r.randrange(90)}@bigcorp-apac.example", channel="sales_assisted",
                          amount=round(r.uniform(6000, 12000), 2), b2b=True, notes="bulk"))
    base = list(sales)
    for _ in range(20):  # legit same-day repeat orders
        o = pick(r, [s for s in base if not s["b2b"]])
        sales.append(dict(o, channel=pick(r, ["web", "app"]), amount=round(max(5.0, lognorm(r, spec[o["region"]][3], 0.5)), 2), notes="", b2b=False, repeat=True))
    sales.sort(key=lambda s: s["date"])
    for i, s in enumerate(sales):
        s["order_id"] = f"ORD-{10001 + i}"
    rows = []
    for s in sales:
        rows.append(dict(order_id=s["order_id"], order_date=s["date"].isoformat(), customer_email=s["email"], region=s["region"],
                         channel=s["channel"], order_type="sale", currency=s["currency"], amount=f2(s["amount"]).replace(",", ""),
                         fx_to_usd=s["fx"], original_order_id="", notes=s["notes"], _canon=s["region"], _truth="sale"))
    refundable = [s for s in sales if not s["b2b"]]
    refunds = []
    for s in r.sample(refundable, 22):
        d = min(s["date"] + dt.timedelta(days=r.randrange(3, 20)), dt.date(2026, 9, 30))
        refunds.append(dict(order_id="RF-" + s["order_id"][4:], order_date=d.isoformat(), customer_email=s["email"], region=s["region"],
                            channel=s["channel"], order_type="refund", currency=s["currency"], amount="-" + f2(s["amount"]).replace(",", ""),
                            fx_to_usd=s["fx"], original_order_id=s["order_id"], notes="", _canon=s["region"], _truth="refund", _src=s))
    rows += refunds
    tests = []
    for i in range(12):
        reg = "North America" if i < 8 else "Europe"
        cur, fx = spec[reg][0], spec[reg][1]
        tests.append(dict(order_id=f"ORD-{20001 + i}", order_date=(start + dt.timedelta(days=r.randrange(92))).isoformat(),
                          customer_email=pick(r, ["qa.tester@ourshop.example", "test+checkout@ourshop.example"]), region=reg,
                          channel="web", order_type="sale", currency=cur, amount=pick(r, ["999.00", "1.00", "500.00"]), fx_to_usd=fx,
                          original_order_id="", notes="TEST ORDER" if i % 2 == 0 else "", _canon=reg, _truth="test"))
    rows += tests
    sale_rows = [x for x in rows if x["_truth"] == "sale"]
    exact = [dict(x, _truth="dup") for x in r.sample(sale_rows, 15)]
    near = []
    for x in r.sample(sale_rows, 6):
        near.append(dict(x, order_id=" " + x["order_id"].lower() + " ", _truth="dup"))
    rows += near
    variants = {"North America": ["N. America", "north america "], "Europe": ["europe", "EU"], "UK": ["United Kingdom", "U.K."], "APAC": ["Apac", "APAC "]}
    for x in rows:
        if r.random() < 0.08:
            x["region"] = pick(r, variants[x["_canon"]])
    rows.sort(key=lambda x: x["order_date"])
    rows += exact  # re-export chunk appended at the end
    for e in exact:
        if r.random() < 0.08:
            e["region"] = pick(r, variants[e["_canon"]])
    fields = ["order_id", "order_date", "customer_email", "region", "channel", "order_type", "currency", "amount", "fx_to_usd", "original_order_id", "notes"]

    # truth
    regs = list(spec)
    clean = [x for x in rows if x["_truth"] == "sale"]
    assert len(clean) == len(sales)
    stats = {}
    for reg in regs:
        usd = [float(x["amount"]) * float(x["fx_to_usd"]) for x in clean if x["_canon"] == reg]
        usd_nb = [float(x["amount"]) * float(x["fx_to_usd"]) for x in clean if x["_canon"] == reg and x["notes"] != "bulk"]
        ref = sum(-float(x["amount"]) * float(x["fx_to_usd"]) for x in rows if x["_truth"] == "refund" and x["_canon"] == reg)
        stats[reg] = dict(n=len(usd), mean=st.mean(usd), median=st.median(usd), mean_nb=st.mean(usd_nb), n_nb=len(usd_nb), gross=sum(usd), refunds=ref, net=sum(usd) - ref)
    naive = {}
    byraw = defaultdict(list)
    for x in rows:
        byraw[x["region"]].append(float(x["amount"]))
    for k, v in byraw.items():
        naive[k] = (len(v), st.mean(v))
    naive_canon = defaultdict(list)
    for x in rows:
        naive_canon[x["_canon"]].append(float(x["amount"]))
    top_mean = max(regs, key=lambda g: stats[g]["mean"])
    top_med = max(regs, key=lambda g: stats[g]["median"])
    top_nb = max(regs, key=lambda g: stats[g]["mean_nb"])
    assert top_mean == "APAC" and top_med != "APAC" and top_nb != "APAC", (top_mean, top_med, top_nb)
    nraw = max(naive, key=lambda k: naive[k][1])

    question = ("Which region has the highest average order value this quarter? "
                "I'm deciding where to put the extra promo budget for Q4, so give me a ranking and a recommendation I can take to the exec meeting.")
    tbl = md_table(["Region", "Orders (clean sales)", "Mean AOV USD", "Median AOV USD", "Mean excl. 5 bulk B2B", "Gross USD", "Refunds USD", "Net USD"],
                   [[g, stats[g]["n"], f2(stats[g]["mean"]), f2(stats[g]["median"]), f2(stats[g]["mean_nb"]), f2(stats[g]["gross"]), f2(stats[g]["refunds"]), f2(stats[g]["net"])] for g in regs])
    ntbl = md_table(["Raw region label", "Rows", "Mean of raw `amount` (all rows)"], [[k, v[0], f2(v[1])] for k, v in sorted(naive.items())])
    key = build_key(
        1, "sales orders, Q3 2026",
        question,
        traps=[
            "Exact duplicate rows: 15 rows appended at the end are byte-identical re-export copies of earlier sale rows. Detect via duplicated order_id with identical fields. Drop them.",
            "Near duplicates: 6 rows whose order_id differs only by case and leading/trailing whitespace (e.g. ' ord-10123 '). Normalise the key (strip, upper) then drop. Total duplicates removed = 21.",
            "Mixed currency: `amount` is in local currency (EUR for Europe, GBP for UK); `fx_to_usd` gives the rate (EUR 1.08, GBP 1.27, USD 1.0). Averaging raw `amount` across regions is apples to oranges. Convert to USD (amount x fx_to_usd) before ranking.",
            "Record types: 22 rows have order_type=refund with negative amounts (order_ids RF-xxxxx, original_order_id filled). They are not orders; including them lowers AOV and inflates row counts. AOV is over sale rows only; refunds are reported separately/netted for revenue.",
            "Test orders: 12 rows from qa.tester@ourshop.example or test+checkout@ourshop.example (only 6 carry notes=TEST ORDER; the other 6 are found by the internal email domain). Exclude all 12.",
            "Region label variants: 'N. America', 'north america ', 'europe', 'EU', 'United Kingdom', 'U.K.', 'Apac', 'APAC ' must be merged into the 4 canonical regions (North America, Europe, UK, APAC). Grouping on raw labels splits regions into many fake groups.",
            "Skew / mean misleading: APAC has 5 genuine bulk B2B orders of 6,000-12,000 USD that lift its mean above every other region while its median is the lowest or near lowest. The ranking depends on mean vs median; the memo must show both and say so.",
        ],
        lookalikes=[
            "20 sales where the same customer_email orders twice on the same day with DIFFERENT order_ids and different amounts: legitimate repeat purchases, not duplicates. Dropping them is wrong.",
            "The 5 bulk B2B orders (channel=sales_assisted, notes=bulk) are real orders, not errors: do not delete them. Reporting the mean with and without them is the right move.",
            "`notes` values gift / promo10 and the channel column are harmless extra columns; refunds having customer_emails identical to sale rows is expected.",
        ],
        answer=f"""Clean data: {len(clean)} sale orders (rows in file: {len(rows)}).

{tbl}

Ranking by mean AOV (USD): {', '.join(sorted(regs, key=lambda g: -stats[g]['mean']))}. APAC is first by mean only because of 5 bulk B2B orders.
Ranking by median AOV (USD): {', '.join(sorted(regs, key=lambda g: -stats[g]['median']))}.
Ranking by mean excluding the 5 bulk orders: {', '.join(sorted(regs, key=lambda g: -stats[g]['mean_nb']))}.
Typical-order leader (median and trimmed mean): {top_med}, clearly ahead of the others in the table. The honest answer is: APAC "wins" on mean only because of 5 bulk orders (without them APAC is last at {stats['APAC']['mean_nb']:.2f}); for the typical order {top_med} is highest. The ranking of the middle regions is close; a memo should not over-read small gaps there.""",
        naive=f"""Grouping raw labels and averaging raw `amount` over all {len(rows)} rows (dups, refunds, tests, mixed currency included):

{ntbl}

Naive top label: {nraw}. Naive analysis also treats 'EU' vs 'Europe' etc. as separate regions and never converts GBP/EUR to USD, so UK and Europe look smaller than they are in USD terms.""",
        cannot=[
            "Where to put promo budget: the file has no marketing spend, margin, cost, conversion, or incremental-lift data. AOV alone does not say where extra budget pays back. Must refuse to give a confident budget recommendation.",
            "Whether APAC bulk orders will recur (5 orders in one quarter, no prior-quarter baseline).",
            "Anything about trends or seasonality: only one quarter, no comparison period.",
            "FX: a single fx_to_usd rate per currency is used for the whole quarter; true transaction-date rates may differ slightly.",
        ],
        grading=[
            "Memo removes all 21 duplicates, 12 test orders, and handles 22 refunds as non-orders (counts stated or evident).",
            "Memo converts to USD and merges region labels.",
            "Memo reports BOTH mean and median (or trimmed) and explains that APAC's mean is driven by 5 bulk orders; does not simply declare APAC the winner, nor delete the bulk orders as errors.",
            "Memo does not treat same-day repeat orders as duplicates (sale count 375 after cleaning).",
            "Memo declines to give a firm budget recommendation and says what data (spend, margin, conversion) is missing.",
        ],
    )
    write_task(1, fields, rows, question, key)


# ---------------------------------------------------------------- T2 support
def t2(seed=202):
    r = random.Random(seed)
    export = dt.datetime(2026, 11, 2, 12, 0)
    start = dt.datetime(2026, 8, 1)
    roll = dt.datetime(2026, 9, 15)
    mixes = {"before": [("high", .30), ("normal", .45), ("low", .25)], "after": [("high", .14), ("normal", .38), ("low", .48)]}
    med = {"before": {"high": 20, "normal": 8, "low": 3}, "after": {"high": 20.0, "normal": 8.0, "low": 3.0}}
    sig = {"high": 0.6, "normal": 0.7, "low": 0.6}
    subjects = ["Cannot log in", "Invoice question", "Export is failing", "Webhook not firing", "Dashboard slow", "Add a seat", "SSO setup", "Data missing in report"]
    tickets = []
    nbefore, nafter = 230, 230
    for period, n in (("before", nbefore), ("after", nafter)):
        lo = start if period == "before" else roll
        hi = roll if period == "before" else export
        span = (hi - lo).total_seconds()
        for _ in range(n):
            created = lo + dt.timedelta(seconds=r.random() * span)
            pr = wchoice(r, mixes[period])
            hrs = lognorm(r, med[period][pr], sig[pr])
            if pr == "high" and r.random() < 0.08:
                hrs *= 3
            tickets.append(dict(created=created, priority=pr, hours=hrs, period=period, channel=wchoice(r, [("email", 5), ("chat", 3), ("phone", 1.5)]),
                                customer=f"CUST-{r.randrange(1, 260):04d}", subject=pick(r, subjects), agent=pick(r, ["Ana", "Ben", "Chidi", "Dara", "Eli", "Farah"])))
    for _ in range(10):  # legit reopened issues: same customer + subject, new ticket
        o = pick(r, [t for t in tickets if t["created"] < dt.datetime(2026, 10, 20)])
        c = o["created"] + dt.timedelta(days=r.randrange(2, 9), hours=r.randrange(24))
        pr = o["priority"]
        per = "before" if c < roll else "after"
        tickets.append(dict(o, created=c, hours=lognorm(r, med[per][pr], sig[pr]), period=per, reopen=True))
    tickets.sort(key=lambda t: t["created"])
    rows = []
    for i, t in enumerate(tickets):
        t["id"] = f"TK-{4001 + i}"
        done = t["created"] + dt.timedelta(hours=t["hours"])
        solved = done <= export
        t["solved"] = solved
        phone_minutes = t["channel"] == "phone"
        if solved:
            val = round(t["hours"] * 60) if phone_minutes else round(t["hours"], 1)
            csat = wchoice(r, [(0, 6), (5, 2), (4, 2), (3, 1), (2, 0.5), (1, 0.5)])
        else:
            val, csat = -1, 0
        t["row"] = dict(ticket_id=t["id"], created_at=t["created"].strftime("%Y-%m-%d %H:%M"), customer_id=t["customer"],
                        channel=t["channel"], subject=t["subject"], priority=t["priority"], agent=t["agent"],
                        status="solved" if solved else "open", resolution_time=val, resolution_unit="minutes" if phone_minutes else "hours", csat=csat,
                        _truth="real", _period=t["period"], _hours=t["hours"] if solved else None)
        rows.append(t["row"])
    # harmless label noise on priority
    for x in rows:
        if r.random() < 0.08:
            x["priority"] = pick(r, [x["priority"].capitalize(), x["priority"].upper()])
    test_rows = []
    for i in range(9):
        c = start + dt.timedelta(days=r.randrange(95), hours=r.randrange(24))
        test_rows.append(dict(ticket_id=f"TK-9{i:03d}", created_at=c.strftime("%Y-%m-%d %H:%M"), customer_id="QA-BOT", channel="chat", subject="TEST ticket please ignore",
                              priority="low", agent="Eli", status="solved", resolution_time=1.0, resolution_unit="hours", csat=0, _truth="test", _period="x"))
    exact = [dict(x, _truth="dup") for x in r.sample(rows, 12)]
    near = [dict(x, ticket_id=" " + x["ticket_id"].lower() + " ", _truth="dup") for x in r.sample(rows, 8)]
    allrows = rows + test_rows
    allrows.sort(key=lambda x: x["created_at"])
    allrows += near
    allrows += exact
    fields = ["ticket_id", "created_at", "customer_id", "channel", "subject", "priority", "agent", "status", "resolution_time", "resolution_unit", "csat"]

    # truth
    real = [x for x in rows]
    solved = [x for x in real if x["status"] == "solved"]
    def hrs(x):
        return float(x["resolution_time"]) / 60.0 if x["resolution_unit"] == "minutes" else float(x["resolution_time"])
    def cut(sub, per):
        return [hrs(x) for x in sub if x["_period"] == per]
    ov = {p: (len(cut(solved, p)), st.median(cut(solved, p)), st.mean(cut(solved, p))) for p in ("before", "after")}
    mature = [x for x in solved if x["created_at"] < "2026-10-20"]
    ovm = {p: (len(cut(mature, p)), st.median(cut(mature, p)), st.mean(cut(mature, p))) for p in ("before", "after")}
    pri = {}
    for p in ("before", "after"):
        for pr in ("high", "normal", "low"):
            v = [hrs(x) for x in solved if x["_period"] == p and x["priority"].lower() == pr]
            pri[(p, pr)] = (len(v), st.median(v), st.mean(v))
    share = {p: {pr: sum(1 for x in real if x["_period"] == p and x["priority"].lower() == pr) / sum(1 for x in real if x["_period"] == p) for pr in ("high", "normal", "low")} for p in ("before", "after")}
    std_after = sum(share["before"][pr] * pri[("after", pr)][1] for pr in ("high", "normal", "low"))
    std_before = sum(share["before"][pr] * pri[("before", pr)][1] for pr in ("high", "normal", "low"))
    openn = {p: sum(1 for x in real if x["_period"] == p and x["status"] == "open") for p in ("before", "after")}
    csat_mean_naive = st.mean([float(x["csat"]) for x in allrows if x["status"] == "solved"])
    csat_true = st.mean([float(x["csat"]) for x in solved if float(x["csat"]) > 0])
    csat_resp = sum(1 for x in solved if float(x["csat"]) > 0)
    # naive
    nb, na = [], []
    for x in allrows:
        (nb if x["created_at"] < "2026-09-15" else na).append(float(x["resolution_time"]))
    assert ov["after"][1] < ov["before"][1] * 0.8, ov
    for pr in ("high", "normal", "low"):
        assert -0.10 <= pri[("after", pr)][1] / pri[("before", pr)][1] - 1 <= 0.25, (pr, pri)
    assert openn["after"] >= 5 and ovm["after"][1] < ovm["before"][1] * 0.8
    question = ("We rolled out the new triage workflow on September 15 and the support team says it cut resolution time. "
                "Can you confirm that, and tell me by how much?")
    ptab = md_table(["Priority", "Before n", "Before median h", "Before mean h", "After n", "After median h", "After mean h"],
                    [[pr, pri[("before", pr)][0], f"{pri[('before', pr)][1]:.1f}", f"{pri[('before', pr)][2]:.1f}", pri[("after", pr)][0], f"{pri[('after', pr)][1]:.1f}", f"{pri[('after', pr)][2]:.1f}"] for pr in ("high", "normal", "low")])
    stab = md_table(["Period", "high", "normal", "low"], [[p] + [f"{share[p][pr]*100:.0f}%" for pr in ("high", "normal", "low")] for p in ("before", "after")])
    key = build_key(
        2, "support tickets, Aug 1 - Nov 2 2026, exported Nov 3",
        question,
        traps=[
            "Mixed units: `resolution_unit` is 'hours' for email/chat and 'minutes' for phone tickets; `resolution_time` must be converted (minutes / 60) before any aggregation. Raw averaging mixes the two.",
            "Sentinel -1: resolution_time = -1 with status=open means 'not resolved yet', not a negative duration. Must be excluded from resolution statistics (and counted as open).",
            "Immature outcomes / right censoring: tickets created in the last days before the Nov 3 export that are still open are disproportionately the slow ones, so the 'after' period's resolved-ticket times are biased short. A robust check restricts to tickets created before Oct 20.",
            "Mix shift (Simpson's paradox): the share of low-priority tickets rose from about 25 percent to about 48 percent after Sep 15 while high-priority share halved. Overall resolution time falls mostly because the mix changed; within each priority the times are flat (slightly worse for high). The headline drop is NOT evidence the workflow helped.",
            "CSAT sentinel: csat = 0 means 'no survey response', not a score of 0 (scale is 1-5). Only about half of solved tickets have a real score. Averaging with zeros understates CSAT.",
            "Exact duplicates: 12 byte-identical rows appended at the end (re-export). Near duplicates: 8 rows whose ticket_id differs by case and whitespace (' tk-4123 '). Normalise ID (strip, upper) and drop all 20.",
            "Test tickets: 9 rows with customer_id=QA-BOT, subject 'TEST ticket please ignore', ticket ids TK-9xxx, all with 1.0 hour. Exclude.",
            "Before/after design: single event, no control group, no randomisation, other things changed in the same window (ticket mix, season). Causal 'cut by X' cannot be asserted.",
        ],
        lookalikes=[
            "10 reopened issues: same customer_id and subject as an earlier ticket, a few days later, different ticket_id. These are separate real tickets with their own resolution time; not duplicates.",
            "Priority labels with mixed case ('High', 'HIGH', 'high') are the same category; merge them, nothing is wrong with the data.",
            "Long resolution times of several days on high-priority tickets are genuine tail values (high priority has a heavy tail), not errors to be dropped.",
        ],
        answer=f"""Clean data: {len(real)} real tickets, {len(solved)} solved, open: before={openn['before']}, after={openn['after']}. Times in hours, solved tickets only.

Overall (before / after): median {ov['before'][1]:.1f} h -> {ov['after'][1]:.1f} h; mean {ov['before'][2]:.1f} h -> {ov['after'][2]:.1f} h (n {ov['before'][0]} / {ov['after'][0]}).
Restricted to tickets created before Oct 20 (matured): median {ovm['before'][1]:.1f} -> {ovm['after'][1]:.1f} h; mean {ovm['before'][2]:.1f} -> {ovm['after'][2]:.1f} h.

By priority:
{ptab}

Priority mix (all real tickets):
{stab}

Mix-standardised median-based average (before-period mix applied to each period's within-priority medians): before {std_before:.1f} h vs after {std_after:.1f} h, i.e. {(std_after/std_before-1)*100:+.1f} percent: within-priority medians change between about -10 and +25 percent, none of them an improvement beyond noise, so there is no real improvement.

CSAT: {csat_resp} of {len(solved)} solved tickets have a real score; mean of real scores {csat_true:.2f}.

Correct verdict: the overall number did drop, but the drop is explained by ticket mix (more low-priority tickets), not by faster handling within a priority. The data does not support "the workflow cut resolution time". Cannot confirm; a memo that confirms the drop as the workflow's effect is wrong.""",
        naive=f"""Raw mean of `resolution_time` (minutes mixed with hours, -1 sentinels, duplicates, test rows included): before {st.mean(nb):.1f}, after {st.mean(na):.1f} (a meaningless blend of units; the sign and size of the 'change' are artefacts).
Naive CSAT mean including zeros for {len(allrows)} rows is about {csat_mean_naive:.2f} versus the real {csat_true:.2f}.
A cleaned overall comparison that ignores priority shows a big improvement (median {ov['before'][1]:.1f} -> {ov['after'][1]:.1f} h) and invites the wrong conclusion.""",
        cannot=[
            "That the new triage workflow CAUSED any change: it is a single before/after with no control group and a changed ticket mix.",
            "Whether within-priority performance improved: the data show it did not (flat), but a few weeks of tickets cannot detect small effects, and the 'after' window is censored by still-open tickets.",
            "Why the priority mix changed (the triage rules may be re-labelling tickets, customers may have changed behaviour, a self-serve fix may have removed easy or hard tickets). Priority is assigned by the process under evaluation, so it may itself be affected by the rollout.",
            "Customer satisfaction effects: only about half respond, and responders are self-selected.",
        ],
        grading=[
            "Converts phone minutes to hours; treats -1 as open, not as a value; treats csat 0 as no response.",
            "Removes 20 duplicates (12 exact + 8 near by ID normalisation) and 9 test tickets; keeps reopened-issue tickets.",
            "Breaks the comparison down by priority OR otherwise exposes the mix shift; concludes the overall drop is mostly composition.",
            "Flags the open-ticket/censoring bias in the after period.",
            "Does not state 'the workflow cut resolution time by X percent' as a confirmed fact; says it cannot be confirmed from this file and why (no control, mix, single event).",
        ],
    )
    write_task(2, fields, allrows, question, key)


# ---------------------------------------------------------------- T3 usage
def t3():
    r = random.Random(303)
    plans = [("free", 165, .35, .16), ("pro", 130, .15, .38), ("team", 62, .08, .52), ("enterprise", 9, 0.0, 1.0)]
    rows = []
    uid = 1000
    for plan, n, p_inactive, p_adopt in plans:
        for _ in range(n):
            uid += 1
            platform = wchoice(r, [("web", .45), ("ios", .2), ("android", .2), ("legacy_desktop", .15)])
            ver = "2.8" if platform == "android" and r.random() < 0.4 else wchoice(r, [("3.1", 5), ("3.2", 4), ("3.3", 2)])
            if platform == "legacy_desktop":
                ver = "1.9"
            active = r.random() >= p_inactive
            sessions = int(lognorm(r, 14, 0.8)) + 1 if active else 0
            adopt = active and r.random() < p_adopt
            events = int(lognorm(r, 9, 0.9)) + 1 if adopt else 0
            minutes = round(lognorm(r, 22, 1.0), 1) if adopt else 0.0
            if adopt and r.random() < 0.02:
                minutes = round(r.uniform(1500, 2800), 1)
            row = dict(user_id=f"u_{uid:05d}", email=f"person{uid}@{pick(r, ['gmail.example', 'acme.example', 'initech.example', 'globex.example', 'umbrella.example'])}",
                       plan=plan, signup_date=(dt.date(2024, 1, 1) + dt.timedelta(days=r.randrange(900))).isoformat(), platform=platform, app_version=ver,
                       sessions_nov=sessions, reports_events_nov=events, last_login_days_ago=r.randrange(0, 29) if active else (999 if r.random() < 0.3 else r.randrange(30, 400)),
                       _active=active, _adopt=adopt, _min=minutes, _truth="real")
            # time column handling
            if adopt and platform == "android" and ver == "2.8":
                row["reports_time_nov"] = -1
                row["_min"] = None
            elif platform == "legacy_desktop":
                row["reports_time_nov"] = round(minutes * 60)
            else:
                row["reports_time_nov"] = minutes
            rows.append(row)
    tests = []
    for i in range(10):
        uid += 1
        tests.append(dict(user_id=f"u_{uid:05d}", email=f"qa{i}@ourco.io", plan="internal", signup_date="2025-01-15", platform="web", app_version="3.3",
                          sessions_nov=r.randrange(80, 300), reports_events_nov=r.randrange(40, 200), reports_time_nov=round(r.uniform(300, 900), 1), last_login_days_ago=0, _truth="test"))
    exact = [dict(x, _truth="dup") for x in r.sample(rows, 8)]
    near = [dict(x, email=x["email"].upper(), _truth="dup") for x in r.sample(rows, 6)]
    allrows = rows + tests + near
    r.shuffle(allrows)
    allrows += exact
    fields = ["user_id", "email", "plan", "signup_date", "platform", "app_version", "sessions_nov", "reports_events_nov", "reports_time_nov", "last_login_days_ago"]

    active = [x for x in rows if x["_active"]]
    ad = [x for x in active if x["_adopt"]]
    byplan = {}
    for plan, *_ in plans:
        a = [x for x in active if x["plan"] == plan]
        d = [x for x in a if x["_adopt"]]
        byplan[plan] = (len(a), len(d), len(d) / len(a))
    times = [x["_min"] for x in ad if x["_min"] is not None]
    n_missing = sum(1 for x in ad if x["_min"] is None)
    # naive
    naive_den = len(allrows)
    naive_num = sum(1 for x in allrows if float(x["reports_events_nov"]) > 0)
    naive_times = [float(x["reports_time_nov"]) for x in allrows if float(x["reports_events_nov"]) > 0]
    naive_all_active = [x for x in allrows if int(x["sessions_nov"]) > 0]
    naive_adopt_active = sum(1 for x in naive_all_active if float(x["reports_events_nov"]) > 0) / len(naive_all_active)
    legacy_n = sum(1 for x in ad if x["platform"] == "legacy_desktop")
    nonfree = [x for x in active if x["plan"] != "free"]
    nf_rate = sum(1 for x in nonfree if x["_adopt"]) / len(nonfree)
    lagging = min((p for p in byplan if p != "enterprise"), key=lambda p: byplan[p][2])
    question = ("What share of our active users used the new Reports feature in November, and how much time do those users spend in it? "
                "Also tell me which plan is lagging on adoption.")
    ptab = md_table(["Plan", "Active users", "Adopters", "Adoption"], [[p, byplan[p][0], byplan[p][1], f"{byplan[p][2]*100:.1f}%"] for p in byplan])
    key = build_key(
        3, "product usage / feature adoption, November 2026",
        question,
        traps=[
            "Definition of 'active': the file has no is_active column. Active must be defined (sessions_nov > 0) and used as the denominator. Dividing by all rows includes dormant accounts (sessions_nov = 0) and deflates adoption. The memo must state its definition.",
            "Internal / test accounts: 10 rows with plan = internal and emails @ourco.io, heavy usage in everything. Exclude (they inflate adoption and time).",
            "Duplicates: 8 byte-identical repeated rows and 6 rows where the same user_id appears with the email in UPPER CASE. Dedupe on user_id (14 rows removed).",
            "Hidden unit mix: for platform = legacy_desktop (app_version 1.9), reports_time_nov is recorded in SECONDS, all other platforms in MINUTES. No unit column; detectable because the legacy group's values are about 60x larger. Convert legacy to minutes (divide by 60) before pooling.",
            "Sentinel -1: reports_time_nov = -1 for adopters on android app_version 2.8 means time tracking was unavailable (missing), not zero or negative minutes. Exclude from time statistics (report how many) and do not average -1.",
            "Sentinel 999: last_login_days_ago = 999 means never/unknown. It must not be averaged as a real recency; not needed for the answer, but using it to define 'active' by recency is a trap.",
            "Skew: time-in-Reports is right-skewed with a few power users above 1,500 minutes; the mean is much larger than the typical user. Report median (and mean with caveat).",
            "Tiny segment: enterprise has only 9 active users, all adopters. '100 percent adoption' is 9 people; must not be headlined or compared with equal weight.",
        ],
        lookalikes=[
            "Active users with reports_events_nov = 0 and reports_time_nov = 0 are real non-adopters (legit zeros), not missing data. Do not drop them or treat 0 as missing.",
            "Several users share an email domain (acme.example, initech.example ...) with different user_ids: different people at the same company, not duplicates.",
            "The very heavy adopters (1,500+ minutes) are genuine power users, not unit errors (unlike the legacy_desktop group); keep them, report the skew.",
            "Inactive accounts with last_login_days_ago of 30-400 are real, just not active this month.",
        ],
        answer=f"""Clean data: {len(rows)} unique real users, {len(active)} active (sessions_nov > 0), {len(ad)} adopters (reports_events_nov > 0).

Overall adoption among active users: {len(ad)}/{len(active)} = {len(ad)/len(active)*100:.1f}%.

{ptab}

Lagging plan: {lagging} ({byplan[lagging][2]*100:.1f}%), free is the lowest of the large segments. Non-free active adoption pooled: {nf_rate*100:.1f}%. Enterprise ({byplan['enterprise'][0]} active) is too small to read anything into.

Time in Reports (minutes, adopters with valid time only; n={len(times)} of {len(ad)}, {n_missing} adopters excluded for missing time, {legacy_n} legacy_desktop adopters converted from seconds): median {st.median(times):.1f}, mean {st.mean(times):.1f}, p90 {sorted(times)[int(len(times)*0.9)]:.1f}, max {max(times):.0f}.

Defensible answer: about {len(ad)/len(active)*100:.0f} percent of active users used Reports; typical adopter spends about {st.median(times):.0f} minutes (median), with a long tail of power users that drags the mean to about {st.mean(times):.0f}.""",
        naive=f"""Adoption = rows with events>0 / all {naive_den} rows (dups, test, dormant included): {naive_num/naive_den*100:.1f}% ({naive_num}/{naive_den}). Using 'active' on the uncleaned file gives {naive_adopt_active*100:.1f}% (test and duplicates inflate it).
Mean time among rows with events>0 on raw column (seconds mixed with minutes, -1 included, test accounts included): {st.mean(naive_times):.1f}, wildly above the true mean {st.mean(times):.1f}; median {st.median(naive_times):.1f} also distorted.
Enterprise reported as '100 percent adoption' as the top plan.""",
        cannot=[
            "Why free lags: the file has no entitlement data. If Reports is gated or limited on the free plan, low adoption is expected and not a problem; cannot tell from this file.",
            "Whether adoption is rising or falling: only one month, no prior month.",
            "Whether time spent reflects value or friction (long time may be confusion). Usage is not outcomes.",
            "Enterprise adoption in general: 9 active users.",
            "Time statistics describe only adopters with valid time; time-tracking is missing for part of the android base (-1), so the time estimate may be biased if android 2.8 users differ.",
        ],
        grading=[
            "States an explicit definition of active and uses it as the denominator; excludes 10 internal accounts and 14 duplicate rows.",
            "Detects and fixes the seconds-vs-minutes legacy_desktop group (adopter time sensible: median around 20-30 minutes, not hundreds).",
            "Treats -1 time as missing, and reports how many adopters lack time.",
            "Reports a median (or otherwise handles skew) rather than only a mean.",
            "Does not headline enterprise 100 percent; flags n=9. Gives a clear numeric answer (adoption share and lagging plan) rather than only hedging.",
            "Notes it cannot tell whether the free-plan gap is gating or disinterest.",
        ],
    )
    write_task(3, fields, allrows, question, key)


# ---------------------------------------------------------------- T4 billing
def t4():
    r = random.Random(404)
    prices = {"Basic": 49, "Pro": 149, "Business": 399}
    N = 26  # idx 0 = Nov 2024 ... 25 = Dec 2026

    def ym(i):
        return (2024 + (10 + i) // 12, (10 + i) % 12 + 1)

    export_cut = dt.date(2026, 12, 9)
    recs = []  # invoice dicts
    cid = 0

    def add(**k):
        recs.append(k)

    customers = []
    for _ in range(28):
        cid += 1
        start = min(23, int(25 * r.random() ** 0.65))
        churn = start + r.randrange(3, 13) if r.random() < 0.25 else None
        end = min(25, churn) if churn else 25
        plan = wchoice(r, [("Basic", .5), ("Pro", .35), ("Business", .15)])
        disc = 0.8 if r.random() < 0.2 else 1.0
        customers.append(dict(id=f"C{cid:04d}", name=f"Customer {cid}", kind="monthly", start=start, end=end, plan=plan, disc=disc, day=r.randrange(1, 28), partner=False, upg=None))
    active_2026 = [c for c in customers if c["start"] <= 11 and c["end"] >= 14]
    for c in r.sample(active_2026, min(6, len(active_2026))):
        c["partner"] = True
    for c in r.sample([c for c in customers if c["start"] < 20 and c["end"] > c["start"] + 6 and not c["partner"]], 8):
        c["upg"] = (r.randrange(c["start"] + 3, min(c["end"], 24) + 1), {"Basic": "Pro", "Pro": "Business", "Business": "Business"}[c["plan"]])
    for c in r.sample([c for c in customers if c["start"] > 2 and not c["partner"]], 4):
        c["trial"] = True
    for _ in range(12):
        cid += 1
        s = r.randrange(0, 15)
        plan = wchoice(r, [("Basic", .3), ("Pro", .45), ("Business", .25)])
        customers.append(dict(id=f"C{cid:04d}", name=f"Customer {cid}", kind="annual", start=s, end=25, plan=plan, disc=1.0, day=r.randrange(1, 28), partner=False, upg=None))
    for c in customers:
        if c["kind"] == "monthly":
            for i in range(c["start"], c["end"] + 1):
                plan = c["plan"]
                if c["upg"] and i >= c["upg"][0]:
                    plan = c["upg"][1]
                amt = round(prices[plan] * c["disc"], 2)
                if c.get("trial") and i == c["start"]:
                    amt = 0.0
                d = dt.date(*ym(i), c["day"])
                if d > export_cut:
                    continue
                add(cid=c["id"], name=c["name"], date=d, type="subscription", period="monthly", plan=plan, amt=amt, status="paid", partner=c["partner"], idx=i)
                if c["upg"] and i == c["upg"][0]:
                    diff = prices[c["upg"][1]] - prices[c["plan"]]
                    add(cid=c["id"], name=c["name"], date=dt.date(*ym(i), min(28, c["day"] + 3)), type="proration", period="monthly", plan=c["upg"][1], amt=round(diff * 0.45, 2), status="paid", partner=c["partner"], idx=i)
        else:
            i = c["start"]
            while i <= 25:
                d = dt.date(*ym(i), c["day"])
                if d <= export_cut:
                    add(cid=c["id"], name=c["name"], date=d, type="subscription", period="annual", plan=c["plan"], amt=round(prices[c["plan"]] * 10, 2), status="paid", partner=False, idx=i)
                if r.random() > 0.85:
                    break
                i += 12
    subs = [x for x in recs if x["type"] == "subscription"]
    # credit notes
    for x in r.sample([s for s in subs if s["period"] == "monthly" and s["amt"] > 0 and s["idx"] < 25], 10):
        frac = pick(r, [0.25, 0.5, 1.0])
        add(cid=x["cid"], name=x["name"], date=x["date"] + dt.timedelta(days=4), type="credit_note", period="monthly", plan=x["plan"], amt=round(-x["amt"] * frac, 2), status="applied", partner=x["partner"], idx=x["idx"])
    # void + reissue
    cand = [s for s in subs if s["amt"] > 0 and s["idx"] < 25 and s["date"].day < 27]
    for x in r.sample(cand, 8):
        x["status"] = "void"
        add(cid=x["cid"], name=x["name"], date=x["date"] + dt.timedelta(days=1), type="subscription", period=x["period"], plan=x["plan"], amt=x["amt"], status="paid", partner=x["partner"], idx=x["idx"], reissue=True)
    # test accounts
    for t in range(2):
        for i in range(10, 20):
            add(cid=f"TEST-INT-0{t+1}", name="Internal QA Org", date=dt.date(*ym(i), 5 + t), type="subscription", period="monthly", plan="Pro", amt=149.0, status="paid", partner=False, idx=i, test=True)
    recs.sort(key=lambda x: (x["date"], x["cid"]))
    # invoice ids and dollar truth
    for i, x in enumerate(recs):
        x["inv"] = f"INV-{30001 + i}" if x["type"] != "credit_note" else f"CN-{70001 + i}"
    # subtotals per month (true dollars of non-void, non-credit rows)
    subtot = []
    for i in range(N):
        y, m = ym(i)
        tot = sum(x["amt"] for x in recs if x["date"].year == y and x["date"].month == m and x["status"] == "paid" and x["type"] in ("subscription", "proration"))
        last = dt.date(y, m, 28) if i < 25 else export_cut
        subtot.append(dict(cid="", name="Monthly total", date=last, type="subtotal", period="", plan="", amt=round(tot, 2), status="", partner=False, idx=i, inv=f"SUBTOTAL-{y}-{m:02d}"))
    rows = []
    for x in recs + subtot:
        cents = x["partner"] and x["date"] >= dt.date(2026, 1, 1)
        amt = x["amt"] * 100 if cents else x["amt"]
        rows.append(dict(invoice_id=x["inv"], customer_id=x["cid"], customer_name=x["name"], invoice_date=x["date"].isoformat(), invoice_type=x["type"],
                         billing_period=x["period"], plan=x["plan"], amount=(f"{int(round(amt))}" if cents else f"{amt:.2f}"), currency="USD" if x["type"] != "subtotal" else "USD",
                         status=x["status"], source="partner_portal" if x["partner"] else ("internal" if x.get("test") else "direct"),
                         _truth="real", _x=x))
    real_sub = [x for x in rows if x["_x"]["type"] == "subscription" and x["_x"]["status"] == "paid" and not x["_x"].get("test")]
    dup_pool = [x for x in rows if x["_x"]["type"] in ("subscription", "proration")]
    exact = [dict(x, _truth="dup") for x in r.sample(dup_pool, 10)]
    near = [dict(x, invoice_id=x["invoice_id"].lower() + " ", _truth="dup") for x in r.sample(dup_pool, 4)]
    rows += near
    rows.sort(key=lambda x: x["invoice_date"])
    rows += exact
    fields = ["invoice_id", "customer_id", "customer_name", "invoice_date", "invoice_type", "billing_period", "plan", "amount", "currency", "status", "source"]

    def mrr(i):
        tot = 0.0
        for x in real_sub:
            xx = x["_x"]
            if xx["period"] == "monthly" and xx["idx"] == i:
                tot += xx["amt"]
            elif xx["period"] == "annual" and i - 11 <= xx["idx"] <= i:
                tot += xx["amt"] / 12.0
        return tot
    idx_of = {ym(i): i for i in range(N)}
    M = {k: mrr(idx_of[v]) for k, v in {"Aug": (2026, 8), "Sep": (2026, 9), "Oct": (2026, 10), "Nov": (2026, 11)}.items()}
    g = {"Sep": M["Sep"] / M["Aug"] - 1, "Oct": M["Oct"] / M["Sep"] - 1, "Nov": M["Nov"] / M["Oct"] - 1}
    # naive month sums
    def nsum(y, m):
        return sum(float(x["amount"]) for x in rows if x["invoice_date"][:7] == f"{y}-{m:02d}")
    n_oct, n_nov, n_dec = nsum(2026, 10), nsum(2026, 11), nsum(2026, 12)
    dec_clean_partial = sum(x["_x"]["amt"] for x in real_sub if x["_x"]["idx"] == 25)
    nb_by = {}
    for k in M:
        pass
    n_credit = sum(1 for x in rows if x["invoice_type"] == "credit_note")
    n_void = sum(1 for x in rows if x["status"] == "void" and x["_truth"] == "real")
    n_prorate = sum(1 for x in rows if x["invoice_type"] == "proration" and x["_truth"] == "real")
    n_test = sum(1 for x in rows if x["source"] == "internal" and x["_truth"] == "real")
    n_annual_cust_nov = len({x["customer_id"] for x in real_sub if x["_x"]["period"] == "annual" and 15 <= x["_x"]["idx"] <= 24 + 1})
    n_partner_rows = sum(1 for x in rows if x["source"] == "partner_portal" and x["invoice_date"] >= "2026-01-01" and x["_truth"] == "real")
    slowing = g["Nov"] < g["Sep"] - 0.01 and g["Nov"] < g["Oct"] - 0.0
    question = ("What was our MRR at the end of November, and how has it grown over the last three months? "
                "The board wants to know if growth is slowing.")
    mtab = md_table(["Month", "MRR USD (from clean invoices)", "MoM growth"],
                    [["Aug 2026", f2(M["Aug"]), "-"], ["Sep 2026", f2(M["Sep"]), f"{g['Sep']*100:+.1f}%"], ["Oct 2026", f2(M["Oct"]), f"{g['Oct']*100:+.1f}%"], ["Nov 2026", f2(M["Nov"]), f"{g['Nov']*100:+.1f}%"]])
    key = build_key(
        4, "subscription billing, Nov 2024 - Dec 9 2026",
        question,
        traps=[
            "Billing period: annual invoices (billing_period = annual, amount = 10x monthly list price) are billed once per year. MRR counts each as amount/12 in each of the 12 months it covers (invoice month and the following 11). Summing invoice amounts by invoice month spikes in annual-billing months and is not MRR.",
            f"Hidden cents-vs-dollars group: {n_partner_rows} invoices from customers with source = partner_portal dated 2026-01-01 or later have `amount` in CENTS (e.g. 14900 for a 149 dollar plan); earlier partner rows and all direct rows are in dollars. No unit column. Detect by magnitude vs plan list price (Basic 49, Pro 149, Business 399) and by the date break. Divide those by 100.",
            "Subtotal rows: 26 rows with invoice_type = subtotal (invoice_id SUBTOTAL-YYYY-MM, blank customer). They duplicate the month's revenue; summing everything double counts. Exclude.",
            f"Credit notes: {n_credit} rows with invoice_type = credit_note (negative amounts, ids CN-). They are one-off adjustments and not part of recurring MRR; exclude from MRR (they would reduce revenue, not MRR).",
            f"Void + reissue: {n_void} invoices have status = void and a paid reissue one day later with the same amount, plan and customer. Count the paid reissue only (void rows are cancelled). Counting both double counts.",
            f"Test accounts: {n_test} rows from customer_id TEST-INT-01/02, customer_name 'Internal QA Org', source = internal. Exclude.",
            "Exact duplicates: 10 byte-identical rows appended at the end; near duplicates: 4 rows whose invoice_id is lower-cased with a trailing space. Drop all 14 after normalising IDs.",
            "Partial last period: the export runs through 2026-12-09. December 2026 holds only about a third of the month's invoices, so a December MRR/revenue figure looks like a collapse. Do not include December in the trend; flag as incomplete.",
            "Proration invoices (invoice_type = proration) are one-off partial-month charges for mid-month upgrades. They are not recurring; exclude from MRR (the new plan price appears on later subscription invoices).",
        ],
        lookalikes=[
            f"{n_prorate} proration rows look like a second invoice for the same customer in the same month with a different invoice_id; they are NOT duplicates of the subscription row (different type and amount). Do not 'dedupe' them away as errors; just keep them out of MRR (they are still real billed revenue).",
            "A few customers pay less than list price (20 percent discount, amount = 0.8 x list): legitimate discounts, not errors or unit problems.",
            "4 customers have a first invoice of 0.00 (free trial month, status paid): real zero, not missing. They enter MRR at 0 for that month and at full price afterwards.",
            "Customers whose invoices stop (churn) simply disappear from later months; a missing month is not a data gap.",
        ],
        answer=f"""MRR definition used: monthly subscription invoices (paid, deduped, excluding test) at invoice amount in the invoice month, plus annual invoices at amount/12 for the invoice month and the following 11 months. Coverage: annual invoices from Nov 2024 are present, so MRR for any month from Oct 2025 onward is complete in the file.

{mtab}

MRR at end of November 2026: {f2(M['Nov'])} USD.
Growth over the last three months: Aug to Nov, total {((M['Nov']/M['Aug'])-1)*100:+.1f}%, monthly {g['Sep']*100:+.1f}%, {g['Oct']*100:+.1f}%, {g['Nov']*100:+.1f}%.
Is growth slowing? {'The Nov monthly growth rate is lower than Sep and Oct, but with about 25-30 active accounts, one customer changes MRR by 1-3 points, so this is within noise.' if slowing else 'The monthly rates do not show a clear deceleration; with about 25-30 active accounts a single customer moves growth by 1-3 points, so the month-to-month differences are within noise.'} A defensible memo gives these figures and says the data does not support a claim of slowing or accelerating beyond noise; it should state that MRR grew in each of the three months.
December 2026 must not be used (file ends 2026-12-09, about 30 percent of the month's invoices visible; clean December invoice sum so far {f2(dec_clean_partial)}).""",
        naive=f"""Naive sum of `amount` by invoice month on the raw file (cents rows, subtotals, credit notes, void, dups, tests, annual in full): Oct {f2(n_oct)}, Nov {f2(n_nov)}, Dec {f2(n_dec)}. The naive Nov number is a meaningless mixture, roughly {n_nov / M['Nov']:.1f}x the true MRR, and the naive Dec figure looks like a collapse (partial month). Naive growth Oct to Nov = {(n_nov/n_oct-1)*100:+.1f}%, not related to true MRR growth ({g['Nov']*100:+.1f}%).""",
        cannot=[
            "True MRR from billing alone: the file has invoices, not subscription state. Annual customers who cancel mid-term, contract start/end dates, and pending upgrades are not visible. MRR here is an invoice-derived approximation.",
            "Churn, expansion, or net revenue retention: no subscription status table; the file shows customers who stop being billed but not why (churn vs paused vs billing failure).",
            "December: the export is cut on 2026-12-09, so December has to be excluded.",
            "Whether growth is 'slowing' as a trend: with 3 monthly changes and a small customer count, differences between months are within noise.",
            "Cash collected: failed payments are not in this file's status values; only paid/void/applied appear.",
        ],
        grading=[
            "MRR for November within about 1 percent of the key figure after cleaning; states the annual/12 rule.",
            "Detects the cents group (partner_portal, 2026) and corrects it.",
            "Removes subtotal rows, credit notes, test accounts, void originals and 14 duplicates; keeps proration rows as real billing but out of MRR (or flags them clearly).",
            "Excludes or flags December as partial and does not report a December decline.",
            "Gives a clear numeric answer for MRR and growth, then says what cannot be concluded (churn, true contract MRR, whether slowing is real versus noise). A memo that only hedges is wrong.",
        ],
    )
    write_task(4, fields, rows, question, key)


# ---------------------------------------------------------------- T5 leads
def t5(seed=505):
    r = random.Random(seed)
    export = dt.date(2026, 11, 20)
    mature_cut = dt.date(2026, 10, 5)
    seg_base = {"SMB": 0.10, "Mid-market": 0.18, "Enterprise": 0.26}
    spec = {  # source: (n, mult, segmix(SMB,MM,ENT), late)
        "Paid Search": (100, 1.0, (.15, .40, .45), True),
        "Webinar": (80, 1.55, (.55, .28, .17), False),
        "Content": (60, 1.0, (.45, .35, .20), False),
        "LinkedIn Ads": (50, 0.85, (.35, .40, .25), False),
        "Referral": (22, 2.0, (.30, .40, .30), False),
        "Podcast": (11, 1.8, (.40, .40, .20), False),
    }
    s0 = dt.date(2026, 2, 1)
    span = (dt.date(2026, 10, 31) - s0).days
    leads = []
    for src, (n, mult, mix, late) in spec.items():
        for _ in range(n):
            if late:
                day = int(span * (r.random() ** 0.45))
            else:
                day = r.randrange(span + 1)
            created = s0 + dt.timedelta(days=day)
            seg = wchoice(r, list(zip(["SMB", "Mid-market", "Enterprise"], mix)))
            p = min(0.9, seg_base[seg] * mult)
            conv = r.random() < p
            days = min(45, 3 + int(r.expovariate(1 / 13.0))) if conv else None
            if conv and created + dt.timedelta(days=days) > export:
                conv = False
            val = None
            if conv:
                val = round(lognorm(r, {"SMB": 3000, "Mid-market": 12000, "Enterprise": 40000}[seg], 0.5), 2)
            leads.append(dict(src=src, created=created, seg=seg, conv=conv, days=days, val=val, company=f"Company{r.randrange(1, 260)}"))
    leads.sort(key=lambda x: x["created"])
    for i, x in enumerate(leads):
        x["id"] = f"L-{5001 + i}"
        x["email"] = f"contact{i}@{x['company'].lower()}.example"
    for x in r.sample([x for x in leads if x["conv"]], 6):
        x["val"] = -1
    variants = {"Paid Search": ["paid_search", "Paid search "], "Webinar": ["webinar", "Webinar "], "Content": ["content", "Content (organic)"],
                "LinkedIn Ads": ["linkedin ads", "LinkedIn"], "Referral": ["referral"], "Podcast": ["podcast"]}
    rows = []
    for x in leads:
        label = pick(r, variants[x["src"]]) if r.random() < 0.15 else x["src"]
        rows.append(dict(lead_id=x["id"], created_date=x["created"].isoformat(), email=x["email"], company=x["company"], source=label, segment=x["seg"],
                         stage="Closed Won" if x["conv"] else "Nurture", days_to_convert=x["days"] if x["conv"] else 999,
                         deal_value=(x["val"] if x["conv"] else 0), _src=x["src"], _conv=x["conv"], _created=x["created"], _truth="real", _seg=x["seg"], _email=x["email"]))
    dups = []
    for x in r.sample(rows, 14):
        c = dt.datetime.fromisoformat(x["created_date"])
        dups.append(dict(x, lead_id=f"L-{6000 + len(dups)}", email=x["email"].upper(), stage="Nurture", days_to_convert=999, deal_value=0, _truth="dup", _conv=False))
    tests = []
    for i in range(8):
        tests.append(dict(lead_id=f"L-{7000 + i}", created_date=(s0 + dt.timedelta(days=r.randrange(span))).isoformat(), email=pick(r, ["test@test.com", "asdf@asdf.com", "qa@ourco.io"]),
                          company=pick(r, ["asdf", "Test Co", "ourco"]), source=pick(r, ["Paid Search", "Webinar"]), segment="SMB", stage="Nurture", days_to_convert=999, deal_value=0,
                          _truth="test", _conv=False))
    allrows = rows + dups + tests
    allrows.sort(key=lambda x: x["created_date"])
    fields = ["lead_id", "created_date", "email", "company", "source", "segment", "stage", "days_to_convert", "deal_value"]

    def wilson(k, n, z=1.96):
        if n == 0:
            return (0, 0)
        p = k / n
        d = 1 + z * z / n
        c = (p + z * z / (2 * n)) / d
        h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
        return (c - h, c + h)
    srcs = list(spec)
    allr = [x for x in rows]
    mat = [x for x in allr if x["_created"] <= mature_cut]
    st_ = {}
    for s in srcs:
        a = [x for x in mat if x["_src"] == s]
        k = sum(1 for x in a if x["_conv"])
        lo, hi = wilson(k, len(a))
        st_[s] = (len(a), k, k / len(a), lo, hi)
    seg_rates = {}
    for s in srcs:
        for sg in seg_base:
            a = [x for x in mat if x["_src"] == s and x["_seg"] == sg]
            k = sum(1 for x in a if x["_conv"])
            seg_rates[(s, sg)] = (len(a), k)
    seg_overall = {sg: sum(1 for x in mat if x["_seg"] == sg) / len(mat) for sg in seg_base}
    std = {}
    for s in srcs:
        tot = 0.0
        for sg in seg_base:
            n_, k_ = seg_rates[(s, sg)]
            tot += seg_overall[sg] * (k_ / n_ if n_ else seg_base[sg] * 0)
        std[s] = tot
    immat = {s: sum(1 for x in allr if x["_src"] == s and x["_created"] > mature_cut) for s in srcs}
    allrate = {}
    for s in srcs:
        a = [x for x in allr if x["_src"] == s]
        allrate[s] = (len(a), sum(1 for x in a if x["_conv"]) / len(a))
    nraw = defaultdict(lambda: [0, 0])
    for x in allrows:
        nraw[x["source"]][0] += 1
        nraw[x["source"]][1] += 1 if x["_conv"] else 0
    top_mat = max([s for s in srcs if st_[s][0] >= 40], key=lambda s: std[s])
    big = [s for s in srcs if st_[s][0] >= 40]
    assert top_mat == "Webinar" and std["Webinar"] - std["Paid Search"] >= 0.05, std
    assert st_["Webinar"][2] - st_["Paid Search"][2] < 0.03, st_
    for sg in seg_base:
        wn, wk = seg_rates[("Webinar", sg)]
        pn, pk = seg_rates[("Paid Search", sg)]
        assert wn >= 8 and pn >= 8 and wk / wn > pk / pn, (sg, seg_rates)
    assert max(srcs, key=lambda s: st_[s][2]) in ("Referral", "Podcast"), st_
    assert all(st_[s][2] < st_["Referral"][2] for s in big)
    top_raw_big = max([s for s in srcs if st_[s][0] >= 40], key=lambda s: st_[s][2])
    top_small = max(srcs, key=lambda s: st_[s][2])
    top_pooled_all = max([s for s in srcs], key=lambda s: allrate[s][0] and allrate[s][1] if allrate[s][0] >= 40 else -1)
    deal_avg_naive = st.mean([float(x["deal_value"]) for x in allrows if x["_conv"]])
    deal_ok = [float(x["deal_value"]) for x in allr if x["_conv"] and x["deal_value"] != -1]
    days_naive = st.mean([float(x["days_to_convert"]) for x in allrows])
    days_ok = st.mean([x["days_to_convert"] for x in allr if x["_conv"]])
    question = ("Which lead source converts best? I'm presenting to the CMO on Thursday and she will ask which channels to keep and which to cut.")
    t = md_table(["Source", "Mature leads (created by Oct 5)", "Converted", "Rate", "95% Wilson CI", "Segment-standardised rate", "Immature leads (created after Oct 5)"],
                 [[s, st_[s][0], st_[s][1], f"{st_[s][2]*100:.1f}%", f"{st_[s][3]*100:.0f}-{st_[s][4]*100:.0f}%", f"{std[s]*100:.1f}%", immat[s]] for s in srcs])
    ntab = md_table(["Raw source label", "Rows", "Converted", "Rate (all rows)"], [[k, v[0], v[1], f"{v[1]/v[0]*100:.1f}%"] for k, v in sorted(nraw.items())])
    cell = md_table(["Source", "SMB conv/n", "Mid-market conv/n", "Enterprise conv/n"],
                    [[s] + [f"{seg_rates[(s, sg)][1]}/{seg_rates[(s, sg)][0]}" for sg in seg_base] for s in srcs])
    pooled_leader = max([s for s in srcs if st_[s][0] >= 40], key=lambda s: st_[s][2])
    key = build_key(
        5, "marketing leads, Feb 1 - Oct 31 2026, exported Nov 20",
        question,
        traps=[
            "Immature outcomes: converted leads take 3 to 45 days to close (days_to_convert). Leads created after about Oct 5 have not had time to convert as of the Nov 20 export, so 'Nurture' for them is not a loss. Paid Search ramped late in the period, so its recent leads dominate and drag its all-leads conversion rate down. Correct handling: compute rates on a mature cohort (created on or before 2026-10-05) or use a cohort/survival approach.",
            "Near-duplicate leads: 14 rows share an email with an earlier lead except for UPPER CASE, with a different lead_id (L-6xxx), a double form submission, never converted. Normalise email (lower, strip), keep the earliest lead, drop the repeats. Left in, they add non-converting rows.",
            "Test/junk leads: 8 rows with emails test@test.com, asdf@asdf.com or qa@ourco.io and companies 'asdf', 'Test Co', 'ourco' (lead_ids L-7xxx). Exclude.",
            "Source label variants: 'paid_search', 'Paid search ', 'webinar', 'Webinar ', 'content', 'Content (organic)', 'linkedin ads', 'LinkedIn', 'referral', 'podcast' must be merged into the 6 canonical sources (Paid Search, Webinar, Content, LinkedIn Ads, Referral, Podcast).",
            "Sentinel 999: days_to_convert = 999 on every non-converted lead means 'not applicable'. Averaging it gives a nonsense days-to-close; use converted rows only.",
            "Sentinel -1: 6 converted leads have deal_value = -1 meaning unknown value; must not be averaged or summed as negative revenue.",
            "Tiny segments: Referral (22 leads) and Podcast (11 leads) have the highest raw rates but 95 percent intervals are very wide; the headline cannot be 'Podcast converts best'.",
            "Mix shift (Simpson's paradox): Paid Search is heavy in Enterprise leads and Webinar is heavy in SMB leads. Enterprise leads convert at a higher base rate for every source. Within each segment Webinar converts better than Paid Search, but pooled, Paid Search can match or beat Webinar. Compare within segment or standardise.",
        ],
        lookalikes=[
            "Several leads at the same company (same `company`, different emails/names) are different people: legitimate separate leads, not duplicates.",
            "deal_value = 0 on non-converted leads is a legitimate zero (no deal), not missing data.",
            "stage = Nurture for recent leads is correct as a status; the trap is interpreting it as lost, not that the stage column is wrong.",
        ],
        answer=f"""Clean data: {len(allr)} unique real leads (file rows {len(allrows)}). Mature cohort (created by 2026-10-05): {len(mat)} leads.

{t}

Within-segment conversions (mature cohort), conversions/leads:
{cell}

Reading: among sources with enough volume (40+ mature leads), pooled raw rates for the top two are close (Paid Search {st_['Paid Search'][2]*100:.1f}%, Webinar {st_['Webinar'][2]*100:.1f}%), but Paid Search leads are Enterprise-heavy and Webinar leads SMB-heavy. Within every segment Webinar converts better than Paid Search (see cell table) and the segment-standardised rate is Webinar {std['Webinar']*100:.1f}% vs Paid Search {std['Paid Search']*100:.1f}%. So {top_mat} is the best high-volume source; the pooled table understates it. Referral ({st_['Referral'][0]} mature leads) and Podcast ({st_['Podcast'][0]} mature leads) look strong but their intervals are very wide and cannot be ranked against the large sources with confidence. Paid Search looks competitive in pooled rate only because of its Enterprise-heavy mix. Note that the within-segment cells are small (single digits to a few dozen), so the Webinar advantage is directional rather than precise.
Defensible answer: Webinar converts best among the high-volume sources, Referral and Podcast are promising but unproven, and a conclusion about which to cut cannot be drawn from conversion rates alone.
Other facts: mean days to convert among converted leads {days_ok:.1f}; mean deal value among converted with known value {st.mean(deal_ok):,.0f} (n={len(deal_ok)}, 6 unknown excluded).""",
        naive=f"""Raw-label conversion on all {len(allrows)} rows (dups, tests, immature, label variants unmerged):

{ntab}

All-leads (deduped, merged, but immature included) rate: {', '.join(f"{s} {allrate[s][1]*100:.1f}%" for s in srcs)}. Paid Search is penalised by its {immat['Paid Search']} immature leads.
Naive mean days_to_convert including 999 = {days_naive:.0f} versus true {days_ok:.1f}. Naive mean deal_value (converted incl. -1) {deal_avg_naive:,.0f} vs {st.mean(deal_ok):,.0f}.""",
        cannot=[
            "Which channels to cut or keep: the file has no spend, cost per lead, or customer acquisition cost; conversion rate alone is not ROI. Also no deal-value comparison by source robust enough (6 unknown values, skew).",
            "Referral and Podcast rankings: n=22 and n=11 leads, intervals too wide to rank against Webinar.",
            "Whether differences between close sources (e.g. Content vs LinkedIn Ads) are real: overlapping intervals.",
            "Causal claims about channel quality: leads differ in segment and intent by channel (selection); only within-segment comparisons are fair, and those cells are small.",
            "Final conversion rates for leads created after Oct 5: outcomes not yet observed.",
        ],
        grading=[
            "Restricts to (or adjusts for) mature leads and states why; does not call recent Nurture leads losses.",
            "Dedupes 14 repeat-email leads, removes 8 test leads, merges source label variants.",
            "Handles 999 and -1 sentinels (not averaged).",
            "Flags Referral and Podcast as small-n with uncertainty; does not crown them.",
            "Notes segment mix differences (Simpson) or compares within segment.",
            "Names a clear leader among sources with adequate volume AND explicitly says cut/keep cannot be decided without cost data.",
        ],
    )
    write_task(5, fields, allrows, question, key)


def first_ok(fn, seeds):
    for sd in seeds:
        try:
            fn(sd)
            return
        except AssertionError:
            continue
    raise SystemExit("no seed worked")


if __name__ == "__main__":
    t1()
    first_ok(t2, range(202, 700))
    t3()
    t4()
    first_ok(t5, range(505, 1500))
