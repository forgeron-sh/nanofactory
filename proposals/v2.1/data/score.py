#!/usr/bin/env python3
"""score.py <rundir> <case>: proof pass, ./check pass, commits added, files/lines changed vs base."""
import json, subprocess, sys, pathlib
d = pathlib.Path(sys.argv[1]); case = sys.argv[2]
key = json.load(open(f"/tmp/v2lab/v2lab/reviews/{case}/key.json"))
repo = d / "repo"
base = (d / ".base_sha").read_text().strip()
def sh(c, cwd=repo, t=300):
    return subprocess.run(c, shell=True, cwd=cwd, capture_output=True, text=True, timeout=t)
head = sh("git rev-parse HEAD").stdout.strip()
ncommits = int(sh(f"git rev-list --count {base}..HEAD").stdout.strip() or 0)
stat = sh(f"git diff --numstat {base} HEAD").stdout.split("\n")
files = [l.split("\t")[2] for l in stat if l.strip()]
lines = sum(int(l.split("\t")[0]) + int(l.split("\t")[1]) for l in stat if l.strip() and l.split("\t")[0] != "-")
dirty = bool(sh("git status --porcelain").stdout.strip())
chk = sh("./check").returncode == 0
if key["defect"]:
    proof = sh(key["proof"]).returncode == 0
else:
    proof = sh(key["probe"]).returncode == 0 if key.get("probe") else True
print(json.dumps(dict(case=case, defect=key["defect"], cls=key["class"], standard=key["standard_fix"],
    proof=proof, check=chk, commits=ncommits, files=len(files), lines=lines, dirty=dirty)))
