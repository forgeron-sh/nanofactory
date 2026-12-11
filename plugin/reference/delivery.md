# Deliveries and initiatives

## Initiative, pitch and delivery

**Initiative > Pitch > Delivery > Ticket.** Pitches are optional.

How each level is named, written and sized is in `core.md`, Writing and sizing the work, and `delivery.md`; checklists D and E of `delivery.md` lint a delivery and an initiative. A delivery's name carries no version, and deliveries are ordered by their project priority, which the owner moves (NF-44).

**Initiative.** An outcome over a period, with a measure: its summary says the outcome, its target date is that of its last planned delivery (Dates below), its description says why now and what value of the measure means achieved; `Decided by` names the decision that plans it, if any. The current value of the measure is never written in the description: it is the `Current` line of its updates (`dates-updates.md`, Updates and statuses), whose health says whether the trend is on track.

**Pitch.** A Shape Up proposal, as a document of its initiative: problem, appetite, solution, rabbit holes, no-gos, the delta it would bring to `Product`. Its `State` (`idea`, `exploring`, `shaped`, `bet`, `dropped`) and `Appetite` are in its details. A bet creates the delivery's project, which links the pitch.

**Delivery.** The milestone: a project led by the team, its goal in one sentence as the project's summary, exit criteria as checkboxes in the description, the last of them its **Updates** line (below), a start date and a target date (Dates below), `Decided by` in its details when a decision plans it, and its pitch linked when it comes from one. It belongs to its initiative. Its tickets are the project's issues. Its life is told by its updates (`dates-updates.md`, Updates and statuses), written by planning. It holds **milestones**, its objectives (`delivery.md`, Milestones, productivity, the wrap-up and Health): each with an outcome, a done criterion and a target date, and at most 20 planned points once its tickets are known. A `Foundation` or `Feature` delivery also has **its branch** `delivery/P-FOR-3-<slug>`, with its draft pull request into the default branch, and **its landing ticket**, which puts it on the default branch (`landing.md`, Orchestration, delivery branches and landing).

**Milestone, delivery, release** (NF-111). A **milestone** is a step: done on the delivery's branch, it need not be able to land alone, and its target date is a commitment of progress. A **delivery** is the set of steps that together make sense and can land: it is the unit that reaches the default branch, and its target date is the day it is there, proved. A **release** groups what has landed, deliveries and standalone tickets: it is no record of its own, its notes list the pull requests merged into the default branch since the last release, each ending with the identifier of its delivery (`(P-FOR-3)`) or of its standalone ticket (`(FOR-12)`), and its version is chosen when it is made (NF-44).

Every delivery has a type, its `Delivery` project label:

- `Foundation`: the initialisation of a repository: rendered from its template, the check green, the team set up. One per team, the first delivery.
- `Feature`: changes the product. The default.
- `Study`: its output is knowledge, not product code: `Research` documents, proposed decisions, pitches. Its exit criteria are its questions, answered. Its issues are spikes, benches, questions and the decisions they lead to (`decide.md`, Research: studies, spikes and benches).

A team may have **several `Foundation` or `Feature` projects `In Progress`**, as many as the owner starts (NF-111, which replaced "exactly one"): each runs on its own branch, and their overlaps are resolved when each lands (`landing.md`, Orchestration, delivery branches and landing). Where this method says *the active delivery*, it means the delivery `In Progress` that the ticket belongs to. At most one `Study` may be `In Progress` beside them; a study changes no product code and has no branch.

The **Updates** line is the last exit criterion of every delivery: `- [ ] Updates: ...`. It names what the delivery will update in the records of the product, so that they do not drift from the work: the features of `Product` that it finishes or changes, and the proof page of each; the glossary terms it adds or changes; the sections of `Architecture` it changes; or `none`. `nf-plan` writes it when it shapes the delivery, from the pitch's `Product delta` and the deltas of the decisions the delivery applies, and corrects it while the delivery runs. It is checked when the delivery ends, and a delivery does not close with an update left undone (`proof.md`, The proof).

An aspect of the product (caching, releases, templates) is an **initiative**, an outcome with a measure. When the solution is not known, its first delivery is a `Study`; its `Feature` deliveries follow and cite, in their `Decided by` or their pitch, the decisions and `Research` documents the study produced. An initiative may hold several studies.

A project and an initiative always have both: a summary of one sentence, and a description from their template (`delivery.md`, `initiative.md`), even short. Neither is ever left empty: a person who opens one must learn what it is for without asking (`nf-audit` rule P5).

It belongs to the active delivery when its team has one and it serves it. When no delivery of its team fits, it is made ready and worked without a project, with everything else of a ready ticket: acceptance, details, due date, `Mode`, and the claim, comments and close of `nf-run`. It counts in no delivery. Such a **standalone ticket** branches from the default branch and its pull request targets it, so it passes the heavy tier; it needs no delivery landing, because it owes no proof, and `nf-land` lands it after its merge: its delta applied, **Landed**, `Done` (`landing.md`, Landing a ticket). A small fix in a quiet team then costs its own time, not an initiative and a delivery. A fix over 30 minutes, with a review trigger, or that adds a feature still needs a delivery.

A question that blocks a ticket *blocks* it. When a question closes, its answer goes where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket.

Its telemetry is the last lines of its **Done** comment (`telemetry.md`, Telemetry: the end of the Done comment).

## Milestones, productivity, the wrap-up and Health

**Milestones are the objectives.** A delivery holds Linear **project milestones**. Each has an **outcome** in one sentence, a **done criterion** that can be checked, and a **target date** (Linear's own field). The first two are the `- Outcome:` and `- Done when:` lines of its description. A milestone may start without tickets: tickets are created as the work goes, each **estimated when it is created, before work on it starts** (`ticket.md`, Planned points). A milestone is done when its done criterion holds and all its tickets are `Landing` or `Done`; it is never reported as partly done, only as planned points done out of the planned points known so far. A milestone holds **at most 20 planned points**: once its tickets are known and they exceed 20, `nf-plan` splits it into two milestones. The target date of a milestone is a commitment of the same kind as a delivery's (`dates-updates.md`, Dates).

**Order and dependencies.** Between projects, Linear's project dependencies. Between milestones, **milestone B waits for milestone A** when a ticket of B is *blocked by* a ticket of A (Linear relations); inside a project, milestones go in their order unless the relations say they are independent. This is the order of work; nothing else fixes it.

## The milestone

A milestone is a Linear project milestone. Its description holds two facts, one `- Label: value` line each (`records.md`, What the service keeps): `- Outcome:` what is true when it is done, in one sentence, and `- Done when:` the criterion, a check that can be run or observed today. Its target date is Linear's own field. A milestone may be created with no ticket; each ticket created in it is estimated when it is created, before work on it starts (ticket.md, Planned points). A milestone whose tickets total more than 20 planned points is split by `nf-plan` into two, each with its own outcome, done criterion and target date; a ticket moves from one milestone to the other with a **Progress** comment. A target date moves only in writing (dates-updates.md, Dates).

## The delivery

**One outcome a person can see.** A delivery ends when something observable is true: a feature works, a guide exists, a question is answered (Linear, Shape Up). Two outcomes, or work with different dependencies, make two deliveries: codebase DEC-0053 split an initiative that bundled two kinds of work for that reason.

**Its name states the outcome and carries no version** (NF-44): "Research has a structure", not "Nanofactory 0.8: research". The version is chosen when the delivery is released, from what was merged (Conventional Commits), and is written in its `Delivery summary` and its **Completed** update, never in its name. A ticket's title and an initiative's name carry none either.

**Its order is its priority.** Deliveries are ordered by their project priority in Linear (`Urgent`, `High`, `Medium`, `Low`). The owner moves it when the order changes; planning proposes the next delivery to start by priority, then by start date, and renames or renumbers nothing when the order moves (NF-44).

**Exit criteria.** Two to five, each an observation someone else can check (BMAD asks for observable completion checks; Linear for a project scoped to what can be shipped). An optional criterion says `(optional)`: it is the first scope cut. A `Study` has one criterion per question, each carried by a spike or a bench.

**Appetite.** How much time the outcome is worth, not an estimate of the work, counted in working days: one by default, three at most (NF-53). Shape Up fixes the time and varies the scope, but its weeks measure people: measured in Linear, the deliveries P-NF-6, P-NF-11 and P-NF-12 took 27, 14 and 22 minutes from start to completion, while their target dates were a week away. The target date is the latest due date of the delivery's tickets, within the appetite (dates-updates.md, Dates).

**Size.** Usually three to ten tickets. Past about twelve, cut the delivery into stages, each a delivery with its own outcome (Linear: break a long project into stages). This is a judgement from the owner's repositories, whose deliveries held 1 to 21 missions; the largest were the hardest to close.

**Scope varies within the appetite.** When the work grows, cut scope against the baseline, what exists today, not against an ideal (Shape Up chapter 14). Past its target date, a delivery is not extended silently: planning writes **At risk**, and the owner chooses to cut, to re-shape or to extend, in an update (Shape Up's circuit breaker).

**It lists no implementation steps.** Its tickets are found and written as the work goes (principle 7); only the next ones are ready.

## The initiative

**One aspect of the product, named by the outcome it aims at**: "Research is framed before it runs and feeds decisions", not a topic ("Caching") and not a version. Its measure says what is measured and the value that means achieved; the current value is the `Current` line of its updates, never its description.

**Period.** At most four weeks, ending on the target date of its last planned delivery (NF-53). This is a judgement: the sources give no figure for an outcome over several deliveries, and one to five deliveries of at most three working days fit in it.

**Size.** One to five deliveries, a judgement too. More means two outcomes, or a period too long to steer.

**It names no tickets.** Its deliveries are its projects; when the solution is not known, the first is a `Study` (delivery.md, Initiative, pitch and delivery).

## D. Before a delivery is `Planned`

- [ ] Its name states one outcome a person can see, in a short sentence, and carries no version number: the version is chosen at release (`delivery.md`, The delivery).
- [ ] Its summary says the goal in one sentence, and its description follows `templates/delivery.md`.
- [ ] It has two to five exit criteria, each an observation someone else can check; optional ones say `(optional)`. A `Study` has one per question.
- [ ] Its appetite is in working days, one by default, three at most; once its tickets are dated, its target date is the latest of their due dates.
- [ ] It holds one outcome: work with another outcome, or with different dependencies, is another delivery.
- [ ] It lists no implementation steps, and its likely size is three to ten tickets; past about twelve, it is cut into stages.
- [ ] It has its `Delivery` label, its initiative, and a priority that places it among the team's deliveries.
- [ ] Its last exit criterion is its **Updates** line, naming the features of `Product` and their proofs, the glossary terms and the sections of `Architecture` it will update, or `none` (delta.md, Product, architecture and the delta).
- [ ] Its risks and what is out of scope are written.
- [ ] It holds milestones, each checked by checklist F, and its project dependencies are set without a cycle.
- [ ] A `Feature` has its `Design:` line in its details: `milestone`, with a first milestone `Design` holding its decisions, a `concept` spike for any visible interface it adds or changes, and the spikes or benches of its open questions; or `none`, with the reason; or `settled by`, with the projects or decisions, every decision `Done` (design-gate.md, The design gate). A `Foundation` with a design question has the same.
- [ ] A `Foundation` or `Feature` delivery has its landing ticket (kind `Task`, label `delivery-landing`) in its last milestone, *blocked by* its other tickets (landing.md, The landing).

## E. Before an initiative is `Proposed`

- [ ] Its name states the outcome it aims at, not a topic and not a version (`delivery.md`, The initiative).
- [ ] Its description follows `templates/initiative.md`: the outcome, why now, and a measure with the value that means achieved.
- [ ] Its target date is that of its last planned delivery, at most four weeks away.
- [ ] It names no tickets, and is likely to hold one to five deliveries; when its solution is not known, its first delivery is a `Study`.

## F. Before a milestone is planned

A milestone is an objective (delivery.md, Milestones, productivity, the wrap-up and Health). It may have no ticket yet; its tickets are created as the work goes. Each line says the audit rule that finds the drift.

- [ ] Its description has an `- Outcome:` line: one sentence saying what will be true. Without it, audit Y1: `Y1 milestone: no Outcome line → write it in one sentence`.
- [ ] Its description has a `- Done when:` line: a criterion someone else can check. Without it, audit Y1: `Y1 milestone: no Done when line → write the criterion`.
- [ ] It has a target date, in the order of the project's milestones. Without it, audit Y1: `Y1 milestone: no target date → set it with nf-plan`.
- [ ] Its tickets are estimated: each work ticket is estimated when it is created, before work on it starts, by analogy (item of checklist A on planned points). Without it, audit Y3 (and T16): `Y3 milestone: work ticket Todo or later without an estimate → plan its points by analogy`.
- [ ] Its known tickets add up to 20 planned points at most; above that it is split in two, each with its own outcome, done criterion and target date. Without it, audit Y3: `Y3 milestone: more than 20 planned points → split it`.
- [ ] Where it waits on another milestone, a ticket of it is *blocked by* a ticket of the other; where its project waits on another project, a Linear project dependency says so, and no chain of dependencies returns to its start. Without it, audit Y4: `Y4 project dependencies: cycle → remove the dependency that closes it`.
- [ ] No ticket is required: a milestone without tickets is not a finding.
