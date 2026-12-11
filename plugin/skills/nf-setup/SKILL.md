---
name: nf-setup
description: Set up Nanofactory for a repository with the owner, step by step, as a conversation - the Linear team, its statuses, labels, views and templates, and the Nanofactory section of AGENTS.md. Use when the owner asks, in any words or language, to set up, configure, install or start Nanofactory or Linear for a repository ("help me set up Nanofactory"), when AGENTS.md has no Nanofactory section, or when nf-audit reports A1 or A2.
---

# Set up Nanofactory, with the owner

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` sections 2, 3 and 11 and `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` first if they are not in context.

## 0. A guided conversation

The owner may know nothing of the method yet. Lead them, one short step at a time, in their language:

1. **Look first, say what you see.** Read the repository (`AGENTS.md`, the CI, how the check runs) and the Linear workspaces the connector opens (`list_workspaces`, `list_teams`). Tell the owner in three or four lines what exists and what is missing.
2. **Explain in a few lines** what Nanofactory will add: a team in Linear for this repository, deliveries as milestones, tickets as the unit of work, the comments the agents write, and the views of METHOD section 11. Offer to say more; do not lecture.
3. **Ask only what you cannot find**, a few questions at a time, each with your proposal: the workspace; the team's key and name (propose one from the repository's name); the check command, if `AGENTS.md` names none (propose the one CI runs); whether the branch pattern of METHOD section 2 fits (a cloud session may push only the branch it is given), and if not, what the `Configuration` document says; where proof pages are published and in which language (METHOD section 4, The proof), for the two lines `Proof pages` and `Proof pages language` of `Configuration`.
4. **Show the plan** before any write: what you will create, what you will change, what only the owner can do. Wait for their go.
5. **Do it** (sections 1 and 2), reading every record back, and report as you go in one line per step.
6. **Hand over**: the views to open first (*Today*, *At risk*, *Waiting on a human*, and the roadmap in the favourites), what the owner must still do, and the first move: `nf-plan` to start a delivery, or `nf-next` to make its first tickets ready.

When the owner gave everything in one message, or asks to go fast, skip the questions and show the plan.

## 1. Check, then create what is missing

Read what exists first, and create only what is missing: never a duplicate, never a deletion or a rename. Keep a list of what you create; it goes to the owner at the end.

1. **The team** of the repository (`list_teams`; one team per repository, its key prefixes every identifier). If it does not exist, ask the owner for its key and name unless they gave them, then `save_team` (timezone of the owner).
2. **Triage**: the team setting `triage` on (`list_settings`, then `update_settings` with `{"triage": true}`); it adds the status `Triage`.
3. **Statuses** (`list_issue_statuses`): `In Review`, `Human` and `Problem`, of type `started`, and `Landing`, of type `completed` (`save_issue_status`; a status's type cannot be changed once created), placed just before `Done` (`move_issue_status`), besides the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate` (`METHOD.md` section 3, Statuses).
4. **Labels** (`list_issue_labels` with groups), workspace labels so that every team shares them:
   - the group `Kind` and its labels `Decision`, `Bench`, `Spike`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`;
   - the group `Verdict` and its labels `confirmed`, `conditional`, `refuted`, `inconclusive`;
   - the group `Mode` and its labels `afk`, `hitl`;
   - the labels `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`.
   Check that a group is exclusive: adding a second `Kind` label to an issue must be refused. If it is not, tell the owner (`nf-audit` K1 then carries the rule alone).

   And the workspace **project** label group `Delivery`, exclusive, with `Foundation`, `Feature` and `Study` (`list_project_labels`, then `save_project_label`). Give every delivery of the team its type, asking the owner when it is not obvious: the first delivery of a repository is `Foundation`, research is `Study`, the rest `Feature`. And the plain project label `system` (METHOD section 3, System projects).
   **The system project `Wrap-ups`** of the team (`list_projects`): name `Wrap-ups`, label `system`, no target date, no start date, no issues, created if missing, labelled if it exists without the label (never a second one, never a deletion); a team that holds it under its former name renames it and its index (`reference/migrations.md`, From 0.19.1 to 0.20.0). It is not a delivery: it takes no `Delivery` label.
   **The system project `Sessions`**, the same way: name `Sessions`, label `system`, no dates, no issues, a one-line summary. Its documents `Sessions · YYYY-MM-DD` are made by `nf-session`, one per day.
   **The system project `Planning`**, in team NF only, the same way: name `Planning`, label `system`, no dates, no issues, a one-line summary. It serves every team of the workspace (METHOD section 3, System projects), so another team does not create one: it reads the one of NF. With it, in its drive, the two documents `Calibration` (from `${CLAUDE_PLUGIN_ROOT}/reference/templates/calibration.md`, version `v1` of decision NF-75 as it stands there, the anchors table left for planning to fill from real tickets) and `Allocation` (from `allocation.md`, with the calendar asked of the owner: working weekdays, days off, time zone), if they do not exist, without the opening HTML comment. Check that Linear's estimates are enabled for the team on the scale 1, 2, 3, 5, 8, 13, 21 (zero not allowed), and tell the owner if they are not.
5. **Views**: the ten views of `METHOD.md` section 11, shared with the team (`list_custom_views`, then `save_custom_view` with `shared: team`; filters by IDs from `list_issue_statuses` and `list_issue_labels`; relative dates are written `P1D`, `P1W` for the past and `+P2D`, `+P1W` for the future: `after P1D` means "in the last day", `before +P2D` "due within 2 days, overdue included"). Every filter has an `and` group at its root; a view of open work filters on the status types `backlog`, `unstarted` and `started` and is displayed with `completed: none`; the view *Landing* filters on the status `Landing` and shows it, completed as it is. A view that exists with an `or` root, or that shows closed issues it should not, is rewritten as that section says. The project view is named after the product (*Nanofactory roadmap*); add it to the owner's favourites (`add_favorite`, type `view`) and say so. The filter, display and description of each are in that section: write the description word for word, and give an existing view without one its description. Read each view back with `list_issues` or `list_projects` and its `customView`, and check that it holds what it should.
6. **Templates** (`list_templates`), workspace templates generated from `${CLAUDE_PLUGIN_ROOT}/reference/templates/`, without the opening HTML comment (it becomes the template's description): issue templates `Ticket` (labels `Task`, `afk`), `Decision` (label `Decision`), `Bench` (label `Bench`), `Spike` (label `Spike`); project template `Delivery`; document templates `Pitch`, `Research`, `Research index`, `Deliverable`, `Delivery summary`, `Initiative summary`, `Deliveries index`, `Wrap-ups index`, `Wrap-up`, `Sessions`, `Rounds`, `Calibration`, `Allocation`. `proof.html`, `feature-proof.html` and `wrapup.html` are not Linear templates: planning and `nf-wrapup` build the pages from the files. The document template `Wrap-up` comes from `wrapup-document.md`, and `Wrap-ups index` from `wrapups.md`, and `Sessions` from `sessions.md` (its title is the day's, `Sessions · YYYY-MM-DD`); `Calibration` and `Allocation` come from `calibration.md` and `allocation.md`. The templates `Delivery` and `Delivery summary` carry the **Updates** line and section. The files stay the source: when the plugin changes a template, update the Linear one (`save_template` with its `id`).
7. **Documents of the team**: `Product` and `Architecture`, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/product.md` and `architecture.md`, if they do not exist (the Features table of `Product` has its `Proof` column). If they exist and the table has no `Proof` column, add it (`reference/migrations.md`, From 0.15.0 to 0.16.0). The index `Deliveries`, from `deliveries-index.md`, if it does not exist: empty until a delivery is completed. The index `Wrap-ups` is not created here: `nf-wrapup` creates it in the `Wrap-ups` project with the first wrap-up from `wrapups.md`; if the team holds one at its root, that is the move of `reference/migrations.md`, From 0.17.0 to 0.18.0, which you offer to the owner. If the team holds `Research: ...` documents, the index `Research` from `research-index.md`, and the move of each document a project produced into that project's drive (`reference/migrations.md`, From 0.10.0 to 0.11.0).
8. Recommended to the owner, not created: a Linear user for the agent, so that its writes do not carry the owner's name.

The service may refuse a text the Markdown is fine with (for instance bold text that contains inline code): rewrite the sentence, never drop it. Read every record back.

## 2. The repository

If the repository holds records of the work (a `docs/` of studies or architecture, reports, decisions, plans), propose to move them to the team's drives as `reference/migrations.md` (From 0.9.0 to 0.10.0) says, before the first ticket. Write the section of METHOD section 2 at the end of `AGENTS.md`, with the workspace and the team, and the line that names the check if `AGENTS.md` has none. Write the team document `Configuration` in plain text (one fact per line, written for a person) with the lines `Proof pages` and `Proof pages language`, and the branch patterns if those of METHOD section 2 do not fit. Read both back.

A repository or a team set up by a Nanofactory older than 0.6.0 (a `.nanofactory/` or `work/` folder, copied `nf-*` skills, `nanofactory.toml`, issues labelled `Mission`) is not migrated by this version: tell the owner to migrate it first with the plugin at tag `v0.6.0` (`claude plugin marketplace add forgeronsh/nanofactory#v0.6.0`), whose `nf-setup` and `reference/migrations.md` cover it, and stop.

Tell the owner what was created and what is left for them to do.
