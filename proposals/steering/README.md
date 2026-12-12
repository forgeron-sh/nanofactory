# Steering: planning and prioritisation without an orchestrator (PROPOSAL, nothing adopted)

Status: proposal. Nothing is wired into `plugin/`, nothing was written to the real Linear, nothing runs on `main`.
The report (French, with sources) is `planner/rapport.md` in the project files.

## What this is

A small deterministic script, `plugin/scripts/steer`, and a short skill, `plugin/skills/nf-steer/SKILL.md`.

- The script reads the planning snapshot (`plugin/reference/snapshot.md`) and prints a digest: pace, deliveries and their health,
  the tickets to start now with their score, the tickets to prepare for `nf-next`, the decisions only the owner can take, and what to watch.
- The dispatcher calls it after every pass to choose which ready tickets to launch (`launch` in `--json`). 0 tokens.
- The skill is run by an agent only when a decision is due (a flag in the digest, or the owner asks). It reads the digest, says where
  things stand in six lines, and recommends one option per decision. It writes nothing on its own.

## The score

For a ticket that is `Todo` with every blocker closed, in a delivery `In Progress`:

```text
score = (V + T + U + K + C) / points        points = planned points, 3 when unpointed (flagged)
```

| Term | Meaning | Value |
| --- | --- | --- |
| V value | the owner's priority of the delivery (Linear) | Urgent 8, High 5, Medium 3, Low 2, none 1 |
| T time criticality | days the delivery needs at its pace over days left; pace = factory median pts/day divided by the active deliveries | ratio over 1: 8, from 0.8: 5, from 0.5: 3, else 1 (no target date: 1) |
| U unblock value | planned points of the open tickets that wait on this one, transitively | 0: 0, up to 2: 1, up to 5: 3, up to 8: 5, more: 8 |
| K kind | a defect is worth fixing early, a debt a little | Defect 3, Debt 1, Task 0 |
| C critical path | the ticket is on the longest chain of points of its delivery (only when the delivery has several open tickets) | 2 or 0 |

Order: with `--order priority-first` (default, recommended), the delivery's Linear priority decides and the score breaks ties inside a priority; with `--order score`, the score alone. Ties: older ticket first, then identifier. In flight work is never displaced (finish before start).
Worked example (`spike/sample-snapshot.json`): NF-23 = (V5 + T8 + U8 + K0 + C2) / 3 = 7.67; NF-22, one point, no dependents = (5 + 8) / 1 = 13.
Small tickets float up, as in every WSJF; that is intended, and what the simulation measures.

## Rules, not scores

- **Capacity.** Tickets in `In Progress` may not exceed `--max-wip` (runner slots). With `--review-cap N`, no ticket starts while N wait in `In Review`, `Human` or `Problem`.
- **Breaker (Shape Up).** A delivery past its appetite (working days since start) or past its budget (`budget_usd`, from the `cost_usd` of its tickets) with points left is held: no new dispatch, and the owner gets "cut, re-shape or extend?".
- **Health.** `off track` at a ratio of 1.25 or more, past appetite or past budget; `at risk` from 0.8, or when the budget share spent exceeds the points share done by 25 points (from 40 % spent).
- **Stuck.** In flight longer than the greater of `--stuck-days` and the p85 cycle time; `Human` or `Problem` for one working day or more is a decision.
- **Bets.** With `--bets N`, a delivery in `Backlog` or `Planned` is ranked by (V + T) / appetite days, and a slot opens when fewer than N deliveries are active or one is nearly done. The script ranks; the owner bets.

## Snapshot fields added (all optional)

`tickets[].started_at`, `tickets[].status_since`, `tickets[].cost_usd`, `projects[].appetite_days`, `projects[].budget_usd`, `projects[].title`.
`cost_usd` comes from `scripts/session-facts` and the `Calibration` prices (`factory-data` already prices the tokens).
The script reads the same field names as `velocity` and `schedule` but not their validator: to adopt it, move it onto their reader and
the allocation of the pilot order (NF-88), which replaces the equal share of the pace between deliveries.

## Files

- `plugin/scripts/steer`, `plugin/skills/nf-steer/SKILL.md`: the files meant to be adopted.
- `spike/sim.py`: the simulation (it imports the real script), `spike/results.txt`, `spike/runs.csv`, `spike/sample-snapshot.json`, `spike/sample-late.json` (a day-10 state that exercises every flag).
