# Indicators, steering and evaluation

Three loops, none inside an agent session: `steer` orders the work at every dispatcher pass, `indicators` says once a day whether the factory is healthy, Factory Bench says whether a change to the method is better. All three are scripts; the only agent is `nf-steer`, launched on a decision.

## Steering

`steer` reads the planning snapshot and the ledger and prints the digest: each delivery's health (on track, at risk, off track: the same words as Linear's project updates), the tickets to start, the decisions for the owner, the watch list.

Order of ready tickets: the delivery's Linear priority first, then, inside a priority,

`score = (V + T + U + K + C) / points` (points: the estimate, 3 when missing, flagged)

| Term | Meaning | Values |
| --- | --- | --- |
| V | the delivery's Linear priority | Urgent 8, High 5, Medium 3, Low 2, none 1 |
| T | days needed at the delivery's pace over days left | 1 or more: 8; 0.8: 5; 0.5: 3; else 1; no target date: 1 |
| U | points of open tickets waiting on this one, transitively | 0: 0; up to 2: 1; up to 5: 3; up to 8: 5; more: 8 |
| K | kind | Defect 3, Debt 1, Task 0 |
| C | on the delivery's critical path (longest chain in points) | 2 or 0 |

A weighted shortest job first (cost of delay over size). The scales are initial, to recalibrate on the bench after about 30 real tickets. Breaker: a delivery past its appetite in days, or its `Budget USD`, is not extended silently: the digest puts cut, reshape or extend to the owner, cut by default. No review gate and no WIP formula: the simulation showed both hurt or say nothing (planning spike).

`nf-steer` runs only when the digest has a `Decisions` line, once a day at most, or when the owner asks. It reads the digest and the pitch concerned, says where things stand in six lines and recommends one option per decision. It writes nothing to Linear.

## Health

Seven indicators, read together, never as targets. Every figure is derived by a script
from git, GitHub, Linear state changes, CI and the ticket points; the agent reports one line (`messages.md`, The Report line).
Window: the last 10 working days. A rate over fewer than 5 tickets is shown with `~` and raises no alert.

| # | Axis | Indicator | Formula | Data | Free or reported |
| --- | --- | --- | --- | --- | --- |
| 1 | Health | Burn of a delivery | `(points left / pace) / working days left`, pace = points Done per working day over the window | Estimate, Done dates, target date | free (same as `schedule`) |
| 2 | Flow | Throughput | `points Done in the window / 10` | Linear Done transitions, Estimate | free |
| 3 | Flow | Cycle p85 and stuck | p85 of `Done - Started` in working days; stuck = In Progress older than 2 x p85 | Linear state changes | free |
| 4 | Quality | First pass | `tickets Done with CI green on the first push and one review round / tickets Done` | GitHub checks, reviews | free |
| 5 | Quality | Escape | `tickets Done reverted or followed by a linked Defect within 14 days / tickets Done` | git reverts, `Fixes NF-x` | free |
| 6 | Cost | USD per point | `sum of session cost of Done tickets / points Done` | `total_cost_usd` of each job in the dispatcher's ledger | free (hook or cron) |
| 7 | Learning | Spec cause | `tickets Done whose Report line says cause contract or scope / tickets Done` | the report line, field `cause` | reported |

Only #7 and the checks of `proof` and `unverified` come from the agent. Offline, not per ticket: the Factory Bench
score, run when the method changes (pass rate, pass^k, tokens per pass), never as a live gauge.

### Rules (each ends in a steer decision)

| Signal | Rule | Decision |
| --- | --- | --- |
| Burn above 1 | `at risk`, above 2 `off track` | the update `At risk`, the owner cuts, reframes or extends (breaker) |
| Burn between 0.8 and 1 | `watch` | shown only |
| Stuck | an In Progress ticket older than 2 x p85 | steer stuck rule: hand over or split |
| Escape | one in the window | no new bet in that delivery until read (error budget policy) |
| First pass | delivery under the factory by 25 points, at least 8 tickets | Decisions line: read the verdicts and the contract |
| Spec cause | 25 percent or more, at least 5 tickets | Decisions line: tickets under-specified, check the Spec and Contract gate |
| USD per point | delivery above 1.5 x the median of tickets, at least 5 tickets | Decisions line: ticket size or model |
| Throughput | last 5 days under half of the 5 before | look at tickets waiting on a person |

An alert is read once a day by `steer`, never paged (SRE: every alert must be actionable). Absolute thresholds are
initial choices: replace them by the factory's own median after 20 tickets.

### Not measured, and why

- Lines, commits, tool calls, comment words, tokens alone: activity, gamed by padding (SPACE, DORA say so).
- Time, cost or quality stated by the agent: an opinion on its own work; it is measured .
- Agent confidence or self-score: uncalibrated, and it would be optimised.
- Per-agent or per-model ranking: no stable unit, and it breeds finger-pointing (DORA).
- Acceptance rate of suggestions: there is no suggestion step, the contract is the acceptance.
- Session facts, fingerprints, 15-column tables: no steering decision reads them.
- Pass rate as a live gauge: the Bench is at ceiling (100 percent), it only discriminates on cost and time.

## Evaluation: Factory Bench

The method is code: a change to a skill, a template or a rule of the dispatcher is a pull request, and it is measured before it merges.

- Run the bench on the changed role with at least 2 runs per cell (3 where two variants are close): author tasks for `nf-run`, frozen review cases for `nf-review`, intake samples for `nf-intake`.
- Compare with the current method on the same cells: pass rate and pass^k (all runs pass), cost per pass, p85 duration, review detection and false blocks.
- Adopt when quality is not lower on any cell and cost per pass is not more than 10 percent higher; otherwise say which cell regressed.
- Keep a set of cases never used to tune a method, and add a case each time an escape is found in real work.
- Report the noise: run count, spread, and whether the tasks still discriminate. A cell where every variant passes says nothing about quality.
