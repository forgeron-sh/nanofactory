# The dispatcher

`nf-dispatch` is a script with no model in it. It reads the state from Linear and git, decides with the rules below, launches agent jobs, and writes back. It replaces the orchestrator agent: in the spike, every one of the orchestrator's 8 cycles was mechanical, and the script delivered the same 4 of 4 tickets for 437k tokens instead of 1,076k.

## When it runs

`nf-dispatch tick` does one pass: ingest ended jobs, check and merge, launch ready jobs, land. `nf-dispatch run` loops until nothing runs and nothing changed. It is woken by a timer, by hand, or by a Linear webhook. One instance at a time (a lock, or an Actions `concurrency` group): the dispatcher is the single routine writer of Linear.

## The rules, in order

1. **Ready**: a ticket is ready when it is `Todo`, every *blocked by* is `Landing` or `Done`, and every gate of its delivery holds (`frame.md`, Gates).
2. **Order**: by the delivery's Linear priority, then by the `steer` score inside a priority (`indicators.md`, Steering). The score never overrides a priority.
3. **Capacity**: at most `--max` author jobs at once, and never two tickets with overlapping `Areas` at once. `nf-dispatch lint` flags an `Areas` that covers a whole top folder: it serialises everything.
4. **Author job**: a fresh clone on branch `nf-<n>`, the prompt = `nf-run` + the ticket + the Briefs of its references. The runner caps turns, budget in USD and wall time.
5. **Collect**: the job ended when its final message is parsed (`messages.md`). `Done`: run the repository check in a fresh clone, compare the changed files with `Areas` (more than 2 files outside: `Human`), push, open the pull request (Linear's integration links it and moves the status). `Stopped`: post the message, status `Human`. Unreadable output, a red check or a timeout: one relaunch, then `Human`.
6. **Review job**: for every `Task`, `Defect` and `Debt`, a fresh session with `nf-review`, the ticket, the author's message, the diff and the Briefs. `Spike` and pool issues are read by the owner.
7. **Rounds**: `Review: not valid` relaunches an author job with the review; the second review reads only the delta. After two rounds not valid: `Human`.
8. **Merge**: `Review: valid` and a green check: merge into `delivery/P-NF-n` (the integration moves the ticket to `Landing`). A ticket with no delivery opens its pull request on the default branch and waits for the owner's merge.
9. **Land**: when every ticket of a delivery is `Landing`, run the heavy check on the delivery branch updated from the default branch. Clean: open the landing pull request; the owner merges it; the dispatcher sets the tickets `Done`. A conflict or a red heavy check: one **lander** job (a fresh session that resolves and explains), then `Human`.
10. **Write**: the agent's message as a comment on its ticket; `Human` and its reason; the steer digest. Nothing else. Every write is a template; no write needs a model.

## The ledger

Each job appends one line to the ledger (a JSON line per job, kept outside git): ticket, role, round, start, end, `total_cost_usd` and tokens from the runner, the exit, and the parsed `Report:` line. `indicators` and `steer` read it with Linear and git. The agent reports nothing else.

## Judgement stays where it is

Choosing and writing tickets, framing, accepting, betting, cutting scope and merging a landing are not dispatch: they are the owner's or a planning session's. The dispatcher calls them out in the digest and waits.
