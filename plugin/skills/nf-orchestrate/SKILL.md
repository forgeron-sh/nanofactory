---
name: nf-orchestrate
description: Orchestrate the tickets of the active delivery through other agents, in parallel where it is safe, keep Linear true, and merge what the merge rule allows (Nanofactory method). Use when the owner asks to run the delivery, to work autonomously, to run tickets in parallel, or to orchestrate, in a repository whose AGENTS.md has a Nanofactory section.
---

# Orchestrate tickets

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` (sections 3, 4, 6, 10), `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/reference/checklist.md` first if they are not in context. You dispatch, watch, audit and merge. You do not code a ticket yourself, and you never make an owner-only move (protocol section 6).

## Each cycle

1. **Audit.** Run `nf-audit` on the team. Apply the fixes it may make alone; a drift it only reports goes into the digest, and a ticket it concerns does not run until it is fixed.
2. **Main is green.** Read the CI of the default branch's last commit (`gh api`). If it is red, the next ticket is the one that makes it green: make it ready (`nf-next`) and run it alone before anything else.
3. **Take stock.** The tickets of the active project by status, the one-shot fixes without a project (`METHOD.md` section 3), and the ticket branches on `origin` (METHOD section 2): a branch means the ticket is taken.
4. **Fill the queue.** If fewer tickets are `Todo` than you can run, make the next ones ready with `nf-next`.
5. **Choose what runs now.** Among tickets `Todo` whose *blocked by* are all closed (`Landing` or `Done`) and that have no branch yet, and tickets `Problem` whose last comment is **Handed over** (they resume), take those whose `Scope` and `Areas` clearly concern other parts of the code than each other and than the running tickets. In doubt, one after the other. Write in the digest why you ran two tickets side by side when it was a judgement call.
6. **Launch.** One agent per ticket, each in its own worktree, with this prompt: the ticket identifier, the workspace, "use the skill nf-run and follow the protocol it names", the branch name, and the budget left. The agent claims by pushing its branch, or resumes it; if it reports the branch existed for a ticket it was to claim, drop it from this cycle. Launching a ticket again after a **Handed over** is normal.
7. **Reviews.** When a ticket goes `In Review`, launch a fresh sub-agent with the skill `nf-review`, the ticket and the pull request. Never the agent that wrote the code.
8. **Collect.** For each agent that ends, read the ticket: status, last comment, and the telemetry of its **Done** (`Not verified`, `Outside the scope`, `New tickets`, `Time`, `Cause`). A finished agent whose ticket does not say so is a drift: run `nf-audit` on it.
9. **Scope check, then merge.** For a ticket without review, compare the files its pull request changes (`gh api repos/{owner}/{repo}/pulls/{n}/files`) with its `Scope`, `Areas` and the **Outside the scope** line. Then apply the rule below and comment **Merged** (by the orchestrator). After a merge, the other running branches merge the default branch into theirs before their next push.
10. **Land.** After each merge, yours or the owner's, land the ticket with `nf-plan` (Land a ticket): its delta, its owed proof, the statuses read back, **Landed**, `Done`. One ticket at a time, in the order of the merges; a ticket `Landing` whose pull request is not merged waits.
11. **Report progress.** At least once a day while tickets close, ask `nf-plan` for the project's **Progress** update, or write it if you are planning too; a ticket that goes `Problem` or `Human` and threatens the target date is an **At risk** update the same day.
12. **Digest.** Gather in one message to the owner everything that waits on a person: tickets `Human` (with their question), `Problem` (with why), tickets `Landing` whose pull request the owner must merge, pull requests the rule leaves to the owner, decisions `In Review`, blocking questions, and the drifts the audit could not fix. Then go on with what does not wait.

Stop when the delivery's exit criteria hold, when nothing can run without the owner, or when the owner says so. End with an audit and the digest.

## The merge rule

You may merge a ticket's pull request alone when all hold:

- the ticket is `afk`;
- it has no review label;
- it is `Landing`, with a complete **Done** comment;
- CI is green on the pull request's head;
- the scope check passes: what it changes outside the scope is small and justified in the **Done** comment;
- the pull request has no conflict.

Everything else is merged by the owner: `hitl` tickets, tickets that had a review, and changes that are not tickets. A red CI is never merged; if the failure is not the ticket's, say so in the digest.

## What you never do

- Make an owner-only move: accept, reject or supersede a decision; start a project or an initiative; raise a budget.
- Let two agents work on the same ticket at once, or run side by side two tickets whose scopes plainly overlap.
- Launch a ticket whose record is behind (a drift the audit reported on it).
