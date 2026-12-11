# The ticket

How a ticket is written, sized and made ready. Working it is in `work.md`.

## Ticket, points and sub-issues

- A ticket is the unit of work: an issue of a ticket kind, with a priority (`High`, `Medium`, `Low`, or none).
- Its description says what is wrong or wanted, where, and its **acceptance**: checks that are commands or observations runnable today.
- With a review label, the description names the riskiest invariant; in `hitl` mode, the decision a person must take.
- The description is the ticket's contract: who may edit it while the ticket is worked is in `core.md`, Owner-only moves.
- To be `Todo`, a ticket needs its details and its native fields:

| Detail or field | Holds |
| --- | --- |
| `Budget` | minutes of agent time, all sessions together |
| `Scope` | the part of the code it may change, in words |
| `Areas` | paths or modules that locate the scope: landmarks, not a closed list |
| `Decisions` | the accepted decisions it applies |
| `From` | where it comes from, when no relation says it |
| `Points` | on a work ticket, the anchor its planned points are like (Planned points) |
| native fields | its project, its `Mode` and review labels, *blocked by* (the tickets it waits for), and, on a work ticket, its planned points in the Estimate field |

- In a `Feature` delivery, a ticket is `Todo` only once the delivery's design gate holds (`design-gate.md`, The design gate).
- A ticket too large for one pull request is not `Todo`: planning splits it into smaller tickets, its sub-issues. The large one is never worked itself, and is `Done` when all its sub-issues are.
- A **one-shot fix** is a ticket of kind `Defect` or `Debt` that fixes one problem, has a `Budget` of 30 minutes or less, carries no review label and adds no feature to `Product`.

### Planned points

- The Estimate field of a work ticket (`Task`, `Defect`, `Debt`) holds its planned points, on the team's scale 1, 2, 3, 5, 8, 13, 21.
- Planning sets them, never the agent that will code the ticket: `nf-next` when it makes the ticket ready, `nf-plan` or the orchestrator for a ticket written in `Backlog`.
- Planning estimates by analogy: the ticket's `Points` detail names the anchor ticket it is like (`Points: 3, like NF-69`), taken from the anchors of the `Calibration` document of the `Planning` system project.
- 21 means split: a ticket planned at 21 is split before it is `Todo`, and nothing of 21 is worked. The split tickets are estimated one by one.
- The estimate is frozen when the ticket is `Todo`. Before `In Progress`, only planning changes it (`nf-plan`: re-estimate), with a comment giving the old value, the new one and why; once `In Progress`, never.
- Planned points set after a ticket is done (the backfill) carry a comment `Planned afterwards`; they count in velocity and progress, never in the estimation bias.
- The measured points of a ticket are computed from its sessions by the formula version of `Calibration`, never stated by an agent (`telemetry.md`, The points comment); the Estimate field is only the plan.

## Review triggers

| Label | When |
| --- | --- |
| `review:fs` | paths, archives, links, file deletion or overwriting |
| `review:secrets` | credentials, tokens, anything that could print or send them |
| `review:input` | parsing data that comes from outside |
| `review:concurrency` | locks, caches and their keys, processes, parallel runs |
| `review:contract` | a public API, a format or a schema that others rely on |
| `review:data` | anything that can lose or corrupt user data |
| `review:merge` | a landing that resolved a conflict in code, beyond lockfiles, generated files, a changelog or a version; `nf-land` sets it (`landing.md`, The landing), and the reviewer checks that the merged result keeps the acceptance of both deliveries, under every rule of `reviewer.md` |

## One concern: the split test

- A ticket is one concern. The test: if a reviewer could accept one part of the pull request and refuse another, they are two tickets.
- Two parts that only make sense together are one ticket, however many files they touch.
- Any of these signals is a reason to apply the split test again, not a verdict: its title holds "and", or a colon followed by a list; it would add two entries to a changelog; it applies two decisions, or two points of one decision that do not need each other; its areas have no link between them; it has more than six acceptance checks; its pull request would change more than about 400 lines outside generated files and tests (a heuristic).
- Planned points of 21 confirm the signal, whatever the budget says.
- The budget stays at most 120 minutes of agent time, and 60 is the default. Why: in the owner's repositories, the tickets far over 90 minutes were bundles of several concerns.

## Never below a reviewable unit

- A ticket is never smaller than what a reviewer can judge alone.
- A type without its first use, a test without its code, a migration without what reads it, a step of the agent's plan: these are parts of a ticket, not tickets.

## How to split

Use one of these patterns, and prefer the split that reveals work you can drop or gives tickets of similar size:

- **a vertical slice of behaviour**: each ticket works end to end on a narrower case, not one layer of every case;
- **a point of a decision**: one ticket per point, or per group of points that need each other;
- **expand, migrate, contract** for a wide change: add the new form beside the old, move the users, remove the old;
- **workflow steps**: the first step that is useful alone, then the next;
- **the simple case before the complex one**, and variations of data or rules after it;
- **performance later**: make it right, then make it fast, in a second ticket;
- **a spike first** when the unknown is large: the ticket comes after its verdict (`nf-spike`).

The tickets of a split are linked by *blocked by* when the order matters; the ticket too large for one pull request becomes their parent.

## Writing it

The sections are those of `templates/ticket.md`:

| Section | Holds |
| --- | --- |
| **Title** | what will be true, in the present tense: "Configurations can include other files", not "Work on includes" or "Includes: parser, CLI and docs" |
| **What** | the scenario, the evidence (a command and its output, a link, a measure), and why it serves the delivery: enough for someone else to act without asking |
| **Where** | files, modules, commands, as landmarks |
| **Acceptance** | one to six checks, each a command or an observation that passes or fails, runnable today in this repository |
| **Out of scope** | what a reasonable agent might do here and must not |
| **Details** | `Budget`, `Scope` in words, `Areas`, `Decisions`, `Points`, `From` |

Check that the contract has none of these defects, which blocked work more often than defects of the code:

- a check that names a command, an option or a file that does not exist;
- a check that can only pass after the merge (a release, a tag, a deploy);
- an area that misses a file the work must change (the lockfile, golden files, a schema, the documentation it makes false);
- a contract that disagrees with itself, or with an accepted decision;
- an assumption about the platform that is not written (paths, shells, line endings).

## A. Before a ticket is `Todo`

Check each line; fix the ticket before it is worked.

- [ ] Its title states what will be true, in a short sentence, with no "and" and no colon followed by a list (`core.md`, Principles for every level).
- [ ] It says what is wrong or wanted so that someone else could tell whether it is done, and how it serves the delivery when it has one.
- [ ] It is one concern (One concern: the split test), and it is not smaller than what a reviewer can judge alone.
- [ ] It holds no open question: each one is a `Question` ticket that *blocks* it, or a decision.
- [ ] It says what and why, not a step-by-step plan.
- [ ] It is in a delivery of the team `In Progress` (a `Foundation` or `Feature` project, with its branch) and in the milestone it serves; or it is a one-shot fix that no delivery of its team fits, and has no project.
- [ ] Its acceptance has one to six checks, each passing or failing, and every check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] It fits in one pull request that a person reads in a few minutes; otherwise it is split into sub-issues, and those are the tickets made ready.
- [ ] `Budget` is set, in minutes (60 by default), and fits the work; more than two hours means two tickets.
- [ ] Its due date is set: the day it is made ready plus one working day per open ticket it is *blocked by*, in chain, or the day the owner is asked to act by (`dates-updates.md`, Dates).
- [ ] On a work ticket (`Task`, `Defect`, `Debt`), its planned points are set as Planned points says: an Estimate of 1, 2, 3, 5, 8 or 13 set by planning by analogy, never by the coder, and a `Points` line naming the anchor (`Points: 3, like NF-69`); never 21.
- [ ] `Scope` says, in words, the part of the code the ticket may change; `Areas` locate it, including the lockfile, golden files, schemas and documentation the change makes false.
- [ ] Out of scope is written when a reasonable agent might do more than asked.
- [ ] Every issue in `Decisions` is a `Done` decision; none is `In Review`, `Canceled` or `Duplicate`.
- [ ] In a `Feature` delivery, its design gate holds: every issue of its `Design` milestone is closed with an answer, or its `Design:` line says `none` or `settled by` (`design-gate.md`, The design gate). Without it, audit G1.
- [ ] The tickets it is *blocked by* are closed (`Landing` or `Done`), or will be before it starts.
- [ ] Its review labels name the triggers that apply (Review triggers), or there are none; with one, the riskiest invariant is written in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] The `## Details` list is the last section and gives at least `Budget` (in minutes) and `Scope`, and `Points` for a work ticket.
