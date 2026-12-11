---
name: nf-audit
description: Compare Linear with git and GitHub and list every drift of the Nanofactory record, fixing alone only what the protocol allows. Use at each orchestrator cycle, at the end of a ticket (on that ticket) or of a delivery (on the team), when the owner asks whether Linear is up to date, or before trusting the state of a ticket.
---

# Audit the record

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md`, Fields and Owner-only moves, once, at the start: no other part of the core. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. The rules of audit.md, What `nf-audit` checks (A, P, K, T, S, F, H, Q, D, R, C, Y, G, L): check exactly those, no more.

## Scope

Read `audit.md` whole, at this step: The checks and What `nf-audit` checks.

- **A ticket** (`nf-audit FOR-12`): rules K1, T1 to T16 and R1, R2 on that issue, L3 on its pull request and, for a landing ticket, L2 and L4, and Y3 on its milestone, and Q2 on the questions that block it, and G1 on its delivery's design gate when it is a work ticket of a `Feature` delivery. **A spike**: K1, S1, S2 and the rules T as audit.md, What `nf-audit` checks applies them to spikes.
- **The team** (default): every rule, on the tickets of the projects `In Progress`, on the team's tickets without a project that are `Todo` or later and not closed, on the tickets of any project that are `In Progress`, `In Review`, `Human` or `Problem`, on the triage, and on the decisions changed since the last project update, and on the projects and initiatives of the team with their updates, statuses, descriptions, `Delivery` labels and dates (P3 to P8), and on the team's spikes that are not `Canceled` (S1, S2), and on the team's drive and its `Research` index (S3), and on the features of `Product` and their proofs (F1, F2: a `finished` feature with no proof, a proof older than the last merge that changed its feature), and on the `Wrap-ups` system project, its index and its wrap-ups (P9, H1 to H3: a system project without its label or with a date or issues, a table that is not the one of its template, a `Wrap-ups` document at the team's root, a wrap-up or daily page without its Markdown document), and on the `Planning` system project (P9, C1: without its label or with a date or issue, without its documents `Calibration` and `Allocation`, or a `Calibration` whose JSON block `ticket-points` cannot read), and on the planned points of the work tickets (T16: a work ticket `Todo` or later without an estimate, planned at 21, or without its `Points` line), and on the session reports (R1, R2: a work ticket closed since the `Sessions` project exists without a **Session** comment, a **Session** comment whose fingerprint is in no row of the day's `Sessions` document), and on the completed deliveries whose **Updates** line is not applied (P8), and on the milestones (Y1, Y3: a milestone of a project `In Progress` without target date, without its `- Outcome:` or `- Done when:` line, or holding more than 20 planned points; a work ticket of a milestone `Todo` or later without an estimate; a milestone with no ticket is not a drift) and on the project dependencies (Y4: a cycle), and on the design gate of each `Feature` delivery `Planned` or `In Progress` (G1: no `Design` milestone first and no `Design:` line saying `none` or `settled by`, a work ticket `Todo` or later while an issue of `Design` is open or closed without an answer, a decision accepted under delegation without the owner's **Design delegated** comment on the project or outside its limits), and on the delivery branches and landings (L1 to L4: a `Foundation` or `Feature` project `In Progress` without its `delivery/` branch, its delivery pull request or its landing ticket; two landings at once, or a landing started on a draft; a ticket that targets another branch than its delivery's, or a pull request merged into the default branch outside a landing or a standalone ticket; a landing `Done` without its `Late finds` line, with a delta still owed or a ticket of its delivery without **Landed**), and on the working days that closed a work ticket (Y2: no wrap-up or daily for the day). A ticket whose **Started** says `Branch: none, Linear only` has no branch nor pull request to find.

## What to read

Read `records.md`, What the service keeps and Comments, and `landing.md`, Where things are (the branch patterns).

- Linear: `list_issues` (team, project, state, label), `get_issue` (with the fields `documents`, `relations`, `links`, `stateHistory`), `list_comments`, `get_document`, `get_project` (with `includeResources`, for the project's drive), `list_documents` (team, project, initiative), `list_projects`, `get_status_updates`, `list_issue_statuses`, `list_issue_labels`, `list_project_labels`.
- Git and GitHub: `git ls-remote --heads origin` for the branches (`nf/`, `spike/`, `bench/`, `delivery/`); `gh api repos/{owner}/{repo}/pulls?state=all&head={owner}:{branch}` for each ticket's pull request and each delivery pull request, with its `base.ref` and `draft`; `gh api repos/{owner}/{repo}/commits/{sha}/check-runs` for CI.
- The repository: its `AGENTS.md` has one Nanofactory section that names the workspace and the team, and nothing else of the method (rule A2).

Read the facts of a description from its `## Details` list, by label (core.md, Fields); a missing `Budget` or `Scope` is a drift (T1), not a reason to stop. Read a comment as records.md, Comments says: undo the escaping, its kind is its first line, in bold; its facts are the labelled lines, and a fact left out means none.

## What you may fix alone

Reads nothing new; the **Audit fix** comment has its shape in `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`.

Only T7, T8 and T11, exactly as audit.md, What `nf-audit` checks says, each with an **Audit fix** comment (rule, found, fixed) besides the fix itself. Read each fixed issue back. Everything else is reported: never move a status, edit a description or create an issue to make a rule pass.

## Output

Reads nothing new.

One line per drift, sorted by rule:

```text
T3 FOR-12: In Progress without a Started comment → the agent that holds nf/FOR-12-parse-config writes it, or the owner sets Todo
```

Then one line per fix made. Nothing at all when the record is true. Tell the owner, or the orchestrator, how many drifts remain and which wait on a person.
