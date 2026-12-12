#!/usr/bin/env python3
"""Share of 200 simulated factories that raise each alert kind, healthy (no planted problem) against planted
(a revert, 4 contract causes in P-AUTH, one stuck ticket). Burn alerts are left out: the simulated backlog
sizes decide them, not the rules. Usage: noise.py   (run from proposals/indicators)"""
import collections, json, os, subprocess, sys, tempfile
kinds = lambda m: ("stuck" if m[0] == "stuck" else "stop (escape)" if m[0] == "stop" else
                   "look: first pass" if "first pass" in m[2] else "look: spec cause" if "contract or scope" in m[2] else
                   "look: cost" if "cost" in m[2] else "look: throughput" if "throughput" in m[2] else "burn")
for healthy in ("1", "0"):
    c = collections.Counter()
    for seed in range(1, 201):
        t = tempfile.mkdtemp()
        subprocess.run([sys.executable, "sim/make_ledger.py", t, str(seed)], env=dict(os.environ, HEALTHY=healthy), capture_output=True, check=True)
        out = subprocess.run([sys.executable, "scripts/indicators", "dashboard", f"{t}/ledger.jsonl", f"{t}/deliveries.json", "--today", "2026-12-24", "--json"], capture_output=True, text=True).stdout
        c.update({k for k in (kinds(a) for a in json.loads(out)["alerts"]) if k != "burn"})
    print("healthy" if healthy == "1" else "planted", {k: f"{v}/200" for k, v in sorted(c.items())})
