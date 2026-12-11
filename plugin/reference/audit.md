# The audit

## The checks

- **`nf-audit`** compares Linear with git and GitHub by every rule of What `nf-audit` checks.
- It cannot run in CI, since it needs the agent's connector.
- It runs at each orchestrator cycle, at the end of each ticket and at the end of each delivery.

## What `nf-audit` checks

- Each rule has an identifier, used in the **Audit fix** comment and in the audit's output.
- Each row names, in parentheses, the section that holds the rule it checks; the row says only what the audit looks for.
- **Fix** means the audit may fix the drift alone; otherwise it reports it.
- "Worked" means the ticket has a **Started** comment.
- The rules T apply to a spike as to a ticket, with three exceptions: T15 to T18 do not apply (a spike has no delta, no planned points and no merge, and closes straight into `Done`); S1 replaces T1; and T5 asks a spike's **Done** for its `Branch`, `Verdict` and `Research` lines instead of `Pull request`.
- The **cut-off** of a team is the date of the `Method version` line of its `Configuration` (`setup.md`, Where things are). The exemptions of G1, L1 and T18 read it; a team without the line has no cut-off, and those rules apply without exemption.
- Rules P1 to P8 concern deliveries and initiatives. A system project (label `system`) is not one: only P9 checks it.

| Rule | Drift | Fix |
| --- | --- | --- |
| A1 | The team lacks a status, a label, or the documents `Product` and `Architecture` that the method needs (`core.md`, Labels and Statuses; `delta.md`, The documents) | report (`nf-setup`) |
| A2 | The repository's `AGENTS.md` has no Nanofactory section naming the workspace and the team, or the repository holds a part of the method besides that section (`setup.md`, Where things are) | report (`nf-setup`) |
| A3 | The team's `Configuration` has no `Method version` line, or its version is older than `version` in the plugin's `plugin.json` (`setup.md`, Where things are) | report: missing, run `nf-migrate`, which places the team and writes the line; older, run `nf-migrate`, which applies the migrations between the two versions and rewrites the line |
| P1 | More than one `Study` is `In Progress` in the team (`delivery.md`, Initiative, pitch and delivery) | report |
| P2 | The active project has no update for a week while tickets of it closed (`dates-updates.md`, Updates and statuses) | report |
| P3 | A project or an initiative changed status (started, completed, canceled, paused) without an update after the change; or a project is `Completed` or `Canceled` while its initiative has no update since (`dates-updates.md`, Updates and statuses) | report |
| P4 | A status does not say the truth: a project `In Progress` whose tickets are all closed and whose exit criteria are all checked; a project `Completed` with tickets not closed; an initiative `Active` with no project open, or `Completed` with a project open (`dates-updates.md`, Updates and statuses) | report |
| P5 | A project of the team or its initiative has no summary, or an empty description (`delivery.md`, Initiative, pitch and delivery) | report |
| P6 | A delivery (a project of the team that is not a system project) has no `Delivery` label, or more than one; or the team has more than one `Foundation` (`delivery.md`, Initiative, pitch and delivery) | report |
| P9 | A project named `Wrap-ups`, `Sessions` or `Planning` has no `system` label; or a `system` project has a `Delivery` label, a start or target date, or an issue (`records.md`, System projects) | report |
| P7 | A project `In Progress` without a start date and a target date, or `Planned` without a target date; an initiative `Planned` or `Active` without a target date; or a target date passed while the project or initiative is open and has no update since (`dates-updates.md`, Dates) | report |
| P8 | A delivery is `Completed` with an **Updates** line in its description and an item of it not applied (a feature row, its proof page missing or `owed`, a term, a section of `Architecture`); or its `Delivery summary` has no `Updates` section (`proof.md`, The proof: the end of a delivery or an initiative). A delivery with no **Updates** line is exempt | report |
| K1 | An issue has no `Kind` label, or two (`core.md`, Labels) | report |
| T1 | A ticket is `Todo` or later without a project while it is not a one-shot fix (`ticket.md`, Ticket, points and sub-issues), or without the `Budget` and `Scope` of its details, or without an acceptance | report |
| T2 | A ticket's branch exists on `origin` and the ticket is `Backlog` or `Todo`: a claim not recorded (`work.md`, Order of operations with git) | report |
| T3 | A ticket is `In Progress`, `In Review`, `Human` or `Problem` without **Started**, or without its branch on `origin` (for a landing ticket, its delivery's branch) while its **Started** does not say `Branch: none, Linear only`; or it is `In Progress` and its last agent comment is **Handed over** with no **Resumed** after it (`work.md`, Sessions and Order of operations with git) | report |
| T4 | A ticket is `Human` and its last agent comment is not **Blocked**, or `Problem` and it is not **Handed over** (`work.md`, When to stop and ask) | report |
| T5 | A worked ticket is `Landing` or `Done` without a **Done** comment holding its `Pull request` line (a link, or `none, Linear only` for a ticket of Linear records only: `work.md`, The pull request body), its `Time` and its `Cause` (`telemetry.md`, Telemetry: the end of the Done comment); or its branch has commits and it has no pull request (`work.md`, Order of operations with git) | report |
| T6 | A ticket's **Done** names files outside the scope without a reason, and the orchestrator merged it (`landing.md`, Running tickets in parallel) | report |
| T7 | A ticket's pull request is merged and the ticket has no **Merged** comment (`work.md`, Order of operations with git) | **fix**: write **Merged**, by the owner, with the merge commit |
| T8 | A ticket's pull request is closed without merge and the ticket is `Landing` or `Done` | **fix**: **Handed over** with the reason, status `Problem` |
| T9 | A ticket is `In Progress` while a ticket it is *blocked by* is not closed (`Landing` or `Done`) | report |
| T10 | A ticket's `Decisions` names an issue that is not a `Done` decision (`ticket.md`, A. Before a ticket is `Todo`) | report |
| T11 | A ticket's **Done** says CI `pending` or `red` and CI is now known | **fix**: **Progress** saying the CI result; if red, status `Problem` |
| T12 | A deliverable cited in a **Done** is not found in the drive named; or a ticket's work edited a project or team document it did not create, other than `Product` and `Architecture` through its delta (`records.md`, Drives) | report |
| T13 | A ticket with sub-issues was worked itself, or is `Done` while one of its sub-issues is neither `Landing` nor `Done` (`ticket.md`, Ticket, points and sub-issues) | report |
| T14 | A ticket is `Todo` or later and not closed, without a due date; or its due date is passed and it has no **Progress** comment or **Blocked** after that date (`dates-updates.md`, Dates) | report |
| T15 | A ticket is `Done`, its **Done** has an `Updates` line other than `none`, and it has no **Delta applied** comment, or the entry it names is not in `Product` or `Architecture` (`delta.md`, Applying a ticket's delta). A ticket `Landing` is not checked: its delta is applied when it lands | report |
| T16 | A work ticket (kind `Task`, `Defect` or `Debt`) is `Todo` or later in a workspace that has the `Planning` project, and has no Estimate, an Estimate of 21, or no `Points` line in its details naming an anchor, with no `Planned afterwards` comment on it (`ticket.md`, Planned points) | report |
| T17 | A ticket of a delivery is `Landing` while its delivery is `Completed`; or a standalone ticket is `Landing` more than one working day after its merge into the default branch: its landing is late (`landing.md`, Landing a ticket) | report (`nf-land`) |
| T18 | A worked ticket is `Done` while its pull request is not merged (a ticket of Linear records only aside), or has no **Landed** comment (a landing ticket aside, and a ticket closed before the team's cut-off): it skipped its landing (`landing.md`, Landing a ticket) | report |
| S1 | A spike is `Todo` or later without a question, a baseline, criteria and a `Budget`; or its description was edited after it went `In Progress` (`decide.md`, Research: studies, spikes and benches, The spike, rule 1) | report |
| S2 | A spike is `Done` without exactly one `Verdict` label, or without a **Done** comment whose `Research` line names a document that exists; or its verdict is `conditional` and no ticket or decision is *related to* it (`decide.md`, The spike, rules 4 and 5) | report |
| S3 | A `Research: ...` document is in the team's drive while a project produced it; or a project that produced research is `Completed` without its line in the team's `Research` index; or the team has research and no `Research` index (`decide.md`, Research: studies, spikes and benches) | report |
| Q1 | A ticket has stayed in `Triage` past the end of the delivery during which it was created (`core.md`, Principles, 8) | report |
| Q2 | A `Question` that *blocks* a ticket is `Done` without an **Answered** comment (`events.md`, Events and their writes) | report |
| D1 | A decision is `Duplicate` without *duplicate of* | report |
| D2 | A decision was updated after it moved to `Done`: its `updatedAt` is later than its `completedAt` by more than the time of a **Delta applied** or **Amended** comment (`core.md`, Owner-only moves) | report |
| D3 | A decision is `Done` and has no **Delta applied** comment while its delta is not empty (`delta.md`, The delta) | report |
| F1 | A feature of `Product` is `finished` and its `Proof` cell is empty, or is `owed` while the ticket that set it is merged and its delivery is `Completed` (`delta.md`, Features) | report |
| F2 | A feature's proof is older than the last merge that changed it: a ticket merged after the commit its `Proof` cell names, whose **Done** `Updates` line names that feature (`proof.md`, The feature proof) | report |
| H1 | The `Wrap-ups` index in the `Wrap-ups` system project has a first table that is not the one of `templates/wrapups.md`: a column missing or out of order, a row with an empty cell or a `Page` that is not a link, or rows not newest first. No document at all is not a drift: the first wrap-up creates it (`reports.md`, The wrap-up) | report |
| H2 | A document titled `Wrap-ups`, `Daily · ...` or `Wrap-up · ...` is in the team's own drive, at the team's root, instead of the `Wrap-ups` system project (`records.md`, System projects) | report |
| R1 | A worked ticket (not a spike) is `Landing` or `Done`, completed after the `Sessions` project was created, and has no **Session** comment (`telemetry.md`, The session report) | report |
| R2 | A **Session** comment with a `Fingerprint` other than `unknown` whose fingerprint is in no row of the document `Sessions · day` of its start day in the `Sessions` project, the document or the row missing (`telemetry.md`, The session report) | report |
| C1 | The `Planning` system project lacks its document `Calibration` or `Allocation`; or `Calibration` has no section with a fenced JSON block that `scripts/ticket-points --calibration` accepts; or `Allocation` lacks its `Calendar` section (`records.md`, System projects; `telemetry.md`, The points comment; `reports.md`, The working calendar). Any other section of `Allocation` is not read and is no drift | report |
| Y1 | A milestone of a project `In Progress` has no target date, or no `- Outcome:` or no `- Done when:` line in its description; a milestone with no ticket is not a drift (`delivery.md`, The milestone) | report |
| Y2 | A working day of the calendar, after the creation of the `Wrap-ups` project, on which a work ticket was closed has no document `Wrap-up · ...` or `Daily · ...` dated that day in the `Wrap-ups` project (`reports.md`, The wrap-up) | report |
| Y3 | A milestone holds tickets with more than 20 planned points in all, or a work ticket of a milestone is `Todo` or later without an estimate (`delivery.md`, The milestone; `ticket.md`, Planned points) | report |
| G1 | A `Feature` delivery `Planned` or `In Progress` breaks its design gate (`design-gate.md`): no milestone named `Design` and no `Design:` line saying `none` or `settled by` in its details; or `Design` is not the first milestone; or a work ticket (kind `Task`, `Defect` or `Debt`) of the delivery is `Todo` or later while an issue of `Design` is open, or closed without an answer (a decision `Canceled` or `Duplicate` without a `Done` successor, a spike without its `Verdict` or `Research` document); or `Design: settled by` names a decision that is not `Done`; or a decision was accepted by an agent with an **Accepted under delegation** comment and no **Design delegated** comment of the owner on its project, or with a `Size` above S, the kind `process`, or outside a limit that comment adds. A delivery started before the team's cut-off is exempt | report |
| Y4 | The Linear project dependencies of the team's projects form a cycle: a project that waits, through one or more dependencies, for itself (`delivery.md`, Milestones, productivity, the wrap-up and Health) | report |
| L1 | A `Foundation` or `Feature` project `In Progress`, started on or after the team's cut-off, has no branch `delivery/<its identifier>-...` on `origin`, no open delivery pull request into the default branch, or no landing ticket (label `delivery-landing`, *blocked by* its other open tickets) (`landing.md`, Delivery branches and The landing) | report |
| L2 | More than one landing ticket of the team is `In Progress`, `In Review`, `Human` or `Problem`; or a landing ticket is `In Progress` while its delivery pull request is still a draft (`landing.md`, The landing) | report |
| L3 | A ticket of a delivery that has a branch targets another branch than its delivery's; or a pull request into the default branch is merged that is neither a delivery's (merged with its landing ticket `In Progress` or later) nor a standalone ticket's (`landing.md`, Delivery branches and The merge rules) | report |
| L4 | A landing ticket is `Done` without `Late finds` in its **Done**, or while a ticket of its delivery owes a delta (an `Updates` line) without **Delta applied**, or has no **Landed** (`landing.md`, Two tiers of checks and The landing) | report |
| H3 | A row of the `Wrap-ups` index, dated after the creation of the `Wrap-ups` project, whose `Page` has no document `Daily · ...` or `Wrap-up · ...` in the `Wrap-ups` project whose first line links the same page (`reports.md`, The wrap-up) | report |

The audit prints one line per drift, `RULE identifier: what is wrong → what to do`, and nothing when Linear is true.
