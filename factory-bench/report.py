#!/usr/bin/env python3
"""Factory Bench scoring and reports.

  report.py record <runs.jsonl> <task> <method> <run#> <rundir> <tokens> <tool_calls> <seconds> [review_rounds] [review_tokens]
      scores the run directory with the hidden tests (bench score) and appends one line to runs.jsonl
  report.py report <runs.jsonl> [--md out.md]       scores per method, per tier, per language, per task
  report.py ab <runs.jsonl> <methodA> <methodB>      paired comparison task by task, with a bootstrap interval

Scale: every objective is 0 to 10, from measurable data only. See README.md ("Scoring").
"""
import json, math, os, random, subprocess, sys, pathlib, collections, statistics as st

HERE = pathlib.Path(__file__).resolve().parent
# anchors of the log scales: (value giving 10, value giving 0)
ANCHORS = {"tokens": (60_000, 200_000), "seconds": (30, 300), "words": (60, 250)}
WEIGHTS = {"success": 30, "reliability": 15, "cost": 20, "speed": 10, "scope": 10, "messages": 5, "review": 10}

def logscore(x, key):
    hi, lo = ANCHORS[key]
    if x <= hi: return 10.0
    if x >= lo: return 0.0
    return 10.0 * (math.log(lo) - math.log(x)) / (math.log(lo) - math.log(hi))

def run_scores(r):
    """objective scores of ONE run. A failed run scores 0 on cost and speed: a cheap failure is not a saving."""
    ok = r["pass"]
    s = {"success": 10.0 if ok else 0.0,
         "cost": logscore(r["tokens"] + r.get("review_tokens", 0), "tokens") if ok else 0.0,
         "speed": logscore(r["seconds"], "seconds") if ok else 0.0,
         "scope": max(0.0, 10.0 - 2.5 * len(r.get("out_of_scope_files", []))),
         }
    if r.get("comment_words", 0) > 0: s["messages"] = logscore(r["comment_words"], "words")  # no message written (raw): not applicable
    rr = r.get("review_rounds")
    if rr is not None: s["review"] = {1: 10.0, 2: 6.0}.get(rr, 0.0) if ok else 0.0
    return s

def pass_hat_k(passes):  # probability that k runs drawn together all pass, from n runs (tau-bench pass^k, k=n)
    return 1.0 if all(passes) else 0.0

def aggregate(rows):
    """rows: runs of one method on one set of tasks -> objective scores"""
    by_task = collections.defaultdict(list)
    for r in rows: by_task[r["task"]].append(r)
    obj = collections.defaultdict(list)
    for t, rs in by_task.items():
        per = [run_scores(r) for r in rs]
        for k in per[0]:
            vals = [p[k] for p in per if k in p]
            obj[k].append(st.mean(vals))
        obj["reliability"].append(10.0 * pass_hat_k([r["pass"] for r in rs]))
    out = {k: st.mean(v) for k, v in obj.items()}
    num = sum(WEIGHTS[k] * out[k] for k in out); den = sum(WEIGHTS[k] for k in out)
    out["overall"] = num / den
    core = ("success", "reliability", "cost", "speed", "scope")  # objectives every method has: the fair way to compare methods that differ in messages and review
    out["core"] = sum(WEIGHTS[k] * out[k] for k in core) / sum(WEIGHTS[k] for k in core)
    out["_n_tasks"] = len(by_task); out["_n_runs"] = len(rows)
    return out

ALLOW = {"CHANGELOG.md"}  # repo conventions asked by CONTRIBUTING files: never counted as out of scope

def load(p):
    rows = [json.loads(l) for l in open(p) if l.strip()]
    for r in rows:
        extra = set(json.loads((HERE / "tasks" / r["task"] / "task.json").read_text()).get("scope_extra", []))
        r["out_of_scope_files"] = [f for f in r.get("out_of_scope_files", []) if f not in ALLOW and f not in extra]
    return rows

def fmt(o):
    cols = ["overall", "core", "success", "reliability", "cost", "speed", "scope", "messages", "review"]
    return " | ".join(f"{o[c]:.1f}" if c in o else "n/a" for c in cols)

HDR = "| overall | core | success | reliability | cost | speed | scope | messages | review |\n|---|---|---|---|---|---|---|---|---|"

def report(p, md=None):
    rows = load(p); L = []
    methods = sorted({r["method"] for r in rows})
    L += ["# Factory Bench report", f"{len(rows)} runs, {len({r['task'] for r in rows})} tasks, methods: {', '.join(methods)}", "",
          "## Score per method (0 to 10; weights " + ", ".join(f"{k} {v}" for k, v in WEIGHTS.items()) + ")", "", "| method | " + HDR.split("\n")[0][1:], "|---|" + HDR.split("\n")[1][1:]]
    for m in methods: L.append(f"| {m} | " + fmt(aggregate([r for r in rows if r["method"] == m])) + " |")
    for name, key in [("tier", "tier"), ("language", "lang")]:
        L += ["", f"## Overall and success by {name}", "", f"| {name} | " + " | ".join(f"{m} overall / success" for m in methods) + " |", "|---|" + "---|" * len(methods)]
        for v in sorted({r[key] for r in rows}):
            cells = []
            for m in methods:
                sub = [r for r in rows if r["method"] == m and r[key] == v]
                if sub: a = aggregate(sub); cells.append(f"{a['overall']:.1f} / {a['success']:.1f}")
                else: cells.append("-")
            L.append(f"| {v} | " + " | ".join(cells) + " |")
    L += ["", "## Raw numbers per task and method (mean of runs)", "", "| task | method | runs | pass | tokens | tools | seconds | comment words | out-of-scope files |", "|---|---|---|---|---|---|---|---|---|---|"]
    for t in sorted({r["task"] for r in rows}):
        for m in methods:
            rs = [r for r in rows if r["task"] == t and r["method"] == m]
            if rs:
                L.append(f"| {t} | {m} | {len(rs)} | {sum(r['pass'] for r in rs)}/{len(rs)} | {st.mean(r['tokens'] for r in rs)/1000:.0f}k | {st.mean(r['tool_calls'] for r in rs):.0f} | {st.mean(r['seconds'] for r in rs):.0f} | {st.mean(r.get('comment_words',0) for r in rs):.0f} | {st.mean(len(r.get('out_of_scope_files',[])) for r in rs):.1f} |")
    L += ["", "## Where to look for gains", ""]
    for m in methods:
        a = aggregate([r for r in rows if r["method"] == m])
        worst = sorted([k for k in a if not k.startswith("_") and k not in ("overall",)], key=lambda k: a[k])[:2]
        L.append(f"- {m}: weakest objectives: " + ", ".join(f"{k} ({a[k]:.1f})" for k in worst))
    txt = "\n".join(L)
    if md: pathlib.Path(md).write_text(txt + "\n")
    print(txt)

def ab(p, A, B, iters=5000):
    rows = load(p); tasks = sorted({r["task"] for r in rows if r["method"] in (A, B)})
    diffs = {}
    for t in tasks:
        ra = [r for r in rows if r["task"] == t and r["method"] == A]; rb = [r for r in rows if r["task"] == t and r["method"] == B]
        if ra and rb: diffs[t] = {"pass": st.mean(r["pass"] for r in rb) - st.mean(r["pass"] for r in ra),
                                  "logtok": math.log(st.mean(r["tokens"] for r in rb) / st.mean(r["tokens"] for r in ra))}
    random.seed(0)
    def ci(key):
        v = [d[key] for d in diffs.values()]
        bs = sorted(st.mean(random.choices(v, k=len(v))) for _ in range(iters))
        return st.mean(v), bs[int(.025 * iters)], bs[int(.975 * iters)]
    m, lo, hi = ci("pass"); print(f"{B} minus {A}, {len(diffs)} paired tasks")
    print(f"pass rate difference: {m:+.2f}  95% bootstrap over tasks [{lo:+.2f}, {hi:+.2f}]  {'significant' if lo > 0 or hi < 0 else 'NOT distinguishable from 0'}")
    m, lo, hi = ci("logtok"); print(f"token ratio B/A: x{math.exp(m):.2f}  [x{math.exp(lo):.2f}, x{math.exp(hi):.2f}]  {'significant' if lo > 0 or hi < 0 else 'NOT distinguishable from 1'}")
    for t, d in diffs.items(): print(f"  {t}: pass {d['pass']:+.2f}, tokens x{math.exp(d['logtok']):.2f}")

def count_words(path, task):
    p = pathlib.Path(path)
    if not p.exists(): return 0
    t = p.read_text().split("\n", 1)[1] if "\n" in p.read_text() else ""
    return len(t.split())

def record(a):
    out, task, method, n, rd, tok, tools, sec = a[:8]; rr = int(a[8]) if len(a) > 8 and a[8] != "-" else None
    rtok = int(a[9]) if len(a) > 9 else 0
    r = subprocess.run([sys.executable, str(HERE / "bench"), "score", task, rd], capture_output=True, text=True)
    j = json.loads(r.stdout); t = json.loads((HERE / "tasks" / task / "task.json").read_text())
    row = {"task": task, "tier": t["tier"], "lang": t["lang"], "method": method, "run": int(n), "pass": j["hidden"]["pass"],
           "tokens": int(tok), "tool_calls": float(tools), "seconds": float(sec), "review_rounds": rr, "review_tokens": rtok,
           "comment_words": count_words(f"{rd}/linear/{task}.comments.md", task),
           "out_of_scope_files": j["metrics"]["out_of_scope_files"], "files_changed": j["metrics"]["files_changed"],
           "lines": j["metrics"]["lines"], "tests_touched": len(j["metrics"]["test_files_touched"]), "hidden_tail": j["hidden"]["tail"][-300:]}
    open(out, "a").write(json.dumps(row) + "\n"); print(json.dumps({k: v for k, v in row.items() if k != "hidden_tail"}))

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["record"]: record(a[1:])
    elif a[:1] == ["report"]: report(a[1], a[a.index("--md") + 1] if "--md" in a else None)
    elif a[:1] == ["ab"]: ab(a[1], a[2], a[3])
    else: print(__doc__)
