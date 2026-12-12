# Nanofactory V2: drop-in files (PROPOSAL, do not merge)

Nothing here is adopted or wired into `plugin/`. It is the file set of the V2 model, ready to replace the current method once the owner validates it, step by step (the migration plan is in the V2 document, linked from the pull request). The reasoning, the evidence and the decision log are Linear-style records kept out of git (principle 9 of `model.md`); this folder holds only what Claude Code and the scripts read.

## What replaces what

| V2 file | Replaces in `plugin/` | Source and state |
| --- | --- | --- |
| `reference/model.md` | `core.md`, `records.md`, `events.md`, `delta.md`, `dates-updates.md`, most of `ticket.md` | new; entities as a pool of issues, 9 statuses, scripts as the only routine writer |
| `reference/messages.md` | `templates/comments.md`, `telemetry.md` (agent part) | spike 2 templates plus the Report line of PR 72; measured in the V2 trials |
| `reference/dispatch.md`, `reference/lander.md`, `scripts/nf-dispatch`, `scripts/nf-runner` | `nf-orchestrate`, `nf-land`, `landing.md` | PR 68, prompts re-pointed to the V2 skills; 14 deterministic tests pass; file backend only |
| `reference/frame.md`, `scripts/nf-brief` | `design-gate.md`, `decide.md` (study), `templates/pitch.md` | PR 65 and flow v2, pool issues instead of project documents; 5 tests pass |
| `reference/intake.md`, `templates/intake.md`, `skills/nf-intake` | Findings of `work.md`, the `Triage` part of `nf-plan` | PR 71, kinds and links mapped to V2 |
| `reference/indicators.md`, `scripts/steer`, `scripts/indicators`, `skills/nf-steer` | `reports.md`, `snapshot.md` (in part), `nf-health`, `nf-wrapup`, `nf-session`, `audit.md` (in part) | PRs 70 and 72, plus the Factory Bench gate |
| `scripts/report-line` | the Session and Points comments | new; 5 tests pass |
| `skills/nf-run` | `nf-run`, `work.md`, checklist B | spike 2 coder, adapted to the dispatcher |
| `skills/nf-review` | `nf-review`, `reviewer.md`, `review.md` | spike 2 reviewer v2; 24 reviews in the V2 trials |
| `skills/nf-plan` | `nf-plan`, `nf-next`, `delivery.md` | PR 69 decomposition plus delivery and breakdown |
| `skills/nf-research`, `skills/nf-design` | `nf-decide` (research part), `nf-spike` (concept), `nf-bench` (product benches become spikes) | PR 64, pool issues |
| `templates/*.md` | the 27 templates of `reference/templates/` | initiative (PR 69), delivery, ticket, design, spec, research, intake |

Not rewritten yet, kept as they are until their step of the migration: `nf-setup`, `nf-migrate`, `writing.md`, `audit.md` (its Linear-against-git checks shrink to what `indicators` does not cover), the release workflow.

## Size

| | Current `plugin/` | V2 |
| --- | --- | --- |
| Reference files read by skills (with templates) | 22 files and 27 templates, 324 KB | 7 files and 7 templates, 37 KB |
| Skills | 15, 78 KB | 9 planned (7 here plus `nf-setup` and `nf-migrate`), 19.5 KB for the 7 |
| What the author reads before coding | about 87 KB (`nf-run` and the files it sends to) | 5 KB (`nf-run` and `messages.md`) |

## Run the tests

```sh
python3 -m unittest discover -s proposals/v2/tests -p 'test_*.py'
```

24 tests: the dispatcher with stub agents (14), the Brief tool (5), the Report line parser (5). No model, no Linear.

## Known gaps in these files

- `nf-dispatch` still reads and writes its file backend with the spike's `DES-n` and `RES-n` ids; the Linear backend (pool issues, gate lines, the GitHub integration's statuses) is to write, behind a read-only first step.
- `nf-runner` follows the official headless documentation (`--bare`, `--max-turns`, `--max-budget-usd`, `--output-format json`) and was never run: `claude -p` is not signed in in the containers used so far.
- `steer` and `indicators` read their own sample files; they must share one reader of the planning snapshot and the dispatcher's ledger.
