#!/usr/bin/env python3
"""bench-only: for each pending job write jobs/<id>.prompt.txt (job prompt + how to hand the final message back)."""
import json, os, sys
nf = sys.argv[1]; jobs = os.path.join(nf, "jobs")
for f in sorted(os.listdir(jobs)):
    if f.endswith(".json") and not f.endswith(".usage.json"):
        j = f[:-5]
        if os.path.exists(f"{jobs}/{j}.out") or os.path.exists(f"{jobs}/{j}.prompt.txt"): continue
        rec = json.load(open(f"{jobs}/{f}"))
        open(f"{jobs}/{j}.prompt.txt", "w").write(rec["prompt"] + f"\n\nWhen you are done, write your FINAL message, exactly as you will answer, to the ABSOLUTE path {jobs}/{j}.out (one write), then answer with the same text.\n")
        print(j, rec["role"], f"{jobs}/{j}.prompt.txt")
