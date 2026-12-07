+++
id = "DEC-0006"
title = "Parallel agents: one writer per number, a mission writes only its own files, the branch is the claim"
status = "accepted"
kind = "process"
gain = "Several agents run missions at once without conflicts on shared files, and an orchestrator can schedule, collect and merge without a human in the loop for low-risk work."
risk = "More files (one per ticket) and a stricter report; mitigated by .nanofactory/check.py, which says what is missing, and by the [legacy] table for repositories with a history."
size = "M"
size_means = "Rewrites the method, the skills and the templates; a migration for each repository on 0.2.0."
review_if = "Two missions conflict on a shared file despite the rule, or the orchestrator merges a mission the merge rule excludes."
from = "human"
superseded_by = ""
amended_by = ["DEC-0007"]
+++

## Context

Under 0.2.0, every mission appended to `work/log.md` and `work/tickets.md`, ticked its line in its delivery, and took the next free number: two agents in parallel conflicted on each of those files, and could take the same number. The owner wants several agents to run missions at once, under an orchestrator. The owner accepted this decision explicitly on 2026-12-06, with the nine points below.

## Decision

Layer 0.3.0:

1. One file per ticket in `work/tickets/`. A ticket found during a mission goes to `work/tickets/triage/MIS-nnnn-slug.md` with no number; `nf-plan` numbers it when sorting.
2. A mission writes only its own files: its folder, the code it touches, its triage tickets. `work/log.md` is replaced by the front matter of each report; deliveries carry no list of missions; `work/plan.md` is written only by `nf-plan`.
3. Mission numbers are given by the orchestrator or the owner, never taken by the agent that runs the mission.
4. The branch is the claim lock: pushing `mis/MIS-nnnn-slug` (the pattern can be changed in `work/README.md`) claims the mission; a rejected push means someone else has it.
5. A skill `nf-orchestrate` runs the cycle: main green, stock of branches, queue filled, missions with disjoint `touches` launched in parallel, reports collected, merges.
6. A mission has a `budget` in minutes; past it, the agent stops and sets `problem`.
7. The report's front matter is machine-readable (METHOD section 8).
8. `.nanofactory/check.py`, with its tests, checks `work/`; CI runs it on the rendered layer and on this repository's `work/`.
9. Merge rule: the orchestrator merges alone only an `afk` mission with `review = []`, `done`, and green CI; the owner merges the rest. Nobody but a human changes the status of a decision.

It amends DEC-0001 (no log) and DEC-0005 (tickets as files rather than one table).

## Options set aside

- A lock file in `main`: needs a commit to claim, and conflicts in its turn.
- Keep `tickets.md` with a merge driver: works in git only, not for agents that edit through an API.
- Let agents take the next free number: two agents in parallel take the same one.

## Consequences

Layer 0.3.0 with its migration note. This repository's `work/` is converted: tickets as files, `log.md` in `work/archive/`, reports with front matter, no list of missions in deliveries.
