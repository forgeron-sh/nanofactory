---
name: nf-next
description: Make the next tickets of the active delivery ready to be worked (Nanofactory method): acceptance, budget, scope, labels, split when too large, linted, then Todo. Use when the owner or an orchestrator asks what comes next, to prepare or write the next tickets, or when no ticket is ready, in a repository whose AGENTS.md has a Nanofactory section.
---

# Make the next tickets ready

Makes the next tickets of the active delivery, or a one-shot fix, ready to be worked, and sets them `Todo`.

Inputs: how many tickets the owner or the orchestrator asked for. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start, with its Principles for every level. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

1. **Find the active delivery.** Read `delivery.md`, Initiative, pitch and delivery, and `ticket.md`, Ticket, points and sub-issues. List the team's projects `In Progress` (`list_projects`). With no `Foundation` or `Feature` delivery `In Progress`, or more than one, stop and use `nf-plan`, unless the ticket is a one-shot fix. A `Study` beside it has spikes, not tickets: they are framed with `nf-spike`. Output: the delivery, or none for a one-shot fix.
2. **Check the design gate** of a `Feature` delivery, or of a `Foundation` with a design question. Read `design-gate.md`, The Design line and The gate, then its `Design:` line and milestones (`get_project` with milestones, `list_issues`). When the gate does not hold, make no execution ticket `Todo`, and say which design issue each waits for and on what. With neither a `Design:` line nor a `Design` milestone, stop: that is a gap for `nf-plan`. Output: the gate holds or not.
3. **Check what exists** (`list_issues` on the project); reads nothing new. A `Todo` ticket whose *blocked by* are all closed and that has no branch is the next one: say so, and prepare no more than asked. Tickets `In Progress`, `In Review`, `Human` or `Problem` come first.
4. **Choose**; reads nothing new. From the project's `Backlog`, the tickets that move the delivery towards an exit criterion, highest priority first; a one-shot fix that no delivery of the team fits from `Backlog` without a project, where it stays. If none serves the delivery, stop and ask the owner. Output: the tickets to make ready.
5. **Make each one ready.** Read `ticket.md`, Review triggers, Writing it and Planned points, `records.md`, What the service keeps, and `dates-updates.md`, Dates. Write its description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md` (Writing it); its details and native fields (`ticket.md`, Ticket, points and sub-issues); its planned points by analogy with an anchor of `Calibration` (Planned points; 21 means split at step 6); its labels (Review triggers); its *blocked by*; its due date (`dates-updates.md`, Dates). A ticket whose answer is not known stays `Backlog`: say what would settle it (a decision, a bench, the owner). When the delivery's target date is earlier than the latest due date of its tickets, tell `nf-plan`: the target moves in writing, or the scope is cut. Output: the ticket written.
6. **Split** a ticket that fails the split test or does not fit one pull request: read `ticket.md`, One concern: the split test, Never below a reviewable unit and How to split, and write the smaller tickets as its sub-issues, in the same project, each ready on its own. Output: the sub-issues.
7. **Lint** each ticket with checklist A (read `ticket.md`, A), line by line, until every line holds. Read it back and check that its details survived the write.
8. **Set** `Todo`; reads nothing new. Its planned points are frozen from here (`ticket.md`, Planned points).

Tell the owner, or the orchestrator, in a few lines: the tickets made ready, with their mode, budget and review triggers, and those left in `Backlog` with what they wait for (a design issue named by its identifier).
