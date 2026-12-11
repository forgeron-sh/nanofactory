---
name: nf-plan
description: Keep the plan true in Linear (Nanofactory method): initiatives, pitches, deliveries as projects with their branch and landing ticket, triage, product and architecture documents, project and initiative updates and statuses. Use when the owner asks to plan or re-plan, to add an initiative, shape a pitch or start a delivery, when a delivery has landed or a study ends, when a decision was accepted, or when the triage must be sorted. The landing of a delivery, and of a standalone ticket after its merge, is nf-land's.
---

# Plan with Nanofactory

Keeps the plan true: initiatives, pitches, deliveries with their milestones, dates, branch and landing ticket, updates and statuses, accepted deltas, and the triage.

Inputs: the owner's request, or the event that calls for planning (a delivery started or landed, a decision accepted, a study ended, findings in `Triage`). The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start, with its Principles for every level. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference, and a section already read in this session is not read again. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. Before the first write of the session to Linear, read `records.md`, What the service keeps, Drives and Comments. What planning writes is in `core.md`, The write protocol, 5, and `records.md`, Drives.

## Keep the plan true

1. Read `delivery.md`, Initiative, pitch and delivery. Read the team's projects and initiatives, `Product`, and the active projects with their tickets.
2. Reads nothing new. When the owner has just started a delivery, make its branch (step 10). When none is `In Progress`, or the owner asks for more, propose the next one by priority, then start date (`delivery.md`, The delivery); the owner chooses and starts it (`core.md`, Owner-only moves).
3. **A new initiative.** Read `delivery.md`, The initiative and E, and `dates-updates.md`, Dates. Lint it with checklist E, then `save_initiative` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/initiative.md`, status `Proposed` (`delivery.md`, Initiative, pitch and delivery). Output: the initiative.
4. **A new delivery.** Read `delivery.md`, The delivery and D, `design-gate.md`, The Design milestone and The Design line (and The gate under a **Design delegated** comment), `landing.md`, The landing, and `dates-updates.md`, Dates and Updates and statuses. Lint it with checklist D, then `save_project` led by the team, in its initiative, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/delivery.md`: its `Delivery` label (`delivery.md`, Initiative, pitch and delivery, Types), summary, appetite, target date, **Updates** line (The Updates line), status (`dates-updates.md`, Updates and statuses), its `Design:` line and the design gate below, its milestones (step 9), its landing ticket (`landing.md`, The landing), then the **Planned** updates. Output: the project, read back.

   **The design gate** of a `Feature` delivery, and of a `Foundation` with a design question: list its design questions from the pitch, the decisions it applies and `Architecture`; with one or more, write `Design: milestone` and make the `Design` milestone with one design issue per question (`design-gate.md`, The Design milestone), each by its skill (`nf-decide`, `nf-spike`, `nf-bench`); otherwise write the `Design:` line of The Design line. Under the owner's **Design delegated** comment, accept the decisions its limits allow, each with **Accepted under delegation**, and apply their delta (`design-gate.md`, The gate; `core.md`, Owner-only moves).

5. **A pitch.** Read `decide.md`, Decision, bench, spike and research, and Research: studies, spikes and benches. When the solution is unclear, shape a pitch first: a document `Pitch: ...` of the initiative, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/pitch.md` (`delivery.md`, Initiative, pitch and delivery, Pitch).
6. Reads nothing new beyond step 5. A choice to measure starts a bench (`nf-bench`); an initiative whose solution is not known plans a `Study` first, its questions carried by spikes and benches (`decide.md`, The study).
7. **Dates**: read `dates-updates.md`, Dates, and `snapshot.md`, The planning snapshot. Set the start date when the owner starts a delivery, and the target dates of the table. Date an undated delivery or initiative once: build the snapshot, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/schedule --snapshot <file> --date-undated`, write the dates it prints and the update saying they are a commitment (Committed dates). A target date moves only at the owner's explicit request, through this skill (Committed dates).
8. **Updates and statuses**: read `dates-updates.md`, Updates and statuses, and `snapshot.md`, The planning snapshot, when you compute a verdict; shapes in `${CLAUDE_PLUGIN_ROOT}/reference/templates/updates.md`. After each event of the table, write its updates (`save_status_update`, with its health) and set its statuses. When a project's verdict changes (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/schedule --snapshot <file>`, compared with the last position written), write **Verdict changed** with the position line, `At risk` when behind, `Off track` when the date cannot be met without a cut. Before you hand back, read back the statuses of the project and its initiative.
9. **Milestones and dependencies**: read `delivery.md`, Milestones, productivity, the wrap-up and Health, The milestone, and F. Lint each milestone with checklist F, then write it (`save_milestone`), its order of work as relations and project dependencies (`add_project_dependency`). Read them back.
10. **A delivery's branch**: read `landing.md`, Delivery branches. Once the owner has moved a `Foundation` or `Feature` delivery to `In Progress`, create and push its branch, and in the same minute open its draft delivery pull request (`gh api repos/{owner}/{repo}/pulls -f head=... -f base=... -F draft=true`); link both on the project and name them in its **Started** update (`events.md`, Events and their writes).

## Apply an accepted decision

Read `delta.md`, Product, architecture and the delta. When the owner has moved a decision to `Done` and its `## Delta` is not empty, apply each entry (`save_document` with `patch`), then comment **Delta applied** on the decision (The delta). A ticket's delta is `nf-land`'s.

## The end of a delivery

Read `proof.md`, The proof, and `dates-updates.md`, Updates and statuses. A `Foundation` or `Feature` delivery ends by its landing (`nf-land`, `landing.md`, The landing): write its **Landing** update when the owner takes its pull request out of draft, and afterwards read the landing's `Late finds` line (`landing.md`, Two tiers of checks). End a `Study` yourself, as `nf-land` ends a delivery, without the merge and the proofs of code (`decide.md`, The study).

## End an initiative

Read `proof.md`, The proof, and `dates-updates.md`, Updates and statuses. When the owner confirms its outcome is reached:

1. Check the measure with its source, and that each of its projects is `Completed` or `Canceled`.
2. Build its proof page, at the level of the outcome (`proof.md`, The proof: the end of a delivery or an initiative).
3. Write the `Initiative summary` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/initiative-summary.md`, its first line linking the page, and in the same step its line in the `Deliveries` index.
4. Write the **Completed** update with the last `Current`, and set it `Completed`.

## Sort the triage

Read `ticket.md`, Ticket, points and sub-issues, and `work.md`, Findings. For each issue of the team in `Triage`:

1. Check its kind and its priority.
2. Set `Backlog` (worth doing, not ready or not now), `Todo` (ready, in a delivery `In Progress` or the next one; made ready by `nf-next` when the answer is known, otherwise it stays `Backlog` until a pitch, a bench or the owner settles it), `Canceled` with a one-line comment saying why, or `Duplicate` of the issue it repeats.
3. A finding joins the active delivery only as `work.md`, Findings, allows.
4. Relate a ticket that needs shaping to a pitch's initiative or a bench.

Answer a `Question` where it binds future work, then **Answered** and `Done` (`delivery.md`, Initiative, pitch and delivery, Questions).

## Output

Reads nothing new. Last step of every planning session that wrote to Linear: run `nf-session` (role `planner`, no pull request; the ticket worked on, or `--transcript`). Then tell the owner what is active, what waits on them, and which tickets should come next.
