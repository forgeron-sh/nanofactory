---
name: nf-plan
description: Keep the plan true in Linear (Nanofactory method): initiatives, pitches, deliveries as projects, triage, product and architecture documents, project and initiative updates and statuses. Use when the owner asks to plan or re-plan, to add an initiative, shape a pitch or start a delivery, when a delivery ends, when a decision was accepted, when a feature is finished and its proof is owed, or when the triage must be sorted.
---

# Plan with Nanofactory

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` sections 3, 4 (with its updates and statuses) and 8, `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/reference/writing.md` sections 1, 5 and 6 first if they are not in context. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. Planning is the only writer of projects, initiatives, pitches, `Product`, `Architecture` and the drives of the team, the initiatives and the projects (the work of a ticket may only add deliverables to a project's drive).

## Keep the plan true

1. Read the team's projects and their initiatives, the `Product` document, the active project and its tickets.
2. Exactly one `Foundation` or `Feature` project of the team is `In Progress`, and at most one `Study` beside it (METHOD section 3). If none is, propose the next one to the owner, the team's highest priority first, then the earliest start date; do not choose alone between two real options, and never set `In Progress` yourself: it is the owner's go.
3. A new initiative: `save_initiative`, description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/initiative.md`, summary (the outcome), target date (that of its last planned delivery, at most four weeks away, `METHOD.md` section 3, Dates), status `Proposed`; the description is never left empty. Lint it with checklist E of `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first. The measure's value is never in the description: it is the `Current` line of its updates.
4. A new delivery: `save_project` led by the team, in its initiative, with its `Delivery` label (`Foundation` for the first delivery of a repository, `Study` when its output is knowledge, `Feature` otherwise), description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/delivery.md` (never left empty), its goal as summary, its appetite in working days in its details (one by default, three at most) and a target date within it, its **Updates** line as the last exit criterion (what it will update in `Product`: features and their proofs, glossary terms; in `Architecture`: sections; or `none`; taken from the pitch's `Product delta` and the decisions it applies), status `Backlog`, or `Planned` when an accepted decision plans it; then the update **Planned** on the project and on its initiative. Lint it with checklist D first: its name states its outcome without a version, and its priority places it among the team's deliveries. The owner may move that priority at any time; nothing is renamed when the order moves.
5. When the solution is unclear, shape a pitch first: a document of the initiative titled `Pitch: ...`, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/pitch.md`. A pitch never holds tickets. The owner bets on it by accepting the decision that authorises it; then the project is created and links the pitch.
6. When a choice needs measuring, start a bench (`nf-bench`). When the solution of an initiative is not known, plan a `Study` first: one exit criterion per question, each carried by a spike (`nf-spike`) or a bench, and its `Feature` deliveries after it, citing what it produced.
7. **Dates** (`METHOD.md` section 3, Dates): when the owner starts a delivery, set its start date; once its tickets are dated, its target date is the latest of their due dates, within its appetite; the target date of its initiative follows its last planned delivery. A date that moves is written: the old date, the new one and why, in the update of the project or the initiative. A plan that does not fit in three working days is two deliveries.
8. **Updates and statuses** (`METHOD.md` section 4, table of events; shapes in `${CLAUDE_PLUGIN_ROOT}/reference/templates/updates.md`): after each event of the table, write the update of the project and, where the table says, of its initiative (`save_status_update`, with its health), and set the statuses of the same row. A **Progress** update when a run of tickets closes, and at least once a week while the active project moves; **At risk** or **Off track** as soon as the health changes. No update without news. Before you hand back, read the statuses of the project and its initiative: one that no longer says the truth is set, or asked of the owner when the move is theirs.

## Apply an accepted decision

When the owner has moved a decision to `Done` and its `## Delta` is not empty: apply each entry to the `Product` or `Architecture` document (`save_document` with `patch`), then comment **Delta applied** on the decision (documents, entries; `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`). An entry that does not apply cleanly is a question to the owner, not a guess. A ticket applies the delta of its own work itself at close (`nf-run`, Close; `METHOD.md` section 3, The delta): do not redo it, only read it.

## Make a feature proof

A feature proof is made when a feature is finished, and remade when a change to it is finished; at no other time (`METHOD.md` section 4, The feature proof). Look for rows of `Product` whose `Proof` cell is `owed`, or whose proof commit is older than a merged ticket whose **Done** `Updates` line names the feature (audit F2). At the latest when the delivery ends, and earlier when the orchestrator asks after a merge:

1. Read the team's `Configuration` for where proof pages are published and in which language; if it does not say, ask the owner and stop.
2. Name the commit: the head of the default branch, with the pull requests of the feature merged. Choose the modules from the feature's kind (`METHOD.md` section 4, kind to modules). Rerun the captures there with their colours (`CLICOLOR_FORCE=1 FORCE_COLOR=1`), converted by `python3 ${CLAUDE_PLUGIN_ROOT}/reference/ansi2html.py`; run the tests and note the counts at the same commit.
3. Build the page from `${CLAUDE_PLUGIN_ROOT}/reference/templates/feature-proof.html`: the six sections in order, the modules of the kind, the history from the **Done** and **Merged** comments of the tickets and the proof pages of the deliveries. A figure without its source is left out; what cannot be shown is said in a gap block.
4. Check it in Chromium headless at 1280 and 400 px wide: no console error, no sideways scroll. Publish it where `Configuration` says.
5. Write the link, the commit and the date in the `Proof` cell of the feature's row (`patch`, read back).

## End a delivery

1. Check each exit criterion with evidence, the **Updates** line included: read it item by item. Make the feature proofs still `owed` (above), apply what is not yet applied (a term, a section of `Architecture`, a status), and read `Product` back. A delivery does not close with an update left undone: if one cannot be applied, say what is left, tell the owner, and keep the project `In Progress`. For a `Study`, each question is answered by a spike or bench `Done`, with its verdict and its `Research` document. If one fails, say so; do not lower it without the owner.
2. Read the telemetry lines of the **Done** comments of its tickets, and of the team's one-shot fixes without a project closed since the last delivery ended (`METHOD.md` sections 3 and 8): time against budget, cause, review verdicts, tickets handed over past their budget. If a cause repeats, propose a decision on the method (`nf-decide`).
3. Run `nf-audit` on the team; what it reports is fixed or listed for the owner.
4. Gather the drive: the deliverables of its tickets (the `Deliverables` of their **Done** comments) that outlive the delivery are moved to the project's drive, or to the team's when they hold for the whole repository; Linear cannot move a document, so copy it into the new drive, point the links of the **Done** comments to the copy, then archive the original. Working notes stay with their ticket. `Research: ...` documents stay in the project's drive (NF-48). Then build its proof (`METHOD.md` section 4, The proof), below.
5. **The proof** (NF-61). Read the team's `Configuration` for where proof pages are published and in which language; if it does not say, ask the owner, and stop the proof until they answer.
   1. Name the commit: the head of the default branch, with every pull request of the delivery merged. Rerun each proof there, never on a ticket's branch: the commands that show each exit criterion holds, with their colours (`CLICOLOR_FORCE=1 FORCE_COLOR=1`), saving each output as it came and its exit code; screenshots of an interface from the same commit.
   2. Build the page from `${CLAUDE_PLUGIN_ROOT}/reference/templates/proof.html`, in the language of `Configuration`: the outcome and up to four figures, each with its source, its date and its scope; one diagram; two to four proofs, each terminal output converted by `python3 ${CLAUDE_PLUGIN_ROOT}/reference/ansi2html.py` and pasted unchanged; the timeline of the tickets from their start and completion times in Linear; what comes next, including what is not delivered; the sources. What cannot be shown is said in a gap block, never drawn. A figure without a source is left out.
   3. Check it in Chromium headless at 1280 and 400 px wide: no console error, no sideways scroll. Publish it where `Configuration` says.
   4. Write the project's `Delivery summary` (its `Updates` section lists the Updates line item by item, with the proof pages linked; for a `Study`, with its questions answered, and the version it was released in once the owner has released it) from `${CLAUDE_PLUGIN_ROOT}/reference/templates/delivery-summary.md`: its first line links the page, and its `Proofs` keep the same proofs as text (the command, the commit, the output in a code block). The page carries nothing the summary lacks.
   5. In the same step, add the delivery's line at the top of the team's `Deliveries` index, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/deliveries-index.md`, creating the index if the team has none. If the delivery produced research (spikes, benches, `Research:` documents), add its line to the team's `Research` index too, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research-index.md`, creating that index if the team has none.
6. Write the update **Completed** on the project, with the link to its proof page, its planned target date and its actual completion date, and set it `Completed`; if the last three deliveries of the team all missed, or beat, their target date by more than a working day, propose a decision on the defaults of `METHOD.md` section 3, Dates (`nf-decide`); then the update **Delivery completed** on its initiative, with `Current` if the measure moved and its source, and what comes next. If it was the initiative's last delivery and the outcome is reached, propose **Completed** for the initiative to the owner.
7. Sort the triage (below), then propose the next delivery.

## End an initiative

When the owner confirms that an initiative's outcome is reached (its last delivery completed, its measure at the value that means achieved):

1. Check the measure with its source, and that every project of the initiative is `Completed` or `Canceled`.
2. Build its proof page as for a delivery, at the level of the outcome: its measure in the head, one diagram of what the initiative changed, one proof per delivery taken from that delivery's page and linking it, the timeline of its deliveries, what comes next. The captures obey the same rules; reuse a delivery's capture only with its commit.
3. Write the `Initiative summary` in the initiative's drive, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/initiative-summary.md`: its first line links the page.
4. In the same step, add its line at the top of the team's `Deliveries` index.
5. Write the update **Completed** on the initiative, with the last `Current`, and set it `Completed`.

## Sort the triage

For each issue of the team in `Triage`:

1. Check its kind and its priority.
2. Set its status: `Backlog` (worth doing, not ready or not for now), `Todo` (ready: its acceptance is written and runnable, and it belongs to the active or the next delivery's project), `Canceled` (with a comment of one line saying why), or `Duplicate` of the issue it repeats. Making a ticket ready means writing its acceptance, budget and scope, and splitting it if it is too large (`nf-next`): do it when the answer is known, otherwise it stays `Backlog` until a pitch, a bench or the owner settles it.
3. A finding joins the active delivery, or blocks one of its tickets, only when it serves one of the delivery's exit criteria (`${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` section 3, Findings).
4. A ticket that needs shaping is *related to* a pitch's initiative or a bench.

A `Question` is answered where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket; then the comment **Answered** and `Done`.

## Output

Last step of every planning session that wrote to Linear: run `nf-session` (role `planner`, no pull request). A planning session has no ticket of its own: `nf-session` takes the ticket it worked on, if one, and otherwise writes the row alone, with the transcript passed by `--transcript`. Then tell the owner what is active, what waits on them, and which tickets should come next.
