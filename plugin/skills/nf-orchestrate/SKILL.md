---
name: nf-orchestrate
description: Orchestrate several Nanofactory missions through other agents, in parallel where it is safe, keep Linear true, and merge what the merge rule allows. Use when the owner asks to run the delivery, to work autonomously, to run missions in parallel, or to orchestrate, in a repository that has nanofactory.toml.
---

# Orchestrate missions

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` (sections 3, 4, 6, 10), `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first if they are not in context. You dispatch, watch, audit and merge. You do not code a mission yourself, and you never make an owner-only move (protocol section 6).

## Each cycle

1. **Audit.** Run `nf-audit` on the team. Apply the fixes it may make alone; a drift it only reports goes into the digest, and a mission it concerns does not run until it is fixed.
2. **Main is green.** Read the CI of the default branch's last commit (`gh api`). If it is red, the next mission is the one that makes it green: write it (`nf-next`) and run it alone before anything else.
3. **Take stock.** The missions of the active project by status, and the branches of the `mission_branch` pattern on `origin`: a branch means the mission is taken.
4. **Fill the queue.** If fewer missions are `Todo` than you can run, write the next ones with `nf-next`. Linear numbers them; no agent picks a number.
5. **Choose what runs now.** Among missions `Todo` whose *blocked by* are all `Done` and that have no branch yet, and missions `Problem` whose last comment is a `[handover]` (they resume), take those whose `scope` and `areas` clearly concern other parts of the code than each other and than the running missions. In doubt, one after the other. Write in the digest why you ran two missions side by side when it was a judgement call.
6. **Launch.** One agent per mission, each in its own worktree, with this prompt: the mission identifier, the workspace, "use the skill nf-run and follow the protocol it names", the branch name, and the budget left. The agent claims by pushing its branch, or resumes it; if it reports the branch existed for a mission it was to claim, drop it from this cycle. A mission may take several sessions: launching it again after a `[handover]` is normal.
7. **Reviews.** When a mission goes `In Review`, launch a fresh sub-agent with the skill `nf-review`, the mission, its tickets and the pull request. Never the agent that wrote the code.
8. **Collect.** For each agent that ends, read the issue: status, last comment, and the fields of its `Report` document (`verified`, `not_verified`, `budget_exceeded`, `cause`, `tickets_created`). A finished agent whose issue does not say so is a drift: run `nf-audit` on it.
9. **Scope check, then merge.** For a mission without review, compare the files its pull request changes (`gh api repos/{owner}/{repo}/pulls/{n}/files`) with its `scope`, `areas` and `deviations`. Then apply the rule below and comment `[merged]` (`by: orchestrator`). After a merge, the other running branches merge the default branch into theirs before their next push.
10. **Report progress.** When a mission of the active project closes, ask `nf-plan` for the project status update, or write it if you are planning too.
11. **Digest.** Gather in one message to the owner everything that waits on a person: missions `Human` (with their question), `Problem` (with why), `hitl` missions in `Backlog`, pull requests the rule leaves to the owner, decisions `In Review`, blocking questions, and the drifts the audit could not fix. Then go on with what does not wait.

Stop when the delivery's exit criteria hold, when nothing can run without the owner, or when the owner says so. End with an audit and the digest.

## The merge rule

You may merge a mission's pull request alone when all hold:

- the mission is `afk`;
- it has no review label;
- it is `Done`, with a complete `Report` document and a `[done]` comment;
- CI is green on the pull request's head;
- the scope check passes: what it changes outside the scope is small and justified in `deviations`;
- the pull request has no conflict.

Everything else is merged by the owner: `hitl` missions, missions that had a review, and changes that are not missions. A red CI is never merged; if the failure is not the mission's, say so in the digest.

## What you never do

- Make an owner-only move: accept, reject or supersede a decision; start a project or an initiative; raise a budget.
- Let two agents work on the same mission at once, or run side by side two missions whose scopes plainly overlap.
- Launch a mission whose record is behind (a drift the audit reported on it).
