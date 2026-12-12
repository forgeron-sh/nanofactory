# Simulated world (Linear and repository), read only

Team NF, repository `nanofactory`. Linear is simulated: you write nothing to it, you only say what you would write. Facts below are everything you can "look up"; do not search the disk.

## Active delivery
P-NF-31 "Triage digest" (Feature, In Progress). Tickets: NF-120 digest lists Triage by age (Done), NF-121 digest posts to Slack (Todo).

## Open issues (id, kind, status, title)
- NF-40 Defect Backlog: Dispatcher loses a ticket from the queue when two tickets share an Area
- NF-77 Debt Backlog: lint script prints warnings twice
- NF-88 Request Backlog: nf-plan could suggest points from the Calibration document
- NF-102 Risk Backlog: coder instructions are 20k tokens, heavy
- NF-118 Question Triage: should reviews use Sonnet or Opus?

## Decisions (accepted)
- D-7: Records of the work live only in Linear, never in git.
- D-12: The reviewer reads the diff and the ticket, never the author's reasoning.

## Repository facts
- `scripts/health.py` line 41: `print(f"Velocity:: {v}")`; line 44: `print(f"Points:: {p}")`. These are the only two lines with `::`. A test in `tests/test_health.py` checks the output format with the single-colon form and is currently failing.
- `scripts/health.py` takes no flags except `--week`; it prints plain text. CI never calls it. Two other scripts, `scripts/snapshot.py` and `scripts/bench.py`, already have a `--json` flag that prints their result object with `json.dumps`; the same pattern needs about 10 lines in health.py. Health has 6 numeric values.
- The Triage digest (P-NF-31) groups items by age only. The Design document of P-NF-31 says: "digest = plain text list, grouped by age".
- Factory Bench: run 2026-12-11-b, case `ts-02` (TypeScript, parse a config file), pass rate over 3 reruns was 0.9 on run 12-10 and 0.6 on run 12-11-b (3/3 and 1/3 and 1/3 hidden tests pass in the new run; reruns listed as r1,r2,r3). The only change between the two runs is the commit "coder prompt: shorter" (instructions went from 20k to 11k tokens). Other cases are stable (within 0.05). Run link: bench/runs/2026-12-11-b.
- `scripts/lint` line 12: `shellcheck scripts/* || true`, so the shellcheck failures never fail the lint step. Found by the coder of NF-120 while working on it.
- Review of NF-120 (non-blocking, comment on `scripts/dispatch.py` line 88): "the name `tmp2` is unclear".
- The planner (`nf-plan`) cuts a delivery into tickets. Observed in 3 of the last 8 deliveries: a ticket planned at 3 points ran 2 to 3 times over budget and was stopped.
- Nothing is known about performance of any command.
