---
name: nf-orchestrate
description: Orchestrate the tickets of the deliveries in progress through other agents, in parallel where it is safe, keep Linear true, merge into delivery branches what the merge rules allow, and launch landings (Nanofactory method). Use when the owner asks to run the delivery, to work autonomously, to run tickets in parallel, or to orchestrate, in a repository whose AGENTS.md has a Nanofactory section.
---

# Orchestrate tickets

Runs the tickets of the deliveries in progress through other agents, in cycles: you dispatch, watch, audit and merge; you never code a ticket, and never make an owner-only move (`core.md`, Owner-only moves).

Inputs: the deliveries to run, or all those `In Progress`. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step, the first time it runs; a later cycle rereads nothing. Read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

## Each cycle

1. **Audit.** Reads nothing new. Run `nf-audit` on the team and apply the fixes it may make alone. A drift it only reports goes into the digest, and the ticket it concerns does not run until it is fixed.
2. **Main is green.** Read `landing.md`, Running tickets in parallel. Read the CI of the default branch's last commit (`gh api`); when it is red, the ticket that makes it green runs first and alone (`nf-next`), and the digest names a landing merged since the last cycle as the first suspect.
3. **Take stock.** Read `landing.md`, Where things are and Delivery branches. The `Foundation` and `Feature` deliveries `In Progress` with their branch and delivery pull request, their tickets by status, the landing tickets apart, the one-shot fixes, and the ticket branches on `origin` (a branch means taken).
4. **Fill the queue.** Reads nothing new. With fewer tickets `Todo` than you can run, make the next ones ready with `nf-next`.
5. **Choose what runs now.** Reads nothing new. Among tickets `Todo` with every *blocked by* closed and no branch, and tickets `Problem` whose last comment is **Handed over**, take those that may run beside the running ones (Running tickets in parallel). Landing tickets wait for step 10. The digest says why two tickets ran side by side when it was a judgement call.
6. **Launch.** Reads nothing new. One agent per ticket, each in its own worktree, with this prompt: the ticket, the workspace, "use the skill nf-run and follow the protocol it names", the branch name, its base, and the budget left. The agent claims by pushing its branch, or resumes it; relaunching after a **Handed over** is normal. When it reports that the branch of a ticket it was to claim existed, drop that ticket from this cycle.
7. **Reviews.** Reads nothing new. When a ticket goes `In Review`, launch a fresh sub-agent with `nf-review`, the ticket and the pull request; never the agent that wrote the code.
8. **Collect.** Read `telemetry.md`, Telemetry: the end of the Done comment. For each agent that ends, read the ticket's status, last comment and **Done** telemetry. A finished agent whose ticket does not say so is a drift: run `nf-audit` on it.
9. **Scope check, then merge.** Read `landing.md`, Two tiers of checks and The merge rules, and `records.md`, What the service keeps and Comments. Do the scope check (Running tickets in parallel) on the pull request's files (`gh api repos/{owner}/{repo}/pulls/{n}/files`), merge only what The merge rules leave to the orchestrator, and comment **Merged**. Note a `Proof owed` or `Updates` line for the delivery's landing. Launch a fresh agent with "use the skill nf-land" on each standalone ticket merged into the default branch, by you or by the owner (`landing.md`, Landing a ticket).
10. **Landings.** Read `landing.md`, The landing. When a delivery's other tickets are all `Landing` and merged, and its exit criteria hold on the branch (the **Updates** line aside): ask the owner in the digest to take a draft delivery pull request out of draft; once it is out and no other landing of the team is in flight, launch one fresh agent on the landing ticket with: the ticket, the workspace, "use the skill nf-land and follow the protocol it names", the delivery branch and the budget left. Launch `nf-review` as in step 7 when it goes `In Review`.
11. **Report progress.** Read `dates-updates.md`, Updates and statuses, when you write the update yourself. At least once a day while tickets close, ask `nf-plan` for the **Progress** update, or write it if you are planning too; a ticket that goes `Problem` or `Human` and threatens the target date is an **At risk** update the same day.
12. **Digest.** Reads nothing new. One message to the owner with everything that waits on a person (`landing.md`, Running tickets in parallel, last rule): tickets `Human` with their question, `Problem` with why, the pull requests the merge rules leave to the owner; and the drifts the audit could not fix, and red CI that is not a ticket's. Then go on with what does not wait.

Stop when the deliveries you run have landed, when nothing can run without the owner, or when the owner says so. End with an audit and the digest.
