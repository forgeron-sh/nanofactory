---
name: nf-run
description: Carry out a mission (the brief that gives one or more tickets to an agent) end to end or resume it, keeping Linear true at every step (Nanofactory method). Use when the owner or an orchestrator says to run, do, take, resume or finish a mission (a Linear issue of kind Mission, e.g. FOR-12), or to continue the work, in a repository that has nanofactory.toml.
---

# Run a mission

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md`, `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first if they are not in context. `nanofactory.toml` gives the workspace, the team, the branch pattern and the check command. Every Linear call names that workspace.

The protocol binds you: each event below is written to Linear before you go on, and read back. If Linear cannot be written, stop (protocol section 5). What concerns the mission as a whole is written on the mission; what concerns one ticket is written on that ticket.

## Read

Read the mission issue (`get_issue`) and its comments, each of its tickets (sub-issues) with their comments, the decisions in its `decided` field, and what the brief and the tickets point to. Nothing else is required reading.

## Start: claim or resume

**First session** (no `[claim]` on the mission):

1. Check: kind `Mission`, status `Todo`, at least one ticket, every mission it is *blocked by* is `Done`, every issue in `decided` is a `Done` decision. Otherwise stop and say why.
2. Create the branch from the default branch, named by `mission_branch` (`mis/FOR-12-slug`), and push it at once. If the push is rejected because the branch exists, another agent has the mission: stop, change nothing, and say so.
3. Then, on the mission: status `In Progress`, assignee `me`, a link to the branch, the comment `[claim]` (`branch`, `base`, `budget`, `agent`). Read it back.

**Later session** (a `[claim]` exists):

1. Resume only if the mission's last agent comment is a `[handover]`, or a `[blocked]` the owner has answered (a person's comment after it, or the blocking question `Done`). If it is `In Progress` with a `[step]` last, another session may be at work: stop and say so.
2. Check out the mission's branch, merge the default branch into it if it moved, and start from the `next` of the last `[handover]`.
3. On the mission: status `In Progress`, the comment `[resume]` (`branch`, `from`, `after`, `spent`, `agent`). Read it back.

Note the time. The `budget` counts all sessions: what is left is `budget` minus `spent`.

## Work, ticket by ticket

- Take the tickets in the order the brief gives, or the order that makes sense. For each: set it `In Progress`; tests first where there is behaviour (a commit of tests, then a commit of code); then its acceptance, check by check.
- When a ticket's acceptance holds: the comment `[done]` on the ticket (`mission`, `commit`, `checks`, `deliverables`), then the ticket `Done`.
- A result that concerns one ticket is a `[step]` on that ticket; a result that concerns the mission (the repository's check green on the whole, the pull request opened, a change outside the scope and why) is a `[step]` on the mission. Three to eight comments per mission in all, not one per command.
- Run the repository's check (`check.command`) and `python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"` locally before each push.
- Stay within the `scope`. If a ticket needs more, do it, say why in a `[step]` on the mission, and keep it for the report's `deviations`.
- A ticket you cannot finish (blocked by something outside the mission, larger than it looked): the comment `[handover]` on the ticket (`why`), the ticket back to `Backlog`, removed from the mission's sub-issues. The other tickets go on.
- Write only your own records: the mission, its documents and comments, its tickets, the tickets you create. Never a project, an initiative, a pitch, `Product` or `Architecture`: if one is false, say so in the report. Never add a ticket to the mission: a new need is a ticket in `Triage`.
- Never edit the mission's description, nor a ticket's acceptance: if one is wrong, that is a `[blocked]`.
- Stop and ask only on the cases of `METHOD.md` section 6: a `Question` ticket that *blocks* the mission if the question outlives the session, the comment `[blocked]` on the mission (`question`, `options`, `needs`, `ticket`), status `Human`. For the rest, decide and note it in a `[step]`.
- **Deliverables.** A document the work produces (an analysis, a spec, a guide, notes) goes in the drive it belongs to (`METHOD.md` section 2, Drives): on the ticket when it is proper to one ticket, on the mission otherwise, or added to the project's drive when it serves the whole delivery. From `${CLAUDE_PLUGIN_ROOT}/reference/templates/deliverable.md`, with its title prefix. Never edit a project or team document you did not create. A file that is not text stays in git; the document links to its commit.
- A non-blocking finding becomes a ticket at once: search first that it does not exist (`list_issues` with `query`), then create it in `Triage`, with its kind, the description of `${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md` (`source` = this mission), *related to* the mission and to the ticket it concerns, no project. Keep its identifier for the report. Go on.

## End of a session that does not close the mission

When the budget is spent, or the session must end: update the `Report` document (what is done, what is left, minutes so far, `budget_exceeded` if so), push what is committed, the comment `[handover]` on the mission (`done`, `left`, `next`, `commit`), status `Problem`. Do not start a new approach past the budget. The next session resumes from your `next`.

## Review, only with a review label

Open the pull request, comment `[step]` on the mission with `result: review asked`, set `In Review`, and follow `${CLAUDE_PLUGIN_ROOT}/reference/review.md`: a fresh sub-agent (skill `nf-review`), or ask the orchestrator or the owner for a fresh session, with the brief, the tickets and the diff. Read its `Review` document. One round of fixes at most, each fix a `[step]`. Still `not_valid`: `[handover]`, status `Problem`, and the owner decides.

## Close

1. Every ticket is `Done` with its `[done]`, or back in `Backlog` with its `[handover]`. At least one is `Done`; if none is, this is not a close but a `[handover]`.
2. Push, and open the pull request (if not open yet): its title names the mission; its body lists the tickets, says what was verified and what was not, and links the mission.
3. Wait for CI when you can; read its state with `gh api` on the head commit.
4. List the files the pull request changes that are outside the `areas` (`gh api repos/{owner}/{repo}/pulls/{n}/files`); each must be in `deviations` with why.
5. Write the `Report` document of the mission from `${CLAUDE_PLUGIN_ROOT}/reference/templates/report.md`, with every field.
6. Go through checklist B line by line.
7. On the mission: the link to the pull request, the comment `[done]` (`pull_request`, `commit`, `ci`, `report`, `tickets`, `tickets_created`, `deliverables`, `outside_areas`), status `Done`. Read it back.
8. Run `nf-audit` on this mission. Fix what it reports before you hand back.
9. Merge only under the rule of `METHOD.md` section 10, and then write `[merged]`.

Tell the owner, or the orchestrator, in a few lines: done or not, the mission, its tickets and the pull request, what was checked, what remains.
