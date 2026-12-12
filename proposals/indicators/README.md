# Steering indicators (PROPOSAL)

Seven indicators derived by script, plus one report line for the agent. Nothing is adopted, nothing is written to Linear.

- `indicators.md` the spec: formulas, data, rules to steer decisions, what is not measured.
- `report-line.md` the line template and the instruction for agents.
- `scripts/indicators` derivation: `dashboard LEDGER DELIVERIES`, `bench RUNS.jsonl`, `jobs RUNS.csv`.
- `sim/` simulated ledger (`make_ledger.py`, seed 7) and copies of the Factory Bench and orchestrator-less runs.
- `trial/` outputs: `dashboard.txt`, `bench.txt`, `jobs.txt`, `noise.txt` (`noise.py`: 200 simulated factories).

Run: `python3 scripts/indicators dashboard sim/ledger.jsonl sim/deliveries.json --today 2026-12-24`
Prices are an ASSUMED 6 USD per million tokens; the real ones come from `Calibration`.
