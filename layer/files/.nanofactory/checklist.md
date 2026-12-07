# Checklists

Managed by the `nanofactory` layer.

## A. Before a mission is `Todo` (contract lint)

Most blocked missions in the repositories this method comes from were blocked by a defect of the contract, not of the code. Check each line; fix the contract before starting.

- [ ] The mission is in the project `In Progress` of the team, and says how it serves it.
- [ ] The goal is one behaviour, stated so that someone else could tell whether it is met.
- [ ] Out of scope is written: what a reasonable agent might do and must not.
- [ ] Every acceptance check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] Every issue in `decided` is a `Done` decision. None is `In Review`, `Canceled` or `Duplicate`.
- [ ] The missions it is *blocked by* are `Done`, or will be before it starts.
- [ ] `touches` lists the files and folders the work is expected to change (indicative).
- [ ] The tickets it finishes are its sub-issues, and `Todo`.
- [ ] Its review labels name the triggers that apply (`.nanofactory/METHOD.md` section 7), or there are none.
- [ ] With a review label, the contract names the riskiest invariant, in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] "Stop when" says what done looks like, and what makes the agent stop early.
- [ ] `budget` is set, in minutes, and fits the work.
- [ ] The fields block parses as TOML.
- [ ] The mission fits in one pull request.

## B. Before a mission is `Done`

- [ ] Every acceptance check of the contract passes, and the report says how each was checked.
- [ ] Tests came before the code where there is behaviour; a test changed after its commit is named in the report.
- [ ] The repository's check passes locally, `python3 .nanofactory/check.py` included.
- [ ] No secret, no real personal data, in code, fixtures, logs, comments or documents.
- [ ] Every deviation from `touches` or from the contract is named in the report.
- [ ] Documentation that the change makes false is updated in the same pull request.
- [ ] Non-blocking findings are tickets in `Triage`, *related to* the mission; the sub-issues are `Done`.
- [ ] The targeted review, if any, is `valid`, or a human accepted the remaining findings.
- [ ] The `Report` document has its complete fields block (`.nanofactory/templates/report.md`).
- [ ] The comments `[claim]`, `[step]` and `[done]` are on the issue, with their required lines (`protocol.md` section 2).
- [ ] The mission wrote no record of planning: no project, initiative, pitch, `Product` or `Architecture`.
- [ ] `nf-audit` on this mission prints nothing.
- [ ] The pull request names the mission's identifier and says what was verified and what was not.
