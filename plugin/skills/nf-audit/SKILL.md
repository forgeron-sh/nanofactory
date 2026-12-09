---
name: nf-audit
description: Compare Linear with git and GitHub and list every drift of the Nanofactory record, fixing alone only what the protocol allows. Use at each orchestrator cycle, at the end of a mission (on that mission) or of a delivery (on the team), when the owner asks whether Linear is up to date, or before trusting the state of a mission.
---

# Audit the record

Read `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` (sections 2, 6 and 7) first if it is not in context. `nanofactory.toml` gives the workspace, the team and the branch pattern. The rules A1 to D3 are those of protocol section 7: check exactly those, no more.

## Scope

- **A mission** (`nf-audit FOR-12`): rules M1 to M16 on that issue, and its tickets, and T2 on the questions that block it.
- **The team** (default): every rule, on the active project's missions, on the missions not `Done` or `Canceled` of any project, on the triage, and on the decisions changed since the last project status update.

## What to read

- Linear: `list_issues` (team, project, state, label), `get_issue` (with the fields `documents`, `relations`, `links`, `stateHistory`), `list_comments`, `get_document`, `get_project` (with `includeResources`, for the project's drive), `list_documents` (team, project, initiative), `list_projects`, `get_status_updates`, `list_issue_statuses`, `list_issue_labels`.
- Git and GitHub: `git ls-remote --heads origin` for the branches; `gh api repos/{owner}/{repo}/pulls?state=all&head={owner}:{branch}` for each mission's pull request; `gh api repos/{owner}/{repo}/commits/{sha}/check-runs` for CI.
- The repository: `python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"` (rule A2).

Parse each `toml nanofactory` block as TOML; a block that does not parse is a drift (M2), not a reason to stop.

## What you may fix alone

Only M9, M10 and M15, exactly as protocol section 7 says, each with an `[audit]` comment (`rule`, `found`, `fixed`) besides the fix itself. Read each fixed issue back. Everything else is reported: never move a status, edit a description or create an issue to make a rule pass.

## Output

One line per drift, sorted by rule:

```
M5 FOR-12: In Progress without a [claim] comment → the agent that holds mis/FOR-12-parse-config writes it, or the owner sets Todo
```

Then one line per fix made. Nothing at all when the record is true. Tell the owner, or the orchestrator, how many drifts remain and which wait on a person.
