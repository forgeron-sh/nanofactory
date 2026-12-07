---
name: nf-next
description: Choose and write the next mission contract as a Linear issue (Nanofactory method). Use when the owner or an orchestrator asks for the next mission, to write a mission, or "what do we do next", in a repository that has nanofactory.toml and .nanofactory/.
---

# Write the next mission

Read `.nanofactory/METHOD.md`, `.nanofactory/protocol.md` and `.nanofactory/checklist.md` first if they are not in context. `nanofactory.toml` gives the workspace and the team.

1. **Find the active delivery**: the team's project `In Progress` (`list_projects` with the team and state). None, or more than one: stop and use `nf-plan`.
2. **Check what exists** (`list_issues` on the project, kind `Mission`). A mission `Todo` whose *blocked by* are all `Done` is the next one: do not write another. Missions `In Progress`, `In Review`, `Human` or `Problem` come first.
3. **Choose** the smallest piece that moves the delivery towards an exit criterion, or closes tickets it owns (sorted tickets in `Backlog`). If it does not serve the active delivery, stop and ask the owner.
4. **Write** the issue in the project, from `.nanofactory/templates/mission.md`. Linear gives its identifier; nobody picks a number.
   - Title: a behaviour, in a few words.
   - Behaviour, not implementation. Acceptance: commands or observations that exist today.
   - Labels: kind `Mission`; `Mode` `afk`, or `hitl` only when a person must take a named decision; the review labels of `METHOD.md` section 7 that apply.
   - *Blocked by*: the missions it depends on.
   - Sub-issues: the tickets it finishes; set them `Todo`.
   - Fields: `budget` (minutes; a mission that needs more than a few hours is two missions), `touches` (as precise as you can: the orchestrator schedules on it), `decided` (accepted decisions only).
5. **Lint** the contract with checklist A, line by line, until every line holds. Read the issue back and check that the fields block parses.
6. **Set** `Todo` (in `hitl` mode, `Backlog` until the owner says go).

Tell the owner the mission's identifier, its mode, its budget and its review triggers in three lines.
