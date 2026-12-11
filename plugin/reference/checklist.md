# Checklists

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

## A. Before a ticket is `Todo`

Most blocked work in the repositories this method comes from was blocked by a defect of the contract, not of the code. Check each line; fix the ticket before it is worked.

- [ ] Its title states what will be true, in a short sentence, with no "and" and no colon followed by a list (`writing.md` section 1).
- [ ] It says what is wrong or wanted so that someone else could tell whether it is done, and how it serves the delivery when it has one.
- [ ] It is one concern: no reviewer could accept one part of its pull request and refuse another (the split test, `writing.md` section 2), and it is not smaller than what a reviewer can judge alone.
- [ ] It holds no open question: each one is a `Question` ticket that *blocks* it, or a decision.
- [ ] It says what and why, not a step-by-step plan.
- [ ] It is in a delivery of the team `In Progress` (a `Foundation` or `Feature` project, with its branch) and in the milestone it serves; or it is a one-shot fix (METHOD section 3) that no delivery of its team fits, and has no project.
- [ ] Its acceptance has one to six checks, each passing or failing, and every check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] It fits in one pull request that a person reads in a few minutes; otherwise it is split into sub-issues, and those are the tickets made ready.
- [ ] `Budget` is set, in minutes (60 by default), and fits the work; more than two hours means two tickets.
- [ ] Its due date is set: the day it is made ready plus one working day per open ticket it is *blocked by*, in chain, or the day the owner is asked to act by (METHOD section 3, Dates).
- [ ] Its planned points are set, for a work ticket (`Task`, `Defect`, `Debt`): the Estimate field holds a value of 1, 2, 3, 5, 8 or 13, set by planning by analogy and never by the coder, the `Points` line of its details names the anchor it is like (`Points: 3, like NF-69`), and it is not 21: planned points of 21 mean split (METHOD section 3, Planned points).
- [ ] `Scope` says, in words, the part of the code the ticket may change; `Areas` locate it, including the lockfile, golden files, schemas and documentation the change makes false.
- [ ] Out of scope is written when a reasonable agent might do more than asked.
- [ ] Every issue in `Decisions` is a `Done` decision. None is `In Review`, `Canceled` or `Duplicate`.
- [ ] In a `Feature` delivery, its design gate holds: every issue of its `Design` milestone is closed with an answer, or its `Design:` line says `none` or `settled by` (METHOD section 3, The design gate). Without it, audit G1.
- [ ] The tickets it is *blocked by* are closed (`Landing` or `Done`), or will be before it starts.
- [ ] Its review labels name the triggers that apply (`METHOD.md` section 7), or there are none; with one, the riskiest invariant is written in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] The `## Details` list is the last section and gives at least `Budget` (in minutes) and `Scope`, and `Points` for a work ticket.

## B. Before a ticket is closed (`Landing`)

- [ ] Every acceptance check holds, and the **Done** comment says how each passed.
- [ ] Tests came before the code where there is behaviour, in a commit of their own that builds alone, and each new test was seen failing for the reason its check gives; a test changed after its commit is named in the **Done** comment.
- [ ] Each acceptance check names, on its ✓ line, the test or command that proves it, read again: it would fail if the check were false. A check that says every, each, any or never is tested on each member it ranges over that the ticket puts in scope, not on one.
- [ ] A test that guards a fix was run on the code before the fix and fails there; the **Done** comment says so. No assertion was weakened, loosened or removed to get green; a test fixed because it was wrong is named, with why.
- [ ] The repository's check, the one its `AGENTS.md` names, passes locally.
- [ ] No secret, no real personal data, in code, fixtures, logs, comments or documents.
- [ ] Every change outside the scope is named with why in the **Done** comment.
- [ ] Documentation that the change makes false is updated in the same pull request.
- [ ] The pull request adds no record of the work to git: no report, study, analysis, decision, plan, product or architecture description, and no copy or index of a Linear document (METHOD principle 10).
- [ ] Defects in this ticket's own work are fixed in it; only findings outside it, or left non-blocking by the review, are tickets in `Triage`, *related to* this one (METHOD section 3, Findings).
- [ ] The targeted review, if any, is `valid`, or a human accepted the remaining findings.
- [ ] Every deliverable is a document in the drive it belongs to, with its title prefix, and is cited in the **Done** comment; a file that is not text stays on its spike or bench branch, or where it was made, and is linked by commit.
- [ ] The comments follow `templates/comments.md`: **Started** (and a **Resumed** per later session), the **Progress** that matter, and **Done** with its checks and its telemetry.
- [ ] The work wrote no record of planning: no project, initiative or pitch, and edited no project or team document it did not create. `Product` and `Architecture` not at all: the ticket's delta is named, never applied at close.
- [ ] If the work finished or changed a feature, a term, the status line or a component, the **Done** has its `Updates` line (and `Proof owed` for a feature); the entries are owed, applied after the merge by `nf-land` (by the delivery's landing for a ticket of a delivery, on the ticket itself for a standalone ticket); otherwise there is no `Updates` line (METHOD section 3, The delta).
- [ ] `nf-audit` on this ticket prints nothing.
- [ ] The pull request's title is in Conventional Commits and ends with the ticket's identifier in parentheses (`feat: configurations can include files (FOR-12)`); its body says what was verified and what was not.

## C. Before a spike is `Todo`

- [ ] It asks one question, in one sentence, and says the hypothesis it tests.
- [ ] Its baseline is named: the status quo or an alternative, so that "change nothing" can be the answer.
- [ ] Every criterion is a gate that passes or fails, or a measure with a metric and a threshold, and says how it is measured.
- [ ] The protocol says what is built, on which data, how many runs, on which machine.
- [ ] `Type` is `feasibility`, `measure` or `concept`, and `Budget` is set in minutes.
- [ ] It belongs to a delivery of the team, usually a `Study`, and is *related to* what it feeds.
- [ ] In `hitl` mode, the owner approved the criteria in a comment.
- [ ] No other spike, bench or `Research:` document already answers the question.

## D. Before a delivery is `Planned`

- [ ] Its name states one outcome a person can see, in a short sentence, and carries no version number: the version is chosen at release (`writing.md` section 5).
- [ ] Its summary says the goal in one sentence, and its description follows `templates/delivery.md`.
- [ ] It has two to five exit criteria, each an observation someone else can check; optional ones say `(optional)`. A `Study` has one per question.
- [ ] Its appetite is in working days, one by default, three at most; once its tickets are dated, its target date is the latest of their due dates.
- [ ] It holds one outcome: work with another outcome, or with different dependencies, is another delivery.
- [ ] It lists no implementation steps, and its likely size is three to ten tickets; past about twelve, it is cut into stages.
- [ ] It has its `Delivery` label, its initiative, and a priority that places it among the team's deliveries.
- [ ] Its last exit criterion is its **Updates** line, naming the features of `Product` and their proofs, the glossary terms and the sections of `Architecture` it will update, or `none` (METHOD section 3).
- [ ] Its risks and what is out of scope are written.
- [ ] It holds milestones, each checked by checklist F, and its project dependencies are set without a cycle.
- [ ] A `Feature` has its `Design:` line in its details: `milestone`, with a first milestone `Design` holding its decisions, a `concept` spike for any visible interface it adds or changes, and the spikes or benches of its open questions; or `none`, with the reason; or `settled by`, with the projects or decisions, every decision `Done` (METHOD section 3, The design gate). A `Foundation` with a design question has the same.
- [ ] A `Foundation` or `Feature` delivery has its landing ticket (kind `Task`, label `delivery-landing`) in its last milestone, *blocked by* its other tickets (METHOD section 10, The landing).

## E. Before an initiative is `Proposed`

- [ ] Its name states the outcome it aims at, not a topic and not a version (`writing.md` section 6).
- [ ] Its description follows `templates/initiative.md`: the outcome, why now, and a measure with the value that means achieved.
- [ ] Its target date is that of its last planned delivery, at most four weeks away.
- [ ] It names no tickets, and is likely to hold one to five deliveries; when its solution is not known, its first delivery is a `Study`.

## F. Before a milestone is planned

A milestone is an objective (METHOD section 4). It may have no ticket yet; its tickets are created as the work goes. Each line says the audit rule that finds the drift.

- [ ] Its description has an `- Outcome:` line: one sentence saying what will be true. Without it, audit Y1: `Y1 milestone: no Outcome line → write it in one sentence`.
- [ ] Its description has a `- Done when:` line: a criterion someone else can check. Without it, audit Y1: `Y1 milestone: no Done when line → write the criterion`.
- [ ] It has a target date, in the order of the project's milestones. Without it, audit Y1: `Y1 milestone: no target date → set it with nf-plan`.
- [ ] Its tickets are estimated: each work ticket is estimated when it is created, before work on it starts, by analogy (item of checklist A on planned points). Without it, audit Y3 (and T16): `Y3 milestone: work ticket Todo or later without an estimate → plan its points by analogy`.
- [ ] Its known tickets add up to 20 planned points at most; above that it is split in two, each with its own outcome, done criterion and target date. Without it, audit Y3: `Y3 milestone: more than 20 planned points → split it`.
- [ ] Where it waits on another milestone, a ticket of it is *blocked by* a ticket of the other; where its project waits on another project, a Linear project dependency says so, and no chain of dependencies returns to its start. Without it, audit Y4: `Y4 project dependencies: cycle → remove the dependency that closes it`.
- [ ] No ticket is required: a milestone without tickets is not a finding.
