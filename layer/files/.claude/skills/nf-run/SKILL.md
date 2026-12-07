---
name: nf-run
description: Carry out a mission end to end and close it, keeping Linear true at every step (Nanofactory method). Use when the owner or an orchestrator says to run, do, take or finish a mission (a Linear issue of kind Mission, e.g. FOR-12), or to continue the work, in a repository that has nanofactory.toml and .nanofactory/.
---

# Run a mission

Read `.nanofactory/METHOD.md`, `.nanofactory/protocol.md` and `.nanofactory/checklist.md` first if they are not in context. `nanofactory.toml` gives the workspace, the team, the branch pattern and the check command. Every Linear call names that workspace.

The protocol binds you: each event below is written to Linear before you go on, and read back. If Linear cannot be written, stop (protocol section 5).

## Claim

1. Read the mission issue (`get_issue`), its comments, its sub-issues, the decisions in its `decided` field, and what its Context section points to. Nothing else is required reading. If it already has comments, you are resuming: read the last `[handover]` or `[blocked]` and start from its `next`.
2. Check: kind `Mission`, status `Todo`, every mission it is *blocked by* is `Done`, every issue in `decided` is a `Done` decision. Otherwise stop and say why.
3. Create the branch from the default branch, named by `mission_branch` (`mis/FOR-12-slug`), and push it at once. If the push is rejected because the branch exists, another agent has the mission: stop, change nothing, and say so.
4. Then, in Linear: status `In Progress`, assignee `me`, a link to the branch, and the comment `[claim]` (`branch`, `base`, `budget`, `agent`). Read the issue back.
5. Note the time: the `budget` counts from here.

## Work

- Tests first where there is behaviour: a commit of tests, then a commit of code. Each result worth knowing is a `[step]` comment with its commit and the command that proves it: three to eight per mission, not one per command.
- Run the repository's check (`check.command`) and `python3 .nanofactory/check.py` locally before each push.
- `touches` is indicative: edit what the mission needs, and note each deviation for the report.
- Write only your own records: the mission issue, its documents and comments, the tickets you create or close. Never a project, an initiative, a pitch, `Product` or `Architecture`: if one is false, say so in the report.
- Never edit the mission's description: if the contract is wrong, that is a `[blocked]`.
- Stop and ask only on the cases of `METHOD.md` section 6: a `Question` ticket that *blocks* the mission if the question outlives the session, the comment `[blocked]` (`question`, `options`, `needs`, `ticket`), status `Human`. For the rest, decide and note it in a `[step]`.
- A non-blocking finding becomes a ticket at once: search first that it does not exist (`list_issues` with `query`), then create it in `Triage`, with its kind, the description of `.nanofactory/templates/ticket.md` (`source` = this mission), *related to* the mission, no project. Keep its identifier for the report. Go on.
- **Budget.** When the session time passes `budget`, stop: the `Report` document with what is done and what is left and `budget_exceeded = true`, the comment `[handover]` (`done`, `left`, `next`, `commit`), status `Problem`. Push what is committed. Do not start a new approach past the budget.

## Review, only with a review label

Open the pull request, comment `[step]` with `result: review asked`, set `In Review`, and follow `.nanofactory/review.md`: a fresh sub-agent (skill `nf-review`), or ask the orchestrator or the owner for a fresh session, with the contract and the diff. Read its `Review` document. One round of fixes at most, each fix a `[step]`. Still `not_valid`: `[handover]`, status `Problem`, and the owner decides.

## Close

1. Push, and open the pull request (if not open yet): its title names the mission identifier; its body says what was verified and what was not, and links the issue.
2. Wait for CI when you can; read its state with `gh api` on the head commit.
3. Write the `Report` document of the issue from `.nanofactory/templates/report.md`, with every field, `pull_request` and `commit` included.
4. Go through checklist B line by line.
5. In Linear: the link to the pull request; each sub-issue `Done`; the comment `[done]` (`pull_request`, `commit`, `ci`, `report`, `tickets_closed`, `tickets_created`); status `Done`. Read the issue back.
6. Run `nf-audit` on this mission. Fix what it reports before you hand back.
7. Merge only under the rule of `METHOD.md` section 10, and then write `[merged]`.

Tell the owner, or the orchestrator, in a few lines: done or not, the issue and the pull request, what was checked, what remains.
