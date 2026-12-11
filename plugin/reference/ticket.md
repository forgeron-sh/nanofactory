# The ticket

## Ticket, points and sub-issues

**Ticket.** The unit of work: an issue of a ticket kind, with a priority (`High`, `Medium`, `Low`, or none). Its description says what is wrong or wanted, where, and its **acceptance**: checks that are commands or observations runnable today. In a `Feature` delivery, it is `Todo` only once the delivery's design gate holds (The design gate above). To be `Todo` it also needs its details: `Budget` (minutes of agent time, all sessions together), `Scope` (the part of the code it may change, in words), `Areas` (paths or modules that locate the scope: landmarks, not a closed list), `Decisions` (accepted decisions it applies), `From` (where it comes from, when it is not a relation); and, natively, its project, its `Mode` and review labels, *blocked by* (the tickets it waits for), and, for a work ticket, its planned points in the Estimate field, with the `Points` fact of its details naming the anchor (below). With a review label, the description names the riskiest invariant; in `hitl` mode, the decision a person must take. Nobody edits the description while the ticket is worked: it is the contract.

**Planned points** (NF-75 points 1 to 3, NF-81). Linear's Estimate field of a work ticket (`Task`, `Defect`, `Debt`) holds its planned points, on the team's scale 1, 2, 3, 5, 8, 13, 21. Planning sets them, never the agent that will code the ticket: `nf-next` when it makes the ticket ready, `nf-plan` or the orchestrator for a ticket written in `Backlog`. It estimates by analogy: it names in the ticket's details the anchor ticket the new one is like (`Points: 3, like NF-69`), taken from the anchors of the `Calibration` document of the `Planning` system project. A ticket planned at 21 is split before it is `Todo`: 21 means split, and nothing of 21 is worked. The estimate is frozen when the ticket is `Todo`; before it is `In Progress` it changes only through planning (`nf-plan`: re-estimate), with a comment giving the old value, the new one and why; once `In Progress`, never. Planned points set after a ticket is done (the backfill) carry a comment `Planned afterwards`, count in velocity and progress, and never in the estimation bias. The measured points of a ticket are computed from its sessions by the formula version of `Calibration`, never stated by an agent; the Estimate field is only the plan.

A **one-shot fix** is a ticket of kind `Defect` or `Debt` that fixes one problem, has a `Budget` of 30 minutes or less, carries no review label and adds no feature to `Product` (NF-57).

A ticket too large for one pull request is not `Todo`: planning splits it into smaller tickets, its sub-issues; the large one is never worked itself and is `Done` when all its sub-issues are.

## Review triggers

- `review:fs`: paths, archives, links, file deletion or overwriting;
- `review:secrets`: credentials, tokens, anything that could print or send them;
- `review:input`: parsing data that comes from outside;
- `review:concurrency`: locks, caches and their keys, processes, parallel runs;
- `review:contract`: a public API, a format or a schema that others rely on;
- `review:data`: anything that can lose or corrupt user data;
- `review:merge`: a landing that resolved a conflict in code, beyond lockfiles, generated files, a changelog or a version (`landing.md`, The landing). `nf-land` sets it when that happens; the reviewer checks that the merged result keeps the acceptance of both deliveries, under the same rules as every targeted review (`review.md`, NF-112).

## One concern: the split test

A ticket is one concern. The test: **if a reviewer could accept one part of the pull request and refuse another, they are two tickets** (superpowers). Two parts that only make sense together are one ticket, however many files they touch.

Signals that a ticket holds more than one concern. Any one of them is a reason to apply the split test again, not a verdict:

- its title holds "and", or a colon followed by a list;
- it would add two entries to a changelog;
- it applies two decisions, or two points of one decision that do not need each other;
- its areas have no link between them;
- it has more than six acceptance checks (BMAD asks for three to six completion checks);
- its pull request would change more than about 400 lines outside generated files and tests. This is a heuristic: Google's practice calls about 100 lines usually reasonable and 1000 usually too large, and SmartBear reports that review finds fewer defects beyond 200 to 400 lines (a vendor figure).

The planned points confirm the signal: a ticket that planning would put at 21 is too large, whatever its budget says (ticket.md, Planned points). The budget stays at most 120 minutes of agent time, and 60 is the default (METHOD principle 3). In the owner's repositories, coder time was mostly 15 to 90 minutes per mission, and the outliers (145 to 270 minutes) were bundles of several concerns (flow logs of codebase and minifactory).

**Example.** NF-39 (Nanofactory 0.8.0) passed its budget and still held three concerns: typed deliveries and studies, the spike and its verdicts, then setup and release, plus an observation of the service outside its decision. A reviewer could have accepted the spike and refused the two projects `In Progress`: three tickets, and a fourth, tiny one for the observation.

## Never below a reviewable unit

A ticket is never smaller than what a reviewer can judge alone. A type without its first use, a test without its code, a migration without what reads it, a step of the agent's plan: these are parts of a ticket, not tickets (BMAD: implementation steps never become tickets). Splitting below that multiplies records without a reviewer's gate between them.

## How to split

Use one of these patterns (Humanizing Work, Stackforge, Shape Up), and prefer the split that reveals work you can drop or that gives tickets of similar size:

- **a vertical slice of behaviour**: each ticket works end to end on a narrower case, not one layer of every case;
- **a point of a decision**: one ticket per point, or per group of points that need each other;
- **expand, migrate, contract** for a wide change: add the new form beside the old, move the users, remove the old;
- **workflow steps**: the first step that is useful alone, then the next;
- **the simple case before the complex one**, and variations of data or rules after it;
- **performance later**: make it right, then make it fast, in a second ticket;
- **a spike first** when the unknown is large: the ticket comes after its verdict (`nf-spike`).

The tickets of a split are linked by *blocked by* when the order matters; a ticket too large for one pull request becomes their parent and is never worked itself (ticket.md, Ticket, points and sub-issues).

## Review findings

A review's findings that become tickets (work.md, Findings) are never bundled into one "hardening" ticket. Write one ticket per finding, or one per invariant that several findings break. In minifactory, MIS-0005 took ten findings of one review in five milestones and cost about 270 minutes, seven sessions and four reviews before a person closed it (minifactory `work/flow-log.md`).

## Writing it

The sections are those of `templates/ticket.md`. What each must hold:

- **Title**: what will be true, in the present tense: "Configurations can include other files", not "Work on includes" or "Includes: parser, CLI and docs".
- **What**: the scenario, the evidence (a command and its output, a link, a measure), and why it serves the delivery. Enough for someone else to act without asking.
- **Where**: files, modules, commands, as landmarks.
- **Acceptance**: one to six checks, each a command or an observation that passes or fails, runnable today in this repository (Anthropic: "something it can run that comes back pass or fail").
- **Out of scope**: what a reasonable agent might do here and must not.
- **Details**: `Budget`, `Scope` in words, `Areas`, `Decisions`, `Points`, `From`. `Points` names the anchor the planned points are like (`Points: 3, like NF-69`), taken from the `Calibration` document; the Estimate field holds the value. Planning sets both, never the coder. A ticket that would be 21 is split, with the patterns above, and the split tickets are estimated one by one.

The defects that blocked work most often in the owner's repositories were defects of the contract, not of the code (the Nanofactory team's document "Research: How Codebase, Minifactory and Stackforge were built", codebase `work/archive/flow-log.md`). Check that the ticket has none of them:

- a check that names a command, an option or a file that does not exist;
- a check that can only pass after the merge (a release, a tag, a deploy);
- an area that misses a file the work must change (the lockfile, golden files, a schema, the documentation it makes false);
- a contract that disagrees with itself, or with an accepted decision;
- an assumption about the platform that is not written (paths, shells, line endings).

## A. Before a ticket is `Todo`

Most blocked work in the repositories this method comes from was blocked by a defect of the contract, not of the code. Check each line; fix the ticket before it is worked.

- [ ] Its title states what will be true, in a short sentence, with no "and" and no colon followed by a list (`core.md`, Principles for every level).
- [ ] It says what is wrong or wanted so that someone else could tell whether it is done, and how it serves the delivery when it has one.
- [ ] It is one concern: no reviewer could accept one part of its pull request and refuse another (the split test, `ticket.md`, Writing it), and it is not smaller than what a reviewer can judge alone.
- [ ] It holds no open question: each one is a `Question` ticket that *blocks* it, or a decision.
- [ ] It says what and why, not a step-by-step plan.
- [ ] It is in a delivery of the team `In Progress` (a `Foundation` or `Feature` project, with its branch) and in the milestone it serves; or it is a one-shot fix (ticket.md, Ticket, points and sub-issues) that no delivery of its team fits, and has no project.
- [ ] Its acceptance has one to six checks, each passing or failing, and every check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] It fits in one pull request that a person reads in a few minutes; otherwise it is split into sub-issues, and those are the tickets made ready.
- [ ] `Budget` is set, in minutes (60 by default), and fits the work; more than two hours means two tickets.
- [ ] Its due date is set: the day it is made ready plus one working day per open ticket it is *blocked by*, in chain, or the day the owner is asked to act by (dates-updates.md, Dates).
- [ ] Its planned points are set, for a work ticket (`Task`, `Defect`, `Debt`): the Estimate field holds a value of 1, 2, 3, 5, 8 or 13, set by planning by analogy and never by the coder, the `Points` line of its details names the anchor it is like (`Points: 3, like NF-69`), and it is not 21: planned points of 21 mean split (ticket.md, Planned points).
- [ ] `Scope` says, in words, the part of the code the ticket may change; `Areas` locate it, including the lockfile, golden files, schemas and documentation the change makes false.
- [ ] Out of scope is written when a reasonable agent might do more than asked.
- [ ] Every issue in `Decisions` is a `Done` decision. None is `In Review`, `Canceled` or `Duplicate`.
- [ ] In a `Feature` delivery, its design gate holds: every issue of its `Design` milestone is closed with an answer, or its `Design:` line says `none` or `settled by` (design-gate.md, The design gate). Without it, audit G1.
- [ ] The tickets it is *blocked by* are closed (`Landing` or `Done`), or will be before it starts.
- [ ] Its review labels name the triggers that apply (`ticket.md`, Review triggers), or there are none; with one, the riskiest invariant is written in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] The `## Details` list is the last section and gives at least `Budget` (in minutes) and `Scope`, and `Points` for a work ticket.
