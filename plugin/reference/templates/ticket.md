<!-- Template of a ticket: an issue of kind Defect, Risk, Debt, Task, Request or Question, with a priority or none.
     Found while working another ticket: status Triage, "related to" it, no project; Details may wait until it is made ready.
     Todo, ready to be worked, only when its acceptance and the Budget and Scope of Details are written and it fits one pull request.
     Native: project (the delivery), Mode label (afk | hitl), review labels (review:fs ...), "blocked by" the tickets it waits for, due date (set when it goes Todo, dates-updates.md, Dates),
     Planned points of a work ticket (Task, Defect, Debt): the Estimate field, set by planning when it goes Todo, never by the coder, by analogy with an anchor of the `Calibration` document; the `Points` line of Details names the anchor. 21 means split (ticket.md, Planned points).
     "related to" the ticket or decision it comes from. A Question that stops a ticket "blocks" it.
     Only the owner edits this description while the ticket is worked (core.md, Owner-only moves). How to write and size it: reference/ticket.md, Writing it.
     The title states what will be true, in a short sentence. -->
## What

The scenario, the evidence, the request or the question: what is wrong or wanted, and why it serves the delivery. Enough for someone else to act without asking.

## Where

Files, modules, commands, links.

## Acceptance

- [ ] A check that is a command or an observation, runnable today, that passes or fails. One to six checks.

## Out of scope

What a reasonable agent might do for this ticket and must not (optional).

## Riskiest invariant

Only with a review label: the one property that must hold, in one sentence.

## Human decision

Only in `hitl` mode: the decision a person must take, and what the agent does before it.

## Details

- Budget: 60 min
- Scope: the configuration parser and its tests, in words.
- Areas: crates/parser, crates/cli
- Decisions: FOR-3
- Points: 3, like FOR-12
- From: FOR-9
