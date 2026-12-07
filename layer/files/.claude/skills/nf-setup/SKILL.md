---
name: nf-setup
description: Prepare a repository and its Linear team for the Nanofactory method, and import an existing work/ folder of an earlier version into Linear. Use when the owner asks to set up Nanofactory or Linear for a repository, when nanofactory.toml is not filled in, when nf-audit reports A1, or when migrating from Nanofactory 0.3.0 or earlier.
---

# Set up a team, and import a work/ folder

Read `.nanofactory/METHOD.md` sections 2 and 3 and `.nanofactory/protocol.md` first if they are not in context.

## 1. Check, then create what is missing

Read what exists first, and create only what is missing: never a duplicate, never a deletion or a rename. Keep a list of what you create; it goes to the owner at the end.

1. **The team** of the repository (`list_teams`; one team per repository, its key prefixes every identifier). If it does not exist, ask the owner for its key and name unless they gave them, then `save_team` (timezone of the owner).
2. **Triage**: the team setting `triage` on (`list_settings`, then `update_settings` with `{"triage": true}`); it adds the status `Triage`.
3. **Statuses** (`list_issue_statuses`): `In Review`, `Human` and `Problem`, of type `started` (`save_issue_status`), besides the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate`.
4. **Labels** (`list_issue_labels` with groups), workspace labels so that every team shares them:
   - the group `Kind` and its labels `Mission`, `Decision`, `Bench`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`;
   - the group `Mode` and its labels `afk`, `hitl`;
   - the labels `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`.
   Check that a group is exclusive: adding a second `Kind` label to an issue must be refused. If it is not, tell the owner (`nf-audit` M1 then carries the rule alone).
5. **Views** shared with the team (`list_custom_views`, then `save_custom_view`; filters by IDs from `list_issue_statuses` and `list_issue_labels`):
   - *Active delivery*: projects of the team whose status type is `started`;
   - *Triage*: issues of the team in `Triage`;
   - *Waiting on a human*: issues of the team in `Human` or `Problem`; or with labels `Mission` and `hitl` in `Backlog`; or with label `Decision` in `In Review`; or with label `Question`, a *blocks* relation, and not closed.
   Read each view back with `list_issues` or `list_projects` and its `customView`.
6. **Templates** (`list_templates`), workspace templates generated from `.nanofactory/templates/`, without the opening HTML comment (it becomes the template's description): issue templates `Mission` (labels `Mission`, `afk`), `Ticket` (label `Task`), `Decision` (label `Decision`), `Bench` (label `Bench`); project template `Delivery`; document templates `Report`, `Pitch`, `Research`, `Deliverable`, `Delivery summary`, `Rounds`. The files stay the source: when the layer changes a template, update the Linear one (`save_template` with its `id`).
7. **Documents of the team**: `Product` and `Architecture`, from `.nanofactory/templates/product.md` and `architecture.md`, if they do not exist.
8. Recommended to the owner, not created: a Linear user for the agent, so that its writes do not carry the owner's name.

The service may refuse a text the Markdown is fine with (for instance bold text that ends with inline code): rewrite the sentence, never drop it. Read every record back.

## 2. The repository

**`nanofactory.toml`** at the repository's root: `workspace`, `team`, the branch patterns, the check command. Then `python3 .nanofactory/check.py` must print nothing.

## 3. Import a work/ folder (from 0.3.0 or earlier)

Import into the team, in this order, so that relations can point to what already exists. Keep a table `old id → Linear identifier` in a scratch file as you go; it is the import's log, not a record.

| From `work/` | To Linear |
| --- | --- |
| `product.md`, `architecture.md` | the documents `Product` and `Architecture` (replace the template) |
| `research/RES-*` | documents `Research: [RES-nnnn] title` |
| `decisions/DEC-*` | issues of kind `Decision`, titled `[DEC-nnnn] title`; status `Done` (accepted), `In Review` (proposed), `Canceled` (rejected), `Duplicate` of the successor (superseded) |
| `initiatives/INI-*` | initiatives; `current` and its history become status updates |
| `pitches/PIT-*` | documents `Pitch: [PIT-nnnn] title` of their initiative |
| `deliveries/DLV-*` | projects `[DLV-nnnn] title`, with their status; at most one `In Progress`, and only if it was `active` |
| `tickets/*` and `tickets/triage/*` | issues of the ticket kinds, titled `[DEF-nnnn] title` (triage tickets have no old id); their status; QST `open` → `Backlog`, `answered`/`assumed` → `Done` with an `[answer]` comment |
| `missions/MIS-*/mission.md` | issues of kind `Mission`, titled `[MIS-nnnn] title`, in their project; `depends_on` → *blocked by*, `closes` → sub-issues, `decided` → the new identifiers, `touches` → `areas` with a `scope` written from them. A mission not yet started whose contract describes the work itself is split: its goal and acceptance become a `Task` ticket, its sub-issue; the rest stays the brief. Done missions are imported as they are: history |
| `missions/MIS-*/report.md`, `review.md` | documents `Report` and `Review` of the mission |
| `benches/BEN-*` | issues of kind `Bench`, documents `Frame` and `Rounds`; the `try/` folder stays in git history |
| `plan.md`, `archive/`, `nanofactory.toml` | not imported: `plan.md` is the projects' statuses; the archive stays in git history |

Rules of the import:

- The body of each file becomes the description, its TOML front matter the `toml nanofactory` block (without `id` and `status`, which Linear holds).
- An old identifier inside a text is rewritten to its new identifier where it is a relation, and kept as is in prose (the title carries it, so a search finds it).
- Write the import's relations last, when every issue exists.
- Missions `running` at the time of the import keep their branch: write their `[claim]` with the existing branch.
- Comment `[audit]` on nothing: the import writes records, not fixes.
- A superseded decision is created in `Backlog`, then moved to `Duplicate` of its successor once the successor exists. An `amended_by` gets a *related to* relation and an `[amended]` comment; a delta already applied gets a `[delta]` comment.
- A `done` mission gets its `Report` document, a link to its pull request, and the comments `[done]` and `[merged]` written from the GitHub record (pull request, head and merge commits), so that `nf-audit` M7 and M9 hold. A mission from before 0.3.0 has `budget = 0` and a `budget_note`.
- Projects: a delivery `active` other than the one kept `In Progress` becomes `Planned`, with the reason in its summary.

When everything is imported, run `nf-audit` on the team. When it prints nothing (or only drifts the owner accepts), delete `work/` in a pull request that links the import's table; the files stay in git history. Then `python3 .nanofactory/check.py` must print nothing.

Tell the owner what was created, what was imported (counts per kind), and what is left for them to do.
