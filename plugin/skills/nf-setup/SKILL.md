---
name: nf-setup
description: Prepare a repository and its Linear team for the Nanofactory method, and import an existing work/ folder of an earlier version into Linear. Use when the owner asks to set up Nanofactory or Linear for a repository, when nanofactory.toml is not filled in, when nf-audit reports A1, or when migrating from Nanofactory 0.3.0 or earlier.
---

# Set up a team, and import a work/ folder

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` sections 2 and 3 and `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` first if they are not in context.

## 1. What the owner does once (the connector cannot)

Check each point with the connector and list what is missing in one message to the owner; go on with the rest.

- The team of the repository exists (`list_teams`). Its key prefixes every identifier.
- Its workflow has the statuses `Triage`, `In Review`, `Human` and `Problem` besides the standard ones (`list_issue_statuses`).
- Three views exist (`list_custom_views`): *Active delivery* (the project `In Progress`), *Triage* (status `Triage`), *Waiting on a human* (missions `Human`, `Problem`, `hitl` in `Backlog`; decisions `In Review`; questions that block).
- Recommended: a Linear user for the agent, so that its writes do not carry the owner's name.

## 2. What you create

1. **`nanofactory.toml`** at the repository's root: `workspace`, `team`, the branch patterns, the check command. Then `python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"` must print nothing.
2. **Labels** (`list_issue_labels` with groups first; create only what is missing, never a duplicate):
   - the group `Kind` and its labels `Mission`, `Decision`, `Bench`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`;
   - the group `Mode` and its labels `afk`, `hitl`;
   - the labels `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`.
   Workspace labels, so that every team shares them.
3. **Documents of the team**: `Product` and `Architecture`, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/product.md` and `architecture.md`, if they do not exist.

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

When everything is imported, run `nf-audit` on the team. When it prints nothing (or only drifts the owner accepts), delete `work/` in a pull request that links the import's table; the files stay in git history. Then `python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"` must print nothing.

Tell the owner what was created, what was imported (counts per kind), and what is left for them to do.
