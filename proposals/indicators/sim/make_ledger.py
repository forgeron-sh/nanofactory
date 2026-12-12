#!/usr/bin/env python3
"""Make a SIMULATED ledger (one record per ticket) and the deliveries file, to trial `scripts/indicators`.

Nothing here is real data. Sizes come from the Factory Bench orders of magnitude (tokens, hours); the rates
(first pass, escapes, causes) are invented, with planted problems the dashboard must reveal:
P-AUTH has a cluster of `contract` causes, one revert and a stuck ticket; P-BILL is slow and costly.
The price is an ASSUMED blended 6 USD per million tokens. Usage: make_ledger.py OUTDIR [seed]
"""
import json, random, sys, datetime as dt

out = sys.argv[1]
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
TODAY = dt.date(2026, 12, 24)

def wd(back):
    """Working day `back` days before TODAY."""
    d, n = TODAY, 0
    while n < back:
        d -= dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return str(d)

deliveries = [
    {"id": "P-FIX", "title": "Checkout defects", "priority": "Urgent", "target": "2026-12-28", "started": wd(8)},
    {"id": "P-AUTH", "title": "Passkeys login", "priority": "High", "target": "2026-12-31", "started": wd(10)},
    {"id": "P-BILL", "title": "Invoices export", "priority": "Medium", "target": "2027-01-08", "started": wd(10)},
]
# (delivery, tickets, first start offset, days between starts, speed factor, cost factor)
plan = [("P-FIX", 7, 8, 1.0, 1.0, 1.0), ("P-AUTH", 11, 10, 0.95, 1.5, 1.0), ("P-BILL", 14, 10, 0.9, 3.5, 1.6)]
rows, n = [], 20
for dl, k, first, gap, speed, cost in plan:
    for i in range(k):
        n += 1
        pts = rng.choice([1, 1, 2, 2, 3, 5])
        tokens = int(rng.lognormvariate(11.3, 0.3) * (0.5 + 0.35 * pts))
        start_back = first - i * gap
        dur = max(0.4, rng.lognormvariate(-0.3, 0.4) * (0.6 + 0.3 * pts) * speed)
        done_back = start_back - dur
        r = {"id": f"NF-{n}", "delivery": dl, "points": pts, "created": wd(first + 1)}
        if start_back <= 0:
            r.update(state="Todo", started=None, done=None, tokens=0, usd=0)
        elif done_back <= 0.3:
            r.update(state="In Progress", started=wd(round(start_back)), done=None, tokens=tokens // 2, usd=round(tokens / 2 * 6e-6 * cost, 2))
        else:
            rounds = 1 if rng.random() < 0.88 else (2 if rng.random() < 0.8 else 3)
            c = "none"; x = rng.random()
            c = "infra" if x < 0.06 else "scope" if x < 0.10 else "review-loop" if x < 0.13 else "none"
            r.update(state="Done", started=wd(round(start_back)), done=wd(round(done_back)),
                     tokens=tokens, usd=round(tokens * 6e-6 * cost, 2), review_rounds=rounds,
                     ci_first_green=rng.random() < (0.93 if dl != "P-BILL" else 0.85), first_review_valid=rounds == 1,
                     escape=False, cause=c, proof="ok", unverified=0 if rng.random() < 0.8 else rng.choice([1, 1, 2]),
                     new=0 if rng.random() < 0.88 else 1)
        rows.append(r)
# planted problems (skipped with HEALTHY=1, to measure the false alert rate)
import os
HEALTHY = os.environ.get('HEALTHY') == '1'
done_auth = [r for r in rows if r["delivery"] == "P-AUTH" and r["state"] == "Done"]
for r in ([] if HEALTHY else done_auth[1:5]):
    r.update(cause="contract", review_rounds=max(2, r["review_rounds"]), first_review_valid=False)
done_auth[2]["escape"] = not HEALTHY
stuck = next((r for r in rows if r["delivery"] == "P-AUTH" and r["state"] == "In Progress"), None)
if stuck and not HEALTHY:
    stuck.update(id="NF-27", started=wd(9))
for r in rows:
    for k in ("review_rounds", "ci_first_green", "first_review_valid", "escape", "cause", "proof", "unverified", "new"):
        r.setdefault(k, None)
json.dump(deliveries, open(f"{out}/deliveries.json", "w"), indent=1)
with open(f"{out}/ledger.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
import collections
print(collections.Counter((r["delivery"], r["state"]) for r in rows))
