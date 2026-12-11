# Factory Bench

A benchmark of coding tasks to evaluate **agent methods** (the instructions given to an author, a coder, a reviewer), not models. It answers: is method B better than method A, on which objective, on which kind of task, and by how much beyond the noise.

Real tasks (TypeScript and Rust first, a little Python), hidden tests, repeated runs, a 0 to 10 score per objective computed from measurements only.

## Layout

```text
factory-bench/
  bench               prepare / score / validate / list (Python 3 standard library only)
  report.py           record runs, report scores, A/B comparison
  tasks/<id>/         task.json, ticket.md, hidden/gold.patch, hidden/test.patch
  prompts/            the task prompts given to an agent for each method (old, new, raw)
  notes/              study of existing benchmarks, per language notes (tooling, dialect, sources)
  results/<label>/    runs.jsonl (one line per run) and report.md
```

Prerequisites: git, node 22 with npm and pnpm, Rust stable with cargo, Python 3 with pytest and mpmath. Network access to GitHub, npm and crates.io. A warmed copy of each repository is cached in `~/.cache/factory-bench` (set `BENCH_CACHE`), about 9 GB for the 12 tasks.

## Use

```sh
./bench list
./bench validate <task>                  # base must fail the hidden tests, base + gold patch must pass (mandatory for a new task)
./bench prepare <task> /tmp/runs/A/<task>/r1   # fresh repo, no upstream history, ticket in linear/, local origin
# ... an agent works RUN/repo following a method ...
./report.py record results/mylabel/runs.jsonl <task> <method> 1 /tmp/runs/A/<task>/r1 <tokens> <tool_calls> <seconds> [review_rounds] [review_tokens]
./report.py report results/mylabel/runs.jsonl --md results/mylabel/report.md
./report.py ab results/mylabel/runs.jsonl <methodA> <methodB>
```

Rules of a measured run: score runs one at a time (parallel Rust scoring produced one flaky failure; `bench score` retries a failure once and the retry is recorded); 3 runs per task and method (2 were used for the first data, which is the minimum, not the target); run the same tasks for every method; never tune a method on the tasks you report (keep tasks aside as a holdout).

## Objectives and scale

Every run gives raw numbers. Each objective becomes a score from 0 to 10; a task's score is the mean over its runs; a method's score is the mean over tasks.

| Objective | Measure | 10 | 0 | Weight |
| --- | --- | --- | --- | --- |
| success | hidden tests pass (run passes or not) | pass | fail | 30 |
| reliability | all runs of a task pass (pass^k, as in tau-bench) | all pass | one fails | 15 |
| cost | tokens of the author plus of the review, log scale | 60k or less | 200k or more | 20 |
| speed | wall time, log scale | 30 s or less | 300 s or more | 10 |
| scope | files changed that the real fix and its tests did not touch, minus 2.5 per file | none | 4 files or more | 10 |
| messages | words of the comments the method writes, log scale (n/a if the method writes none) | 60 words or less | 250 or more | 5 |
| review | rounds needed (1 = 10, 2 = 6, 3 or more = 0), n/a without review | 1 round | 3 or more | 10 |

A failed run scores 0 on cost and speed: a cheap failure is not a saving. `overall` renormalises over the objectives a method has; `core` uses only success, reliability, cost, speed and scope, so it is the fair column to compare methods that differ in messages and review. Tool calls, lines changed and tests touched are reported but not scored. The anchors are in `report.py` (`ANCHORS`, `WEIGHTS`): change them there, and change them for all methods at once.

Why these choices: success and reliability carry 45 % because a method that is cheap and wrong is useless; reliability separates a method that works every time from one that works on average, which Ely asked as a stability criterion; log scales because a doubling of tokens matters the same at 60k as at 120k; the token floor is about 50k (base context of a subagent), so 60k is the best a method can really do.

## Optimising with it

- `report.py report` lists, per method, the weakest objectives, and gives results per tier and per language, so you see where a method loses (for example the old method loses on messages and speed, not on success).
- `report.py ab A B` compares two variants of an instruction task by task, with a bootstrap interval over tasks; it says "NOT distinguishable" when the interval contains no change. To A/B one instruction: copy the prompt, change one rule, run both variants on the same tasks at least 3 times each, compare.
- Per-role cost: record `review_tokens` separately (done), and add author/reviewer/fixer tokens per run if you want to attribute cost to a role.

## Tasks

See `notes/typescript.md`, `notes/rust.md` and the table in `results/first-data/REPORT.md`. Selection rules: permissive licence; base commit, gold patch and test patch available; hidden command fails at base and passes with the gold patch; ticket understandable without the patch; tests run in this container in under 5 minutes; preference for fixes dated after the model cutoff (contamination). The study of existing benchmarks (SWE-bench family, Aider polyglot, Terminal-Bench, tau-bench, METR) is in `notes/existing-benchmarks.md`.

## Anti-leak and known limits

- The workspace is a new `git init` with one commit: no upstream history (which holds the fix). Hidden tests are applied only at scoring time.
- Agents are told to read only their run directory and the method files; there is no sandbox, so a determined agent could read `tasks/`. Check traces if you suspect it.
- Scope detection is a file-level heuristic: a test inside the fixed file (Rust unit tests) or a changelog line can look out of scope. `task.json` may list `scope_extra` files, and `CHANGELOG.md` is always allowed.
- Tokens are the subagent totals (cache included, about 50k of base context per run), not billed tokens.

## Method files

The prompts in `prompts/` point to the method under test: `old` reads `plugin/` of this repository, `new` reads `proposals/after-method/` of branch `claude/project-thread-e4d4e6` (checked out with `git worktree add /tmp/afterwt origin/claude/project-thread-e4d4e6`, the path written in `prompts/new_*.md`). To test another variant, copy a prompt file, point it at the variant's folder, and give it a new method name when recording.

## Roles and mixes

The same tasks evaluate each role alone, so a method can be improved one role at a time and roles can be mixed (`report.py roles runs.jsonl results/roles`).

| Role | What it is judged on | Data |
| --- | --- | --- |
| coder | its result before any review: hidden tests, tokens of its own phase, time, scope, message length (weights 35, 30, 15, 10, 10) | `runs.jsonl`, coder prompt per method |
| reviewer | frozen diffs: `bench case-prepare <case> <dir>` builds a repo with a fixed diff (reviews/<case>.diff) and a neutral "done" claim; defect cases are validated (visible check passes, hidden tests fail), clean cases the other way round. Scores: detection 50, no false alarm 30, cost 20 | `reviews/`, `results/roles/reviews.jsonl` |
| author | what its ticket allows a fixed coder to do: hidden pass 50, coder tokens 30, ticket length 20. The author gets a short user report (`authors/<task>.report.md`) and read-only access to the repo | `authors/`, `results/roles/authors.jsonl` |

A mix is a cell (author, coder, reviewer), each one of old, new, raw. Data of a cell: the author writes `ticket-out.md`; `bench prepare` then `cp ticket-out.md RUN/linear/<task>.md`; a coder with its prompt works it; `bench score` gives the hidden result; the reviewer reviews the coder's branch (copy the run directory first, each reviewer writes its own `Review.md`). Main effects are read by comparing cells that differ in one role only. A full 2 x 2 x 2 on 3 tasks costs about 24 author or coder phases and 12 reviews (roughly 2 million tokens); the first sample here ran only the cells needed to validate the machinery (see `results/roles/roles.md`).

To add a reviewer case from a real fix: apply the fix to the base commit, remove one half of it (or one guard), keep the tests of the remaining half, save `reviews/<id>.diff` and `reviews/<id>.json` (task, kind, keywords), then `bench case-validate <id>`. Upstream fixes are not guaranteed clean: two upstream Rust fixes had a real residual bug that reviewers found, so a clean case needs a reference oracle (hidden tests are not enough).
