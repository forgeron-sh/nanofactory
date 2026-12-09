# Checklists

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

## A. Before a ticket is `Todo`, and a mission is `Todo`

Most blocked missions in the repositories this method comes from were blocked by a defect of the contract, not of the code. Check each line; fix the ticket or the brief before starting.

### A1. Each ticket of the mission

- [ ] It says what is wrong or wanted so that someone else could tell whether it is done.
- [ ] Its acceptance is written, and every check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] It is `Todo`, and not already a sub-issue of another mission.

### A2. The brief

- [ ] The mission is in the project `In Progress` of the team, and says how its tickets serve it.
- [ ] It has at least one ticket as sub-issue, and its tickets fit in one pull request.
- [ ] `scope` says, in words, the part of the code the mission may change; `areas` locate it.
- [ ] Out of scope is written: what a reasonable agent might do and must not.
- [ ] Every issue in `decided` is a `Done` decision. None is `In Review`, `Canceled` or `Duplicate`.
- [ ] The missions it is *blocked by* are `Done`, or will be before it starts.
- [ ] Its review labels name the triggers that apply (`METHOD.md` section 7), or there are none.
- [ ] With a review label, the brief names the riskiest invariant, in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] "Stop when" says what done looks like, and what makes the agent stop early.
- [ ] `budget` is set, in minutes, and fits the tickets.
- [ ] The fields block parses as TOML.

## B. Before a mission is `Done`

- [ ] Every ticket is `Done` with its own `[done]` (each acceptance check and how it passed), or back in `Backlog` with a `[handover]` that says why.
- [ ] Tests came before the code where there is behaviour; a test changed after its commit is named in the report.
- [ ] The repository's check passes locally, `python3 check.py` included.
- [ ] No secret, no real personal data, in code, fixtures, logs, comments or documents.
- [ ] Every change outside the scope, and every departure from the brief, is named in the report's `deviations` with why; the `[done]` lists the files outside the areas.
- [ ] Documentation that the change makes false is updated in the same pull request.
- [ ] Non-blocking findings are tickets in `Triage`, *related to* the mission.
- [ ] The targeted review, if any, is `valid`, or a human accepted the remaining findings.
- [ ] The `Report` document has its complete fields block (`templates/report.md`).
- [ ] Every deliverable is a document in the drive it belongs to, with its title prefix, and is cited in the `[done]` and the report's `deliverables`; a file that is not text is in git and linked by commit.
- [ ] The mission carries `[claim]` (and a `[resume]` per later session), its `[step]` and its `[done]`; each ticket carries what concerns it; all with their required lines (`protocol.md` section 2).
- [ ] The mission wrote no record of planning: no project, initiative, pitch, `Product` or `Architecture`, and edited no project or team document it did not create.
- [ ] `nf-audit` on this mission prints nothing.
- [ ] The pull request names the mission's identifier and its tickets, and says what was verified and what was not.
