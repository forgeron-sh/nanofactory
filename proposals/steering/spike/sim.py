#!/usr/bin/env python3
"""Spike: run the steer script's ranking on a synthetic backlog and compare it with naive orders.

The ranking and the gates are the real code of plugin/scripts/steer (imported, not copied). Everything else
is a model: worker durations are lognormal around 0.4 working day per point, one reviewer takes 25 % of the
author's time (min 0.1 day), a ticket is merged after its review. Targets and sizes were fixed before the
first run. Usage: python3 sim.py [--seeds 200] [--csv runs.csv] [--snapshot sample-snapshot.json]
"""

import argparse
import csv
import datetime
import importlib.machinery
import importlib.util
import json
import math
import os
import random
import statistics

HERE = os.path.dirname(os.path.realpath(__file__))
loader = importlib.machinery.SourceFileLoader("steer", os.path.join(HERE, "..", "plugin", "scripts", "steer"))
spec = importlib.util.spec_from_loader("steer", loader)
steer = importlib.util.module_from_spec(spec)
loader.exec_module(steer)

T0 = datetime.date(2026, 12, 14)  # Monday; the calendar below works 7 days a week so a sim day is a date
WORKERS = 4
DAY_PER_POINT = 0.4
REVIEW_FACTOR = 0.25

# (id, delivery, kind, points, blocked_by, created_rank)  rank: older tickets have a lower number
BACKLOG = (
    [(f"NF-{i}", "P-DOCS", "Task", 2, [], i) for i in range(1, 7)]
    + [("NF-10", "P-BILL", "Task", 3, [], 10), ("NF-11", "P-BILL", "Task", 3, [], 11), ("NF-12", "P-BILL", "Task", 2, [], 12),
       ("NF-13", "P-BILL", "Task", 5, [], 13), ("NF-14", "P-BILL", "Task", 2, [], 14), ("NF-15", "P-BILL", "Task", 3, [], 15),
       ("NF-16", "P-BILL", "Task", 3, ["NF-10", "NF-11", "NF-12"], 16)]
    + [("NF-20", "P-AUTH", "Task", 2, [], 20), ("NF-21", "P-AUTH", "Task", 3, [], 21), ("NF-22", "P-AUTH", "Task", 1, [], 22),
       ("NF-23", "P-AUTH", "Task", 3, [], 23), ("NF-24", "P-AUTH", "Task", 5, ["NF-23"], 24), ("NF-25", "P-AUTH", "Task", 5, ["NF-24"], 25),
       ("NF-26", "P-AUTH", "Task", 2, ["NF-23"], 26), ("NF-27", "P-AUTH", "Task", 3, ["NF-25", "NF-26"], 27)]
    + [("NF-30", "P-FIX", "Defect", 2, [], 30), ("NF-31", "P-FIX", "Defect", 3, [], 31)]
)
PROJECTS = {  # priority 1 urgent .. 4 low; targets are working days after T0
    "P-FIX": {"priority": 1, "target": 3, "appetite": 2},
    "P-AUTH": {"priority": 2, "target": 8, "appetite": 8},
    "P-BILL": {"priority": 3, "target": 9, "appetite": 8},
    "P-DOCS": {"priority": 4, "target": None, "appetite": 6},
}
HISTORY_DAYS = 12  # closed tickets before T0 so that the pace and the cycle time exist


def iso(d):
    return d.isoformat()


def snapshot(now, state, history):
    """Build the planning snapshot at sim time `now` (working days after T0) from the sim state."""
    as_of = T0 + datetime.timedelta(days=int(now))
    tickets = list(history)
    for tid, proj, kind, pts, blocked, rank in BACKLOG:
        s = state[tid]
        tickets.append({
            "identifier": tid, "team": "NF", "kind": kind, "project": proj, "status": s["status"], "planned_points": pts,
            "blocked_by": blocked, "created_at": f"2026-12-01T{rank:02d}:00:00Z",
            "started_at": iso(T0 + datetime.timedelta(days=int(s["start"]))) if s["start"] is not None else None,
            "completed_at": iso(T0 + datetime.timedelta(days=int(s["done"]))) + "T12:00:00Z" if s["done"] is not None else None,
        })
    projects = []
    for pid, p in PROJECTS.items():
        projects.append({
            "identifier": pid, "team": "NF", "status": "In Progress", "priority": p["priority"],
            "start_date": iso(T0), "appetite_days": p["appetite"],
            "target_date": iso(T0 + datetime.timedelta(days=p["target"])) if p["target"] else None,
        })
    return {"version": 1, "as_of": iso(as_of), "tickets": tickets, "projects": projects, "initiatives": [],
            "calendar": {"working_weekdays": [1, 2, 3, 4, 5, 6, 7], "days_off": []}}


def make_history():
    out = []
    for n in range(24):  # 24 closed tickets of 3 points in the 8 days before T0: 3 tickets a day, about 9 points a day
        d = T0 - datetime.timedelta(days=8 - n // 3)
        out.append({"identifier": f"NF-H{n}", "team": "NF", "kind": "Task", "project": "P-OLD", "status": "Done", "planned_points": 3,
                    "blocked_by": [], "created_at": "2026-11-20T00:00:00Z", "started_at": iso(d - datetime.timedelta(days=1)),
                    "completed_at": iso(d) + "T12:00:00Z"})
    return out


def pick(policy, now, state, history):
    """Return the ticket ids the policy wants to start now, best first, up to the free workers."""
    flight = sum(1 for s in state.values() if s["status"] == "In Progress")
    if flight >= WORKERS:
        return []
    ready = [tid for tid, proj, kind, pts, blocked, rank in BACKLOG
             if state[tid]["status"] == "Todo" and all(state[b]["status"] == "Done" for b in blocked)]
    prio = {tid: PROJECTS[proj]["priority"] for tid, proj, *_ in BACKLOG}
    rank = {tid: r for tid, *_, r in BACKLOG}
    if policy == "fifo":
        ordered = sorted(ready, key=lambda t: rank[t])
    elif policy == "priority":
        ordered = sorted(ready, key=lambda t: (prio[t], rank[t]))
    elif policy == "prio>score":  # exploratory variant added after the first run: Linear priority first, the score breaks ties
        snap = snapshot(now, state, history)
        result = steer.steer(snap, *steer_inputs(snap), max_wip=WORKERS, review_cap=99, stuck_days=99, bets=0, hold=False, order="score")
        ordered = [x["ticket"] for x in sorted(result["ready"], key=lambda x: (prio[x["ticket"]], -x["score"], x["ticket"]))]
    else:
        review_cap = 2 if policy.endswith("+gate") else 99
        snap = snapshot(now, state, history)
        result = steer.steer(snap, *steer_inputs(snap), max_wip=WORKERS, review_cap=review_cap, stuck_days=99, bets=0, hold=False, order="score")
        return [x["ticket"] for x in result["launch"]]
    return ordered[: WORKERS - flight]


def steer_inputs(snap):
    as_of, tickets, projects = (steer.day(snap["as_of"], ""), {}, {p["identifier"]: p for p in snap["projects"]})
    for t in snap["tickets"]:
        tickets[t["identifier"]] = t
    return as_of, tickets, projects


def run(policy, seed):
    rng = random.Random(seed)
    base = {tid: {"status": "Todo", "start": None, "done": None, "author": None, "review": None, "enter_review": None} for tid, *_ in BACKLOG}
    history = make_history()
    for tid, proj, kind, pts, *_ in BACKLOG:
        base[tid]["author"] = max(0.1, pts * DAY_PER_POINT * rng.lognormvariate(0, 0.4))
        base[tid]["review"] = max(0.1, REVIEW_FACTOR * base[tid]["author"] * rng.lognormvariate(0, 0.3))
    state, now = base, 0.0
    events = []  # (time, kind, ticket)
    reviewer_free_at, review_q = 0.0, []
    cycle = {}
    stats = {"idle_slots": 0.0}
    while any(s["status"] != "Done" for s in state.values()):
        for tid in pick(policy, now, state, history):
            s = state[tid]
            s["status"], s["start"] = "In Progress", now
            events.append((now + s["author"], "authored", tid))
        events.sort()
        if not events:
            break
        now, kind, tid = events.pop(0)
        s = state[tid]
        if kind == "authored":
            s["status"], s["enter_review"] = "In Review", now
            review_q.append(tid)
        elif kind == "reviewed":
            s["status"], s["done"] = "Done", now
            cycle[tid] = now - s["start"]
        # the single reviewer takes the oldest waiting review
        if review_q and not any(e[1] == "reviewed" for e in events):
            nxt = review_q.pop(0)
            events.append((max(now, state[nxt]["enter_review"]) + state[nxt]["review"], "reviewed", nxt))
            events.sort()
    end = {}
    for proj in PROJECTS:
        end[proj] = max(state[tid]["done"] for tid, p, *_ in BACKLOG if p == proj)
    return end, statistics.mean(cycle.values()), max(end.values())


def summarise(policy, seeds):
    rows = []
    for seed in range(seeds):
        end, cycle, span = run(policy, seed)
        row = {"policy": policy, "seed": seed, "cycle": round(cycle, 3), "makespan": round(span, 3)}
        late_weighted = 0.0
        met = 0
        counted = 0
        for proj, p in PROJECTS.items():
            row[f"end_{proj}"] = round(end[proj], 3)
            if p["target"] is not None:
                counted += 1
                late = max(0.0, end[proj] - p["target"])
                met += late == 0
                late_weighted += late * (5 - p["priority"])  # urgent weighs 4, low weighs 1
        row["targets_met"] = met
        row["targets_total"] = counted
        row["weighted_lateness"] = round(late_weighted, 3)
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--csv", default=os.path.join(HERE, "runs.csv"))
    ap.add_argument("--snapshot", default=os.path.join(HERE, "sample-snapshot.json"))
    args = ap.parse_args()
    state0 = {tid: {"status": "Todo", "start": None, "done": None} for tid, *_ in BACKLOG}
    with open(args.snapshot, "w") as handle:
        json.dump(snapshot(0, state0, make_history()), handle, indent=1)
    all_rows = []
    table = []
    for policy in ("fifo", "priority", "prio>score", "score-noUC", "score", "score+gate"):
        if policy == "score-noUC":  # ablation: no unblock value, no critical path
            saved = (steer.unblock_value, steer.critical_set)
            steer.unblock_value, steer.critical_set = (lambda _x: 0), (lambda *a: set())
            rows = summarise("score", args.seeds)
            steer.unblock_value, steer.critical_set = saved
            for r in rows:
                r["policy"] = policy
        else:
            rows = summarise(policy, args.seeds)
        all_rows += rows
        def avg(k): return statistics.mean(r[k] for r in rows)
        def sd(k): return statistics.pstdev(r[k] for r in rows)
        table.append((policy, avg("targets_met"), avg("weighted_lateness"), sd("weighted_lateness"), avg("makespan"), avg("cycle"),
                      statistics.mean(r["end_P-FIX"] for r in rows), statistics.mean(r["end_P-AUTH"] for r in rows),
                      statistics.mean(r["end_P-BILL"] for r in rows), statistics.mean(r["end_P-DOCS"] for r in rows)))
    with open(args.csv, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(all_rows[0].keys()))
        writer.writeheader()
        writer.writerows(all_rows)
    by = {}
    for r in all_rows:
        by.setdefault(r["policy"], {})[r["seed"]] = r
    def paired(a, b, key):
        diffs = [by[a][s][key] - by[b][s][key] for s in range(args.seeds)]
        m, se = statistics.mean(diffs), statistics.stdev(diffs) / math.sqrt(len(diffs))
        return f"{a} - {b} {key}: {m:+.2f} (95% CI {m - 1.96 * se:+.2f} .. {m + 1.96 * se:+.2f})"
    print(f"{args.seeds} seeds per policy; targets: FIX 3 d, AUTH 8 d, BILL 9 d (DOCS none)")
    print("policy      met/3  w.lateness(sd)  makespan  cycle   end FIX  AUTH  BILL  DOCS")
    for p, met, wl, wsd, span, cyc, f, a, b, d in table:
        print(f"{p:<11} {met:5.2f}  {wl:6.2f} ({wsd:4.2f})   {span:7.2f}  {cyc:5.2f}   {f:6.2f} {a:5.2f} {b:5.2f} {d:5.2f}")
    print("Paired differences (same seed, same durations):")
    for a, b, key in (("score", "priority", "weighted_lateness"), ("score", "priority", "makespan"), ("score", "fifo", "weighted_lateness"), ("prio>score", "priority", "weighted_lateness"), ("prio>score", "priority", "makespan"), ("prio>score", "score", "weighted_lateness"),
                      ("score", "score-noUC", "weighted_lateness"), ("score+gate", "score", "cycle"), ("score+gate", "score", "weighted_lateness")):
        print("  " + paired(a, b, key))


if __name__ == "__main__":
    main()
