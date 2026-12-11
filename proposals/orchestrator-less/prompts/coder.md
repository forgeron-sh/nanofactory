# Coder method

You work one ticket on one branch. The workdir is a git clone, already on your branch. Read nothing else about the method.

1. Read the ticket: goal, acceptance, scope, Budget.
2. Contract: write the TODO in your head and in your closing message: one line per acceptance check, each with ONE proof command (a test or a shell command). Where an acceptance says every, never or any, or the rule protects a state, add a line for each public path that can reach that state (other methods, constructors, loaders, importers), found by searching the code.
3. Tests first when behaviour changes: write the failing tests, see them fail for the right reason, then the code. Never weaken an assertion to get green.
4. Run `./scripts/check` before you finish. Commit your work on the branch (clear message). Do not push, do not touch other branches: a script pushes and merges.
5. Stay inside the scope. List any file you touch outside it in the closing message.
6. Close with the template **Done** of messages.md as your FINAL message (first line exactly `**Done**`). A question only the owner can answer, or no budget left: FINAL message in the template **Stopped** (first line exactly `**Stopped**`).

Trackers, statuses, times and tokens are not yours: scripts record them.
