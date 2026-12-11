---
name: nf-setup
description: Set up Nanofactory for a repository with the owner, step by step, as a conversation - the Linear team, its statuses, labels, views and templates, and the Nanofactory section of AGENTS.md. Use when the owner asks, in any words or language, to set up, configure, install or start Nanofactory or Linear for a repository ("help me set up Nanofactory"), when AGENTS.md has no Nanofactory section, or when nf-audit reports A1 or A2.
---

# Set up Nanofactory, with the owner

Sets up a repository and its Linear team for the method, with the owner, one short step at a time, in their language.

Inputs: the repository and the workspaces the connector opens; the owner's answers.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` and `${CLAUDE_PLUGIN_ROOT}/reference/setup.md` (Where things are, The checks, The views) once, at the start: every step applies `setup.md`. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. A step that names nothing reads nothing new. This skill reads no migration: an existing team, or a record in an old layout, is handed to `nf-migrate`.

## 0. A guided conversation

The owner may know nothing of the method yet.

1. **Look first, say what you see.** Read the repository (`AGENTS.md`, the CI, how the check runs) and the workspaces (`list_workspaces`, `list_teams`); tell the owner in three or four lines what exists and what is missing.
2. **Explain in a few lines** what the method adds: a Linear team for the repository, deliveries, tickets as the unit of work, the agents' comments, and the views (`setup.md`, The views). Offer to say more; do not lecture.
3. **Ask only what you cannot find**, after reading `landing.md`, Where things are, a few questions at a time, each with your proposal: the workspace; the team's key and name; the check command if `AGENTS.md` names none (propose the one CI runs); whether the branch patterns fit (a cloud session may push only the branch it is given); where proof pages are published and in which language (`setup.md`, Where things are).
4. **Show the plan** before any write: what you will create, what you will change, what only the owner can do. Wait for their go.
5. **Do it** (sections 1 and 2), reading every record back, one line of report per step.
6. **Hand over**: the views to open first (*Today*, *At risk*, *Waiting on a human*, and the roadmap in the favourites), what the owner must still do, and the first move: `nf-plan` to start a delivery, or `nf-next` to make its first tickets ready.

When the owner gave everything in one message, or asks to go fast, skip the questions and show the plan.

## 1. Check, then create what is missing

Read `records.md`, What the service keeps, System projects and Drives.

A team that already has a document `Configuration` (`setup.md`, Where things are) is an existing team: hand it to `nf-migrate` first, which brings it to the plugin's version, then come back here for what is still missing.

Read what exists first and create only what is missing: never a duplicate, a deletion or a rename. Keep the list of what you create for the owner. A record found in an old layout (a system project under a former name, a document at the team's root that belongs in a project's drive, a table without its new column) is not changed here: it is listed for `nf-migrate`.

1. **The team** (`list_teams`; one team per repository, `core.md`, Where things are): if missing, `save_team` with the owner's key, name and time zone.
2. **Triage**: the team setting `triage` on (`list_settings`, then `update_settings` with `{"triage": true}`).
3. **Statuses** (`list_issue_statuses`, `save_issue_status`): those `nf-setup` adds, with their types and order (`core.md`, Statuses).
4. **Labels** (`list_issue_labels` with groups, `list_project_labels`, `save_project_label`): every label of `core.md`, Labels, as workspace labels, the exclusive groups exclusive. Check that a second `Kind` on an issue is refused; if not, tell the owner (`nf-audit` K1 then carries the rule alone). Give every delivery of the team its `Delivery` label (`delivery.md`, Initiative, pitch and delivery, Types), asking the owner when it is not obvious.
5. **System projects** (`list_projects`): `Wrap-ups` and `Sessions` of the team, and `Planning` in team NF only, as System projects says. In `Planning`, the documents `Calibration` (from `${CLAUDE_PLUGIN_ROOT}/reference/templates/calibration.md`, its first version as the template holds it, the anchors left for planning) and `Allocation` (from `allocation.md`, with the calendar asked of the owner), if missing. Check that the team's estimates use the scale of `ticket.md`, Planned points, zero not allowed, and tell the owner if they do not.
6. **Views**: the views of `setup.md`, The views (`list_custom_views`, then `save_custom_view` with `shared: team`, filters by IDs from `list_issue_statuses` and `list_issue_labels`). Relative dates are written `P1D`, `P1W` for the past and `+P2D`, `+P1W` for the future: `after P1D` means "in the last day", `before +P2D` "due within 2 days, overdue included". Rewrite an existing view that breaks that section, and give one without a description its description. Add the project view to the owner's favourites (`add_favorite`, type `view`) and say so. Read each view back with `list_issues` or `list_projects` and its `customView`.
7. **Templates** (`list_templates`): workspace templates generated from `${CLAUDE_PLUGIN_ROOT}/reference/templates/`, the opening HTML comment as the template's description (`records.md`, Drives). Issue templates `Ticket` (labels `Task`, `afk`), `Decision`, `Bench`, `Spike` (each with its kind label); project template `Delivery`; document templates `Pitch`, `Research`, `Research index`, `Deliverable`, `Delivery summary`, `Initiative summary`, `Deliveries index`, `Wrap-ups index` (`wrapups.md`), `Wrap-up` (`wrapup-document.md`), `Sessions`, `Rounds`, `Calibration`, `Allocation`. The templates `Delivery` and `Delivery summary` carry the **Updates** line and section. The `.html` files are pages, not Linear templates. When the plugin changes a template, update the Linear one (`save_template` with its `id`).
8. **Documents of the team**, if missing: `Product` and `Architecture`, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/product.md` and `architecture.md`; the index `Deliveries`, from `deliveries-index.md`. The `Wrap-ups` index is not created here: `nf-wrapup` creates it with the first wrap-up. A team that holds `Research: ...` documents gets the `Research` index from `research-index.md`.
9. Recommend to the owner, without creating it, a Linear user for the agent (`records.md`, The owner's name).

A text the service refuses is rewritten, never dropped (`records.md`, What the service keeps). Read every record back.

## 2. The repository

1. Records of the work found in the repository (`core.md`, Principles, 10) are proposed for a move before the first ticket: list them, move each to the drive of its level (`records.md`, Drives), folded into an existing document rather than a second one, then remove the files and every link to them in one pull request whose description names where each went. Raw outputs and harnesses go to the `spike/` or `bench/` branch they came from, never merged.
2. Write the section of `setup.md`, Where things are, at the end of `AGENTS.md`, and the line that names the check if it has none.
3. Write the team document `Configuration` (`setup.md`, Where things are), with its `Method version` line at `version` of `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json` and today's date, and with the branch patterns when those of `landing.md`, Where things are, do not fit. Read both back.

A repository or a team set up by a Nanofactory older than 0.6.0 (a `.nanofactory/` or `work/` folder, copied `nf-*` skills, `nanofactory.toml`, issues labelled `Mission`) is handed to `nf-migrate`, and this skill stops.

Tell the owner what was created and what is left for them to do.
