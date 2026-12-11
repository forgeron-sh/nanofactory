# Orchestrator-less factory (PROPOSAL, nothing adopted)

Status: proposal. Nothing here is wired into `plugin/`, nothing was written to the real Linear, nothing runs on `main`.
The spike data are in `bench/results/runs.csv`; the report is `orchestrator-less/rapport.md` in the project files.

## Idea in one paragraph

No session stays alive to supervise other sessions. **State lives in records** (tickets, delivery, pool documents; Linear in
production, files in the spike). **A deterministic script reads the state and acts**: launch what is ready, collect what ended,
merge what the rules allow, land. **Sessions keep their freedom**: an author works, a fresh reviewer reviews, the author fixes,
and none of them knows about the others; they only read and write their own records. Plan = tickets with `Blocked by`, grouped by a
delivery; the status of the delivery is computed, never written.

```text
 owner / authors ──write──▶  RECORDS (ticket, delivery, pool: Design, Research)  ◀──read── every session
                                   │  ▲ status, comments, digest (written by the script only)
                       timer, webhook, `run`
                                   ▼  │
                          nf-dispatch tick   (no LLM)
        ingest ended jobs ─▶ check/scope/merge ─▶ launch ready jobs ─▶ land when all tickets are Landing
                                   │
                  runner (claude -p --bare, capped) ── author ── reviewer ── (author again, max 2 rounds) ── lander (only on conflict)
```

## What the orchestrator did, duty by duty, and where each goes

Cost of the agent orchestrator, measured (O1, 4 tickets, Sonnet): 8 cycles, 472k tokens, 47 tool calls, about 59k tokens and
6 calls per cycle, 44 % of all tokens of the delivery. Every cycle of the 8 was mechanical (see the report).

| Duty (nf-orchestrate, landing.md) | Target | Why |
| --- | --- | --- |
| Dispatch: pick ready tickets, one agent each | script (`launch`) | pure function of `Blocked by` and status |
| Sequencing and dependencies | script | statuses `Landing` or `Done` of the blockers |
| Parallel safety (disjoint Areas, max N) | script, plus a lint on tickets | string match on `Areas`; coarse areas serialise (spike finding) |
| Branch lock | script creates the clone and branch; a lock is a status | no race: one dispatcher at a time (Actions `concurrency`) |
| Collect, check green, scope check | script | `./scripts/check` in a fresh clone, file list against `Areas` |
| Launch the review | script | rule: review every task, fresh session |
| Review rounds, retries | script | max 2 review rounds, 1 retry on red, conflict or garbled output, then a person |
| Merge into the delivery branch | script | merge rules of `landing.md` are boolean |
| Status and comments | script (templates) | zero tokens; agents write no tracker record |
| Telemetry | runner writes `.usage.json`, script appends `telemetry.jsonl` | outside the agent loop |
| Budgets, timeouts | runner caps (`--max-turns`, `--max-budget-usd`) plus script timeout | |
| Landing | script; a **lander agent only if** main conflicts or the heavy tier is red | judgement only on conflict |
| Digest to the owner | script, from `Human` and `Problem` tickets | |
| Escalation | script: `Stopped` message, review loop, files outside scope, timeout, merge conflict twice | |
| Choosing and writing the next tickets, the plan | people or planning sessions | judgement, not orchestration |
| Design validity, accepting a decision, merging a reviewed landing | owner (`accept`, `resume`) | owner-only moves stay |

## The records, as a relational model (Ely's request)

One pool of entities, referenced by id, never copied or fixed to one parent.

| Entity | Id | Kind | Owner of the status |
| --- | --- | --- | --- |
| Ticket (task) | `NF-n` | `task` (default) | script |
| Design | `DES-n` (Linear: document `Design: ...`, or an issue of kind `design` that carries it) | `design` | author drafts, **owner agrees** |
| Research | `RES-n` | `research` | author reports, owner agrees |
| Delivery | `P-...` | | derived from its tickets |
| Session / job | `<id>.<role>.<k>` | `author`, `reviewer`, `framer`, `lander` | runner |

Relations (a link table, here the header lines of the referencing record):

| Relation | From | To | Effect |
| --- | --- | --- | --- |
| `Blocked by` | any entity | any entity | gate: waits until the target is `Landing` or `Done`. A design blocks tickets until the owner agrees. |
| `Refs` | ticket, delivery | design, research | read, never gates; the session gets the document (whole if short, else Brief, Surface, Must, Must not); a draft is flagged `DRAFT, not agreed` |
| `Delivery` | ticket, design, research | delivery | membership |

`nf-dispatch refs DES-1` lists who points to it (reverse lookup). Soft rule (not a gate of the method): before a delivery, framing is
either a `DES` or `RES` ticket (it creates a step) or only a `Refs:` line to a document that already exists. The same entity can feed
several deliveries. An author or the dispatcher drafts it (`framer` job, unknowns written `[OPEN: ...]`), the owner runs
`nf-dispatch accept DES-1`.

## Sessions with freedom

- **Author**: the prompt is `prompts/coder.md` plus the ticket and what it references; it commits, never pushes; its final message
  (template `Done` or `Stopped`) is the only thing the script parses.
- **Review by another session**: the script launches a fresh reviewer when the author is `Done` and the check is green.
  A review launched *by the author itself* (a session that spawns a session) was not tested: a subagent here has no `Agent` tool,
  and a `claude -p` called from Bash was not tried because `claude -p` is not signed in in the spike container.
- **Back to the author**: a `not valid` review relaunches an author with the review text; two rounds then a person.
- **Landing**: the lander agent exists only for a conflict or a red heavy tier.

## Files

- `bin/nf-dispatch`: `init`, `tick`, `run` (loop), `status`, `accept`, `resume`, `refs`. Python 3 standard library.
- `prompts/`: `coder.md`, `reviewer.md`, `lander.md`, `design.md`, `research.md`, `messages.md` (the "after" templates of the spike).
- `runner/nf-run-claude.sh`: headless runner (`claude -p --bare`, capped), written from the official docs, not run.
- `workflows/nf-dispatch.yml`: GitHub Actions draft (timer, manual, `repository_dispatch` from a Linear webhook, one run at a time).
- `tests/test_dispatch.py`: 14 tests with stub agents, no LLM (`python3 -m unittest discover -s tests`).
- `bench/`: the harness of the spike (paths are those of the spike container), the 4-ticket delivery and its hidden tests, `results/runs.csv`.

## Not done

- No Linear backend: the script reads and writes files. A backend is about a read of issues with relations and statuses and a few writes;
  Linear has webhooks (HMAC signature, retries) and a native GitHub link by branch name, which would replace `Started` and `Merged`.
- The runner was not run with real `claude -p`; the spike launched sessions as subagents.
- Telemetry beyond `runs.csv` and the cost per job.
