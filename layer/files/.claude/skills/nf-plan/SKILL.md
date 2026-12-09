---
name: nf-plan
description: Keep the plan true in Linear (Nanofactory method): initiatives, pitches, deliveries as projects, triage, product and architecture documents, status updates. Use when the owner asks to plan or re-plan, to add an initiative, shape a pitch or start a delivery, when a delivery ends, when a decision was accepted, or when the triage must be sorted.
---

# Plan with Nanofactory

Read `.nanofactory/METHOD.md` sections 3, 4 and 8 and `.nanofactory/protocol.md` first if they are not in context. `nanofactory.toml` gives the workspace and the team. Planning is the only writer of projects, initiatives, pitches, `Product`, `Architecture` and the drives of the team, the initiatives and the projects (the work of a ticket may only add deliverables to a project's drive).

## Keep the plan true

1. Read the team's projects and their initiatives, the `Product` document, the active project and its tickets.
2. Exactly one project of the team is `In Progress`. If none is, propose the next one to the owner; do not choose alone between two real options, and never set `In Progress` yourself: it is the owner's go.
3. A new initiative: `save_initiative`, description from `.nanofactory/templates/initiative.md`, status `Proposed`; its first `current` is an initiative status update (`current: <value> (<source>)`).
4. A new delivery: `save_project` led by the team, in its initiative, description from `.nanofactory/templates/delivery.md`, the appetite as target date, status `Backlog`, or `Planned` when an accepted decision plans it.
5. When the solution is unclear, shape a pitch first: a document of the initiative titled `Pitch: ...`, from `.nanofactory/templates/pitch.md`. A pitch never holds tickets. The owner bets on it by accepting the decision that authorises it; then the project is created and links the pitch.
6. When a choice needs measuring, start a bench (`nf-bench`).
7. At least once a week while the active project moves, and when a run of tickets closes, write a project status update: what moved, what is left, health (`onTrack`, `atRisk`, `offTrack`).

## Apply an accepted decision

When the owner has moved a decision to `Done` and its `## Delta` is not empty: apply each entry to the `Product` or `Architecture` document (`save_document` with `patch`), then comment **Delta applied** on the decision (documents, entries; `.nanofactory/templates/comments.md`). An entry that does not apply cleanly is a question to the owner, not a guess.

## End a delivery

1. Check each exit criterion with evidence. If one fails, say so; do not lower it without the owner.
2. Read the telemetry lines of the **Done** comments of its tickets (`METHOD.md` section 8): time against budget, cause, review verdicts, tickets handed over past their budget. If a cause repeats, propose a decision on the method (`nf-decide`).
3. Run `nf-audit` on the team; what it reports is fixed or listed for the owner.
4. Gather the drive: the deliverables of its tickets (the `Deliverables` of their **Done** comments) that outlive the delivery are moved to the project's drive, or to the team's when they hold for the whole repository (`save_document` with the new parent); working notes stay with their ticket. Write the project's `Delivery summary` from `.nanofactory/templates/delivery-summary.md`.
5. Write the last project status update, set the project `Completed`, and write the initiative's `current` if it moved, with its source.
6. Sort the triage (below), then propose the next delivery.

## Sort the triage

For each issue of the team in `Triage`:

1. Check its kind and its priority.
2. Set its status: `Backlog` (worth doing, not ready or not for now), `Todo` (ready: its acceptance is written and runnable, and it belongs to the active or the next delivery's project), `Canceled` (with a comment of one line saying why), or `Duplicate` of the issue it repeats. Making a ticket ready means writing its acceptance, budget and scope, and splitting it if it is too large (`nf-next`): do it when the answer is known, otherwise it stays `Backlog` until a pitch, a bench or the owner settles it.
3. A ticket that needs shaping is *related to* a pitch's initiative or a bench.

A `Question` is answered where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket; then the comment **Answered** and `Done`.

## Output

Tell the owner what is active, what waits on them, and which tickets should come next.
