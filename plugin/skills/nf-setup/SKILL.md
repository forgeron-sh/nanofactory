---
name: nf-setup
description: Set up Nanofactory for a repository with the owner, step by step, as a conversation - the Linear team, its statuses, labels, views and templates, and the Nanofactory section of AGENTS.md - and import or migrate the work of an earlier version. Use when the owner asks, in any words or language, to set up, configure, install or start Nanofactory or Linear for a repository ("help me set up Nanofactory"), when AGENTS.md has no Nanofactory section, when a repository still has .nanofactory/ or nanofactory.toml, when nf-audit reports A1, or when migrating from an earlier Nanofactory (a work/ folder of 0.3.0, or the missions of 0.4).
---

# Set up Nanofactory, with the owner

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` sections 2, 3 and 11 and `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` first if they are not in context.

## 0. A guided conversation

The owner may know nothing of the method yet. Lead them, one short step at a time, in their language:

1. **Look first, say what you see.** Read the repository (`AGENTS.md`, a copy of the method left by an earlier version: `.nanofactory/`, `.claude/skills/nf-*`, `nanofactory.toml`; a `work/` folder, the CI, how the check runs) and the Linear workspaces the connector opens (`list_workspaces`, `list_teams`). Tell the owner in three or four lines what exists and what is missing.
2. **Explain in a few lines** what Nanofactory will add: a team in Linear for this repository, deliveries as milestones, tickets as the unit of work, the comments the agents write, and the views of METHOD section 11. Offer to say more; do not lecture.
3. **Ask only what you cannot find**, a few questions at a time, each with your proposal: the workspace; the team's key and name (propose one from the repository's name); the check command, if `AGENTS.md` names none (propose the one CI runs); whether the branch pattern of METHOD section 2 fits (a cloud session may push only the branch it is given), and if not, what the `Configuration` document says; whether a `work/` folder or 0.4 missions are to be imported or retired.
4. **Show the plan** before any write: what you will create, what you will change, what only the owner can do. Wait for their go.
5. **Do it** (sections 1 to 4), reading every record back, and report as you go in one line per step.
6. **Hand over**: the views to open first (*Today*, *Up next*, *Waiting on a human*), what the owner must still do, and the first move: `nf-plan` to start a delivery, or `nf-next` to make its first tickets ready.

When the owner gave everything in one message, or asks to go fast, skip the questions and show the plan.

## 1. Check, then create what is missing

Read what exists first, and create only what is missing: never a duplicate, never a deletion or a rename. Keep a list of what you create; it goes to the owner at the end.

1. **The team** of the repository (`list_teams`; one team per repository, its key prefixes every identifier). If it does not exist, ask the owner for its key and name unless they gave them, then `save_team` (timezone of the owner).
2. **Triage**: the team setting `triage` on (`list_settings`, then `update_settings` with `{"triage": true}`); it adds the status `Triage`.
3. **Statuses** (`list_issue_statuses`): `In Review`, `Human` and `Problem`, of type `started` (`save_issue_status`), besides the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate`.
4. **Labels** (`list_issue_labels` with groups), workspace labels so that every team shares them:
   - the group `Kind` and its labels `Decision`, `Bench`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`;
   - the group `Mode` and its labels `afk`, `hitl`;
   - the labels `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`.
   Check that a group is exclusive: adding a second `Kind` label to an issue must be refused. If it is not, tell the owner (`nf-audit` K1 then carries the rule alone).
5. **Views**: the eight views of `METHOD.md` section 11, shared with the team (`list_custom_views`, then `save_custom_view` with `shared: team`; filters by IDs from `list_issue_statuses` and `list_issue_labels`; relative dates are written `P1D`, `P3D`, `P1W`, and `after P1D` means "in the last day"). The filter, display and description of each are in that section: write the description word for word, and give an existing view without one its description. Read each view back with `list_issues` or `list_projects` and its `customView`, and check that it holds what it should.
6. **Templates** (`list_templates`), workspace templates generated from `${CLAUDE_PLUGIN_ROOT}/reference/templates/`, without the opening HTML comment (it becomes the template's description): issue templates `Ticket` (labels `Task`, `afk`), `Decision` (label `Decision`), `Bench` (label `Bench`); project template `Delivery`; document templates `Pitch`, `Research`, `Deliverable`, `Delivery summary`, `Rounds`. The files stay the source: when the layer changes a template, update the Linear one (`save_template` with its `id`).
7. **Documents of the team**: `Product` and `Architecture`, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/product.md` and `architecture.md`, if they do not exist.
8. Recommended to the owner, not created: a Linear user for the agent, so that its writes do not carry the owner's name.

The service may refuse a text the Markdown is fine with (for instance bold text that contains inline code): rewrite the sentence, never drop it. Read every record back.

## 2. The repository

Write the section of METHOD section 2 at the end of `AGENTS.md`, with the workspace and the team, and the line that names the check if `AGENTS.md` has none. If the branch patterns do not fit, write the team document `Configuration` in plain text (one fact per line, written for a person). Read both back.

A repository that has a copy of the method from an earlier version (`.nanofactory/`, `.claude/skills/nf-*`, a region of `AGENTS.md` that names `.nanofactory/`, `nanofactory.toml`): follow `${CLAUDE_PLUGIN_ROOT}/reference/migrations.md`, section "From 0.5.x to 0.6.0", in one pull request.

## 3. Import a work/ folder (from 0.3.0 or earlier)

Import into the team, in this order, so that relations can point to what already exists. Keep a table `old id → Linear identifier` in a scratch file as you go; it is the import's log, not a record.

| From `work/` | To Linear |
| --- | --- |
| `product.md`, `architecture.md` | the documents `Product` and `Architecture` (replace the template) |
| `research/RES-*` | documents `Research: title` |
| `decisions/DEC-*` | issues of kind `Decision`; status `Done` (accepted), `In Review` (proposed), `Canceled` (rejected), `Duplicate` of the successor (superseded) |
| `initiatives/INI-*` | initiatives; `current` and its history become initiative updates, with a `Current` line |
| `pitches/PIT-*` | documents `Pitch: title` of their initiative |
| `deliveries/DLV-*` | projects, with their status; at most one `In Progress`, and only if it was `active` |
| `tickets/*` and `tickets/triage/*` | issues of the ticket kinds; their status; QST `open` → `Backlog`, `answered`/`assumed` → `Done` with an **Answered** comment |
| `missions/MIS-*` not `done` | a `Task` ticket in its project: the goal and acceptance from the contract, `budget`, `scope` and `areas` from `touches`, `decided` with the new identifiers, `depends_on` → *blocked by*; the tickets it `closes` are *related to* it and closed with it. Too large for one pull request: split it (`nf-next`) |
| `missions/MIS-*` `done` | not imported: the mission, its report and its review stay in git history; each ticket it closed gets a link to its pull request |
| `benches/BEN-*` | issues of kind `Bench`, documents `Frame` and `Rounds`; the `try/` folder stays in git history |
| `plan.md`, `archive/`, `nanofactory.toml` | not imported: `plan.md` is the projects' statuses; the archive stays in git history |

Rules of the import:

- The body of each file becomes the description. Its front matter goes to Linear's own fields where it has one (status, dates, summary, relations), and the rest to a `## Details` list at the end, in the labels of the templates; `id` and `status` are not copied.
- Titles carry no old identifier: Linear's are the only numbers (METHOD principle 9). The old one goes in the details, `- Was: DEC-0081`, so that a search finds it. An old identifier inside a text is rewritten to its new identifier where it is a relation, and kept as is in prose.
- Write the import's relations last, when every issue exists.
- A mission `running` at the time of the import: finish it under 0.3.0 first, or import it as a ticket `In Progress` with a **Started** comment naming its existing branch.
- Comment **Audit fix** on nothing: the import writes records, not fixes.
- A superseded decision is created in `Backlog`, then moved to `Duplicate` of its successor once the successor exists. An `amended_by` gets a *related to* relation and an **Amended** comment; a delta already applied gets a **Delta applied** comment.
- Projects: a delivery `active` other than the one kept `In Progress` becomes `Planned`, with the reason in its summary.

When everything is imported, run `nf-audit` on the team. When it prints nothing (or only drifts the owner accepts), delete `work/` in a pull request that links the import's table; the files stay in git history. Then write the section of `AGENTS.md` (section 2 above).

## 4. Retire the missions of 0.4

A team that ran Nanofactory 0.4 has issues of kind `Mission`. Follow `${CLAUDE_PLUGIN_ROOT}/reference/migrations.md`, section "From 0.4.x to 0.5.0": what you may do is below; archiving the label `Mission` and deleting the templates `Mission` and `Report` is the owner's (protocol section 6).

1. **A mission not closed** (`Backlog`, `Todo`, `In Progress`, `In Review`, `Human`, `Problem`): if it runs, let it finish under 0.4 first. Otherwise, each of its tickets not `Done` gets what the mission carried for it: `budget` (the mission's, shared out), `scope`, `areas`, `decided`, the `Mode` and review labels, the riskiest invariant or the human decision; it leaves the mission (no parent) and is linted with checklist A. The mission is then `Canceled`, with a comment that names the tickets that took its place.
2. **A mission `Done` or `Canceled`** stays as it is, with its label `Mission`, its sub-issues and its comments: history. The audit leaves it alone (protocol section 7).
3. **Labels, statuses, views, templates**: create the views of METHOD section 11 that are missing, and update *Waiting on a human* (no more mission clause); update the template `Ticket`; rewrite the descriptions of the statuses `In Review`, `Human`, `Problem` and of the labels `Mode`, `afk`, `hitl`, `Question` that still speak of missions or of bracket prefixes; create nothing for missions, and list for the owner what to delete (the label `Mission` to archive, the templates `Mission` and `Report`, the view *Active delivery*, replaced by *Roadmap*).
4. **The repository**: its copy of the method goes, as in section 2.
5. **Details instead of TOML**: in each issue not closed, each project, initiative and document of the team, rewrite the `toml nanofactory` block as METHOD section 3 says (Linear's own fields first, then the last section `## Details`, one `- Label: value` per line, labels of the templates); `origin` is dropped, `plan` becomes `Decided by`. Read each one back. Update the workspace templates from the files.
6. **Updates**: write one update on the active project and one on its initiative, in the shapes of `${CLAUDE_PLUGIN_ROOT}/reference/templates/updates.md`, with their health, so that their activity starts from the true state; check that every project and initiative status says the truth (protocol rule P4).

Tell the owner what was created, what was imported or retired (counts per kind), and what is left for them to do.
