# The model

Nanofactory V2 in one page: what exists, how it relates, who moves what. Every other file of the reference details one part of it.

## Principles

1. **Simple first.** A rule stays only if a trial showed it changes a result, or it removes an ambiguity the code and the ticket cannot remove. Everything else is tracking, and tracking is done by scripts.
2. **Quality, cost, speed, in that order.** A change to the method is measured on Factory Bench before it is adopted (`indicators.md`, Evaluation).
3. **Linear is the record; scripts are its only routine writer.** An agent writes one message per session (`messages.md`). Statuses, links, digests and numbers come from the dispatcher, the scripts and Linear's GitHub integration.
4. **No orchestrator.** A deterministic dispatcher moves the work (`dispatch.md`). Sessions keep their freedom inside a ticket. Judgement is called at named points only: framing, review, a landing conflict, a steering decision, the owner's moves.
5. **A pool, not a tree.** Research, design and spec are entities of the team, referenced by any number of deliveries and tickets, owned by none.
6. **Proportional.** Every signal takes the smallest route that can carry it (`intake.md`): a tiny defect goes straight to a ticket, a review and a merge.
7. **Every task is reviewed** by a fresh session, and a finding blocks only with a proof that fails.
8. **The owner decides.** Agents propose; the owner accepts a document, bets on a delivery, merges a landing.
9. **Git holds only code.** Every record of the work is a Linear issue or document. **Linear's numbers only**: nothing is numbered by us.

## Entities

| Entity | In Linear | Holds | Status owned by |
| --- | --- | --- | --- |
| Initiative | initiative | outcome, measure, why now, out of scope, the **pitches** (one row each), unknowns (`templates/initiative.md`) | owner |
| Delivery | project, one per bet pitch | a **Brief** of 15 lines from its pitch, three **gate lines**, appetite, budget, target date (`templates/delivery.md`) | derived from its tickets; the bet is the owner's |
| Ticket | issue of kind `Task`, `Defect`, `Debt` or `Spike` | goal, acceptance, scope, out of scope, budget, `Refs:` (`templates/ticket.md`) | dispatcher and the GitHub integration |
| Decision | issue of kind `Decision` | the choice, its options, the recommendation | owner (accepts, rejects) |
| Research, Design, Spec | issue of kind `Research`, `Design` or `Spec`, **in no project**, carrying one document of the same title (`templates/research.md`, `design.md`, `spec.md`) | the content is the document; the issue gives it a number, relations and a status | author drafts (`In Progress`), owner agrees (`Done`) |
| Intake item | issue in `Triage` (`templates/intake.md`) | the signal, its source, its proposed route | the sorter, then the owner for heavy routes |

A Spec has a `Contract` section (data shapes, API and tool schemas, file formats). A delivery heavy in data may split it into its own `Spec` issue titled `Contract: ...`.

## Relations

| Relation | Written as | Effect |
| --- | --- | --- |
| reference | `Refs: NF-12, NF-15` in `## Details` of a ticket or a delivery, plus a Linear *related* link | the session receives each referenced document's Brief, and the part its scope touches; never blocks; a pool issue not yet `Done` is passed as `DRAFT` |
| gate | a gate line of a delivery: `Research: NF-12`, `Design: none, <why>`, `Spec: settled by NF-9` | breakdown waits until every gate holds: its issue is `Done`, or the owner accepted the `none` |
| order | Linear *blocked by* | the dispatcher starts a ticket only when its blockers are `Landing` or `Done` |
| membership | the ticket's project | the delivery a ticket lands with; pool issues have none |

A pool entity serves several deliveries: reference it, never copy it. `nf-brief refs NF-15` lists who points to it.

## Statuses of a ticket

`Triage` (found, not sorted) → `Backlog` (sorted, not ready) → `Todo` (ready: written to the template, gates held) → `In Progress` (a session works it; set by the GitHub integration when the branch is pushed) → `In Review` (pull request open, review running) → `Landing` (merged into the delivery branch; set by the integration's rule on target `delivery/*`) → `Done` (landed in the default branch). Off the line: `Human` (waits on a person: a question, a third review round, a red check twice), `Canceled`.

Nine statuses. An agent never sets one.

## Owner-only moves

Accept a pool issue (`Done`) or a `none` gate line; accept or reject a decision; set an initiative `Active`; bet on a delivery (`Backlog` to `Planned`) and start it (`In Progress`); accept an intake item routed to a delivery or an initiative; merge a landing into the default branch; change a priority, an appetite, a budget or a target date.

## Fields

What Linear has a field for goes in that field (priority, estimate, target date, relations). The rest goes in the last section of a description, `## Details`, one labelled fact per line: `Budget`, `Scope`, `Areas`, `Refs`, `Appetite`, `Budget USD`, the gate lines, `Origin`.

## Writing the work

A ticket is one concern: one branch, one pull request a person reads in minutes, a budget of an hour or two of agent time. Its acceptance is runnable or observable. It names what the agent cannot see (the other public paths, the riskiest invariant, a trust boundary) when the writer knows it. It never explains how to code.
