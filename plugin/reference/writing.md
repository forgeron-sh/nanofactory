# Writing and sizing the work

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

How each level of work is written and how big it is (decision NF-41 of the Nanofactory team). `METHOD.md` says what the entities are; this file says how to write them well. Read it before writing a ticket (`nf-next`), a decision (`nf-decide`), a spike (`nf-spike`), a delivery or an initiative (`nf-plan`). Decisions NF-41 and NF-44 settle it. The checklists of `checklist.md` hold its rules as lines to tick.

The rules come from the owner's own repositories and from public methods, named in [Sources](#sources). Where a number is a heuristic or a judgement, the text says so. A number here is a signal to look again, never a limit an audit enforces.

## 1. Principles for every level

1. **Altitude.** A piece of work sits at the lowest level that holds it (BMAD), and a level never carries the content of the level below. An initiative names no tickets. A delivery lists no implementation steps. A ticket writes no step-by-step plan, only its outcome and its checks.
2. **One outcome, checkable by someone else.** Every unit says what will be true when it is done, so that a person who did not write it can tell (Linear, INVEST, Anthropic). If you cannot write that sentence, the unit is not ready.
3. **What and why, not how.** Name the outcome, the evidence, the boundaries and what is out. Say how only where the tests and the existing code do not determine it (spec-kit, Shape Up, superpowers). Over-specified contracts that spell out types and states the agent would have found leave no room for a better design and go stale first.
4. **No open question in a ready unit.** A question found while writing becomes a `Question` ticket that *blocks* the unit, or a decision. The unit waits; it never carries "to be decided" inside its contract (spec-kit).
5. **Titles state the outcome**, in a short sentence (Linear). The title is what a person reads in a list, a board and a notification.
6. **Fixed time, variable scope.** A ticket has a budget, a spike a timebox, a delivery an appetite. Past it, stop and re-shape: hand over, cut, or ask the owner. Never extend silently (Shape Up).
7. **Walk the territory before drawing the map.** Only the next tickets are made ready. The rest are found while working and written when they are known (Shape Up, Linear).

| Level | Holds | Its title says | Never holds |
| --- | --- | --- | --- |
| Initiative | an outcome over a period, its measure, its deliveries | the outcome it aims at | tickets, implementation |
| Delivery | one outcome a person can see, its exit criteria, its tickets | its result | implementation steps |
| Ticket | one concern, its acceptance, its budget and scope | what will be true | a step-by-step plan, a second concern |
| Decision | one choice, its options and consequences | what is decided | the work that applies it |
| Spike | one question, its criteria, its verdict | its question | product code to merge |

## 2. The ticket

### One concern: the split test

A ticket is one concern. The test: **if a reviewer could accept one part of the pull request and refuse another, they are two tickets** (superpowers). Two parts that only make sense together are one ticket, however many files they touch.

Signals that a ticket holds more than one concern. Any one of them is a reason to apply the split test again, not a verdict:

- its title holds "and", or a colon followed by a list;
- it would add two entries to a changelog;
- it applies two decisions, or two points of one decision that do not need each other;
- its areas have no link between them;
- it has more than six acceptance checks (BMAD asks for three to six completion checks);
- its pull request would change more than about 400 lines outside generated files and tests. This is a heuristic: Google's practice calls about 100 lines usually reasonable and 1000 usually too large, and SmartBear reports that review finds fewer defects beyond 200 to 400 lines (a vendor figure).

The planned points confirm the signal: a ticket that planning would put at 21 is too large, whatever its budget says (METHOD section 3, Planned points). The budget stays at most 120 minutes of agent time, and 60 is the default (METHOD principle 3). In the owner's repositories, coder time was mostly 15 to 90 minutes per mission, and the outliers (145 to 270 minutes) were bundles of several concerns (flow logs of codebase and minifactory).

**Example.** NF-39 (Nanofactory 0.8.0) passed its budget and still held three concerns: typed deliveries and studies, the spike and its verdicts, then setup and release, plus an observation of the service outside its decision. A reviewer could have accepted the spike and refused the two projects `In Progress`: three tickets, and a fourth, tiny one for the observation.

### Never below a reviewable unit

A ticket is never smaller than what a reviewer can judge alone. A type without its first use, a test without its code, a migration without what reads it, a step of the agent's plan: these are parts of a ticket, not tickets (BMAD: implementation steps never become tickets). Splitting below that multiplies records without a reviewer's gate between them.

### How to split

Use one of these patterns (Humanizing Work, Stackforge, Shape Up), and prefer the split that reveals work you can drop or that gives tickets of similar size:

- **a vertical slice of behaviour**: each ticket works end to end on a narrower case, not one layer of every case;
- **a point of a decision**: one ticket per point, or per group of points that need each other;
- **expand, migrate, contract** for a wide change: add the new form beside the old, move the users, remove the old;
- **workflow steps**: the first step that is useful alone, then the next;
- **the simple case before the complex one**, and variations of data or rules after it;
- **performance later**: make it right, then make it fast, in a second ticket;
- **a spike first** when the unknown is large: the ticket comes after its verdict (`nf-spike`).

The tickets of a split are linked by *blocked by* when the order matters; a ticket too large for one pull request becomes their parent and is never worked itself (METHOD section 3).

### Review findings

A review's findings that become tickets (METHOD section 3, Findings) are never bundled into one "hardening" ticket. Write one ticket per finding, or one per invariant that several findings break. In minifactory, MIS-0005 took ten findings of one review in five milestones and cost about 270 minutes, seven sessions and four reviews before a person closed it (minifactory `work/flow-log.md`).

### Writing it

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

## 3. The decision

A decision settles one choice. Its title says what is decided, as a sentence that stays true once accepted ("Every delivery has a type"), not the question ("Should deliveries have a type?"). Its points are numbered so that the tickets that apply it can name them, and a point that needs no other is a ticket of its own (section 2, How to split). It never holds the work that applies it: that work is written in tickets of a delivery, which name the decision in `Decisions`.

## 4. The spike

A spike answers one question (METHOD section 5). Its title is that question, ending with a question mark: "Can a snapshot of the target rebuild a worktree in under five seconds?", not "Target snapshot" or "Spike: caching". A second question is a second spike. Its timebox is its `Budget`, and its criteria are fixed before it runs (checklist C): a criterion that proves wrong is a finding, never a silent edit.

## 5. The delivery

**One outcome a person can see.** A delivery ends when something observable is true: a feature works, a guide exists, a question is answered (Linear, Shape Up). Two outcomes, or work with different dependencies, make two deliveries: codebase DEC-0053 split an initiative that bundled two kinds of work for that reason.

**Its name states the outcome and carries no version** (NF-44): "Research has a structure", not "Nanofactory 0.8: research". The version is chosen when the delivery is released, from what was merged (Conventional Commits), and is written in its `Delivery summary` and its **Completed** update, never in its name. A ticket's title and an initiative's name carry none either.

**Its order is its priority.** Deliveries are ordered by their project priority in Linear (`Urgent`, `High`, `Medium`, `Low`). The owner moves it when the order changes; planning proposes the next delivery to start by priority, then by start date, and renames or renumbers nothing when the order moves (NF-44).

**Exit criteria.** Two to five, each an observation someone else can check (BMAD asks for observable completion checks; Linear for a project scoped to what can be shipped). An optional criterion says `(optional)`: it is the first scope cut. A `Study` has one criterion per question, each carried by a spike or a bench.

**Appetite.** How much time the outcome is worth, not an estimate of the work, counted in working days: one by default, three at most (NF-53). Shape Up fixes the time and varies the scope, but its weeks measure people: measured in Linear, the deliveries P-NF-6, P-NF-11 and P-NF-12 took 27, 14 and 22 minutes from start to completion, while their target dates were a week away. The target date is the latest due date of the delivery's tickets, within the appetite (METHOD section 3, Dates).

**Size.** Usually three to ten tickets. Past about twelve, cut the delivery into stages, each a delivery with its own outcome (Linear: break a long project into stages). This is a judgement from the owner's repositories, whose deliveries held 1 to 21 missions; the largest were the hardest to close.

**Scope varies within the appetite.** When the work grows, cut scope against the baseline, what exists today, not against an ideal (Shape Up chapter 14). Past its target date, a delivery is not extended silently: planning writes **At risk**, and the owner chooses to cut, to re-shape or to extend, in an update (Shape Up's circuit breaker).

**It lists no implementation steps.** Its tickets are found and written as the work goes (principle 7); only the next ones are ready.

## 6. The initiative

**One aspect of the product, named by the outcome it aims at**: "Research is framed before it runs and feeds decisions", not a topic ("Caching") and not a version. Its measure says what is measured and the value that means achieved; the current value is the `Current` line of its updates, never its description.

**Period.** At most four weeks, ending on the target date of its last planned delivery (NF-53). This is a judgement: the sources give no figure for an outcome over several deliveries, and one to five deliveries of at most three working days fit in it.

**Size.** One to five deliveries, a judgement too. More means two outcomes, or a period too long to steer.

**It names no tickets.** Its deliveries are its projects; when the solution is not known, the first is a `Study` (METHOD section 3).

## Sources

Read on 2026-12-10.

- The owner's repositories: the Nanofactory team's document "Research: How Codebase, Minifactory and Stackforge were built"; codebase `work/archive/flow-log.md`, `work/archive/prompts/contract.md` and `work/decisions/DEC-0053`; minifactory `work/flow-log.md` and `work/missions/MIS-0005-store-hardening/mission.md`; stackforge `docs/reframing.md` section 5.2.
- Linear Method, write issues not user stories and scope projects: <https://linear.app/method/write-issues-not-user-stories>, <https://linear.app/method/scope-projects>.
- Shape Up, Ryan Singer: <https://basecamp.com/shapeup>, chapters 3, 6, 8, 12 and 14.
- INVEST in good stories and SMART tasks, Bill Wake (2003): <https://xp123.com/invest-in-good-stories-and-smart-tasks/>.
- The Humanizing Work guide to splitting user stories: <https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/>.
- obra/superpowers, skill writing-plans: <https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md>.
- GitHub spec-kit, spec-driven development: <https://github.com/github/spec-kit/blob/main/spec-driven.md>.
- BMAD Method, epics and stories and the ticket tree: <https://docs.bmad-method.org/plan/plan-an-epics-stories/>, <https://docs.bmad-method.org/reference/ticket-tree/>.
- Claude Code best practices, Anthropic: <https://code.claude.com/docs/en/best-practices>.
- Google engineering practices, small CLs: <https://google.github.io/eng-practices/review/developer/small-cls.html>.
- SmartBear, best practices for peer code review (a vendor page): <https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/>.
