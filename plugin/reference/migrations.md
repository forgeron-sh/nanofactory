# Migrations

The steps a repository and its team take from one version of the method to the next, one section per version. Since 0.6.0 the method is a Claude Code plugin and nothing of it is copied into a repository; the sections before 0.6.0 speak of the Codebase layer, `codebase update` and `.nanofactory/`, which were how it was installed then.

## From 0.5.x to 0.6.0

Nothing changes in Linear. In the repository, in one pull request:

1. **Install the plugin**: `claude plugin marketplace add forgeronsh/nanofactory`, then `claude plugin install nanofactory@nanofactory` (`--scope project` for this clone only). Optionally declare it in `.claude/settings.json` (`extraKnownMarketplaces`, `enabledPlugins`) so that everyone who opens the repository is offered it.
2. **Remove the copy of the method**: `.nanofactory/`, `.claude/skills/nf-*`, and the Nanofactory region of `AGENTS.md`. With Codebase, remove the layer from `extends` in `codebase.toml` first, so that `codebase update` does not bring them back.
3. **Write the section of METHOD section 2** at the end of `AGENTS.md`, with the workspace and the team of `nanofactory.toml`, then delete `nanofactory.toml`. Its `check.command` is the check that `AGENTS.md` names before a push: add that line if `AGENTS.md` names none. If its `ticket_branch` or `bench_branch` is not the default (`nf/{id}-{slug}`, `bench/{id}-{slug}`), write it in the team document `Configuration`.
4. **Drop `python3 .nanofactory/check.py`** from the repository's check and its CI.
5. **Audit**: `nf-audit` on the team prints nothing (rule A2 checks the section and that no copy is left).

`nf-setup` does steps 2 to 4 when it finds a copy of the method.

## From 0.4.x to 0.5.0

`codebase update` replaces the managed files (`.nanofactory/`, `.claude/skills/nf-*`, the `AGENTS.md` region) and removes `.nanofactory/templates/mission.md`, `report.md` and `comment.md`. It does not touch `nanofactory.toml` (seeded) nor Linear. Then:

1. **Finish what runs.** A mission `In Progress`, `In Review`, `Human` or `Problem` is finished, or handed over, under 0.4 before step 3. No new mission is written.
2. **`nanofactory.toml`**: rename `mission_branch` to `ticket_branch` (for example `ticket_branch = "nf/{id}-{slug}"`). `python3 .nanofactory/check.py` must print nothing.
3. **Retire the missions**, with `nf-setup` section 4: each ticket of a mission not closed takes over its budget, scope, areas, decisions, mode and review labels and leaves it; the mission is `Canceled` with a comment naming those tickets. Missions `Done` or `Canceled` stay as history, with their label.
4. **Linear, by the owner** (deletions are the owner's, protocol section 6): archive the label `Mission`; delete the workspace templates `Mission` and `Report`; delete the view *Active delivery*, replaced by *Roadmap*. `nf-setup` creates the views of METHOD section 11 that are missing and updates *Waiting on a human* (no more mission clause).
5. **Details instead of TOML.** In every open issue, project, initiative and document of the team, the `toml nanofactory` block becomes what METHOD section 3 says: a project's `goal` its summary, an initiative's `period` its target date, `plan` a `Decided by` detail, `origin` dropped, and every other field a line of the last section `## Details` (`budget = 60` → `- Budget: 60 min`, `decided = ["FOR-3"]` → `- Decisions: FOR-3`, `was` → `- Was:`). `nf-setup` section 4 does it; closed issues may keep their block as history. Update the workspace templates from the new files.
6. **Updates.** Write one update on the active project and on its initiative in the shapes of `templates/updates.md`, so that the activity starts from the true state; former updates stay as they are.
7. **Branches.** Branches of the old pattern (`mis/...`) of missions already merged can be deleted; a branch still open belongs to a mission of step 1.
8. **Audit**: `nf-audit` on the team prints nothing, or only drifts the owner accepts.

## From 0.3.0 to 0.4.0

`codebase update` replaces the managed files (`.nanofactory/`, `.claude/skills/nf-*`, the `AGENTS.md` region), removes `.nanofactory/templates/bench/`, and seeds `nanofactory.toml`. It does not touch `work/`. Then, in one pull request:

1. **The team.** The owner names the repository's team (key and name), or lets `nf-setup` ask.
2. **Set up**, with the skill `nf-setup` (layer 0.4.1 or later): it creates what is missing in Linear (team, statuses, labels, views, templates, `Product` and `Architecture`) and fills `nanofactory.toml` (workspace, team, check command).
3. **Merge or close what is in flight.** Missions `running` keep their branch: the import writes their `[claim]`. Prefer to finish them under 0.3.0 before the import.
4. **Import** `work/` with `nf-setup` section 3: every entity, its old identifier in a `Was` detail (since 0.5.0; 0.4.x put it at the start of the title), relations written last.
5. **Audit**: `nf-audit` on the team prints nothing, or only drifts the owner accepts.
6. **Delete `work/`** (keep `work/archive/` if you want it in the tree; the rest stays in git history), and remove `work/nanofactory.toml` with it. Remove `python3 .nanofactory/check.py work` from the repository's check if it was written so: the check now runs from the root, `python3 .nanofactory/check.py`.
7. **Run the check.** `python3 .nanofactory/check.py` must print nothing.

## From 0.2.0 to 0.3.0

`codebase update` replaces the managed files (`.nanofactory/`, `.claude/skills/nf-*`, the `AGENTS.md` region). It does not touch `work/`, which belongs to the repository. Convert `work/` by hand, in one pull request, before the next mission:

1. **Tickets.** Each row of `work/tickets.md` becomes `work/tickets/<ID>-slug.md` from `.nanofactory/templates/ticket.md`: `id`, `type` (the prefix), `title`, `status`, `priority`, `source`, `closed_by`, and `blocking` for a `QST`. Put in the body what the row could not hold: the scenario, the evidence, the note of an older system it came from. Rows in `triage` keep their number (they were numbered under 0.2.0); only tickets found from now on are born in `work/tickets/triage/` without one. Then delete `work/tickets.md`.
2. **Log.** Move `work/log.md` to `work/archive/log.md`, unchanged. From now on each mission's telemetry is the front matter of its `report.md` (`METHOD.md` section 8).
3. **Deliveries.** Remove the `## Missions` section of each delivery: a delivery's missions are those whose `delivery` field names it.
4. **Missions in progress.** Give each `ready` or `draft` mission a `budget` (minutes). A mission already `running` keeps its branch; if its branch name does not follow the pattern of `work/README.md`, note it there.
5. **`work/README.md`.** Write the mission branch pattern, and add `python3 .nanofactory/check.py` to the check command, in CI too.
6. **Mark the history.** Write `work/nanofactory.toml` with the highest number of each prefix before the migration, so that the check does not ask old files for what 0.3.0 introduced (report front matter, a report on every done mission, `decided` citing only accepted decisions, the 0.3.0 states):

   ```toml
   [legacy]
   MIS = 123
   DEC = 80
   DLV = 16
   ```

   Entities above those numbers follow 0.3.0 in full. Front matter must still parse and ids stay unique, history included.
7. **Run the check.** `python3 .nanofactory/check.py` must print nothing.
