# Nanofactory: the method

Nanofactory is a work method for a repository built by an owner and agents. The work lives in **Linear**; the code lives in git. There is no CLI and no server: the agent reads and writes Linear through its connector, and follows a written protocol so that Linear is always true.

The method aims for short rounds with agents working in parallel: small tickets, each one branch and one pull request, closed as soon as its acceptance holds. It keeps rigour where it pays: written decisions, tickets with runnable acceptance, measured choices (the bench), an independent review of risky tickets only, and a record that is never behind the work.

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`. A repository keeps none of these files, only a section of its `AGENTS.md` (section 2); the method changes in `forgeronsh/nanofactory`, and a repository gets it by updating the plugin.

## 1. Principles

1. **Linear is the record.** What is not in Linear did not happen. Every event of a ticket is written there before the agent goes on (`protocol.md`).
2. **The ticket is the unit of work.** A ticket says what to do, where, how to check it, and within what budget and scope. One ticket, one branch, one pull request, one agent at a time; it may take several sessions, and any session can resume it from its last comment. A second agent appears only for a targeted review (section 7). An orchestrator may run several tickets at once (section 10).
3. **Small and fast.** A ticket fits in one pull request that a person reads in a few minutes, and in a budget of an hour or two of agent time. A larger piece of work is split into several tickets, linked by *blocked by* when the order matters.
4. **One gate: the repository's check, in CI**, plus the checklist at the end of a ticket (`checklist.md`) and `nf-audit`, which compares Linear with git.
5. **Decisions are the authority.** An accepted decision wins over any other document. A proposed one is not settled. Only the owner accepts, rejects or supersedes a decision.
6. **The right ticket before the ticket done right.** Every ticket that is worked belongs to the active delivery; every delivery serves an initiative or a need the owner chose.
7. **A ticket writes only its own records**: its issue, its documents, its comments, the tickets it creates, and the code. Projects, initiatives, pitches, product and architecture are written by planning. Two tickets in parallel therefore never write the same record.
8. **Nothing accumulates unread.** Non-blocking findings become tickets in `Triage`, sorted at least when a delivery ends.
9. **Linear's numbers only.** Every issue is named by its Linear identifier (`FOR-12`), every delivery by its project (`P-FOR-3`). No numbering of our own: no prefix, no counter.

## 2. Where things are

A repository holds its code and, of the method, one section at the end of its `AGENTS.md`, written by `nf-setup`:

```markdown
## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`).

- Linear: workspace `forgeronsh`, team `FOR`.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`. Without the plugin, read `plugin/reference/METHOD.md` of `forgeronsh/nanofactory` before any work.
```

The repository's check is the one its `AGENTS.md` names before a push. A ticket's branch is `nf/<ID>-<slug>` and a bench's `bench/<ID>-<slug>`, `<ID>` being the issue's identifier (`nf/FOR-12-login-form`). A repository that needs something else says so in a document of its team titled `Configuration`, in plain text, one fact per line; skills read it when it exists. Nothing else of the method is in the repository: no `.nanofactory/`, no copy of the skills, no script.

Everything else is in Linear, in the repository's **team** (one team per repository):

| Entity | In Linear | Identifier |
| --- | --- | --- |
| Initiative | initiative | its name |
| Pitch | document of the initiative, titled `Pitch: ...` | its title |
| Delivery, the milestone | project, led by the team | `P-FOR-n` |
| Ticket | issue of kind `Defect`, `Risk`, `Debt`, `Task`, `Request` or `Question` | `FOR-n` |
| Review | document of the ticket, titled `Review` | — |
| Decision | issue of kind `Decision` | `FOR-n` |
| Bench | issue of kind `Bench`, with documents `Frame` and `Rounds` | `FOR-n` |
| Research | document of the team, titled `Research: ...` | its title |
| Product, architecture | documents of the team, titled `Product` and `Architecture` | — |
| Plan | the project `In Progress` and the views of section 11 | — |

### Drives

The documents attached to a level are that level's **drive**: where its deliverables and notes live. Linear attaches a document to a team, an initiative, a project or an issue; documents are Markdown. A file that is not text (an image, an archive, a PDF) stays in git or where it was made, and the document links to it (to a commit, not to a branch).

| Drive | What goes there | Who writes |
| --- | --- | --- |
| **Team**: the repository as a whole | `Product`, `Architecture`, `Research: ...`, lasting guides | planning; a ticket only through the delta of an accepted decision |
| **Initiative** | pitches, studies, measures | planning |
| **Project**: the delivery | the delivery's deliverables (specs, release notes, guides), and the `Delivery summary` written when it ends | planning; a ticket may **add** a deliverable, never edit a document it did not create |
| **Ticket** | `Review`, a deliverable proper to that ticket (an analysis, a diagnosis, a comparison), working notes | the agent that works the ticket; the reviewer for `Review` |

A document's title starts with what it is: `Deliverable: ...`, `Spec: ...`, `Note: ...`, `Research: ...`, `Pitch: ...`; `Product`, `Architecture`, `Review`, `Frame`, `Rounds` and `Delivery summary` are fixed titles. A deliverable is cited in the **Done** comment of the ticket that produced it. When a delivery ends, planning moves the deliverables of its tickets that outlive the delivery to the project's or the team's drive; working notes stay with their ticket.

The templates of `templates/` are the bodies to write in those descriptions, documents and comments; the HTML comment that opens each one is guidance, not to be copied. `nf-setup` prepares a team; `nf-audit` checks it.

## 3. The entities

### Labels

Workspace labels, created by `nf-setup` (with the views of section 11 and the workspace templates generated from `templates/`):

- **`Kind`**, an exclusive group: `Decision`, `Bench`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`. Every issue has exactly one.
- **`Mode`**, an exclusive group: `afk` (the agent finishes alone), `hitl` (a person must take a named decision). Tickets only; none means `afk`.
- **Review triggers**, plain labels: `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data` (section 7). Tickets only.

### Fields

What Linear has a field for goes in that field: a project's goal is its summary, its appetite its target date; an initiative's outcome is its summary, its period its target date; links between issues are relations. What Linear has no field for is written for a person, as the last section of the description, `## Details`, one labelled fact per line:

```markdown
## Details

- Budget: 60 min
- Scope: the configuration parser and its tests.
- Areas: crates/parser, crates/cli
- Decisions: FOR-3
```

A fact that does not apply is left out. The labels are those of the templates; `nf-audit` reads a fact by its label, so keep the label and the shape of the value (`60 min`, identifiers separated by commas).

### Statuses

Issue statuses of a team: the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate`, and four that `nf-setup` adds once: `Triage` (the team's triage setting), and `In Review`, `Human`, `Problem` (type `started`).

| Entity | Status in Linear |
| --- | --- |
| Ticket | `Triage` found, not sorted · `Backlog` sorted, not ready or not planned · `Todo` ready: acceptance, budget and scope written · `In Progress` a session is working on it · `In Review` under targeted review · `Human` waiting for a person · `Problem` stopped (budget, review loop, session ended without closing) · `Done` · `Canceled` won't do · `Duplicate` |
| Question | as a ticket; `Done` when answered or assumed (the **Answered** comment says which and where it binds) |
| Decision | `In Review` proposed · `Done` accepted · `Canceled` rejected · `Duplicate` superseded, with *duplicate of* its successor |
| Bench | `Backlog` asked · `In Progress` researching or trying · `Human` workshop with the owner · `In Review` recommended · `Done` decided · `Canceled` dropped |
| Delivery (project) | `Backlog` draft · `Planned` (also a delivery paused: the reason in its summary; there is no `Paused`) · `In Progress` active · `Completed` done · `Canceled` abandoned |
| Initiative | `Proposed` draft · `Planned` · `Active` · `Completed` achieved · `Canceled` dropped |

**Owner-only moves**: a decision out of `In Review`; a project to `In Progress`; an initiative to `Active`; a pitch to `bet`. An agent never makes them.

### The chain

**Initiative > Pitch > Delivery > Ticket.** Pitches are optional.

**Initiative.** An outcome over a period, with a measure: its summary says the outcome, its target date ends the period, its description says why now and what value of the measure means achieved; `Decided by` names the decision that plans it, if any. The current value of the measure is never written in the description: it is the `Current` line of its updates (section 4), whose health says whether the trend is on track.

**Pitch.** A Shape Up proposal, as a document of its initiative: problem, appetite, solution, rabbit holes, no-gos, the delta it would bring to `Product`. Its `State` (`idea`, `exploring`, `shaped`, `bet`, `dropped`) and `Appetite` are in its details. A bet creates the delivery's project, which links the pitch.

**Delivery.** The milestone: a project led by the team, its goal in one sentence as the project's summary, exit criteria as checkboxes in the description, an appetite as the target date, `Decided by` in its details when a decision plans it, and its pitch linked when it comes from one. It belongs to its initiative. Its tickets are the project's issues. Exactly one project per team is `In Progress`: the active delivery. Its life is told by its updates (section 4), written by planning.

A project and an initiative always have both: a summary of one sentence, and a description from their template (`delivery.md`, `initiative.md`), even short. Neither is ever left empty: a person who opens one must learn what it is for without asking (`nf-audit` rule P5).

**Ticket.** The unit of work: an issue of a ticket kind, with a priority (`High`, `Medium`, `Low`, or none). Its description says what is wrong or wanted, where, and its **acceptance**: checks that are commands or observations runnable today. To be `Todo` it also needs its details: `Budget` (minutes of agent time, all sessions together), `Scope` (the part of the code it may change, in words), `Areas` (paths or modules that locate the scope: landmarks, not a closed list), `Decisions` (accepted decisions it applies), `From` (where it comes from, when it is not a relation); and, natively, its project, its `Mode` and review labels, and *blocked by* (the tickets it waits for). With a review label, the description names the riskiest invariant; in `hitl` mode, the decision a person must take. Nobody edits the description while the ticket is worked: it is the contract.

A ticket too large for one pull request is not `Todo`: planning splits it into smaller tickets, its sub-issues; the large one is never worked itself and is `Done` when all its sub-issues are. A ticket found while working another is created in `Triage`, *related to* it. A question that blocks a ticket *blocks* it. When a question closes, its answer goes where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket.

A ticket may take several sessions: each one starts with **Started** or **Resumed** and ends with **Done**, **Handed over** or **Blocked**, so that the next one starts from the last comment. Its telemetry is the last lines of its **Done** comment (section 8).

**Decision.** An issue of kind `Decision`: what is decided, why, what was set aside, consequences, and a `## Delta` of the `Product` and `Architecture` documents. Details: `Kind` (`product`, `architecture`, `process`), `Gain`, `Risk`, `Size` (`XS` to `XL`, with what it means here), `Review if`, `From` (a pitch, a bench, a question, a ticket, or the owner). Planning applies the delta once the owner accepts it. An accepted decision is never edited: a later one supersedes it (*duplicate of*) or amends it (*related to*, and an **Amended** comment on the older one).

**Bench.** A measured choice between options (section 5).

**Research.** A document of the team titled `Research: ...`: what was learnt, with sources and dates. Details: `Kind` (`benchmark`, `survey`, `study`, `watch`), `Checked` (the date the sources were last checked), `Feeds`. Stale when `Checked` is too old for what it feeds.

**Product and architecture.** Two documents of the team: what the product is (identity, glossary, features) and how it is built (components, conventions, pitfalls, libraries and tools). They change only through an accepted decision's delta, or a question's answer.

## 4. The cycle

1. **Plan** (`nf-plan`): keep the plan true. One project `In Progress` per team. Shape a pitch when a delivery needs one. Sort `Triage`. When a delivery ends, read the **Done** comments of its tickets.
2. **Make the next tickets ready** (`nf-next`): in the active delivery, the tickets that come next get their acceptance, budget, scope and labels, are split if they are too large, and are linted with checklist A; then `Todo`.
3. **Claim** (`nf-run`): push the ticket's branch, then `In Progress`, assignee, comment **Started**. The branch is the lock (section 10). A later session resumes it with **Resumed**.
4. **Work** (`nf-run`): tests first where there is behaviour, then the acceptance, check by check. A result worth recording is a **Progress** comment. Past the `budget`, stop: **Handed over**, `Problem`.
5. **Review, only if a trigger applies** (`nf-review`): `In Review`, one pass by a fresh session, at most one round of fixes; the reviewer also checks the diff against the scope.
6. **Close** (`nf-run`): checklist B, the pull request, comment **Done**, status `Done`. `nf-audit` on the ticket prints nothing. The merge follows section 10 and is recorded by **Merged**.

A ticket whose scope is only Linear records (views, labels, templates, descriptions: no file of the repository) has no branch and no pull request: its **Started** says `Branch: none, Linear only`, its **Done** says `Pull request: none, Linear only`, and the audit asks neither of it.

A choice between real options goes through `nf-decide`. If it needs measuring, `nf-bench` first.

### Updates and statuses

A project and an initiative tell their life in Linear's updates (the activity of the project or initiative), not in their description. An update is written by planning when something happened that a person following the work would want to know, and only then: no update without news, and never one per ticket. Each has a health (`On track`, `At risk`, `Off track`) and the human shape of `templates/updates.md`: the event alone in bold, then plain sentences, then labelled facts.

| Event | Project update | Initiative update | Status set in the same step |
| --- | --- | --- | --- |
| A delivery is created or planned | **Planned** | **Planned**, naming the new delivery | project `Backlog` or `Planned` |
| The owner starts a delivery | **Started** | **Started** if it is its first delivery, with `Current` | project `In Progress` (owner); initiative `Active` (owner) |
| A run of tickets closed, or a week passed while tickets closed | **Progress** | none | the tickets' own |
| The health changes (budget overrun, exit criterion in doubt, blocked on the owner) | **At risk** or **Off track** | **At risk** if the outcome is in doubt | none |
| A delivery is paused | **Paused**, with the reason | none | project `Planned` |
| A delivery ends | **Completed**, with its outcome and the `Delivery summary` | **Delivery completed**, with `Current` if the measure moved, and what comes next | project `Completed`; its tickets all closed |
| A delivery is abandoned | **Canceled**, with the reason | **Delivery canceled** | project `Canceled` |
| The measure moves without a delivery ending | none | **Progress**, with `Current` | none |
| The initiative is achieved or dropped | none | **Completed** or **Canceled**, with the last `Current` | initiative `Completed` or `Canceled`, its projects closed |

A status that no longer says the truth is a drift, whatever caused it: after each event above, planning reads back the statuses of the ticket's project and of its initiative, and sets them or asks the owner for the moves that are theirs.

## 5. The bench

A bench answers "which option?" with measures, not opinions. It is an issue of kind `Bench` with two documents:

- `Frame`: kind (`tech`, `product`, `process`), who asked and for what, the problem, the constraints taken from decisions and `Architecture`, the criteria weighted `must`, `high` or `low`, the options and their results;
- `Rounds`: one entry per workshop round with the owner (who, what, what it changes), appended, never rewritten.

The measuring script and one throwaway folder per option live on the branch `bench/<ID>-slug`, linked from the issue.

The steps: **frame**; **research** (candidates that break a constraint are dropped; what is learnt becomes `Research` documents); **options** side by side; **try** the same small task with each option, measured by the same script; **workshop** with the owner (`Human`); **recommend** one option with its confidence and evidence (`In Review`); **decide**: a decision with `from` naming the bench, whose gain, risk and size come from the measures. The bench is `Done` when the owner accepts it.

## 6. When to stop and ask

The agent stops, writes a **Blocked** comment (and a `Question` ticket that *blocks* the ticket when the question outlives the session), and sets the ticket `Human`, when:

1. the work would change an accepted decision, or build on a proposed one;
2. the work would change a public API, a contract's meaning, a data schema or a dependency rule;
3. the acceptance is ambiguous, or two real options exist (that is a decision);
4. the ticket does not serve the active delivery;
5. a targeted review still blocks after one round of fixes;
6. the change needs a security trade-off, or accepts a risk;
7. in `hitl` mode, the work reaches the decision the ticket names.

It also stops, with `Problem`, when the `budget` is exceeded (section 4), and stops altogether when Linear cannot be written (`protocol.md` section 5).

Going outside the `scope` is not a reason to stop. If the work needs it, do it, and name it with its reason in the **Done** comment. Whoever checks the ticket before the merge compares the diff with the scope (section 10).

## 7. The targeted review

A second, fresh session reviews the ticket only when it carries a review label:

- `review:fs`: paths, archives, links, file deletion or overwriting;
- `review:secrets`: credentials, tokens, anything that could print or send them;
- `review:input`: parsing data that comes from outside;
- `review:concurrency`: locks, caches and their keys, processes, parallel runs;
- `review:contract`: a public API, a format or a schema that others rely on;
- `review:data`: anything that can lose or corrupt user data.

The procedure is in `review.md`: one pass aimed at the riskiest invariant the ticket names; a finding blocks only with a test that fails on the reviewed commit; one round of fixes; then a human decides. Without a trigger there is no review: CI, the checklist and the audit are enough.

## 8. Telemetry: the end of the Done comment

The **Done** comment of a ticket ends with labelled facts that a program can read (`templates/comments.md`), so that an orchestrator decides without reading prose and planning can count:

```
Not verified: Windows paths. New tickets: FOR-31.
Time: 42 of 60 min. Cause: none.
```

The last line is always there; the others only when they have something to say (a missing one means none).

- `Not verified`: what was not checked.
- `Outside the scope`: the changed files outside the areas, with why, and tests changed after their commit.
- `New tickets`: identifiers of the tickets created while working it.
- `Deliverables`: documents produced, each `title (drive)`.
- `Time`: agent time, all sessions together, against the budget, and the number of sessions when there was more than one. Over the budget, the ticket did not close in this comment: it was handed over first.
- `Cause`: what cost time: `contract`, `infra`, `scope`, `review-loop`, `none`.

With a review, the comment also names the verdict (`Review: valid (fs)`). When a delivery ends, `nf-plan` reads these lines for every ticket of the delivery. If a cause repeats, it proposes a decision to change the method.

## 9. The checks

- There is no script. `nf-setup` writes and checks the section of `AGENTS.md` and the team; `nf-audit` reports a missing section or a copy of the method left by an earlier version (rule A2).
- **`nf-audit`** compares Linear with git and GitHub: every rule of `protocol.md` section 7. It cannot run in CI (it needs the agent's connector); it runs at each orchestrator cycle, at the end of each ticket and of each delivery.

## 10. Orchestration and merging

An orchestrator is an agent that runs tickets through other agents (skill `nf-orchestrate`). It may run several tickets at once because of three rules:

- **The branch is the lock.** A ticket is taken once its branch exists on `origin`. The agent pushes the branch before anything else; git refuses to create a branch that exists, so the first push wins and the other agent stops. The pattern is in section 2.
- **Parallel only on separate scopes.** Two tickets run at the same time only if their scopes and areas clearly concern different parts of the code, and neither is *blocked by* the other. In doubt, one after the other. A scope that turns out to overlap costs a merge of the default branch, not a broken record.
- **Main must be green.** If the default branch's CI is red, the next ticket is the one that makes it green.

**The scope check.** Before a merge, someone other than the agent that coded compares the files the pull request changes with the ticket's scope and areas, and with the **Outside the scope** line of its **Done** comment: the reviewer when there is a targeted review, the orchestrator otherwise, the owner when they merge. A change outside the scope that is small and justified passes; one that is large or unjustified is not merged by the orchestrator and goes to the owner.

**The merge rule.** The orchestrator may merge a ticket's pull request alone when the ticket is `afk`, has no review label, is `Done`, CI is green, and the scope check passes. The owner merges everything else: `hitl` tickets, reviewed tickets, and changes that are not tickets. Whoever merges, a **Merged** comment records it on the ticket (`nf-audit` writes it when the owner merged).

Everything that waits on a person (tickets `Human` or `Problem`, decisions `In Review`, blocking questions) is in the view *Waiting on a human*; the orchestrator also sends it as one digest, and goes on with the rest.

## 11. The views

`nf-setup` creates these views, shared with the team, so that the owner sees the work without asking an agent. They answer the questions an owner asks of agents that work while they are away; what Linear already shows (all issues, my issues, the backlog, a project's page) is not repeated.

| View | Question | Filter | Display |
| --- | --- | --- | --- |
| *Today* | What moved since yesterday? | closed in the last day, or `started` and updated in the last day | board by status, latest first |
| *This week* | Where does the week stand? | closed in the last 7 days, or `unstarted` or `started` | board by status, by priority |
| *Up next* | What will the agents take? | `Todo`, kind neither `Decision` nor `Bench` | list by project, by priority |
| *Waiting on a human* | What waits on me? | `Human` or `Problem`; or kind `Decision` in `In Review`; or kind `Question` that *blocks* and is not closed | list by status |
| *At risk* | What is about to go wrong? | `In Progress` or `In Review` (not a decision) untouched for a day; `Todo` urgent or high untouched for 3 days; `Triage` older than a week | list by status, oldest first |
| *Triage* | What was found and not sorted? | `Triage` | list, newest first |
| *Decisions* | What did we decide, what is proposed? | kind `Decision`, every status | list by status, latest first |
| *Roadmap* (projects) | Where are the deliveries? | the team's projects | timeline by initiative, with progress, health and target date |

Each view carries a description, which tells a person who opens it what it answers. `nf-setup` writes these, word for word:

| View | Description |
| --- | --- |
| *Today* | What moved since yesterday: tickets closed in the last 24 hours, and those in flight that an agent or a person touched. |
| *This week* | The week on one board: tickets ready, in flight, and closed in the last 7 days. |
| *Up next* | The queue the agents take from: tickets Todo, by delivery and priority. A ticket here has its acceptance, budget and scope written. |
| *Waiting on a human* | What waits on the owner: tickets Human or Problem, decisions In Review, questions that block a ticket. |
| *At risk* | What is about to go wrong: a ticket in flight untouched for a day (a session may have died), an urgent or high ticket ready and untouched for 3 days, a finding left in Triage for a week. |
| *Triage* | What was found and not sorted yet; nf-plan sorts it, at the latest when the delivery ends. |
| *Decisions* | The register of decisions: proposed (In Review) first, then accepted, rejected and superseded. Only the owner moves them. |
| *Roadmap* | The deliveries (milestones) on a timeline, grouped by initiative, with progress, health and target dates. |

A ticket *At risk* is not a drift: it says where to look. A session that died leaves its ticket `In Progress` and untouched; an urgent ticket that nobody takes waits on planning; a finding that rots in `Triage` waits on `nf-plan`.

## 12. What Nanofactory leaves out, on purpose

- **A second record.** Nothing of the work is mirrored in files: Linear is the record, git holds the code.
- **Missions.** Until 0.4, a mission grouped several tickets under one brief, one branch and one report. Rounds were long and tickets closed late; since 0.5.0 the ticket carries its own brief, and the delivery is the grouping.
- **Numbers of our own.** Linear numbers every issue and project; old identifiers (`MIS-0008`, `DEC-0081`) survive only in the `was` field of what was imported.
- **Portability.** Nanofactory is a framework of its own; it no longer follows the Minifactory model.
- **A server or a CLI.** The agent's connector and the skills are enough; a check that needs Linear is a skill (`nf-audit`), not a CI job.
- **Sessions, leases, timers, health scores, cost optimisation, releases**: the branch claim, the budget, the telemetry lines and a changelog stand in for them.
