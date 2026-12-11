# Deliveries and initiatives

## Initiative, pitch and delivery

The levels are **Initiative > Pitch > Delivery > Ticket**. Pitches are optional.

`core.md`, Writing and sizing the work, says how each level is named and written. Checklists D, E and F below lint a delivery, an initiative and a milestone.

**Initiative.** An outcome over a period, with a measure (The initiative, below).

- Its summary says the outcome.
- Its description says why now and what value of the measure means achieved.
- Its target date is that of its last planned delivery (`dates-updates.md`, Dates).
- `Decided by` in its details names the decision that plans it, if any.
- The current value of the measure is never in the description: it is the `Current` line of its updates (`dates-updates.md`, Updates and statuses), whose health says whether the trend is on track.

**Pitch.** A Shape Up proposal, as a document of its initiative.

- It holds the problem, the appetite, the solution, the rabbit holes, the no-gos, and the delta it would bring to `Product`.
- Its details hold its `State` (`idea`, `exploring`, `shaped`, `bet`, `dropped`) and its `Appetite`.
- A bet creates the delivery's project, which links the pitch.

**Delivery.** A project led by the team, in its initiative; its tickets are the project's issues.

- Its summary is its goal in one sentence.
- Its description holds its exit criteria as checkboxes, the last of them its **Updates** line (below).
- It has a start date and a target date (`dates-updates.md`, Dates).
- `Decided by` in its details names the decision that plans it, if any; it links its pitch when it comes from one.
- Planning tells its life in its updates (`dates-updates.md`, Updates and statuses).
- It holds milestones, its objectives (Milestones, productivity, the wrap-up and Health, below).
- A `Foundation` or `Feature` delivery also has its branch `delivery/P-FOR-3-<slug>`, with its draft pull request into the default branch, and its landing ticket, which puts it on the default branch (`landing.md`, Orchestration, delivery branches and landing).

**Milestone, delivery, release.**

| Level | What it is | Its target date |
| --- | --- | --- |
| milestone | a step, done on the delivery's branch; it need not be able to land alone | a commitment of progress |
| delivery | the steps that together make sense and can land; the unit that reaches the default branch | the day it is on the default branch, proved |
| release | what has landed, deliveries and standalone tickets; no record of its own | none: its version is chosen when it is made |

A release's notes list the pull requests merged into the default branch since the last release, each ending with the identifier of its delivery (`(P-FOR-3)`) or of its standalone ticket (`(FOR-12)`).

**Types.** Every delivery has a type, its `Delivery` project label.

| Type | What it is |
| --- | --- |
| `Foundation` | the initialisation of a repository: rendered from its template, the check green, the team set up; one per team, its first delivery |
| `Feature` | changes the product; the default |
| `Study` | its output is knowledge, not product code: `Research` documents, proposed decisions, pitches; its exit criteria are its questions; its issues are spikes, benches, questions and the decisions they lead to (`decide.md`, Research: studies, spikes and benches) |

**Deliveries in progress.** A team may have as many `Foundation` or `Feature` projects `In Progress` as the owner starts.

- Each runs on its own branch; their overlaps are resolved when each lands (`landing.md`, Orchestration, delivery branches and landing).
- *The active delivery* means the delivery `In Progress` that the ticket belongs to.
- At most one `Study` is `In Progress` beside them; a study changes no product code and has no branch.

**The Updates line.** The last exit criterion of every delivery is `- [ ] Updates: ...`.

- It names what the delivery will update in the records of the product: the features of `Product` it finishes or changes, with the proof page of each; the glossary terms it adds or changes; the sections of `Architecture` it changes; or `none`.
- `nf-plan` writes it when it shapes the delivery, from the pitch's `Product delta` and the deltas of the decisions the delivery applies, and corrects it while the delivery runs.
- It is checked when the delivery ends, and a delivery does not close with an update left undone (`proof.md`, The proof).

**An aspect of the product** (caching, releases, templates) is an initiative.

- When its solution is not known, its first delivery is a `Study`.
- Its `Feature` deliveries follow and cite, in their `Decided by` or their pitch, the decisions and `Research` documents the study produced.
- An initiative may hold several studies.

**Never empty.** A project and an initiative always have a summary of one sentence and a description from their template (`templates/delivery.md`, `templates/initiative.md`), even short (`nf-audit` rule P5). Why: a person who opens one must learn what it is for without asking.

**Which delivery a ticket belongs to.**

- A ticket belongs to the active delivery when its team has one and the ticket serves it.
- When no delivery of its team fits, the ticket is a **standalone ticket**: made ready and worked without a project, with everything else of a ready ticket (acceptance, details, due date, `Mode`, and the claim, comments and close of `nf-run`).
- A standalone ticket counts in no delivery. It branches from the default branch and its pull request targets it, so it passes the heavy tier.
- A standalone ticket owes no proof and needs no delivery landing: `nf-land` lands it after its merge (`landing.md`, Landing a ticket).
- A fix over 30 minutes, a fix with a review trigger, or a fix that adds a feature needs a delivery.

**Questions.** A question that blocks a ticket *blocks* it. When it closes, its answer goes where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket.

A ticket's telemetry is the last lines of its **Done** comment (`telemetry.md`, Telemetry: the end of the Done comment).

## Milestones, productivity, the wrap-up and Health

Milestones are the objectives of a delivery: Linear project milestones (The milestone, below).

- A milestone may start without tickets; tickets are created as the work goes.
- Each work ticket is estimated when it is created, before work on it starts (`ticket.md`, Planned points).
- A milestone is done when its done criterion holds and all its tickets are `Landing` or `Done`.
- A milestone is never reported as partly done, only as planned points done out of the planned points known so far.
- The target date of a milestone is a commitment, like a delivery's (`dates-updates.md`, Dates).

**Order and dependencies.** This is the order of work; nothing else fixes it.

- Between projects: Linear's project dependencies.
- Between milestones: milestone B waits for milestone A when a ticket of B is *blocked by* a ticket of A.
- Inside a project, milestones go in their order unless the relations say they are independent.

## The milestone

- Its description holds two lines (`records.md`, What the service keeps): `- Outcome:`, what is true when it is done, in one sentence; and `- Done when:`, a criterion that can be run or observed today.
- Its target date is Linear's own field. It moves only in writing (`dates-updates.md`, Dates).
- It holds at most 20 planned points once its tickets are known.
- When its tickets total more than 20 planned points, `nf-plan` splits it into two milestones, each with its own outcome, done criterion and target date.
- A ticket moves from one milestone to another with a **Progress** comment.

## The delivery

- **One outcome a person can see.** A delivery ends when something observable is true: a feature works, a guide exists, a question is answered. Two outcomes, or work with different dependencies, make two deliveries.
- **Its name states the outcome and carries no version**: "Research has a structure", not "Nanofactory 0.8: research". The version is chosen when the delivery is released, from what was merged (Conventional Commits), and is written in its `Delivery summary` and its **Completed** update. A ticket's title and an initiative's name carry no version either.
- **Its order is its priority.** Deliveries are ordered by their project priority (`Urgent`, `High`, `Medium`, `Low`), which the owner moves when the order changes. Planning proposes the next delivery to start by priority, then by start date. Nothing is renamed or renumbered when the order moves.
- **Exit criteria.** Two to five, each an observation someone else can check. An optional criterion says `(optional)`: it is the first scope cut. A `Study` has one criterion per question, each carried by a spike or a bench.
- **Appetite.** How much time the outcome is worth, not an estimate of the work: in working days, one by default, three at most. Its target date is the latest due date of its tickets, within the appetite (`dates-updates.md`, Dates).
- **Size.** Usually three to ten tickets. Past about twelve, cut it into stages, each a delivery with its own outcome.
- **Scope varies within the appetite.** When the work grows, cut scope against the baseline, what exists today, not against an ideal.
- **Past its target date**, a delivery is not extended silently: planning writes **At risk**, and the owner chooses to cut, to re-shape or to extend, in an update.
- **It lists no implementation steps.** Its tickets are found and written as the work goes (principle 7); only the next ones are ready.

## The initiative

- **One aspect of the product, named by the outcome it aims at**: "Research is framed before it runs and feeds decisions", not a topic ("Caching") and not a version.
- Its measure says what is measured and the value that means achieved.
- **Period.** At most four weeks, ending on the target date of its last planned delivery.
- **Size.** One to five deliveries. More means two outcomes, or a period too long to steer.
- **It names no tickets.** Its deliveries are its projects.

## D. Before a delivery is `Planned`

- [ ] Its name states one outcome a person can see, in a short sentence, and carries no version number (`delivery.md`, The delivery).
- [ ] Its summary says the goal in one sentence, and its description follows `templates/delivery.md`.
- [ ] It has two to five exit criteria, each an observation someone else can check; optional ones say `(optional)`. A `Study` has one per question.
- [ ] Its appetite is in working days, one by default, three at most; once its tickets are dated, its target date is the latest of their due dates.
- [ ] It holds one outcome: work with another outcome, or with different dependencies, is another delivery.
- [ ] It lists no implementation steps, and its likely size is three to ten tickets; past about twelve, it is cut into stages.
- [ ] It has its `Delivery` label, its initiative, and a priority that places it among the team's deliveries.
- [ ] Its last exit criterion is its **Updates** line, naming the features of `Product` and their proofs, the glossary terms and the sections of `Architecture` it will update, or `none` (delta.md, Product, architecture and the delta).
- [ ] Its risks and what is out of scope are written.
- [ ] It holds milestones, each checked by checklist F, and its project dependencies are set without a cycle.
- [ ] A `Feature` has its `Design:` line in its details, as `design-gate.md`, The Design line says. A `Foundation` with a design question has the same.
- [ ] A `Foundation` or `Feature` delivery has its landing ticket (kind `Task`, label `delivery-landing`) in its last milestone, *blocked by* its other tickets (landing.md, The landing).

## E. Before an initiative is `Proposed`

- [ ] Its name states the outcome it aims at, not a topic and not a version (`delivery.md`, The initiative).
- [ ] Its description follows `templates/initiative.md`: the outcome, why now, and a measure with the value that means achieved.
- [ ] Its target date is that of its last planned delivery, at most four weeks away.
- [ ] It names no tickets, and is likely to hold one to five deliveries; when its solution is not known, its first delivery is a `Study`.

## F. Before a milestone is planned

A milestone may have no ticket yet: a milestone without tickets is not a finding. Each line names the audit rule that finds the drift.

| Check | Audit finding when it fails |
| --- | --- |
| Its description has an `- Outcome:` line, one sentence saying what will be true. | `Y1 milestone: no Outcome line → write it in one sentence` |
| Its description has a `- Done when:` line, a criterion someone else can check. | `Y1 milestone: no Done when line → write the criterion` |
| It has a target date, in the order of the project's milestones. | `Y1 milestone: no target date → set it with nf-plan` |
| Each work ticket is estimated when it is created, before work on it starts, by analogy (checklist A, planned points). | `Y3 milestone: work ticket Todo or later without an estimate → plan its points by analogy` (and T16) |
| Its known tickets add up to 20 planned points at most; above that it is split in two, each with its own outcome, done criterion and target date. | `Y3 milestone: more than 20 planned points → split it` |
| Where it waits on another milestone, a ticket of it is *blocked by* a ticket of the other; where its project waits on another project, a Linear project dependency says so, and no chain of dependencies returns to its start. | `Y4 project dependencies: cycle → remove the dependency that closes it` |
