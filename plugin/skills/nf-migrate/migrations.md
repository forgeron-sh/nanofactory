# Migrations

The steps a repository and its team take from one version of the method to the next, one section per version. This file covers 0.6.0 and later. A repository or a team set up by an older version (a `.nanofactory/` or `work/` folder, copied `nf-*` skills, `nanofactory.toml`, issues labelled `Mission`) migrates first with the plugin at tag `v0.6.0`, whose `reference/migrations.md` and `nf-setup` cover 0.2.0 to 0.6.0:

```bash
claude plugin marketplace add forgeronsh/nanofactory#v0.6.0
claude plugin install nanofactory@nanofactory
```

## Markers of a version

A team whose `Configuration` has no `Method version` line is placed by these markers, read in Linear: its version is at least the highest one whose marker holds, with every marker below it holding too. A marker whose record the team does not have yet (no project, no `Product`) holds. The markers give a lower bound, never an exact version.

| Version | Marker |
| --- | --- |
| 0.21.0 | the team has the issue status `Landing` |
| 0.20.0 | the team's system project of wrap-ups, if it has one, is named `Wrap-ups` |
| 0.19.0 | the workspace's team NF has the system project `Planning`, with `Calibration` and `Allocation` in its drive |
| 0.18.0 | the workspace has the project label `system`, and the team's system projects carry it |
| 0.16.0 | the Features table of `Product` has the column `Proof` |
| 0.15.0 | `Configuration` has the lines `Proof pages` and `Proof pages language`, and the team has the document `Deliveries` |
| 0.11.0 | the team has the document `Research`, or no `Research: ...` document |
| 0.8.0 | every project of the team has a label of the group `Delivery` |

## From 0.24.0 to 0.25.0

The skill `nf-migrate` brings a team up to the plugin's version, and a team's `Configuration` says which version it follows (P-NF-30, decision NF-121). The migrations are now in `skills/nf-migrate/migrations.md`, read only by `nf-migrate`.

In Linear, once per team: run `nf-migrate`. It places the team by the markers of a version, applies what the sections below this one still ask, and writes the line `Method version: 0.25.0 (YYYY-MM-DD)` in `Configuration` (`setup.md`, Where things are). Until then audit rule A3 reports the team, and the exemptions of G1, L1 and T18 do not apply to it: the date of the line is the team's cut-off for them.

In the repository, once: if the method section of `AGENTS.md` lists the plugin's skills, add `nf-migrate` to the list, after `nf-setup`. A repository that cites `reference/migrations.md` repoints it to `skills/nf-migrate/migrations.md`.

From now on `nf-setup` writes the `Method version` line when it sets a team up, and `nf-migrate` rewrites it after each migration.

## From 0.23.0 to 0.24.0

The reference and the skills are rewritten simply, every rule kept (P-NF-29, decisions NF-121 and NF-120). The method section of `AGENTS.md` does not change.

What moved: `writing.md` exists again and holds the writing rules of the reference (the section From 0.21.0 to 0.22.0 below says it no longer exists; that was true of 0.22.0 and 0.23.0). The events table is in `events.md`, the reviewer's side of the targeted review in `reviewer.md`, and `reports.md` and `design-gate.md` have new headings. A repository or a Linear document that cites a heading of these files repoints it to the heading `METHOD.md` and the file now give, as in the migration to 0.22.0.

What changes in how a team works (NF-120), from this version, with nothing to create:

1. Only the owner edits the description of a ticket that is `In Progress`, `In Review`, `Human` or `Problem` (`core.md`, Owner-only moves).
2. A targeted review still `not_valid` after its second round ends the session with **Handed over** and status `Problem`; a person decides what follows.
3. Every non-blocking finding of a review is a ticket in `Triage`, created at once.
4. `nf-session` posts the **Points** comment when the ticket it closed is `Landing` or `Done`.

In Linear, once per team: tell whoever works the team's tickets of these four rules, and sort into `Triage` any non-blocking review finding of an open ticket that is not a ticket yet. Tickets, reviews and comments made before keep their form.

## From 0.21.0 to 0.22.0

The reference is split into a core and topic files (P-NF-27, decision NF-121). No rule changes, so nothing changes in how a team works, and the method section of `AGENTS.md` does not change: it names `plugin/reference/METHOD.md`, which is still the entry point and now the map of the files.

What moved: `protocol.md`, `writing.md` and `checklist.md` no longer exist, and the numbered sections of `METHOD.md` are gone. Their text is in `core.md` and the topic files that `METHOD.md` lists, one line each. A section is now cited by file and heading, as "`setup.md`, Where things are" for the old "METHOD.md section 2".

In a repository, once: search the files it keeps beside its code (notes, its own `AGENTS.md` beyond the method section, templates such as `forgeronsh/template`) for `METHOD.md section`, `METHOD section`, `protocol.md`, `writing.md` and `checklist.md`, and repoint each to the file and heading `METHOD.md` gives for it.

In Linear, once per team and optional: the same search in the documents that are still read (`Configuration`, `Architecture`, `Product`, the document and project templates made from `templates/`, whose comments now cite files and headings). Closed tickets, decisions and summaries keep their old citations as history: they name the version they were written under.

## From 0.20.0 to 0.21.0

Four changes: the design gate (NF-107, decision NF-109), the coder and the targeted review (NF-106, decision NF-112), delivery branches with their landing (NF-108, decision NF-111), and the ticket status `Landing` (NF-105, decision NF-110). Each repository and each team acts once, between deliveries if it can.

**The design gate** (NF-107, decision NF-109): a `Feature` delivery settles its design in a first milestone `Design` before its execution tickets. Nothing changes in the repository for it.

**The coder and the targeted review** (NF-106, decision NF-112): nothing to migrate. The rules apply from this version; a `Review` document written before keeps its old layout.

**A delivery lands on the default branch whole, from its own branch, through a landing ticket** (NF-108, decision NF-111). The delta of a ticket's work is no longer applied at its close: it is named in the `Updates` line of its **Done** and applied by `nf-land` after the merge into the default branch, by the delivery's landing for a ticket of a delivery, and by `nf-land` on the ticket itself for a standalone ticket.

**A closed ticket is `Landing` until it lands** (NF-105, decision NF-110): `nf-run` closes into `Landing`, and `nf-land` sets `Done` with **Landed**. Nothing changes in the repository for it; the scripts of the plugin already count `Landing` as done.

In the repository:

1. Name a light check in the `AGENTS.md` sentence that names the repository's check, when the repository has one that is faster than the full check (as `forgeronsh/linear` names `check:push` beside `check`). A repository that names only one runs it in both tiers; nothing else changes.
2. Optional until the template offers it (a TPL ticket): a ruleset on `refs/heads/delivery/*` like the one of the default branch, and a CI that runs the heavy jobs only on a pull request into the default branch that is not a draft. Without it, every pull request runs everything, which is slower and never weaker.

In Linear, once per workspace and once per team (`nf-setup` does the labels and the templates, `nf-plan` the rest, and each record is read back):

1. Create the workspace labels `delivery-landing` (plain) and `review:merge` (beside the other review triggers).
2. Update the project template `Delivery` from `templates/delivery.md`: it gains the `Design:` line of its details.
3. For each `Feature` delivery of the team that is `Backlog` or `Planned` (not yet started): add a first milestone `Design` holding its open design decisions, spikes and benches, with its `- Outcome:`, `- Done when:` and target date, and the line `Design: milestone` in its details; or write `Design: none,` and the reason, or `Design: settled by` and the projects or decisions that settled it. Its landing ticket is created when it is planned or started (step 4 for one already `In Progress`).
4. For each `Foundation` or `Feature` project `In Progress`: its design keeps its tickets as they are (audit rule G1 exempts a delivery started before 0.21.0; adding its `Design:` line is optional). If its tickets have all been merged into the default branch, finish it as before (its end, now made by `nf-land` without a merge). Otherwise give it its branch and its landing ticket: `delivery/P-FOR-3-<slug>` from the head of the default branch with the empty commit `chore: start P-FOR-3`, its draft delivery pull request into the default branch, and the landing ticket (kind `Task`, label `delivery-landing`, title `Land P-FOR-3 on main`, in its last milestone, *blocked by* its open tickets). Its open tickets move to the delivery branch: a ticket `Todo` simply branches from it; a ticket in progress changes the base of its pull request to the delivery branch (`gh api -X PATCH repos/{owner}/{repo}/pulls/{n} -f base=delivery/...`) and merges it in.
5. The deltas already applied by tickets closed before the migration stay as they are; a ticket closed after it leaves its delta owed, to its delivery's landing or, for a standalone ticket, to `nf-land` after its merge.
6. Create the issue status `Landing` in the team: type `completed`, placed before `Done` (`save_issue_status`, then `list_issue_statuses` to read it back). Do it before any ticket closes under this version: `nf-run` closes into it.
7. Create the view *Landing* of METHOD section 11, shared with the team: filter the status `Landing` (an `and` root), list by project, oldest completion first, with its description word for word. Read it back with `list_issues` and its `customView`.
8. Tickets already `Done` stay `Done`: audit T18 asks **Landed** only of a ticket closed after the status was created. A ticket of a delivery still open at the migration that closes after it goes `Landing` and is landed by its delivery's landing.

From now on `nf-plan` writes the `Design` milestone or the `Design:` line when it shapes a `Feature` delivery, and the branch and landing ticket of each `Foundation` or `Feature` delivery; `nf-next` makes no execution ticket `Todo` before the design gate holds; several `Foundation` or `Feature` projects may be `In Progress` (`nf-audit` P1 only counts studies); tickets of a delivery target its branch; the owner starts a landing by taking the delivery pull request out of draft; `nf-run` closes a ticket into `Landing` and `nf-land` lands deliveries and standalone tickets, setting their tickets `Done`; and `nf-audit` reports G1, L1 to L4, T17 and T18. The method section of `AGENTS.md` does not change.

## From 0.19.1 to 0.20.0

**`Dailies` is renamed `Wrap-ups`** (NF-103): the system project that holds a team's wrap-ups, and its index document, take the name of what they hold. Nothing changes in the repository, and no script looks a project up by its name. In Linear, once per team, renaming and never creating a new project or document beside the old one (`nf-setup` does it, and reads every record back):

1. Rename the team's system project `Dailies` to `Wrap-ups` (`save_project` with its `id`), and make its summary and description say that it holds the team's wrap-ups, written by `nf-wrapup`. Keep its label, its drive and every document in it.
2. Rename the index document `Dailies` in that project to `Wrap-ups`, and its heading `## Dailies` to `## Wrap-ups`. Keep every row of every table as it is.
3. Rename the document template `Dailies index` to `Wrap-ups index`, and update it from `templates/wrapups.md`.

The records keep their titles: `Wrap-up · Team FOR · YYYY-MM-DD` for a wrap-up, and `Daily · ...` for the dailies made before 0.19.0. From now on `nf-wrapup`, `nf-setup` and `nf-audit` (P9, H1 to H3, Y2) name the project `Wrap-ups`. The method section of `AGENTS.md` does not change.

## From 0.18.0 to 0.19.0

`session-facts` measures the active time of a session (NF-76): the Sessions row gains the column `Active` after `Duration`. Nothing changes in the repository. In Linear, once per team:

1. Update the document template `Sessions` from `templates/sessions.md`.
2. Change the table of the day's `Sessions · YYYY-MM-DD` document in progress, if there is one: add `Active` after `Duration` in the header and the separator, and `unknown` after the `Duration` cell of each existing row. Do it before the first session of 0.19.0 ends, because rows are appended and a 15-cell row under a 14-column header misreads. The documents of earlier days keep their 14 columns: a row says what it measured by its document's header.

From now on the Session comment's `Time:` line carries the active time and its idle cap. The method section of `AGENTS.md` does not change.

**Planned points** (NF-81, with NF-75 and NF-78). In Linear, once per workspace and once per team (`nf-setup` does it, and reads every record back):

1. Check that estimates are enabled on every team, on the scale 1, 2, 3, 5, 8, 13, 21 with zero not allowed.
2. In team NF only, create the system project `Planning`: name `Planning`, label `system`, no start date, no target date, no issues, a one-line summary. In its drive, create the document `Calibration` from `templates/calibration.md` (version v1, then the anchors: one or two tickets per value of the scale, from real tickets, with their planned and measured points) and the document `Allocation` from `templates/allocation.md` (the calendar asked of the owner; no share until the owner sets one). Other teams create nothing: they read the one of team NF.
3. Add the document templates `Calibration` and `Allocation`, and update the issue template `Ticket` from `templates/ticket.md` (its `Points` line).

From now on `nf-next` sets the Estimate of a work ticket and its `Points` line before `Todo`, and `nf-audit` reports T16 (a work ticket `Todo` or later without an estimate, at 21, or without its `Points` line) and C1 (`Planning` without its documents). A ticket made `Todo` before the `Planning` project exists is exempt from T16, and the tickets already done get their points afterwards, with a `Planned afterwards` comment, in the backfill. The method section of `AGENTS.md` does not change.

**The daily's points and decisions sections** (NF-83, with NF-75 and NF-78). In Linear, once per team: update the document template `Daily` from `templates/daily-document.md` (it gains the sections Points and position and Decisions for the next working day). Nothing else changes: `nf-daily` reads the `Allocation` document of the `Planning` system project and writes the planning snapshot itself, so a workspace without `Planning` gets a daily whose two sections say so as a gap. Dailies already made keep their sections. The method section of `AGENTS.md` does not change.

**Points comment** (NF-82, with NF-75). Nothing to create in Linear. From now on `nf-session` posts a **Points** comment on a ticket when the session that closes it ends, from the `Sessions` rows, the `Review` rounds and the newest `Calibration` version, so a team needs the `Planning` project of the previous step first: without a `Calibration`, no Points comment is posted. A ticket closed before this version has none and the audit does not ask for it; its points are the backfill's. The method section of `AGENTS.md` does not change.

**Milestones, the wrap-up and Health** (NF-93, decision NF-100; it replaces the pilot, the allocation shares and the daily decisions that NF-78 and NF-83 added earlier in this same version, so a team that never applied those steps skips them). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Give every milestone of a delivery that is `Planned` or `In Progress` an outcome and a done criterion in its description (`- Outcome:` and `- Done when:`, one line each) and a target date; create the milestones that a delivery lacks. A milestone may have no ticket yet: tickets are created as the work goes, each estimated when created. Where a milestone's tickets exceed 20 planned points, `nf-plan` splits it. Set the project dependencies between projects, and the *blocked by* relations between tickets of different milestones: the order of work is read from them.
2. Stop writing allocation shares. In the `Allocation` document of the `Planning` project keep the `Calendar` section; leave the `Shares` and `Applied orders` sections as they are, as history, and write nothing in them. Update the document template `Allocation` from `templates/allocation.md`. Stop applying pilot orders: `nf-pilot` and the cockpit simulator are retired.
3. Add the `Price per model` table of `templates/calibration.md` to the document `Calibration` (it is empty: the owner fills it, and `nf-health` says `not measured` for a model without a price).
4. **`nf-daily` is renamed `nf-wrapup`** (NF-97). The `Dailies` project, its index and its documents stay. From now on the wrap-up writes the same records with the title `Wrap-up · scope · YYYY-MM-DD`, without the decisions section, the gauges, the trends and the state of the factory; existing `Daily · ...` documents are left as they are. Update the document template `Daily` from `templates/wrapup-document.md` and rename it `Wrap-up`, and update the template `Dailies index` from `templates/wrapups.md`. In the `Dailies` index document, keep the old table as history under a heading `Before the wrap-up` and put the new table of `templates/wrapups.md` (columns Date, Scope, Window, Points, Hours, Productivity, Headline, Page) above it; the audit reads only the first table. Anything that named `nf-daily` (a scheduled task, a note) names `nf-wrapup`.

From now on a wrap-up is made every working day (`nf-wrapup`) and decides nothing, and `nf-health` reports on the factory on request. There are no cycles, no kick-off and no Pulse. Both skills are in this version; METHOD section 4 (Milestones, productivity, the wrap-up and Health) is their reference.

## From 0.17.0 to 0.18.0

Dailies live in a system project, each as a Markdown document that links its page (NF-69): nothing new at a team's root. Nothing changes in the repository. In Linear, once per team (`nf-setup` does the first two steps, and reads every record back):

1. Create the workspace project label `system` (plain, not in the `Delivery` group), then the team's project `Dailies`: name `Dailies`, label `system`, no start date, no target date, no issues, a one-line summary.
2. Add the document template `Daily` from `templates/daily-document.md`, and update the template `Dailies index` from `templates/dailies.md`.
3. Move the team's `Dailies` document, if it has one at the team's root, into the project: Linear cannot move a document between drives, so create `Dailies` in the drive of the `Dailies` project with the same table, point every link to it, then archive the original (METHOD section 2, Drives). Keep every row as it is. The dailies already made have no Markdown document: the audit asks for one only for a daily made after the project exists (H3). A team with no `Dailies` document does nothing: `nf-daily` creates the project and the index with its first daily.
4. Any other document titled `Daily · ...` at the team's root, if there is one, moves the same way.

From now on `nf-daily` writes, for each daily, the page, its Markdown document and its row in the project's index, and `nf-audit` reports P9 (a system project without its label, or with a date, a `Delivery` label or an issue), H2 (a `Dailies` document at the team's root) and H3 (a daily made without its document). P6 no longer asks a system project for a `Delivery` label.

**Session reports** (NF-70, with the script of NF-68). Each agent session now ends with a measured **Session** comment on its ticket and a row in the day's document `Sessions · YYYY-MM-DD`. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Create the team's system project `Sessions`: name `Sessions`, label `system`, no start date, no target date, no issues, a one-line summary. `nf-session` creates it, and the day's document, when they are missing, so a team that does nothing loses nothing.
2. Add the document template `Sessions` from `templates/sessions.md`.

From now on `nf-run`, `nf-review` and `nf-plan` end with `nf-session`, which runs `scripts/session-facts` (it needs `python3` and `gh`), and `nf-audit` reports R1 (a work ticket closed after the `Sessions` project was created, without a **Session** comment) and R2 (a **Session** comment whose fingerprint is in no row of the day's document). A ticket closed before the project exists is exempt. The method section of `AGENTS.md` does not change.

## From 0.16.0 to 0.17.0

A daily on request gives a team or a project a visual health report (NF-67). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Add the document template `Dailies index` from `templates/dailies.md`. Do not create the team's `Dailies` document: `nf-daily` creates it with the first daily, from that template.
2. Check that `Configuration` has the two lines `Proof pages` and `Proof pages language`: a daily is published where they say. A team that has none adds them (0.15.0).

From now on `nf-audit` reports H1 when the `Dailies` document has a table that is not the one of its template. Nothing is scheduled: a daily is made only when someone asks for one (`nf-daily`).

## From 0.15.0 to 0.16.0

Product and Architecture are updated when the work changes them, and each finished feature has a proof page (NF-66). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Add the column `Proof` to the Features table of the `Product` document: `| Id | Feature | Status | Since | Proof |`. Give each row a `Status` of `planned`, `partial` or `finished`. For each `finished` feature, make its proof page (`nf-plan`, Make a feature proof) and write its link, commit and date in the cell; or write `owed` there. Until a proof is made or listed as `owed`, `nf-audit` reports F1.
2. Add an **Updates** line as the last exit criterion of each delivery that is not completed (`Planned` and `In Progress`): `- [ ] Updates: ...`, naming the features, proofs, glossary terms and sections of `Architecture` it will update, or `none` (METHOD section 3). A delivery completed before 0.16.0 has none and `nf-audit` does not ask for it (P8).
3. Update the templates in Linear: the project template `Delivery`, the document templates `Delivery summary`, `Pitch` and `Product` (the Features table).
4. Check that `Configuration` has `Proof pages` and `Proof pages language`: feature proofs use them as delivery proofs do.
5. Read the new rule for tickets: a ticket whose work changes `Product` or `Architecture` applies the delta of its own work at close and names it in the `Updates` line of its **Done** (`nf-run`, Close). A ticket already in progress does the same at its close.

From now on, `nf-audit` reports T15, P8, F1 and F2.

## From 0.14.0 to 0.15.0

A delivery and an initiative end with a proof page, listed in the team's `Deliveries` index (NF-61); a ticket's pull request opens as a draft at its start (NF-62). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Ask the owner where proof pages are published and in which language, and write the two lines in the team document `Configuration`, creating it if the team has none: `Proof pages: <where, and who shares them>` and `Proof pages language: <the owner's language>`.
2. Create the team document `Deliveries` from `templates/deliveries-index.md`, with no line yet. The deliveries completed before this version keep their `Delivery summary` as it is; planning may add their line to the index, without a proof page, when the owner asks.
3. Add the document templates `Initiative summary` and `Deliveries index`, and update the template `Delivery summary` (its first line and its `Proofs` section).

From the next delivery that ends, `nf-plan` reruns its proofs on the default branch, builds and publishes its proof page, and adds its line to the index. A ticket started from this version opens its draft pull request in its first minute.

## From 0.12.0 to 0.12.1

Nothing changes in the repository. In Linear, once per team: filter the roadmap on the project status types `planned`, `started` and `completed`, with the team as a condition, and give it its new description (METHOD section 11).

## From 0.11.0 to 0.12.0

Work is dated from agent time and owner waits (NF-53). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. Give each open ticket in `Todo` or later of the active or a planned delivery a due date (METHOD section 3, Dates): today plus one working day per open ticket it is *blocked by*, in chain; for a ticket that waits on the owner, the day the owner is asked to act by. Tickets in `Triage` and `Backlog` get none.
2. Give the delivery in progress its start date (the day it went `In Progress`) and its target date (the latest due date of its tickets, within three working days); give each planned delivery a target date, and each initiative `Planned` or `Active` the target date of its last planned delivery. A date that changes is written in an update: the old date, the new one and why.
3. Update the document templates `Delivery summary` and `Pitch`, and the description of the project template if the team has one.
4. Rewrite the views *Today*, *This week* and *At risk* as METHOD section 11 says, filters and descriptions: an `and` root, the open status types, due dates, display `completed: none`. Give *Up next* and *Waiting on a human* the display `completed: none`. Read each back with `list_issues` and its `customView`: no closed issue.
5. Rename the view *Roadmap* after the product (*Nanofactory roadmap*), with its new description, and add it to the owner's favourites.

From now on, `nf-audit` reports T14 for an open planned ticket without a due date or past it without a word, and P7 for a delivery or an initiative without its dates.

## From 0.10.0 to 0.11.0

A research document lives in the project that produced it, and the team keeps one index (NF-48). Nothing changes in the repository. In Linear, once per team (`nf-setup` does it, and reads every record back):

1. List the team's `Research: ...` documents. For each one that a project produced (a study, or the delivery of the spike or bench whose **Done** names it), move it to that project's drive. Linear cannot move a document from one drive to another: create a copy with the same title and content in the project, point every link to it (the **Done** comments of the spikes, benches and tickets that name it) to the copy, then archive the original.
2. Leave in the team's drive only `Product`, `Architecture`, lasting guides and the research born outside any delivery.
3. Create the team document `Research` from `templates/research-index.md`: one line per project that produced research, linking its `Delivery summary`, and one line per research document left in the team's drive.
4. Add the document template `Research index` from `templates/research-index.md`, and update the template `Research`.

From now on, `nf-audit` reports S3 when a research document sits in the team's drive while a project produced it, or a completed project that produced research has no line in the index.

## From 0.9.0 to 0.10.0

Git holds only code (NF-45). Once per repository:

1. List the records of the work in git: studies, analyses, reports of spikes and benches, decisions, plans, white papers, architecture and product descriptions, notes (often under `docs/`, `research/`, `reports/`, `work/` or `design/`). README, `AGENTS.md`, CHANGELOG and the files a forge or a tool reads stay.
2. Move each one to the drive of its level in Linear (METHOD section 2): `Product` and `Architecture` for the team's descriptions, a `Research: ...` document for a study or a report, a decision issue for a decision. Fold a document into the existing one rather than create a second.
3. In one pull request, remove the files and every link to them, and write in its description the Linear document each one moved to. Raw outputs and harnesses go to the `spike/` or `bench/` branch they came from, never merged.
4. Update the `Work method: Nanofactory` section of `AGENTS.md` with the line of METHOD section 2 that says git holds only code.

Nothing changes in Linear.

## From 0.7 to 0.8.0

Nothing changes in the repository. In Linear, once per workspace and team (`nf-setup` does it, and reads every record back):

1. Add the label `Spike` to the group `Kind`, and the exclusive group `Verdict` with `confirmed`, `conditional`, `refuted` and `inconclusive`.
2. Add the exclusive project label group `Delivery` with `Foundation`, `Feature` and `Study`, and give every project of the team one; until then, `nf-audit` reports P6.
3. Add the issue template `Spike` (label `Spike`) from `templates/spike.md`, and update the document templates `Research` and `Delivery summary`.
4. Create the view *Research* of METHOD section 11 for the team, with its description.

A team may now have a `Study` `In Progress` beside its active delivery; rule P1 no longer reports it.

## From 0.6.0 to 0.7.0

Nothing changes in the repository. In Linear, issues labelled `Mission` left by 0.4 are no longer exempt from the audit: archive them, or accept the K1 drift the audit reports when one is in a project it reads.
