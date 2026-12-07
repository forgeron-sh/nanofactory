<!-- Template of a ticket: an issue of kind Defect, Risk, Debt, Task, Request or Question, with a priority or none.
     It is Todo, ready for a mission, only when its acceptance is written. Found during a mission: status Triage,
     "related to" that mission, no project. A Question that stops a mission "blocks" it. -->
```toml nanofactory
source = ""                 # where it came from: a mission (FOR-n), a review, the owner, an imported note
```

## What

The scenario, the evidence, the request or the question: what is wrong or wanted. Enough for someone else to act without asking.

## Where

Files, modules, commands, links.

## Acceptance

- [ ] A check that is a command or an observation, runnable today, that says the ticket is done.

## Out of scope

What a reasonable agent might do for this ticket and must not (optional).
