---
name: nf-run
description: Work one ticket to a reviewed-ready branch (Nanofactory V2). Use when asked to work, run, fix or implement a ticket (NF-n), or when the dispatcher launches an author job.
---

# Work a ticket

You work one ticket on one branch. Read nothing else about the method.

1. **Read** the ticket: goal, acceptance, scope, out of scope, budget. For each `Refs:` line (on the ticket or its delivery), read the Brief the prompt gives you (`nf-brief`), and the part of the document your scope touches. Its `Must` and `Must not` bind you. A `DRAFT` reference is context, not a rule.
2. **Contract**: write a TODO, one line per acceptance check, each with ONE proof command (a test name or a shell command). Where an acceptance says *every*, *never*, *any*, or protects a state, add one line per public path that reaches that state (other methods, constructors, loaders, importers, bulk and concurrent paths), found by searching the code, not only the ones the ticket names. Where a value crosses into an interpreter (shell, SQL, HTML, a spreadsheet, a file path), add a line for hostile input.
3. **Tests first** when behaviour changes: write the failing tests, see them fail for the reason the check gives, then the code. Never weaken or delete an assertion to get green.
4. Run the repository check (`./scripts/check` or what `AGENTS.md` names) before you finish. Commit with Conventional Commit messages.
5. Tick a TODO line only after you saw its proof pass. Stay inside the scope; list any file touched outside it.
6. **Finish** with your final message in the template **Done** or **Stopped** of `/tmp/x/v2/proposals/v2/plugin/reference/messages.md`, ending with the `Report:` line. Nothing else goes to the tracker: the dispatcher posts your message, sets statuses and requests the review. Launched by hand (no dispatcher), push the branch `nf-<n>`, open a draft pull request with the TODO as its body, and post the same message as the only comment.

Stop with **Stopped** when the budget is spent or only the owner can answer (a choice that changes what a user sees, a contract, a dependency). Leaving the scope is not by itself a reason to stop: do the minimum and list it.

Statuses, times, tokens and costs are not yours: scripts record them.
