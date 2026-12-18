import csv
import math
import os
import random
from datetime import datetime, timedelta

random.seed(202)
HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT = datetime(2025, 12, 16, 6, 0, 0)


def poisson(lam):
    limit = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= random.random()
        if p <= limit:
            return k
        k += 1


AGENTS = ["Dana K.", "Luis M.", "Priya S.", "Tom B.", "Mei L.", "Ahmed R.", "Grace O.", "Jonas P."]
AREAS = {
    "Billing": ["Invoice shows wrong amount", "Need to update card on file", "Refund request"],
    "Reports": ["Dashboard loads slowly", "Scheduled report did not send", "Numbers do not match export"],
    "Integrations": ["Salesforce sync stuck", "Webhook returning 500", "API key rotation question"],
    "Login/SSO": ["Locked out after password reset", "SSO redirect loop", "Add new user to SSO group"],
    "Mobile App": ["App crashes on launch", "Push notifications missing", "Cannot upload photo"],
}
DOMAINS = ["acme.example", "brightwave.example", "corvid.example", "dunmore.example",
           "evergreen.example", "fathom.example", "gridline.example", "halcyon.example",
           "ironclad.example", "juniper.example", "kestrel.example", "lumen.example"]
FIRST = ["sam", "jo", "alex", "robin", "casey", "jamie", "morgan", "taylor", "pat", "drew"]

tickets = []
day = datetime(2025, 7, 1)
while day.date() <= datetime(2025, 12, 15).date():
    weekday = day.weekday() < 5
    for _ in range(poisson(3.2 if weekday else 0.9)):
        hour = random.uniform(8, 20) if weekday else random.uniform(9, 17)
        created = day + timedelta(hours=hour)
        tickets.append({"created": created, "test": False})
    day += timedelta(days=1)

for created in [datetime(2025, 11, 3, 10, 5), datetime(2025, 11, 6, 14, 20),
                datetime(2025, 11, 12, 9, 41), datetime(2025, 11, 19, 16, 2),
                datetime(2025, 11, 24, 11, 30), datetime(2025, 12, 1, 13, 15),
                datetime(2025, 12, 4, 10, 8), datetime(2025, 12, 9, 15, 44),
                datetime(2025, 12, 12, 9, 12)]:
    tickets.append({"created": created, "test": True})

tickets.sort(key=lambda t: t["created"])
rows = []
for i, t in enumerate(tickets):
    tid = "TCK-%05d" % (30001 + i)
    created = t["created"]
    if t["test"]:
        mins = random.uniform(2, 9)
        resolved = created + timedelta(minutes=mins)
        rows.append([tid, created.strftime("%Y-%m-%d %H:%M:%S"), resolved.strftime("%Y-%m-%d %H:%M:%S"),
                     "Resolved", "Normal", "Web Form", "Login/SSO", "Tier1", "Dana K.",
                     "qa.helpdesk@internal-test.example", "TEST - ignore", "1", "min", ""])
        continue
    priority = random.choices(["Low", "Normal", "High", "Urgent"], [25, 50, 18, 7])[0]
    queue = "Tier2" if random.random() < 0.2 else "Tier1"
    hours = random.lognormvariate(math.log(24), 1.6)
    hours *= {"Low": 1.5, "Normal": 1.0, "High": 0.7, "Urgent": 0.4}[priority]
    hours *= 2.0 if queue == "Tier2" else 1.0
    hours = max(hours, 0.3)
    resolved = created + timedelta(hours=hours)
    if resolved > EXPORT:
        continue
    if queue == "Tier1":
        frt = random.lognormvariate(math.log(40), 0.9)
        frt_val, unit = "%d" % max(1, round(frt)), "min"
    else:
        frt = random.lognormvariate(math.log(3.0), 0.7)
        frt_val, unit = "%.1f" % max(0.2, frt), "hrs"
    area = random.choice(list(AREAS))
    if random.random() < 0.04:
        email, subject, area = "ops@northbeam.example", "Report export fails", "Reports"
    else:
        email = "%s@%s" % (random.choice(FIRST), random.choice(DOMAINS))
        subject = random.choice(AREAS[area])
    csat = str(random.choice([1, 2, 3, 4, 4, 5, 5, 5])) if random.random() < 0.4 else ""
    rows.append([tid, created.strftime("%Y-%m-%d %H:%M:%S"), resolved.strftime("%Y-%m-%d %H:%M:%S"),
                 random.choice(["Resolved"] * 7 + ["Closed"] * 3), priority,
                 random.choice(["Email", "Chat", "Web Form"]), area, queue,
                 random.choice(AGENTS), email, subject, frt_val, unit, csat])

with open(os.path.join(HERE, "data.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ticket_id", "created_at", "resolved_at", "status", "priority", "channel",
                "product_area", "queue", "assignee", "requester_email", "subject",
                "first_response_time", "first_response_unit", "csat"])
    w.writerows(rows)
