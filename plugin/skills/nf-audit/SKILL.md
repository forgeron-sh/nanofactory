---
name: nf-audit
description: Compare Linear with git and GitHub and list every drift of the Nanofactory record, fixing alone only what the protocol allows. Use at each orchestrator cycle, at the end of a ticket (on that ticket) or of a delivery (on the team), when the owner asks whether Linear is up to date, or before trusting the state of a ticket.
---

# Audit the record

Compares Linear with git and GitHub by the rules of `audit.md`, What `nf-audit` checks, and lists every drift; it fixes alone only what those rules allow.

Inputs: a ticket or a spike (`nf-audit FOR-12`), or the team (the default). The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md`, Fields and Owner-only moves, once, at the start: no other part of the core. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. Check exactly the rules of `audit.md`, no more.

## Scope

Read `audit.md` whole, at this step: The checks and What `nf-audit` checks.

- **A ticket**: K1, T1 to T16, R1 and R2 on the issue; L3 on its pull request; L2 and L4 for a landing ticket; Y3 on its milestone; Q2 on the questions that block it; G1 on its delivery's gate when it is a work ticket of a `Feature` delivery.
- **A spike**: K1, S1, S2, and the rules T as `audit.md`, What `nf-audit` checks, applies them to spikes.
- **The team**: every rule, on:
  - the tickets of the projects `In Progress`, the team's tickets without a project that are `Todo` or later and not closed, and the tickets of any project that are themselves `In Progress`, `In Review`, `Human` or `Problem`;
  - the triage, and the decisions changed since the last project update;
  - the team's projects and initiatives with their updates, statuses, descriptions, labels and dates, and the completed deliveries;
  - the team's spikes that are not `Canceled`, its drive and its `Research` index;
  - the features of `Product` and their proofs;
  - the system projects `Wrap-ups`, `Sessions` and `Planning`, their documents and the session reports;
  - the planned points of the work tickets, the milestones of the projects `In Progress`, and the project dependencies;
  - the design gate of each `Feature` delivery `Planned` or `In Progress`;
  - the delivery branches and landings, and the working days that closed a work ticket.
  - the team's `Configuration` and its `Method version` line.

A ticket whose **Started** says `Branch: none, Linear only` has no branch nor pull request to find.

## What to read

Read `records.md`, What the service keeps and Comments, and `landing.md`, Where things are.

- Linear: `list_issues` (team, project, state, label), `get_issue` (with `documents`, `relations`, `links`, `stateHistory`), `list_comments`, `get_document`, `get_project` (with `includeResources`), `list_documents` (team, project, initiative), `list_projects`, `get_status_updates`, `list_issue_statuses`, `list_issue_labels`, `list_project_labels`.
- Git and GitHub: `git ls-remote --heads origin` for the branches; `gh api repos/{owner}/{repo}/pulls?state=all&head={owner}:{branch}` for each pull request, with its `base.ref` and `draft`; `gh api repos/{owner}/{repo}/commits/{sha}/check-runs` for CI.
- The repository: its `AGENTS.md` (rule A2).
- The team's document `Configuration` and `version` in `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`: rule A3, and the team's cut-off that G1, L1 and T18 read.

Read a description's facts by label (`core.md`, Fields); a missing `Budget` or `Scope` is a drift (T1), not a reason to stop. Read a comment as `records.md`, Comments, says.

## What you may fix alone

Reads nothing new; the **Audit fix** comment has its shape in `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`.

Fix only the rows marked **fix** in `audit.md`, each with an **Audit fix** comment (rule, found, fixed), and read each fixed issue back. Report everything else: never move a status, edit a description or create an issue to make a rule pass.

## Output

Reads nothing new.

One line per drift, sorted by rule:

```text
T3 FOR-12: In Progress without a Started comment → the agent that holds nf/FOR-12-parse-config writes it, or the owner sets Todo
```

Then one line per fix made. Nothing at all when the record is true. Tell the owner, or the orchestrator, how many drifts remain and which wait on a person.
