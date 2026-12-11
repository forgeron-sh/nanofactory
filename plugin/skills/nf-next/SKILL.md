---
name: nf-next
description: Make the next tickets of the active delivery ready to be worked (Nanofactory method): acceptance, budget, scope, labels, split when too large, linted, then Todo. Use when the owner or an orchestrator asks what comes next, to prepare or write the next tickets, or when no ticket is ready, in a repository whose AGENTS.md has a Nanofactory section.
---

# Make the next tickets ready

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md`, `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md`, `${CLAUDE_PLUGIN_ROOT}/reference/writing.md` (sections 1 and 2) and `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first if they are not in context. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

1. **Find the active delivery**: the team's `Foundation` or `Feature` project `In Progress` (`list_projects` with the team and state). None, or more than one: stop and use `nf-plan`, unless the ticket to make ready is a one-shot fix (`METHOD.md` section 3), which is made ready without a project. A `Study` in progress beside it has spikes, not tickets: they are framed with `nf-spike`.
2. **Check what exists** (`list_issues` on the project). A `Todo` ticket whose *blocked by* are all closed (`Landing` or `Done`) and that has no branch yet is the next one: say so and do not prepare more than the orchestrator or the owner asked. Tickets `In Progress`, `In Review`, `Human` or `Problem` come first.
3. **Choose** the tickets of the project, in `Backlog`, that move the delivery towards an exit criterion, the highest priority first. If none serves the active delivery, stop and ask the owner. A one-shot fix that no delivery of the team fits is chosen from `Backlog` without a project, and stays without one.
4. **Make each one ready**, editing its description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md`:
   - its acceptance: checks runnable today. If the answer is not known (a choice between options, an unclear need), it stays `Backlog`, and you say what would settle it: a decision, a bench, the owner;
   - its details, the last section `## Details`: `Budget` (minutes; more than two hours means a split), `Scope` in words (the orchestrator schedules on it, the merge checks against it), `Areas`, `Decisions` (accepted decisions only), `Points` (below);
   - its labels: `Mode` `afk`, or `hitl` only when a person must take a named decision, written in the description; the review labels of `METHOD.md` section 7 that apply, with the riskiest invariant;
   - its planned points, for a `Task`, `Defect` or `Debt`: set the Estimate field by analogy, never the coder's job (`METHOD.md` section 3, Planned points). Read the anchors in the `Calibration` document of the `Planning` system project (team NF), pick the anchor ticket the new one is most like in size and risk, set the estimate to that anchor's planned points, moved one step of the scale 1, 2, 3, 5, 8, 13, 21 only for a reason you write, and add the line `Points: 3, like NF-69` to its details. Planned points of 21 mean the ticket is split first (step 5), never `Todo`. When `Planning` or `Calibration` does not exist yet, say so to the owner and take the closest ticket you know as the anchor, with the same line;
   - *blocked by*: the tickets it waits for;
   - its due date (`METHOD.md` section 3, Dates): today plus one working day per open ticket it is *blocked by*, in chain; for a `hitl` ticket, the day the owner is asked to decide by. Then, if the delivery's target date is earlier than the latest due date of its tickets, tell `nf-plan`: the target moves in writing, or the scope is cut.
5. **Split** a ticket that fails the split test or does not fit one pull request, with a pattern of `writing.md` section 2 (a vertical slice, a point of a decision, expand then migrate then contract, simple before complex, performance later, a spike first): write the smaller tickets as its sub-issues, in the same project, each ready on its own; the large one stays as their parent and is never worked itself.
6. **Lint** each ticket with checklist A, line by line, until every line holds. Read it back and check that its details survived the write.
7. **Set** `Todo`. The planned points are frozen from here (`METHOD.md` section 3): they change only through `nf-pilot`, with a comment.

Tell the owner, or the orchestrator, the tickets made ready, with their mode, budget and review triggers, and those left in `Backlog` with what they wait for, in a few lines.
