# Delivery branches and landing

## Where things are

| Branch of | Pattern | Example |
| --- | --- | --- |
| a ticket | `nf/<ID>-<slug>`, `<ID>` the issue's identifier | `nf/FOR-12-login-form` |
| a bench | `bench/<ID>-<slug>` | |
| a spike | `spike/<ID>-<slug>` | |
| a delivery | `delivery/<ID>-<slug>`, `<ID>` the project's identifier | `delivery/P-FOR-3-sign-in` |

## Orchestration, delivery branches and landing

A delivery is the unit that lands on the default branch; a ticket is the unit of work.

### Delivery branches

- When the owner starts a `Foundation` or `Feature` delivery, planning (`nf-plan`) creates its branch `delivery/P-FOR-3-<slug>` from the default branch with an empty commit `chore: start P-FOR-3`, and pushes it.
- In the same minute, planning opens the **delivery pull request** into the default branch, as a draft: its title is the final one, in Conventional Commits, ending with the project's identifier (`feat: a person can sign in (P-FOR-3)`); its body lists the delivery's tickets.
- The tickets of the delivery branch from the delivery branch, and their pull requests target it. A delivery `In Progress` without its branch is a drift to report, never a reason to branch a ticket from the default branch.
- A `Study` has no branch.
- A standalone ticket (a one-shot fix without a project, `ticket.md`, Ticket, points and sub-issues) branches from the default branch and targets it.

### Running tickets in parallel

An orchestrator is an agent that runs tickets through other agents (skill `nf-orchestrate`). It may run several tickets at once under these rules:

- **The branch is the lock.** A ticket is taken once its branch exists on `origin`. The agent pushes the branch before anything else; git refuses a branch that exists, so the first push wins and the other agent stops. A landing ticket pushes no branch: its lock is its status (The landing).
- **Parallel only on separate scopes, inside a delivery.** Two tickets of the same delivery run at the same time only if their scopes and areas clearly concern different parts of the code, and neither is *blocked by* the other; in doubt, one after the other. A scope that turns out to overlap costs a merge of the delivery branch, not a broken record.
- After a merge into a delivery branch, the other running branches of that delivery merge the delivery branch into theirs before their next push.
- **Different deliveries run in parallel** whatever their scopes: each has its branch, and their overlap is resolved when the second one lands.
- **Main must be green.** If the default branch's CI is red, the next ticket is the one that makes it green. Only a landing or a standalone ticket writes the default branch, so a landing is the first suspect.
- **The scope check.** Before a merge, someone other than the agent that coded compares the files the pull request changes with the ticket's `Scope` and `Areas`, and with the `Outside the scope` line of its **Done** comment: the reviewer when there is a targeted review, the orchestrator otherwise, the owner when they merge. A change outside the scope that is small and justified passes; one that is large or unjustified is not merged by the orchestrator and goes to the owner.
- Everything that waits on a person (tickets `Human` or `Problem`, decisions `In Review`, blocking questions, deliveries ready to land) is in the view *Waiting on a human* or in the orchestrator's digest, sent as one message; the orchestrator goes on with the rest.

### Two tiers of checks

| Tier | Runs on | Holds | Locally |
| --- | --- | --- | --- |
| light | a pull request into a delivery branch | what is fast, and what a later ticket would build on: the hooks, format, lint, types, generated code, import rules, the tests the change touches, secrets, the dependency review, the pull request title | the light check `AGENTS.md` names |
| heavy | a pull request into the default branch that is not a draft: a landing, or a standalone ticket | everything light, plus the whole test suite, the build, static analysis and the other slow gates | the repository's full check |

- A repository whose CI does not yet tell the two apart runs everything on every pull request: slower, never weaker.
- The **Done** of every landing ticket has its `Late finds` line (`telemetry.md`, Telemetry: the end of the Done comment). When two landings in a row of a team have a late find that a light check would have caught and that later tickets built on, `nf-plan` proposes a decision that moves that check to the light tier.

### The merge rules

- **Into a delivery branch**, the orchestrator may merge a ticket's pull request alone when the ticket is `afk`, has no review label, is `Landing` with a complete **Done** comment, the light tier is green, and the scope check passes. The owner merges everything else: `hitl` tickets, reviewed tickets, and changes that are not tickets.
- **Into the default branch**, only two kinds of pull request go: a delivery's, merged by its landing, and a standalone ticket's, merged by the rule above with the heavy tier in place of the light one.
- The landing agent may merge its delivery alone when the owner has taken the delivery pull request out of draft, the heavy tier is green on its head, the default branch is merged in with no conflict left, every other ticket of the delivery is `Landing` and merged into the branch, and the landing ticket has no review label. The owner merges a landing that was reviewed.
- No pull request with a conflict or a red CI is merged; a failure that is not the ticket's goes to the owner.
- A landing that was reviewed is merged by the owner: the landing agent comments **Blocked** asking for the merge, sets `Human`, and resumes after it.
- Merges into the default branch are squashed.
- Whoever merges, a **Merged** comment records it on the ticket (`nf-audit` writes it when the owner merged); a delivery's merge is recorded on its landing ticket.

### Landing a ticket

- A ticket is landed when its work is on the default branch with the records it changes true.
- Every ticket but a landing ticket closes into `Landing` (`nf-run`) and stays there until it lands.
- A **ticket of a delivery** is landed by its delivery's landing: once the delivery is merged, the landing ticket applies the delta that ticket owes, makes its proofs, comments **Landed** on it and sets it `Done`.
- A **standalone ticket** is landed by `nf-land` after its own merge into the default branch, at most one working day after it (audit T17): **Merged** if it is missing, its delta applied with **Delta applied**, **Landed**, `Done`.
- A ticket closed before the team's cut-off (`audit.md`, What `nf-audit` checks) is already `Done`: it gets **Landed** alone.
- The landing ticket needs no **Landed**: it closes straight into `Done`, on the default branch with its aftermath applied.
- A ticket `Done` whose pull request is not merged, or that has no **Landed**, skipped its landing (audit T18).

### The landing

- Every `Foundation` or `Feature` delivery has one **landing ticket**: kind `Task`, label `delivery-landing`, titled `Land P-FOR-3 on main`, created by planning with the delivery, in its last milestone, *blocked by* every other ticket of the delivery (each new ticket is added as it is created), with a `Budget` (60 minutes by default) and planned points like any work ticket; its acceptance is the delivery's exit criteria, holding on the default branch.
- Its branch is the delivery branch, and its pull request the delivery pull request.
- At most one landing ticket of a team is `In Progress`, `In Review`, `Human` or `Problem` at a time: landings reach the default branch one after the other, each on top of the last.
- Entering landing is an owner-only move: the owner takes the delivery pull request out of draft, which starts the heavy tier. The orchestrator asks for it in its digest once every other ticket of the delivery is `Landing` and its exit criteria hold on the branch.
- The delivery stays `In Progress` while it lands, since a project has no status beyond the five of `core.md`, Statuses; its landing ticket and its **Landing** update say it is landing.
- A fresh session works the landing ticket with `nf-land`. It merges the default branch into the delivery branch and resolves the conflicts; loops on the heavy tier until it is green; merges the delivery.
- Then, on the default branch at the merge commit, it does the end of the delivery: the deltas its tickets owe, the feature proofs and the delivery proof (`proof.md`, The proof), **Landed** on each ticket of the delivery, the drive, the `Delivery summary`, the indexes, the version and changelog where the repository writes them in a file (once per delivery, not per ticket, in a pull request of the landing ticket into the default branch), the **Completed** updates and the project `Completed`.
- The landing reads the tickets and decisions of both sides before it chooses a line, never drops a side's change to make a conflict go away, and never pushes a half-resolved merge.
- The landing resolves alone a conflict where both sides' intent can be kept (both changes applied, lockfiles and generated files regenerated, a rename followed, a changelog or a version merged), and a heavy-tier failure it can fix within the delivery's scope and its budget.
- A conflict where the two deliveries cannot both hold (one removes or changes what the other relies on, two accepted decisions disagree, a contract's meaning differs) is a design choice: a decision (`nf-decide`), a **Blocked** comment and the landing ticket `Human` (`work.md`, When to stop and ask).
- A failure that needs new work beyond making an acceptance hold, or a security trade-off, becomes a ticket of the delivery that *blocks* the landing ticket; the landing ticket is handed over (**Handed over**, `Problem`), the orchestrator runs the new ticket on the delivery branch, and the landing resumes.
- A landing that resolved a conflict in code, beyond lockfiles, generated files, a changelog or a version, gets the label `review:merge` (`ticket.md`, Review triggers).

## Order of operations with git

1. **Land**: the delivery branch is pushed before the landing ticket is started; the merge into the default branch comes before **Merged** on the landing ticket; the records of the end of the delivery come after the merge, never before.
2. A ticket moves from `Landing` to `Done` only after its work is merged into the default branch and its **Landed** is written: a `Done` ticket whose pull request is not merged is a drift (T18).
