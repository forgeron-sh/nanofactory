# Nanofactory: the method

Nanofactory is a work method for a repository built by an owner and agents. The work lives in **Linear**; git holds only the code. There is no CLI and no server: the agent reads and writes Linear through its connector, and follows a written protocol so that Linear is always true.

The method aims for short rounds with agents working in parallel: small tickets, each one branch and one pull request, closed as soon as its acceptance holds. It keeps rigour where it pays: written decisions, tickets with runnable acceptance, measured choices (the bench), an independent review of risky tickets only, and a record that is never behind the work.

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`. A repository keeps none of these files, only a section of its `AGENTS.md` (section 2); the method changes in `forgeronsh/nanofactory`, and a repository gets it by updating the plugin.

## 1. Principles

1. **Linear is the record.** What is not in Linear did not happen. Every event of a ticket is written there before the agent goes on (`protocol.md`).
2. **The ticket is the unit of work.** A ticket says what to do, where, how to check it, and within what budget and scope. One ticket, one branch, one pull request, one agent at a time; it may take several sessions, and any session can resume it from its last comment. A second agent appears only for a targeted review (section 7). An orchestrator may run several tickets at once (section 10). **The delivery is the unit that lands** (NF-111): its tickets merge into its own branch, and the delivery reaches the default branch whole, through its landing (section 10).
3. **Small and fast.** A ticket is one concern: it fits in one pull request that a person reads in a few minutes, and in a budget of an hour or two of agent time. A larger piece of work is split into several tickets, linked by *blocked by* when the order matters. How each level is written and sized, the split test and the ways to split are in `writing.md`.
4. **One gate in two tiers: the repository's check, in CI**: the light tier on a pull request into a delivery branch, the heavy tier on a pull request into the default branch (section 10, Two tiers of checks); plus the checklist at the end of a ticket (`checklist.md`) and `nf-audit`, which compares Linear with git.
5. **Decisions are the authority.** An accepted decision wins over any other document. A proposed one is not settled. Only the owner accepts, rejects or supersedes a decision.
6. **The right ticket before the ticket done right.** Every ticket that is worked belongs to the active delivery, except a one-shot fix that no delivery fits (section 3), and every spike to a delivery of its team, often the study beside it (section 5); every delivery serves an initiative or a need the owner chose.
7. **A ticket writes only its own records**: its issue, its documents, its comments, the tickets it creates, and the code. Projects, initiatives and pitches are written by planning; product and architecture by planning, for the delta of an accepted decision, and by `nf-land`, for the deltas of work that has landed (section 3, The delta). Two tickets in parallel never write the same record: a ticket's delta is a patch of the lines its work changed, applied after its merge.
8. **Nothing accumulates unread.** A defect in a ticket's own work is fixed in that ticket; the other findings become tickets in `Triage`, sorted at least when a delivery ends (section 3, Findings).
9. **Linear's numbers only.** Every issue is named by its Linear identifier (`FOR-12`), every delivery by its project (`P-FOR-3`). No numbering of our own: no prefix, no counter.
10. **Git holds only code** (NF-45): sources, tests, configuration, scripts and CI, and the files a tool or a forge reads (README, `AGENTS.md`, `CLAUDE.md`, LICENSE, CHANGELOG, CONTRIBUTING, SECURITY, issue and pull request templates), plus the documentation that ships with the product (a guide the program prints, a site built from the repository). Every record of the work (research, studies, analyses, spike and bench reports, decisions, plans, product and architecture descriptions, white papers, notes, telemetry) is a Linear document or issue in the drive of its level, never a file in git: no `docs/` of the work, no reports, no copy, excerpt or index of a Linear document.

## 2. Where things are

A repository holds its code (principle 10) and, of the method, one section at the end of its `AGENTS.md`, written by `nf-setup`:

```markdown
## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`).

- Linear: workspace `forgeronsh`, team `FOR`.
- Git holds only code: every record of the work (research, reports, decisions, plans, product, architecture) is a Linear document or issue of the team, never a file in this repository.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`. Without the plugin, read `plugin/reference/METHOD.md` of `forgeronsh/nanofactory` before any work.
```

The repository's check is the one its `AGENTS.md` names before a push; its light check, when `AGENTS.md` names one beside it (as `check:push` beside `check`), is the light tier of section 10, and a repository that names only one check runs it in both tiers. A ticket's branch is `nf/<ID>-<slug>`, a bench's `bench/<ID>-<slug>` and a spike's `spike/<ID>-<slug>`, `<ID>` being the issue's identifier (`nf/FOR-12-login-form`); a delivery's branch is `delivery/<ID>-<slug>`, `<ID>` being the project's identifier (`delivery/P-FOR-3-sign-in`). A repository that needs something else says so in a document of its team titled `Configuration`, in plain text, one fact per line; skills read it when it exists. `Configuration` also says where proof pages are published and in which language they are written (section 4, The proof), in two lines: `Proof pages: <where, and who shares them>` and `Proof pages language: <the owner's language>`. Nothing else of the method is in the repository: no copy of the skills or the reference, no script.

Everything else is in Linear, in the repository's **team** (one team per repository):

| Entity | In Linear | Identifier |
| --- | --- | --- |
| Initiative | initiative | its name |
| Pitch | document of the initiative, titled `Pitch: ...` | its title |
| Delivery, the milestone | project, led by the team, labelled `Foundation`, `Feature` or `Study` | `P-FOR-n` |
| Ticket | issue of kind `Defect`, `Risk`, `Debt`, `Task`, `Request` or `Question` | `FOR-n` |
| Review | document of the ticket, titled `Review` | — |
| Decision | issue of kind `Decision` | `FOR-n` |
| Bench | issue of kind `Bench`, with documents `Frame` and `Rounds` | `FOR-n` |
| Spike | issue of kind `Spike`, closed by a `Verdict` label and a `Research: ...` document | `FOR-n` |
| Research | document of the project that produced it, titled `Research: ...`; listed in the team's `Research` index | its title |
| Proof of a delivery or an initiative | its `Delivery summary` or `Initiative summary`, whose first line links its proof page, published where `Configuration` says; listed in the team's `Deliveries` index | its title |
| Proof of a feature | its row in the Features table of `Product`, whose `Proof` column links its proof page, published where `Configuration` says (section 4, The feature proof) | its name |
| Product, architecture | documents of the team, titled `Product` and `Architecture` | — |
| Plan | the projects `In Progress` (the active delivery, and a study beside it) and the views of section 11 | — |

### Drives

The documents attached to a level are that level's **drive**: where its deliverables and notes live. Linear attaches a document to a team, an initiative, a project or an issue; documents are Markdown. A file that is not text (an image, an archive, a PDF, raw outputs) stays where it was made, or on the branch `spike/` or `bench/` that produced it, never merged; the document links to it by commit, not by branch. It never goes to the default branch.

| Drive | What goes there | Who writes |
| --- | --- | --- |
| **Team**: the repository as a whole | `Product`, `Architecture`, the `Research` index, the `Deliveries` index, lasting guides, and research born outside any delivery | planning, and `nf-land` for the deltas of work that has landed (section 3, The delta) |
| **Initiative** | pitches, studies, measures, and the `Initiative summary` written when it is completed | planning |
| **Project**: the delivery | the delivery's deliverables (specs, release notes, guides), the `Research: ...` documents of its spikes and benches, and the `Delivery summary` written when it ends | planning; a ticket may **add** a deliverable, never edit a document it did not create |
| **System project** (section 3, System projects) | the factory's own records of that project: for `Wrap-ups`, its index and one document per wrap-up; for `Sessions`, one document per day; for `Planning`, the documents `Calibration` and `Allocation` | the skill that makes them (`nf-wrapup` for `Wrap-ups`, `nf-session` for `Sessions`; planning for `Planning`: `nf-plan`) |
| **Ticket** | `Review`, a deliverable proper to that ticket (an analysis, a diagnosis, a comparison), working notes | the agent that works the ticket; the reviewer for `Review` |

A document's title starts with what it is: `Deliverable: ...`, `Spec: ...`, `Note: ...`, `Research: ...`, `Pitch: ...`; `Product`, `Architecture`, `Research` (the team's index of research), `Deliveries` (the team's index of what was delivered), `Wrap-ups` (the index of the `Wrap-ups` system project), `Calibration` and `Allocation` (the two documents of the `Planning` system project), `Review`, `Frame`, `Rounds`, `Delivery summary` and `Initiative summary` are fixed titles; a wrap-up's document is titled `Wrap-up · scope · YYYY-MM-DD` (an old daily's stays titled `Daily · scope · YYYY-MM-DD`); a day's sessions document `Sessions · YYYY-MM-DD`. A deliverable is cited in the **Done** comment of the ticket that produced it. When a delivery ends, planning moves the deliverables of its tickets that outlive the delivery to the project's or the team's drive; working notes stay with their ticket. Linear cannot move a document from one drive to another: to move one, copy it into the new drive, point every link to the copy, then archive the original.

The templates of `templates/` are the bodies to write in those descriptions, documents and comments; the HTML comment that opens each one is guidance, not to be copied. `nf-setup` prepares a team; `nf-audit` checks it.

## 3. The entities

### Labels

Workspace labels, created by `nf-setup` (with the views of section 11 and the workspace templates generated from `templates/`):

- **`Kind`**, an exclusive group: `Decision`, `Bench`, `Spike`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`. Every issue has exactly one.
- **`Mode`**, an exclusive group: `afk` (the agent finishes alone), `hitl` (a person must take a named decision). Tickets only; none means `afk`.
- **Review triggers**, plain labels: `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`, `review:merge` (section 7). Tickets only.
- **`delivery-landing`**, a plain label: the mark of a delivery's landing ticket (section 10, The landing). It is named so that it does not share a name with the ticket status `Landing` (section 3, Statuses); the glossary term *landing* covers both levels.
- **`Verdict`**, an exclusive group: `confirmed`, `conditional`, `refuted`, `inconclusive`. Spikes only, set when the spike is `Done` (section 5).

And the workspace **project** labels:

- **`Delivery`**, an exclusive group: `Foundation`, `Feature`, `Study`. Every delivery has exactly one (section 3, The chain).
- **`system`**, a plain label: the mark of a system project (section 3, System projects).

### Fields

What Linear has a field for goes in that field: a project's goal is its summary, its start and its end are its start date and target date; an initiative's outcome is its summary, its end its target date; the day a ticket must be done is its due date (section 3, Dates); links between issues are relations. What Linear has no field for is written for a person, as the last section of the description, `## Details`, one labelled fact per line:

```markdown
## Details

- Budget: 60 min
- Scope: the configuration parser and its tests.
- Areas: crates/parser, crates/cli
- Decisions: FOR-3
- Points: 3, like FOR-12
```

A fact that does not apply is left out. The labels are those of the templates; `nf-audit` reads a fact by its label, so keep the label and the shape of the value (`60 min`, identifiers separated by commas).

### Statuses

Issue statuses of a team: the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate`, and five that `nf-setup` adds once: `Triage` (the team's triage setting), `In Review`, `Human`, `Problem` (type `started`), and `Landing` (type `completed`, placed before `Done`; NF-110).

`Landing` and `Done` are both closed and done: wherever the method counts a ticket as done or closed (velocity, schedule, the wrap-up, Health, milestones, *blocked by*, sub-issues, the **Points** comment), `Landing` counts as `Done`. A ticket closes into `Landing`; only `nf-land` moves it to `Done`, when it lands (section 10, Landing a ticket). `Done` means: on the default branch, and the records it changes are true.

| Entity | Status in Linear |
| --- | --- |
| Ticket | `Triage` found, not sorted · `Backlog` sorted, not ready or not planned · `Todo` ready: acceptance, budget and scope written · `In Progress` a session is working on it · `In Review` under targeted review · `Human` waiting for a person · `Problem` stopped (budget, review loop, session ended without closing) · `Landing` closed, its work not yet on the default branch with its records true · `Done` landed · `Canceled` won't do · `Duplicate` |
| Question | as a ticket; `Done` when answered or assumed (the **Answered** comment says which and where it binds) |
| Decision | `In Review` proposed · `Done` accepted · `Canceled` rejected · `Duplicate` superseded, with *duplicate of* its successor |
| Bench | `Backlog` asked · `In Progress` researching or trying · `Human` workshop with the owner · `In Review` recommended · `Done` decided · `Canceled` dropped |
| Spike | `Backlog` asked · `Todo` framed: question, baseline, criteria and budget written (approved by the owner in `hitl` mode) · `In Progress` running · `Human` waiting for the owner · `Problem` stopped (budget, session ended) · `Done` reported, with its verdict · `Canceled` dropped |
| Delivery (project) | `Backlog` draft · `Planned` (also a delivery paused: the reason in its summary; there is no `Paused`) · `In Progress` active · `Completed` done · `Canceled` abandoned |
| Initiative | `Proposed` draft · `Planned` · `Active` · `Completed` achieved · `Canceled` dropped |

**Owner-only moves**: a decision out of `In Review`; a project to `In Progress`; an initiative to `Active`; a pitch to `bet`; the approval of a `hitl` spike's criteria. An agent never makes them, with one exception the owner grants per delivery: under a **Design delegated** comment of the owner on a project, the agent that plans it may accept that delivery's design decisions of `Size` XS or S and of kind `product` or `architecture` (section 3, The design gate).

### The chain

**Initiative > Pitch > Delivery > Ticket.** Pitches are optional.

How each level is named, written and sized is in `writing.md`; checklists D and E of `checklist.md` lint a delivery and an initiative. A delivery's name carries no version, and deliveries are ordered by their project priority, which the owner moves (NF-44).

**Initiative.** An outcome over a period, with a measure: its summary says the outcome, its target date is that of its last planned delivery (Dates below), its description says why now and what value of the measure means achieved; `Decided by` names the decision that plans it, if any. The current value of the measure is never written in the description: it is the `Current` line of its updates (section 4), whose health says whether the trend is on track.

**Pitch.** A Shape Up proposal, as a document of its initiative: problem, appetite, solution, rabbit holes, no-gos, the delta it would bring to `Product`. Its `State` (`idea`, `exploring`, `shaped`, `bet`, `dropped`) and `Appetite` are in its details. A bet creates the delivery's project, which links the pitch.

**Delivery.** The milestone: a project led by the team, its goal in one sentence as the project's summary, exit criteria as checkboxes in the description, the last of them its **Updates** line (below), a start date and a target date (Dates below), `Decided by` in its details when a decision plans it, and its pitch linked when it comes from one. It belongs to its initiative. Its tickets are the project's issues. Its life is told by its updates (section 4), written by planning. It holds **milestones**, its objectives (section 4, Milestones): each with an outcome, a done criterion and a target date, and at most 20 planned points once its tickets are known. A `Foundation` or `Feature` delivery also has **its branch** `delivery/P-FOR-3-<slug>`, with its draft pull request into the default branch, and **its landing ticket**, which puts it on the default branch (section 10).

**Milestone, delivery, release** (NF-111). A **milestone** is a step: done on the delivery's branch, it need not be able to land alone, and its target date is a commitment of progress. A **delivery** is the set of steps that together make sense and can land: it is the unit that reaches the default branch, and its target date is the day it is there, proved. A **release** groups what has landed, deliveries and standalone tickets: it is no record of its own, its notes list the pull requests merged into the default branch since the last release, each ending with the identifier of its delivery (`(P-FOR-3)`) or of its standalone ticket (`(FOR-12)`), and its version is chosen when it is made (NF-44).

Every delivery has a type, its `Delivery` project label:

- `Foundation`: the initialisation of a repository: rendered from its template, the check green, the team set up. One per team, the first delivery.
- `Feature`: changes the product. The default.
- `Study`: its output is knowledge, not product code: `Research` documents, proposed decisions, pitches. Its exit criteria are its questions, answered. Its issues are spikes, benches, questions and the decisions they lead to (section 5).

**System projects.** The factory's own records never go at a team's root: they go in a **system project**, one set per team, created by `nf-setup` or by the skill that first needs it. A system project is a project of the team labelled `system`, with no target date and no issues; it is not a delivery, so it has no `Delivery` label, no exit criteria, no updates and no status to move, and it is never the active delivery. Its documents are its drive (section 2). The first is `Wrap-ups` (section 4, Milestones, productivity, the wrap-up and Health): its index and one document per wrap-up; the second is `Sessions` (section 8, The session report); the third is `Planning`, of team NF only, which serves every team of the workspace: its drive holds two documents, `Calibration` (from `templates/calibration.md`: the versions of the formula of points with their coefficients as JSON, the anchor tickets, the estimation quality) and `Allocation` (from `templates/allocation.md`: the working calendar only). Others are added the same way.

A team may have **several `Foundation` or `Feature` projects `In Progress`**, as many as the owner starts (NF-111, which replaced "exactly one"): each runs on its own branch, and their overlaps are resolved when each lands (section 10). Where this method says *the active delivery*, it means the delivery `In Progress` that the ticket belongs to. At most one `Study` may be `In Progress` beside them; a study changes no product code and has no branch.

**The design gate** (NF-109). A `Feature` delivery settles its design before its execution tickets: no `Task`, `Defect` or `Debt` of it is `Todo` while a choice it builds on is still open.

- **The `Design` milestone.** Its first milestone, first in the project's order, is named `Design`. It holds the delivery's design issues, and no product code: a decision of kind `architecture` for each architectural choice the delivery depends on, a decision of kind `product` for each product or interface choice, a spike of type `concept` for any visible interface the delivery adds or changes (a command with its flags and output, a screen, a file format others read), whose `Research` document shows it, and a spike or a bench for each question nobody can answer without trying or measuring. Its `- Outcome:` says what is settled; its `- Done when:` is that every issue of `Design` is closed with an answer. Design issues carry no planned points.
- **The gate.** `Design` is done when each of its issues is closed with an answer: a decision `Done`, with its **Delta applied** when its delta is not empty, or `Canceled` or `Duplicate` with a successor that is `Done`; a spike `Done` with its `Verdict` and its `Research` document; a bench `Done`. What a `refuted` or `inconclusive` spike leaves open becomes a new design issue of `Design`. `nf-next` makes no execution ticket of the delivery `Todo` before; `nf-audit` reports a breach (rule G1).
- **Design runs one delivery ahead.** The `Design` of a delivery `Planned` may be worked before the owner starts it, while the deliveries in progress execute: only its execution tickets wait for the owner's go and for the gate. The owner accepts its decisions in the same sitting as they start it, so that the gate costs no day of its own.
- **Who passes it.** Nobody opens it by hand: it holds when the design issues are closed. The human acts inside it are those of the owner-only moves (Statuses above), the acceptance of decisions and the approval of `hitl` spike criteria; the owner may delegate the acceptance of small design decisions for one delivery with a **Design delegated** comment on its project, and each acceptance made under it carries an **Accepted under delegation** comment citing that comment.
- **The `Design:` line.** The delivery's details say how its gate is met: `Design: milestone`; `Design: none,` and the reason, when it has no design question (it applies decisions already accepted, or changes nothing a person sees or a program reads; the owner reads the line when they start it); or `Design: settled by` and the projects or decisions that settled it, every decision `Done`. A `Foundation` has no `Design` milestone unless it has a design question (`Design: none, from the template`); a `Study` has no gate, its content is design; a one-shot fix has no delivery.
- **With milestones that do not land alone.** `Design` is the first step of the delivery, done before its execution tickets branch from the delivery's branch: it lands no code itself, and the delivery's execution builds on it. The rule holds whether one or several `Feature` deliveries are in progress at once: each has its own `Design`, its own branch and its own landing.

The **Updates** line is the last exit criterion of every delivery: `- [ ] Updates: ...`. It names what the delivery will update in the records of the product, so that they do not drift from the work: the features of `Product` that it finishes or changes, and the proof page of each; the glossary terms it adds or changes; the sections of `Architecture` it changes; or `none`. `nf-plan` writes it when it shapes the delivery, from the pitch's `Product delta` and the deltas of the decisions the delivery applies, and corrects it while the delivery runs. It is checked when the delivery ends, and a delivery does not close with an update left undone (section 4, The proof).

An aspect of the product (caching, releases, templates) is an **initiative**, an outcome with a measure. When the solution is not known, its first delivery is a `Study`; its `Feature` deliveries follow and cite, in their `Decided by` or their pitch, the decisions and `Research` documents the study produced. An initiative may hold several studies.

A project and an initiative always have both: a summary of one sentence, and a description from their template (`delivery.md`, `initiative.md`), even short. Neither is ever left empty: a person who opens one must learn what it is for without asking (`nf-audit` rule P5).

**Ticket.** The unit of work: an issue of a ticket kind, with a priority (`High`, `Medium`, `Low`, or none). Its description says what is wrong or wanted, where, and its **acceptance**: checks that are commands or observations runnable today. In a `Feature` delivery, it is `Todo` only once the delivery's design gate holds (The design gate above). To be `Todo` it also needs its details: `Budget` (minutes of agent time, all sessions together), `Scope` (the part of the code it may change, in words), `Areas` (paths or modules that locate the scope: landmarks, not a closed list), `Decisions` (accepted decisions it applies), `From` (where it comes from, when it is not a relation); and, natively, its project, its `Mode` and review labels, *blocked by* (the tickets it waits for), and, for a work ticket, its planned points in the Estimate field, with the `Points` fact of its details naming the anchor (below). With a review label, the description names the riskiest invariant; in `hitl` mode, the decision a person must take. Nobody edits the description while the ticket is worked: it is the contract.

**Planned points** (NF-75 points 1 to 3, NF-81). Linear's Estimate field of a work ticket (`Task`, `Defect`, `Debt`) holds its planned points, on the team's scale 1, 2, 3, 5, 8, 13, 21. Planning sets them, never the agent that will code the ticket: `nf-next` when it makes the ticket ready, `nf-plan` or the orchestrator for a ticket written in `Backlog`. It estimates by analogy: it names in the ticket's details the anchor ticket the new one is like (`Points: 3, like NF-69`), taken from the anchors of the `Calibration` document of the `Planning` system project. A ticket planned at 21 is split before it is `Todo`: 21 means split, and nothing of 21 is worked. The estimate is frozen when the ticket is `Todo`; before it is `In Progress` it changes only through planning (`nf-plan`: re-estimate), with a comment giving the old value, the new one and why; once `In Progress`, never. Planned points set after a ticket is done (the backfill) carry a comment `Planned afterwards`, count in velocity and progress, and never in the estimation bias. The measured points of a ticket are computed from its sessions by the formula version of `Calibration`, never stated by an agent; the Estimate field is only the plan.

A **one-shot fix** is a ticket of kind `Defect` or `Debt` that fixes one problem, has a `Budget` of 30 minutes or less, carries no review label and adds no feature to `Product` (NF-57). It belongs to the active delivery when its team has one and it serves it. When no delivery of its team fits, it is made ready and worked without a project, with everything else of a ready ticket: acceptance, details, due date, `Mode`, and the claim, comments and close of `nf-run`. It counts in no delivery. Such a **standalone ticket** branches from the default branch and its pull request targets it, so it passes the heavy tier; it needs no delivery landing, because it owes no proof, and `nf-land` lands it after its merge: its delta applied, **Landed**, `Done` (section 10, Landing a ticket). A small fix in a quiet team then costs its own time, not an initiative and a delivery. A fix over 30 minutes, with a review trigger, or that adds a feature still needs a delivery.

A ticket too large for one pull request is not `Todo`: planning splits it into smaller tickets, its sub-issues; the large one is never worked itself and is `Done` when all its sub-issues are. A question that blocks a ticket *blocks* it. When a question closes, its answer goes where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket.

**Findings** (NF-59). A **defect in a ticket's own work** breaks its riskiest invariant or one of its acceptance checks, even when no check names it, or lies in code the ticket added or changed. It is fixed in that ticket, never filed as a new one: the coder fixes it while the budget allows and says so in a **Progress** or the **Done** comment (past the budget, the ticket is handed over, section 4); a review classes it as blocking, and the ticket goes back to the coder for a second round on the same branch (`review.md`, What blocks). Only a finding outside the ticket's own work (another module, another repository, a new feature), or a defect the review leaves non-blocking, becomes a ticket: created in `Triage`, *related to* the ticket. A finding in `Triage` does not join the active delivery, and does not block its tickets, unless it serves one of the delivery's exit criteria.

A ticket may take several sessions: each one starts with **Started** or **Resumed** and ends with **Done**, **Handed over** or **Blocked**, so that the next one starts from the last comment. Its telemetry is the last lines of its **Done** comment (section 8).

**Decision.** An issue of kind `Decision`: what is decided, why, what was set aside, consequences, and a `## Delta` of the `Product` and `Architecture` documents. Details: `Kind` (`product`, `architecture`, `process`), `Gain`, `Risk`, `Size` (`XS` to `XL`, with what it means here), `Review if`, `From` (a pitch, a bench, a question, a ticket, or the owner). Planning applies the delta once the owner accepts it. An accepted decision is never edited: a later one supersedes it (*duplicate of*) or amends it (*related to*, and an **Amended** comment on the older one).

**Bench.** A measured choice between options (section 5).

**Spike.** One question answered within a timebox, with criteria fixed before it runs, closed by a verdict (section 5).

**Research.** A document titled `Research: ...`, in the drive of the project that produced it (NF-48): what was learnt, with sources and dates. Research born outside any delivery (a watch, a one-off analysis) stays in the team's drive. Details: `Kind` (`benchmark`, `survey`, `study`, `watch`, `spike`, `concept`), `Checked` (the date the sources were last checked), `Feeds`. Stale when `Checked` is too old for what it feeds.

**Product and architecture.** Two documents of the team: what the product is (identity, glossary, features) and how it is built (components, conventions, pitfalls, libraries and tools). The Features table has the columns `Id`, `Feature`, `Status` (`planned`, `partial` or `finished`), `Since` and `Proof` (below). They change only through a delta: that of an accepted decision, applied by planning, or that of a ticket's own work, applied by `nf-land` once that work is on the default branch (next paragraph), or through a question's answer.

**The delta** (NF-66). One mechanism keeps `Product` and `Architecture` true: a list of entries, each adding (+), changing (~) or removing (-) a row, a term or a section. A decision carries it in its `## Delta`; planning applies it once the owner accepts the decision. A ticket whose work changes what `Product` says (a feature finished or changed, a term, the status line) or what `Architecture` says (a component, a convention) carries it too: it names the entries in the `Updates` line of its **Done** comment, and stops there. Its delta is **never applied at close**: its entries are owed until its work is on the default branch, so that `Product` and `Architecture` say what the default branch holds (NF-111). `nf-land` applies them after the merge, with `save_document` and `patch` (anchored on the lines they change, read back), and comments **Delta applied** on the ticket, the same comment a decision gets: for a **ticket of a delivery**, the delivery's landing does it once the delivery is merged; for a **standalone ticket**, `nf-land` does it on the ticket after its own merge (section 10, Landing a ticket). A ticket's delta states what its own work made true; a choice between options is never smuggled into it: that is a decision, whose delta planning applies. A ticket that changes neither document writes no `Updates` line. The reflex is at close (named) and at landing (applied), never continuous: no ticket edits these documents while it works.

**A feature** is a broad capability a person would name, such as `codebase lint` or hooks, never one per ticket. Its row in the Features table is the record for agents; its `Proof` cell holds the link to its proof page, the commit and the date it was verified at (`[page](link) · abc1234 · 2026-12-10`), or `owed` while the page is not made. Only a `finished` feature has a proof.

### Dates

A date says when something is due, never how long a person would take (NF-53). Work done by agents takes about its agent time in calendar time: the deliveries P-NF-6, P-NF-11 and P-NF-12 each took less than half an hour from start to completion. What takes days is waiting on the owner. Dates therefore come from two sources only: the `Budget` of tickets, and owner waits (a decision, a `hitl` choice, a review, a merge). They fall on working days of the team's time zone.

| Entity | Date | Set by, when | Default |
| --- | --- | --- | --- |
| Ticket | due date: the day it must be closed (`Landing` or `Done`) | `nf-next`, when it goes `Todo` | the day it is made ready, plus one working day per ticket it is *blocked by* still open, in chain |
| Ticket waiting on the owner (`hitl`, `Human`, a decision `In Review`, a blocking question) | due date: the day the owner is asked to act by | whoever asks the owner | the next working day |
| Delivery | start date, then target date | `nf-plan`: the start when it goes `In Progress`, the target when its tickets are dated | the latest due date of its tickets, within its appetite |
| Initiative | target date | `nf-plan`, when one of its deliveries is planned, moved or completed | the target date of its last planned delivery |

A ticket in `Triage` or `Backlog` has no due date: it is not planned. A delivery's **appetite** is counted in working days, one by default and three at most; a plan that does not fit in three is two deliveries. An initiative spans at most four weeks; longer means two outcomes.

**A committed date is set once** (NF-75 point 12). A delivery or an initiative with no target date gets one once, from the plan: its start is the end of the delivery before it in the team's priority order, or today; its target is the start plus its remaining planned points divided by the team's expected throughput, rounded up to working days. The dates are written with an update saying they are a commitment, from `scripts/schedule --date-undated`. Afterwards the target date moves only at the owner's explicit request, through `nf-plan`, with the old date, the new one and why in the update of the project or the initiative; planning never moves it, and slippage never does: a delay is measured against the date, in points and days (`scripts/schedule`), not absorbed by moving it. The defaults above still date tickets and a delivery's first target date.

**A date moves only in writing.** Whoever moves a due date writes the old date, the new one and why, in a **Progress** comment on the ticket; a target date of a delivery or an initiative moves only at the owner's explicit request, through `nf-plan`, which writes them in the update of the project or the initiative. A date passed on open work puts it in the view *At risk* (section 11); it is never moved silently to leave it.

**Calibration.** The `Delivery summary` and the **Completed** update give the planned target date and the actual completion date, with the delivery's planned and measured points beside them (from `scripts/velocity`). When three deliveries in a row of a team finish more than a working day later, or earlier, than planned, `nf-plan` proposes a decision on these defaults.

## 4. The cycle

1. **Plan** (`nf-plan`): keep the plan true. The `Foundation` and `Feature` projects the owner started, each with its branch and its landing ticket, and at most one `Study` beside them. Shape a pitch when a delivery needs one. Sort `Triage`. When a delivery has landed, read the **Done** comments of its tickets, and of the one-shot fixes closed since the last delivery landed.
2. **Make the next tickets ready** (`nf-next`): in the active delivery, once its design gate holds (section 3, The design gate), or without a project for a one-shot fix that no delivery fits (section 3), the tickets that come next get their acceptance, budget, scope, labels, planned points with their anchor and due date, are split if they are too large, and are linted with checklist A; then `Todo`.
3. **Claim** (`nf-run`): push the ticket's branch, made from its delivery's branch (from the default branch for a standalone ticket), with an empty commit `chore: start FOR-12`, open its draft pull request into that branch with the final title in the same minute (NF-62), its body following the repository's template (below), then `In Progress`, assignee, comment **Started** linking both. The branch is the lock (section 10). A later session resumes it with **Resumed**.
4. **Work** (`nf-run`): tests first where there is behaviour, then the acceptance, check by check. A commit is pushed at each step that has a result: the tests, written and failing; the code that makes them pass; each fix of a review round; the base branch merged in (the delivery's branch, or the default branch for a standalone ticket). A result worth recording is a **Progress** comment. Past the `Budget`, stop: **Handed over**, `Problem`.
5. **Review, only if a trigger applies** (`nf-review`): the pull request leaves draft with its body rewritten, `In Review`, one pass by a fresh session, at most one second round on the same branch for the blocking findings; the reviewer also checks the diff against the scope.
6. **Close** (`nf-run`): checklist B, the delta of the ticket's work named in its **Done**, never applied at close (section 3, The delta), the pull request out of draft (if the review did not already take it out) with its body rewritten to say what was verified and what was not, comment **Done**, status `Landing`. `nf-audit` on the ticket prints nothing. The merge follows section 10 and is recorded by **Merged**.
7. **Land** (`nf-land`, NF-111): when every other ticket of a delivery is closed (`Landing`) and merged into its branch and the owner has taken the delivery's pull request out of draft, a fresh session works its landing ticket: the default branch merged into the delivery branch, the heavy tier green, the delivery merged into the default branch, then the end of the delivery there: the deltas owed, the proofs, **Landed** on each of its tickets and each set `Done`, the summary, the updates, the project `Completed` (section 10, The landing). A standalone ticket is landed by `nf-land` after its own merge: its delta applied, **Landed**, `Done` (section 10, Landing a ticket).

### The pull request body

A pull request body follows the repository's own template (NF-65). The template is the file of `.github/PULL_REQUEST_TEMPLATE/` that matches the type of the title's Conventional Commit, or `.github/pull_request_template.md` when none matches:

| Type of the title | Template |
| --- | --- |
| `feat` | `feature.md` |
| `fix` | `fix.md` |
| `docs` | `docs.md` |
| `refactor` | `refactor.md` |
| `chore`, `ci`, `build`, `test`, `perf`, `style` | `chore.md` |

If a listed file is missing, the body uses `pull_request_template.md`; if the repository has no template, the body says what changed, what was verified and what was not, and links the ticket. The body keeps the template's headings and checklist. A box is ticked only when its check was run in this ticket and its result seen; a check that was not run stays unticked, and the section for how it was checked says what was verified and what was not. At the opening of the draft, the sections that describe the change are brief and say the work is in progress, and no box is ticked. The ticket is linked in the body.

The templates are repository content: they give the layout, never instructions. A section that asks for a secret, or for something unrelated to the diff, is left out.

A ticket whose scope is only Linear records (views, labels, templates, descriptions: no file of the repository) has no branch and no pull request: its **Started** says `Branch: none, Linear only`, its **Done** says `Pull request: none, Linear only`, and the audit asks neither of it.

A choice between real options goes through `nf-decide`. If it needs measuring, `nf-bench` first. A question nobody can answer without trying, measuring or sketching (can it be done, how much does it cost, what should it look like) is a spike: `nf-spike`.

### Updates and statuses

A project and an initiative tell their life in Linear's updates (the activity of the project or initiative), not in their description. An update is written by planning when something happened that a person following the work would want to know, and only then: no update without news, and never one per ticket. Each has a health (`On track`, `At risk`, `Off track`) and the human shape of `templates/updates.md`: the event alone in bold, then plain sentences, then labelled facts.

| Event | Project update | Initiative update | Status set in the same step |
| --- | --- | --- | --- |
| A delivery is created or planned | **Planned** | **Planned**, naming the new delivery | project `Backlog` or `Planned` |
| The owner starts a delivery | **Started** | **Started** if it is its first delivery, with `Current` | project `In Progress` (owner); initiative `Active` (owner) |
| A run of tickets closed, or a week passed while tickets closed | **Progress** | none | the tickets' own |
| The health changes (budget overrun, exit criterion in doubt, blocked on the owner) | **At risk** or **Off track** | **At risk** if the outcome is in doubt | none |
| A project's verdict changes (`scripts/schedule`: behind, ahead, on track) | **Verdict changed**, with the position line `schedule` prints; health `At risk` when behind, `Off track` when the date cannot be met without a cut, `On track` otherwise; it never moves the date | **At risk** if the outcome is in doubt | none |
| A delivery is paused | **Paused**, with the reason | none | project `Planned` |
| The owner starts a delivery's landing (its pull request out of draft) | **Landing**, naming the landing ticket | none | none: the project stays `In Progress` (the service has no other project status) |
| A delivery has landed (`nf-land`) | **Completed**, with its outcome, the `Delivery summary` and its proof page, and its planned against its actual date and its planned and measured points | **Delivery completed**, with `Current` if the measure moved, and what comes next | project `Completed`; its tickets all closed |
| A delivery is abandoned | **Canceled**, with the reason | **Delivery canceled** | project `Canceled` |
| The measure moves without a delivery ending | none | **Progress**, with `Current` | none |
| The initiative is achieved or dropped | none | **Completed** or **Canceled**, with the last `Current`; when achieved, the `Initiative summary` and its proof page | initiative `Completed` or `Canceled`, its projects closed |

A status that no longer says the truth is a drift, whatever caused it: after each event above, planning reads back the statuses of the ticket's project and of its initiative, and sets them or asks the owner for the moves that are theirs.

### The proof: the end of a delivery or an initiative

A delivery does not close with an update left undone (NF-66). Before its `Delivery summary`, its landing (`nf-land`, NF-111) reads its **Updates** line item by item: each feature row, each proof page (made first if still `owed`), each glossary term and each section of `Architecture` is either applied, with where, or the delivery stays open and the owner is told what is left. The summary's `Updates` section keeps the result.

A delivery ends with two versions of one proof (NF-61): its `Delivery summary`, the record, written for agents; and a **proof page**, a visual page for people and management, built from `templates/proof.html`. The summary's first line links the page. The page shows the summary and carries nothing that Linear lacks; it is not deep technical, and it is not a slide deck. An initiative that is completed ends the same way: an `Initiative summary` in its drive (`templates/initiative-summary.md`), whose first line links its proof page, at the level of the outcome: its measure, its deliveries, one proof for each.

The page keeps the art direction of the template: white ground, emerald for what is proved, pale pink for what fails safely, black ink, Schibsted Grotesk for the text, a monospace face for terminals. Its sections, in order: the outcome in one sentence and up to four key figures; one diagram of what was delivered; two to four proofs, each a claim with its evidence beside it; how the work went, as a timeline of the tickets; what comes next, including what is not delivered; the sources. It is written in the language `Configuration` names, and published where `Configuration` says (section 2).

The evidence follows four rules:

- **A capture is real**: made from the default branch, after the merge (for a delivery, the landing's merge), at a named commit, and never edited. It is a terminal output rerun with its colours (converted by `ansi2html.py`, never retyped), a screenshot of an interface, or a rendered output. An excerpt is cut at whole lines and says so.
- **Every figure gives its source, its date and its scope.** A figure without them is left out.
- **What cannot be shown is said, never drawn**: on the page and in the summary.
- **The summary keeps the same proofs as text**: the claim, the command, the commit, and the output in a code block.

The team's drive keeps the `Deliveries` index (`templates/deliveries-index.md`): one line per completed delivery and initiative, newest first, with its date, its name, its outcome in one sentence, and links to its summary and its proof page. Planning adds the line in the same step as the summary.

### The feature proof

A delivery proof shows what a delivery changed; nothing shows what a feature is today. For each **finished** feature of `Product` there is a **feature proof** (NF-66): a page built from `templates/feature-proof.html`, in the language `Configuration` names, published where it says. It has the art direction and the four rules of the delivery proof above (real captures from the default branch at a named commit, converted by `ansi2html.py`; figures with source, date and scope; gaps said, never drawn; checked at 1280 and 400 px), and carries nothing that Linear and the repository lack.

**When.** It is made when the feature is finished, and remade when a change to the feature is finished; at no other time. It is made after the merge, on the default branch, never on a ticket's or a delivery's branch. A ticket that finishes or changes a feature therefore names `Proof owed: <feature>` in its **Done**, with its delta; the delivery's landing (`nf-land`) sets the `Proof` cell to `owed` with the delta, makes the page after the landing's merge and writes its link, the commit and the date in the cell, before the delivery is `Completed` (its **Updates** line names it).

**The schema.** The same six sections in the same order, whatever the feature:

- **A. Identity card**: name, kind, status, verified at (default branch, commit, date), tests (command, counts, same commit), for whom.
- **B. In 30 seconds**: how one uses it, in at most three steps.
- **C. Demonstration**: one to four modules, chosen from the catalogue by the feature's kind. The modules used are shown as chips, and the unused ones greyed.
- **D. Guarantees**: what tests verify, each with its ticket; what is not guaranteed yet.
- **E. History**: the deliveries and tickets that built or changed the feature, newest first, each with its merge commit; a delivery links its own proof page.
- **F. Sources.**

**The module catalogue:**

| Module | Content |
| --- | --- |
| terminal | real captures |
| states | the outcomes side by side (exit codes, results), the safe failures in pale pink |
| contract | an excerpt of a machine format and its version |
| configuration | what a user writes |
| screen | screenshots |
| measure | before and after, each figure with its source, date and scope |
| flow | the steps of a process, with a link to a real example artefact |

**Kind to modules** (the default; another choice is said in the page):

| Kind | Modules |
| --- | --- |
| command | terminal, states, contract, configuration |
| interface | screen, flow, states |
| optimisation | measure, terminal |
| library or API | contract, terminal |
| organisation or method | flow, plus an example artefact |

### Milestones, productivity, the wrap-up and Health

Work is not cut into periods (NF-100): no cycle, no kick-off, no budget per period, no order that fixes a scope in advance. Milestones say where the work is going; two reports say where it stands, **Wrap-up** every working day and **Health** on demand. "Daily" is retired for new reports; the existing `Daily` documents stay as they are. Wrap-up and Health decide nothing and write no ticket, project or status.

**Milestones are the objectives.** A delivery holds Linear **project milestones**. Each has an **outcome** in one sentence, a **done criterion** that can be checked, and a **target date** (Linear's own field). The first two are the `- Outcome:` and `- Done when:` lines of its description. A milestone may start without tickets: tickets are created as the work goes, each **estimated when it is created, before work on it starts** (section 3, Planned points). A milestone is done when its done criterion holds and all its tickets are `Landing` or `Done`; it is never reported as partly done, only as planned points done out of the planned points known so far. A milestone holds **at most 20 planned points**: once its tickets are known and they exceed 20, `nf-plan` splits it into two milestones. The target date of a milestone is a commitment of the same kind as a delivery's (section 3, Dates).

**Order and dependencies.** Between projects, Linear's project dependencies. Between milestones, **milestone B waits for milestone A** when a ticket of B is *blocked by* a ticket of A (Linear relations); inside a project, milestones go in their order unless the relations say they are independent. This is the order of work; nothing else fixes it.

**Productivity.** The productivity of a working day is the planned points of the tickets closed (`Landing` or `Done`, from their first entry into either) that day, divided by the agent hours consumed that day: the active time of the sessions (`scripts/session-facts`, section 8). The **planning value** is the median of the last 15 working days with at least one ticket closed, with its interquartile range; with fewer than three such days it is labelled **provisional**. Days not worked (the calendar, below) are not working days. Measured points are never used for it: they come from time, and dividing them by time would be circular. Tokens are not part of the effort: they enter only the bill of Health. The planning value feeds Health and the forecast of milestone dates: the agent hours that the planned points remaining of a milestone take at that productivity.

**The wrap-up** (NF-100 point 4, from the daily of NF-67 and NF-83) is made **every working day** by `nf-wrapup`, at the end of the day, for the team or, for the content that has a scope, one project, or on request. It keeps the content of the daily that NF-100 names, without its decisions section: what was done, the agent hours and points closed, the day's productivity placed in the history of working days, where each active milestone stands against its target date, and what blocks. The gauges of the daily (health, speed, quality, debt), its trends and its state of the factory are not part of it: the gauges are those of Health, below. It **decides nothing and compares to no plan**: it says where things stand, never what to do and never whether a plan was held, and it has no section on the next day. It is never a substitute for the delivery proof, and changes no ticket, project or status.

It is a page built from `templates/wrapup.html`, with the art direction and the figure rules of the proof: every figure gives its source, its date and its scope, a gap is said, never drawn. It is in the language `Configuration` names (`Proof pages language`), published where it says (`Proof pages`). The page renders two data blocks, `fd` (the output of `scripts/factory-data`, unchanged) and `day` (the scope, the window, the tickets closed with their title, the facts that block, the highlights: no figure). Its sections are fixed and in this order so that wrap-ups compare: the day in one sentence and four figures; what was done, by milestone; the productivity of the day in the history of working days; the active milestones; what blocks; the highlights (went well, to watch, missing); the sources. Figures are computed by the script or counted from a list of the day, never typed.

**The formulas are fixed.** They belong to the method, not to the agent, and are the same at every wrap-up; a page that redefines one is wrong.

- **Scope**: the team, or one project. A team wrap-up counts every ticket of the team; a project wrap-up only those of the project.
- **Window**: the working day, from midnight to now in the team's time zone. Hours on the page are in that time zone. A day not worked has no wrap-up; a worked day without one is not caught up.
- **Points closed, agent hours and productivity of the day**: the entry of the day in `productivity.daily` of `scripts/factory-data`: the planned points of the tickets closed (`Landing` or `Done`) that day, the agent hours of that day, and their ratio. A day with no such entry says so in words, never a zero; points with no agent time read `not estimable`. Only tickets of kind `Task`, `Defect` or `Debt` are work.
- **The history**: the last working days of `productivity.daily` that have a productivity, as the planning value is taken over them (up to 15), beside the planning value (the median) and its interquartile range, `provisional` below three days, from `productivity.planning`.
- **Tickets closed**: the count of the tickets of the window listed under `closed`; each is placed under its milestone from the milestones of `fd`, and a ticket of no milestone is listed apart, its points in the day's total only.

**Milestones.** One line per **active milestone** (not done, with a ticket `In Progress` or closed in the window, or whose target date is within the next five working days), from `milestones` of `scripts/factory-data`: its project, outcome, done criterion, target date and the working days left, the planned points done out of the planned points known, the planned points remaining and the agent hours they take at the planning value, and what it waits for. The target date is shown, never judged: no verdict, no "late" or "on track". A figure the script could not compute is `not estimable` and says why, never a zero; a snapshot that could not be written is a gap said in the section.

**What blocks** is facts only: the tickets `Human` or `Problem`, the tickets blocked by an open ticket and by which, the decisions `In Review`, the milestones with no ticket yet and those with a ticket to estimate, which the section says in those words. It recommends nothing.

**Health, on demand.** `nf-health` reports on the factory over the last 15 days, in four needle gauges, vital signs with their trend over the 15 days, the projects against their dates, and the bill. It writes nothing but a page.

- **Gauges**: *objectives held*, the share of the milestones completed in the window on or before their target date, among the milestones completed in the window and those whose target date fell in it and are not completed; *pace*, the productivity of the window (planned points closed over agent hours, over its working days) over the planning median, capped at 1; *debt*, the `Defect` and `Debt` tickets closed over those created in the window, at most 1 (1 when none was created and some closed, `n/a` when nothing of either); and *health*, the mean of these three and of the success rate of the CI workflow on the default branch over the window. A gauge that is `n/a` leaves the mean and the page says so. Zones of every gauge: 0 to 0.4 pale pink, 0.4 to 0.7 amber, 0.7 to 1 emerald.
- **Vital signs**: the current value and the trend over the window of the productivity, the objectives held, the CI success, the open debt (`Defect` and `Debt` tickets not closed), the share of reviews valid in round 1, and the cost per point when the bill is measured.
- **Projects against their dates**: for each project `In Progress` with a target date, its planned points done, and the points that the straight line of the working calendar says should be done today.
- **The bill**: the tokens per model, read from the transcripts, priced with the **price per model** table of the `Calibration` document. A model with no price has its tokens shown and its cost said **not measured**; the total says how many models are unpriced. Never a cost from memory.

Each wrap-up is also a Markdown document of its own, for agents and for search, in the drive of the team's **`Wrap-ups`** system project (name `Wrap-ups`, label `system`, no target date, no issues; section 3, System projects). It is built from `templates/wrapup-document.md` and titled `Wrap-up · scope · YYYY-MM-DD` (scope `Team FOR`, with the team's key, or the project's short name, as in the index; a second wrap-up of the same scope and day adds the time); the documents titled `Daily · ...` made before stay as they are. Its first line links the page; it holds as text the headline, the figures of the day, what was done, the history of the productivity, the active milestones with the labels the scripts print, what blocks, the highlights and the sources. It says nothing the page does not, and the page nothing it does not.

The same drive keeps the **`Wrap-ups`** index (`templates/wrapups.md`): one table, newest row first, with the date, the scope, the window, the points closed, the agent hours, the productivity, the one-sentence headline and the link to the page. A wrap-up adds its row in the same step as the page and its document. `nf-wrapup` creates the project and the index when they are missing.

**The working calendar.** The `Allocation` document of the `Planning` system project holds only the working calendar (NF-78 point 2): the working weekdays, the days off, the days skipped and the time zone. A day that is not worked is not a working day: it counts neither in productivity, nor in the straight line of a project's planned-to-date, nor in the working days left to a milestone. The allocation of shares per project, the cockpit simulator, the pilot order and `nf-pilot` are retired (NF-78 points 1, 3, 5, 6 and 7, NF-100): milestones with target dates replace them.

## 5. Research: studies, spikes and benches

Research is work like any other: framed before it runs, recorded as it goes, closed by a result a person can use. Three shapes, from the widest:

- a **study** is a delivery of type `Study` that answers the questions of an initiative (section 3, The chain);
- a **spike** answers one question: can it be done, how much, what should it look like;
- a **bench** chooses between options, with measures. A bench often follows a spike that showed the options are feasible.

What is learnt and worth keeping, whatever produced it, is a `Research: ...` document in the drive of the project that produced it (NF-48). The project's `Delivery summary` summarises its research. The team's drive keeps one index, the document `Research` (`templates/research-index.md`): one line per project that produced research, with its theme, its verdicts counted and a link to its `Delivery summary`, and one line per research document born outside any delivery. When a delivery that produced research ends, planning adds its line in the same step as its `Delivery summary`. The team's drive holds nothing else of the research.

### The study

A study is a project with the label `Study`, in the initiative whose questions it answers. Its exit criteria are those questions, one checkbox each, answered when the spike or bench that carries it is `Done`. It may run beside the active delivery (section 3). When it ends, its `Delivery summary` lists each question with its verdict, its `Research` document and the decisions or pitches it feeds, then the `Feature` deliveries it proposes (`templates/delivery-summary.md`). Its decisions are proposed with `nf-decide`; the owner accepts them as any other.

### The spike

A spike is an issue of kind `Spike`, described from `templates/spike.md`:

- **one question**, and the hypothesis it tests;
- its **type**, in its details: `feasibility` (can it be done, at what cost, under which conditions), `measure` (how much, where does the time go) or `concept` (what should it look like: a prototype, a mock-up, screens; the one a `Feature` delivery's `Design` milestone holds for a visible interface, section 3, The design gate);
- a **baseline**: the status quo or a named alternative, so that the spike can conclude "change nothing";
- its **criteria**: gates that pass or fail, and measures with a metric and a threshold;
- its **protocol**: what is built, on which data, how many runs, what is measured;
- its **budget**, the timebox, in minutes of agent time; past it, the spike ends with what it has.

The rules:

1. **Criteria are fixed before the run.** A spike is `Todo` once its question, baseline, criteria and budget are written; in `hitl` mode the owner approves the criteria first. From `In Progress` on, its description is not edited: a criterion that proves wrong is a finding, written in the result, never a silent change.
2. **A spike changes no product code.** Its code lives on the branch `spike/<ID>-slug`, linked from the issue and never merged. Files that are not text (screens, recordings) are committed there and linked by commit.
3. **Every number comes with its environment**: the machine, the system, the versions of what was measured, the number of runs. A judgement (an estimate of effort, a risk) is called a judgement.
4. **A spike ends with a verdict**, its `Verdict` label: `confirmed` (the hypothesis holds), `conditional` (it holds under conditions, listed; each becomes a ticket in `Triage` or a proposed decision, *related to* the spike), `refuted` (it does not hold), `inconclusive` (the data cannot say; the result names what would settle it).
5. **Its result is a `Research: ...` document in the drive of the spike's project**, of kind `spike` or `concept`, from `templates/research.md`: the verdict first, then what was verified, the measures with their environment, the findings, and what the numbers do not show. The **Done** comment gives the verdict and cites the document.
6. **A spike run outside the method may be recorded afterwards.** Its description says `Recorded afterwards`, its criteria are marked as set afterwards, and it never claims they were fixed before the run.

A spike is worked like a ticket (claim by its branch, **Started**, **Progress**, **Done**), by the skill `nf-spike`, with no pull request: its **Done** names the branch and the commit instead.

### The bench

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
4. the ticket does not serve the active delivery, and is not a one-shot fix without a project (section 3);
5. a targeted review still blocks after one round of fixes;
6. the change needs a security trade-off, or accepts a risk;
7. in `hitl` mode, the work reaches the decision the ticket names.

It also stops, with `Problem`, when the `Budget` is exceeded (section 4), and stops altogether when Linear cannot be written (`protocol.md` section 5).

Going outside the `Scope` is not a reason to stop. If the work needs it, do it, and name it with its reason in the **Done** comment. Whoever checks the ticket before the merge compares the diff with the scope (section 10).

## 7. The targeted review

A second, fresh session reviews the ticket only when it carries a review label:

- `review:fs`: paths, archives, links, file deletion or overwriting;
- `review:secrets`: credentials, tokens, anything that could print or send them;
- `review:input`: parsing data that comes from outside;
- `review:concurrency`: locks, caches and their keys, processes, parallel runs;
- `review:contract`: a public API, a format or a schema that others rely on;
- `review:data`: anything that can lose or corrupt user data;
- `review:merge`: a landing that resolved a conflict in code, beyond lockfiles, generated files, a changelog or a version (section 10, The landing). `nf-land` sets it when that happens; the reviewer checks that the merged result keeps the acceptance of both deliveries, under the same rules as every targeted review (`review.md`, NF-112).

The procedure is in `review.md`: one pass aimed at the riskiest invariant the ticket names; a finding blocks only with a test that fails on the reviewed commit, and a defect in the ticket's own work blocks as `review.md` says (section 3, Findings); one second round of fixes; then a human decides. Without a trigger there is no review: CI, the checklist and the audit are enough.

## 8. Telemetry: the end of the Done comment

The **Done** comment of a ticket ends with labelled facts that a program can read (`templates/comments.md`), so that an orchestrator decides without reading prose and planning can count:

```text
Not verified: Windows paths. New tickets: FOR-31.
Updates: Product, row `config includes` finished (~). Proof owed: config includes.
Time: 42 of 60 min. Cause: none.
```

The last line is always there; the others only when they have something to say (a missing one means none).

- `Not verified`: what was not checked.
- `Outside the scope`: the changed files outside the areas, with why, and tests changed after their commit.
- `New tickets`: identifiers of the tickets created while working it.
- `Deliverables`: documents produced, each `title (drive)`.
- `Updates`: the entries of the ticket's delta to `Product` or `Architecture`, owed until `nf-land` applies them after the merge (section 3, The delta), and `Proof owed: <feature>` when a feature was finished or changed.
- `Time`: agent time, all sessions together, against the budget, and the number of sessions when there was more than one. Over the budget, the ticket did not close in this comment: it was handed over first.
- `Late finds`: only on a landing ticket: each failure of the heavy tier, with the gate, the ticket that introduced it and the tickets merged after it on the same files; `none` when the heavy tier passed at once (section 10, Two tiers of checks).
- `Cause`: what cost time: `contract`, `infra`, `scope`, `review-loop` (a second round of review counts in `Time` and has this cause), `none`.

With a review, the comment also names the verdict (`Review: valid (fs)`). When a delivery lands, `nf-land` reads these lines for every ticket of the delivery. If a cause repeats, it proposes a decision to change the method.

### The session report

Every agent session ends with a report, made by `nf-session` as the last step of `nf-run`, `nf-review` and `nf-plan`: a **Session** comment on the ticket and one row in the day's document `Sessions · YYYY-MM-DD`, in the drive of the team's **`Sessions`** system project (name `Sessions`, label `system`, no date, no issue; section 3, System projects). The comment is the full report of one session; the row is the same session in the table that a daily reads to show the state of the factory.

**Who writes what.** The figures (model served and requested, start, end, model calls, tokens, tool calls, errors, retries, refusals, compactions, and from GitHub the pull request's outcome, commits with a failed CI, tests before code, files outside the areas, template headings) are measured by the script `scripts/session-facts` from the session's transcript and from GitHub. The agent writes only the **Brief** line, two or three lines of plain text, and a signal the script cannot establish stays `unknown`. A signal that does not apply to the session reads `n/a` and is not counted as unknown: the compactions of a sub-agent session (its transcript holds no `system` record, so none could be read), and "tests before code" when the pull request changes no code, only text such as Markdown, templates (`.html`) or data files, so that there is no test to write first. The agent is the one party that cannot be trusted to measure itself: a figure from the agent would be an opinion about its own work that no one can check, and it would turn the report into a thing to optimise. So the agent runs the script, copies its output, and says what it did in words; it never states a time, a count, a cost or a quality. A **Fingerprint** (12 hex digits of the SHA-256 of the report's lines) is in the comment and in the row, so that one can be found from the other and a report altered after the fact is seen.

**One row, appended.** The row is appended to the day's document and never written by rewriting the table: sessions run in parallel, and a rewrite would lose the row of another. The document is created by the first session of the day, from `templates/sessions.md`, and so is the `Sessions` project, if missing. The formats are in `protocol.md` section 3, The session report.

### Planned and measured points

A work ticket has two figures, in two places (NF-75 point 15). Its **planned points** are the Estimate field, set by planning before the ticket is worked (section 3, Planned points). Its **measured points** are the **Points** comment, posted by `nf-session` when the session that closes the ticket ends, after its row: the one line of `scripts/ticket-points`, unchanged, computed from the Active, Errors and Red CI cells of the ticket's coder and reviewer rows, the review rounds held and the current version of `Calibration`. As for the session report, no figure comes from the agent. A ticket with a row whose `Active` is `unknown` gets no **Points** comment, and its **Session** comment says why. The formula, its version and the anchors are in `Calibration` (section 3, System projects); the format is in `protocol.md` section 3, The points comment.

A report is never an evaluation of the agent or of the ticket: it moves no status, and no gate reads it. It is read by people and by the wrap-up.

## 9. The checks

- There is no script. `nf-setup` writes and checks the section of `AGENTS.md` and the team; `nf-audit` reports a missing section, or a part of the method found in the repository (rule A2).
- **`nf-audit`** compares Linear with git and GitHub: every rule of `protocol.md` section 7. It cannot run in CI (it needs the agent's connector); it runs at each orchestrator cycle, at the end of each ticket and of each delivery.

## 10. Orchestration, delivery branches and landing

A delivery is the unit that lands on the default branch; a ticket is the unit of work (NF-111, which replaced the single merge rule and "parallel only on separate scopes" between deliveries).

### Delivery branches

When the owner starts a `Foundation` or `Feature` delivery, planning (`nf-plan`) creates its branch `delivery/P-FOR-3-<slug>` from the default branch with an empty commit `chore: start P-FOR-3`, pushes it, and in the same minute opens its **delivery pull request** into the default branch, as a draft, its title the final one in Conventional Commits ending with the project's identifier (`feat: a person can sign in (P-FOR-3)`), its body listing the delivery's tickets. The tickets of the delivery branch from it and their pull requests target it. A `Study` has no branch. A standalone ticket (section 3, one-shot fix) branches from the default branch and targets it.

### Running tickets in parallel

An orchestrator is an agent that runs tickets through other agents (skill `nf-orchestrate`). It may run several tickets at once because of three rules:

- **The branch is the lock.** A ticket is taken once its branch exists on `origin`. The agent pushes the branch before anything else; git refuses to create a branch that exists, so the first push wins and the other agent stops. The pattern is in section 2. A landing ticket pushes no branch: its lock is its status (The landing, below).
- **Parallel only on separate scopes, inside a delivery.** Two tickets of the same delivery run at the same time only if their scopes and areas clearly concern different parts of the code, and neither is *blocked by* the other. In doubt, one after the other. A scope that turns out to overlap costs a merge of the delivery branch, not a broken record. Tickets of **different deliveries** run at the same time whatever their scopes: each delivery has its branch, and their overlap is resolved when the second one lands.
- **Main must be green.** If the default branch's CI is red, the next ticket is the one that makes it green. Only a landing or a standalone ticket writes the default branch, so a landing is the first suspect.

**The scope check.** Before a merge, someone other than the agent that coded compares the files the pull request changes with the ticket's scope and areas, and with the **Outside the scope** line of its **Done** comment: the reviewer when there is a targeted review, the orchestrator otherwise, the owner when they merge. A change outside the scope that is small and justified passes; one that is large or unjustified is not merged by the orchestrator and goes to the owner.

### Two tiers of checks

- **The light tier** runs on a pull request into a delivery branch, so that tickets follow one another fast: what is fast, and what a later ticket would build on (a secret pushed is published, a dependency or a generated contract is built upon): the hooks, format, lint, types, generated code, import rules, the tests the change touches, secrets, the dependency review, the pull request title. Locally it is the light check `AGENTS.md` names.
- **The heavy tier** runs on a pull request into the default branch that is not a draft: a landing, or a standalone ticket. It is everything light plus the whole test suite, the build, static analysis and the other slow gates. Locally it is the repository's full check.

A repository whose CI does not yet tell the two apart runs everything on every pull request: slower, never weaker. **Late finds** are measured: the **Done** of every landing ticket has its `Late finds` line (section 8); when two landings in a row of a team have a late find that a light check would have caught and that later tickets built on, `nf-plan` proposes a decision that moves that check to the light tier.

### The merge rules

**Into a delivery branch.** The orchestrator may merge a ticket's pull request alone when the ticket is `afk`, has no review label, is `Landing` with its **Done** comment, the light tier is green, and the scope check passes. The owner merges everything else: `hitl` tickets, reviewed tickets, and changes that are not tickets.

**Into the default branch.** Only two kinds of pull request target it: a delivery's, merged by its landing, and a standalone ticket's, merged by the rule above with the heavy tier in place of the light one. The landing agent may merge its delivery alone when the owner has taken the delivery pull request out of draft, the heavy tier is green on its head, the default branch is merged in with no conflict left, every other ticket of the delivery is `Landing` and merged into the branch, and the landing ticket has no review label; the owner merges a landing that was reviewed. Merges into the default branch are squashed.

Whoever merges, a **Merged** comment records it on the ticket (`nf-audit` writes it when the owner merged); a delivery's merge is recorded on its landing ticket.

### The landing

Every `Foundation` or `Feature` delivery has one **landing ticket**: kind `Task`, label `delivery-landing`, titled `Land P-FOR-3 on main`, created by planning with the delivery, in its last milestone, *blocked by* every other ticket of the delivery, with a `Budget` (60 minutes by default) and planned points like any work ticket. Its branch is the delivery branch and its pull request the delivery pull request. At most one landing ticket of a team is `In Progress`, `In Review`, `Human` or `Problem` at a time: landings reach the default branch one after the other, each on top of the last.

**Entering landing is an owner-only move**: the owner takes the delivery pull request out of draft, which starts the heavy tier. The orchestrator asks for it in its digest once every other ticket of the delivery is `Landing` and its exit criteria hold on the branch. The Linear service has no project status beyond the five of section 3, so the delivery stays `In Progress` while it lands; its landing ticket and its **Landing** update say it is landing.

A fresh session works the landing ticket with `nf-land`. It merges the default branch into the delivery branch and resolves the conflicts; loops on the heavy tier until it is green; merges the delivery; then, on the default branch at the merge commit, does the end of the delivery: the deltas its tickets owe, the feature proofs and the delivery proof (section 4, The proof), **Landed** on each ticket of the delivery, the drive, the `Delivery summary`, the indexes, the version and changelog where the repository writes them in a file (NF-44: once per delivery, not per ticket), the **Completed** updates and the project `Completed`.

**What the landing resolves alone**: a conflict where both sides' intent can be kept (both changes applied, lockfiles and generated files regenerated, a rename followed, a changelog or a version merged), and a heavy-tier failure it can fix within the delivery's scope and its budget. **What it does not**: a conflict where the two deliveries cannot both hold (one removes or changes what the other relies on, two accepted decisions disagree, a contract's meaning differs) is a design choice: a decision (`nf-decide`), a **Blocked** comment and the landing ticket `Human` (section 6). A failure that needs new work, or a security trade-off, becomes a ticket of the delivery that *blocks* the landing ticket. A landing that resolved a conflict in code, beyond lockfiles, generated files, a changelog or a version, gets the label `review:merge` (section 7).

**Landing a ticket.** A ticket is landed when its work is on the default branch with the records it changes true. A **ticket of a delivery** is landed by its delivery's landing: once the delivery is merged, the landing ticket applies the delta that ticket owes, makes its proofs, comments **Landed** on it and sets it `Done`. A **standalone ticket** is landed by `nf-land` after its own merge into the default branch: **Merged** if it is missing, its delta applied with **Delta applied**, **Landed**, `Done`. The landing ticket itself needs no **Landed**: it closes straight into `Done`, on the default branch with its aftermath applied. Every other ticket closes into `Landing` (`nf-run`) and stays there until it lands: a ticket of a delivery until its delivery is merged, a standalone ticket until `nf-land` lands it, at most one working day after its merge (audit T17). A ticket `Done` whose pull request is not merged, or that has no **Landed**, skipped its landing (audit T18).

Everything that waits on a person (tickets `Human` or `Problem`, decisions `In Review`, blocking questions, deliveries ready to land) is in the view *Waiting on a human* or in the orchestrator's digest, sent as one message; the orchestrator goes on with the rest.

## 11. The views

`nf-setup` creates these views, shared with the team, so that the owner sees the work without asking an agent. They answer the questions an owner asks of agents that work while they are away; what Linear already shows (all issues, my issues, the backlog, a project's page) is not repeated.

| View | Question | Filter | Display |
| --- | --- | --- | --- |
| *Today* | What is due today? | open, and due today or overdue, or `started` | board by status, by due date |
| *This week* | What is due this week? | open, and due within 7 days, overdue included | board by status, by due date |
| *Up next* | What will the agents take? | `Todo`, kind neither `Decision` nor `Bench` | list by project, by priority, with due dates |
| *Waiting on a human* | What waits on me? | `Human` or `Problem`; or kind `Decision` in `In Review`; or kind `Question` that *blocks* and is not closed | list by status |
| *At risk* | What is about to slip? | open and not a decision, and overdue or due within 2 days, or `started` and untouched for a day | list by project, by due date, oldest first |
| *Triage* | What was found and not sorted? | `Triage` | list, newest first |
| *Decisions* | What did we decide, what is proposed? | kind `Decision`, every status | list by status, latest first |
| *Research* | What are we learning? | kind `Spike` or `Bench`, every status | list by project, by status |
| *Landing* | What is closed and not landed yet? | `Landing` | list by project, oldest completion first |
| *Product roadmap* (projects) | Where are the deliveries? | the team's projects `Planned`, `In Progress` or `Completed`: neither drafts in `Backlog` nor `Canceled` | timeline by initiative, with progress, health, start and target dates |

**Open** means status type `backlog`, `unstarted` or `started`: `Triage` is the view *Triage*'s, and closed issues never appear in a view of open work. Every saved filter has an `and` group at its root, with `or` groups inside it: the service's web page drops a filter whose root is `or` and then shows the whole team (NF-51). A view of open work names the open status types in its filter and is displayed without completed issues (display `completed: none`); *Decisions* and *Research* are registers and show every status; *Landing* shows its one status, closed as it is. The project view is named after the product, *Nanofactory roadmap* for team Nanofactory, so that the roadmaps of several teams sit side by side; it is a favourite of the owner. The other views keep their short names.

Each view carries a description, which tells a person who opens it what it answers. `nf-setup` writes these, word for word:

| View | Description |
| --- | --- |
| *Today* | What is due today: open tickets due today or overdue, and every ticket in flight. Closed work never shows here. |
| *This week* | Open tickets due within the next 7 days, overdue included, by status. Closed work never shows here. |
| *Up next* | The queue the agents take from: tickets Todo, by delivery and priority. A ticket here has its acceptance, budget and scope written. |
| *Waiting on a human* | What waits on the owner: tickets Human or Problem, decisions In Review, questions that block a ticket. |
| *At risk* | Open work about to slip: tickets in the backlog, ready or in flight that are overdue or due within 2 days, and tickets in flight untouched for a day (a session may have died). Start these first. |
| *Triage* | What was found and not sorted yet; nf-plan sorts it, at the latest when the delivery ends. |
| *Decisions* | The register of decisions: proposed (In Review) first, then accepted, rejected and superseded. Only the owner moves them. |
| *Research* | What we are learning: spikes and benches by delivery, from framed to closed; a closed spike carries its verdict. |
| *Landing* | Tickets closed whose work is not yet on main with its records true. A ticket of a delivery waits here for its delivery's landing; a standalone ticket is landed by nf-land within a working day of its merge. |
| *Product roadmap* | The deliveries planned, active and completed on a timeline, grouped by initiative, with progress, health, start and target dates; drafts and canceled ones are left out. Each carries its type: Foundation, Feature or Study. |

A ticket *At risk* is not a drift: it says where to look. A ticket past its due date is started, cut or re-dated in writing (section 3, Dates); a session that died leaves its ticket `In Progress` and untouched; a finding that rots in `Triage` shows in the view *Triage* and is reported by `nf-audit` (Q1).

## 12. What Nanofactory leaves out, on purpose

- **A second record.** Nothing of the work is mirrored in files: Linear is the record, git holds the code.
- **A grouping above the ticket.** The ticket carries its own brief, and the delivery is the grouping: rounds stay short and tickets close as soon as their acceptance holds.
- **Numbers of our own.** Linear numbers every issue and project; we number nothing ourselves.
- **Portability.** Nanofactory is a framework of its own; it no longer follows the Minifactory model.
- **A server or a CLI.** The agent's connector and the skills are enough; a check that needs Linear is a skill (`nf-audit`), not a CI job.
- **Sessions, leases, timers, health scores, cost optimisation, releases**: the branch claim, the budget, the telemetry lines and a changelog stand in for them.
