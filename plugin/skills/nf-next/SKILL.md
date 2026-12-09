---
name: nf-next
description: Compose the next mission, the brief that gives one or more ready tickets to an agent, as a Linear issue (Nanofactory method). Use when the owner or an orchestrator asks for the next mission, to write a mission, or "what do we do next", in a repository that has nanofactory.toml.
---

# Compose the next mission

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md`, `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first if they are not in context. `nanofactory.toml` gives the workspace and the team.

A mission does not describe the work: its tickets do. You choose tickets and write their brief.

1. **Find the active delivery**: the team's project `In Progress` (`list_projects` with the team and state). None, or more than one: stop and use `nf-plan`.
2. **Check what exists** (`list_issues` on the project, kind `Mission`). A mission `Todo` whose *blocked by* are all `Done` is the next one: do not write another. Missions `In Progress`, `In Review`, `Human` or `Problem` come first.
3. **Choose the tickets**: `Todo` tickets of the delivery (in its project, or sorted for it), not already in a mission, that move it towards an exit criterion. Take together what shares a scope and fits one pull request; one ticket alone is a valid mission. A ticket that is not ready (no runnable acceptance) is not taken: say so, or make it ready if it is planning's to do (`nf-plan`). If no ticket serves the active delivery, stop and ask the owner.
4. **Write the brief**: an issue of kind `Mission` in the project, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/mission.md`. Linear gives its identifier.
   - Title: what the set of tickets achieves, in a few words.
   - Sub-issues: the chosen tickets (`parentId` on each ticket).
   - Labels: `Mode` `afk`, or `hitl` only when a person must take a named decision; the review labels of `METHOD.md` section 7 that apply to any of its tickets.
   - *Blocked by*: the missions it depends on.
   - Fields: `budget` (minutes for all its tickets, all sessions; more than a few hours means two missions), `scope` (in words: the part of the code it may change; the orchestrator schedules on it, the merge checks against it), `areas` (landmarks), `decided` (accepted decisions only).
   - Description: why these tickets together, their order if it matters, out of scope, the riskiest invariant with a review label, the human decision in `hitl`, when to stop.
5. **Lint** with checklist A (A1 for each ticket, A2 for the brief), line by line, until every line holds. Read the issue back and check that the fields block parses.
6. **Set** `Todo` (in `hitl` mode, `Backlog` until the owner says go).

Tell the owner the mission's identifier, its tickets, its mode, its budget and its review triggers in a few lines.
