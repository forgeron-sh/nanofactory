<!-- Template of a ticket: an issue of kind Defect, Risk, Debt, Task, Request or Question, with a priority or none.
     Found while working another ticket: status Triage, "related to" it, no project, the fields block may stay empty.
     Todo, ready to be worked, only when its acceptance, budget and scope are written and it fits one pull request.
     Native: project (the delivery), Mode label (afk | hitl), review labels (review:fs ...), "blocked by" the tickets it waits for.
     A Question that stops a ticket "blocks" it. Nobody edits this description while the ticket is worked. -->
```toml nanofactory
source = ""                 # where it came from: a ticket (FOR-n), a review, the owner, an import
budget = 60                 # minutes of agent time, all sessions together; past it, stop: Problem
scope = "The part of the code this ticket may change, in words."
areas = []                  # landmarks that locate the scope: paths or modules, not a closed list
decided = []                # accepted decisions it applies, e.g. ["FOR-3"]
```

## What

The scenario, the evidence, the request or the question: what is wrong or wanted, and why it serves the delivery. Enough for someone else to act without asking.

## Where

Files, modules, commands, links.

## Acceptance

- [ ] A check that is a command or an observation, runnable today, that says the ticket is done.

## Out of scope

What a reasonable agent might do for this ticket and must not (optional).

## Riskiest invariant

Only with a review label: the one property that must hold, in one sentence.

## Human decision

Only in `hitl` mode: the decision a person must take, and what the agent does before it.
