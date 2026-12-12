---
name: indicators
description: The seven steering indicators of the factory, formulas, sources, rules (PROPOSAL)
---
# Steering indicators

PROPOSAL, not adopted. Seven indicators, read together, never as targets. Every figure is derived by a script
from git, GitHub, Linear state changes, CI and the ticket points; the agent reports one line (`report-line.md`).
Window: the last 10 working days. A rate over fewer than 5 tickets is shown with `~` and raises no alert.

| # | Axis | Indicator | Formula | Data | Free or reported |
| --- | --- | --- | --- | --- | --- |
| 1 | Health | Burn of a delivery | `(points left / pace) / working days left`, pace = points Done per working day over the window | Estimate, Done dates, target date | free (same as `schedule`) |
| 2 | Flow | Throughput | `points Done in the window / 10` | Linear Done transitions, Estimate | free |
| 3 | Flow | Cycle p85 and stuck | p85 of `Done - Started` in working days; stuck = In Progress older than 2 x p85 | Linear state changes | free |
| 4 | Quality | First pass | `tickets Done with CI green on the first push and one review round / tickets Done` | GitHub checks, reviews | free |
| 5 | Quality | Escape | `tickets Done reverted or followed by a linked Defect within 14 days / tickets Done` | git reverts, `Fixes NF-x` | free |
| 6 | Cost | USD per point | `sum of session cost of Done tickets / points Done` | session transcripts priced by `Calibration` | free (hook or cron) |
| 7 | Learning | Spec cause | `tickets Done whose Report line says cause contract or scope / tickets Done` | the report line, field `cause` | reported |

Only #7 and the checks of `proof` and `unverified` come from the agent. Offline, not per ticket: the Factory Bench
score, run when the method changes (pass rate, pass^k, tokens per pass), never as a live gauge.

## Rules (each ends in an existing steer decision)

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

## Not measured, and why

- Lines, commits, tool calls, comment words, tokens alone: activity, gamed by padding (SPACE, DORA say so).
- Time, cost or quality stated by the agent: an opinion on its own work; it is measured (existing rule of `telemetry.md`).
- Agent confidence or self-score: uncalibrated, and it would be optimised.
- Per-agent or per-model ranking: no stable unit, and it breeds finger-pointing (DORA).
- Acceptance rate of suggestions: there is no suggestion step, the contract is the acceptance.
- Session facts, fingerprints, 15-column tables: no steering decision reads them.
- Pass rate as a live gauge: the Bench is at ceiling (100 percent), it only discriminates on cost and time.
