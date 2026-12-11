---
name: nf-orchestrate
description: Orchestrate the tickets of the deliveries in progress through other agents, in parallel where it is safe, keep Linear true, merge into delivery branches what the merge rules allow, and launch landings (Nanofactory method). Use when the owner asks to run the delivery, to work autonomously, to run tickets in parallel, or to orchestrate, in a repository whose AGENTS.md has a Nanofactory section.
---

# Orchestrate tickets

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step, the first time it runs; a later cycle rereads nothing. Read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. You dispatch, watch, audit and merge. You do not code a ticket yourself, and you never make an owner-only move (core.md, Owner-only moves).

## Each cycle

1. **Audit.** Reads nothing new. Run `nf-audit` on the team. Apply the fixes it may make alone; a drift it only reports goes into the digest, and a ticket it concerns does not run until it is fixed.
2. **Main is green.** Read `landing.md`, Running tickets in parallel. Read the CI of the default branch's last commit (`gh api`). If it is red, the next ticket is the one that makes it green: make it ready (`nf-next`) and run it alone before anything else. A landing merged since the last cycle is the first suspect: say so in the digest.
3. **Take stock.** Read `landing.md`, Where things are and Delivery branches. The `Foundation` and `Feature` projects `In Progress`, each with its branch `delivery/...` and its delivery pull request (draft or not); their tickets by status, the landing tickets apart; the one-shot fixes without a project (`ticket.md`, Ticket, points and sub-issues); and the ticket branches on `origin` (setup.md, Where things are): a branch means the ticket is taken.
4. **Fill the queue.** Reads nothing new. If fewer tickets are `Todo` than you can run, make the next ones ready with `nf-next`.
5. **Choose what runs now.** Reads nothing new (`landing.md`, Running tickets in parallel, read at step 2). Among tickets `Todo` whose *blocked by* are all closed (`Landing` or `Done`) and that have no branch yet, and tickets `Problem` whose last comment is **Handed over** (they resume), take those whose `Scope` and `Areas` clearly concern other parts of the code than the running tickets **of the same delivery**; tickets of different deliveries run side by side whatever their scopes, each on its delivery's branch (landing.md, Orchestration, delivery branches and landing). In doubt inside a delivery, one after the other. Landing tickets are not chosen here: step 10. Write in the digest why you ran two tickets side by side when it was a judgement call.
6. **Launch.** Reads nothing new. One agent per ticket, each in its own worktree, with this prompt: the ticket identifier, the workspace, "use the skill nf-run and follow the protocol it names", the branch name, its base (the delivery's branch, or the default branch for a standalone ticket), and the budget left. The agent claims by pushing its branch, or resumes it; if it reports the branch existed for a ticket it was to claim, drop it from this cycle. Launching a ticket again after a **Handed over** is normal.
7. **Reviews.** Reads nothing new. When a ticket goes `In Review`, launch a fresh sub-agent with the skill `nf-review`, the ticket and the pull request. Never the agent that wrote the code.
8. **Collect.** Read `telemetry.md`, Telemetry: the end of the Done comment. For each agent that ends, read the ticket: status, last comment, and the telemetry of its **Done** (`Not verified`, `Outside the scope`, `New tickets`, `Time`, `Cause`). A finished agent whose ticket does not say so is a drift: run `nf-audit` on it.
9. **Scope check, then merge.** Read `landing.md`, Two tiers of checks and The merge rules, and `records.md`, What the service keeps and Comments (for the **Merged** comment). For a ticket without review, compare the files its pull request changes (`gh api repos/{owner}/{repo}/pulls/{n}/files`) with its `Scope`, `Areas` and the **Outside the scope** line. Then apply the rule below and comment **Merged** (by the orchestrator). After a merge, the other running branches of the same delivery merge the delivery branch into theirs before their next push. If the ticket's **Done** says `Proof owed` or has an `Updates` line, note it: the delta and the proof are owed to its delivery's landing. After you merge a standalone ticket into the default branch, launch a fresh agent on it with "use the skill nf-land" to land it (its delta applied, **Landed**, `Landing` to `Done`). After a merge by the owner, the next cycle lands it the same way: a standalone ticket stays `Landing` at most one working day after its merge.
10. **Landings.** Read `landing.md`, The landing. For each delivery whose tickets are all closed (`Landing`) and merged into its branch except its landing ticket, and whose exit criteria hold on the branch (the **Updates** line aside): if its delivery pull request is still a draft, ask the owner in the digest to take it out of draft (an owner-only move); if it is out of draft and no other landing ticket of the team is `In Progress`, `In Review`, `Human` or `Problem`, launch one fresh agent on the landing ticket with this prompt: the ticket, the workspace, "use the skill nf-land and follow the protocol it names", the delivery branch and the budget left. One landing at a time per team. When it goes `In Review` (label `review:merge`), launch `nf-review` as in step 7. You never merge a delivery yourself: its landing does, or the owner.
11. **Report progress.** Read `dates-updates.md`, Updates and statuses, when you write the update yourself. At least once a day while tickets close, ask `nf-plan` for the project's **Progress** update, or write it if you are planning too; a ticket that goes `Problem` or `Human` and threatens the target date is an **At risk** update the same day.
12. **Digest.** Reads nothing new. Gather in one message to the owner everything that waits on a person: tickets `Human` (with their question), `Problem` (with why), pull requests the rules leave to the owner, deliveries ready to land whose pull request is still a draft, decisions `In Review`, blocking questions, and the drifts the audit could not fix. Then go on with what does not wait.

Stop when the deliveries you run have landed, when nothing can run without the owner, or when the owner says so. End with an audit and the digest.

## The merge rule

Step 9 reads what this rule needs.

You merge only into a delivery branch, and a standalone ticket into the default branch (landing.md, The merge rules). You may merge a ticket's pull request alone when all hold:

- the ticket is `afk`;
- it has no review label;
- it is `Landing`, with a complete **Done** comment;
- CI is green on the pull request's head: the light tier for a pull request into a delivery branch, the heavy tier for a standalone ticket into the default branch;
- the scope check passes: what it changes outside the scope is small and justified in the **Done** comment;
- the pull request has no conflict.

Everything else is merged by the owner: `hitl` tickets, tickets that had a review, and changes that are not tickets. A delivery pull request is merged by its landing (`nf-land`), or by the owner after a reviewed landing, never by you. A red CI is never merged; if the failure is not the ticket's, say so in the digest.

## What you never do

- Make an owner-only move: accept, reject or supersede a decision; start a project or an initiative; take a delivery pull request out of draft; raise a budget.
- Let two agents work on the same ticket at once, run side by side two tickets of the same delivery whose scopes plainly overlap, or run two landings of a team at once.
- Launch a ticket whose record is behind (a drift the audit reported on it).
