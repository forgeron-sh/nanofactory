# Changelog of Nanofactory

Up to 0.5.1, the versions of the Codebase layer `nanofactory`; since 0.6.0, of the Claude Code plugin.

## 0.26.0

Proposal, not released. Design documents frame a result, and are attached to a delivery or a ticket, also afterwards. Additive: nothing to migrate.

- **`designs.md`** and `templates/design.md`: a `Design: ...` document with a short `Brief` (goal, surface, structure, must, must not), the `Designs:` line that attaches it, and the form `Design: document` of the design gate.
- **`design-brief`** checks a design document and prints the `Brief` and `Out of scope` that `nf-run` and the reviewer read.
- **The skill `nf-design`** writes or attaches a design, and frames a research with `templates/research-plan.md`.

## 0.25.1

The release of 0.25.0. Its tag `v0.25.0` was made before `nf-migrate` reached `main`: it points at the commit of 0.24.0, and a protected tag cannot be moved. 0.25.1 holds what 0.25.0 says, with no other change. A team on the tag `v0.25.0` updates to `v0.25.1`; its migration is the one of 0.25.0.

## 0.25.0

`nf-migrate` brings a team up to the plugin's version (Nanofactory P-NF-30: NF-136, NF-137; decision NF-121). Every team acts once: migration in [`skills/nf-migrate/migrations.md`](skills/nf-migrate/migrations.md).

- **The skill `nf-migrate`** reads the team's `Method version` line, or places a team without it by the markers of a version; lists the migration steps between that version and the plugin's; checks which already hold; shows the owner the plan in three lists (automatic, for the owner, in the repository); applies the approved steps with every record read back; runs `nf-audit`; and writes the new `Method version` line. `nf-setup` and `nf-wrapup` hand an existing team, a record in an old layout and a repository older than 0.6.0 over to it.
- **The migrations leave the reference**: `reference/migrations.md` moves to `skills/nf-migrate/migrations.md`, read only by `nf-migrate`, with a new section Markers of a version. `METHOD.md` says where they are.
- **The `Method version` line** of a team's `Configuration` (`Method version: x.y.z (YYYY-MM-DD)`) is defined in `setup.md`, Where things are; `nf-setup` writes it when it sets a team up and `nf-migrate` rewrites it after a migration.
- **Audit**: new rule A3 (the line missing, or older than the plugin's version; fix: run `nf-migrate`). The exemptions of G1, L1 and T18, and the ticket already `Done` of `landing.md`, Landing a ticket, are dated from the line: its date is the team's cut-off, and a team without the line has no exemption.

## 0.24.0

Each rule is written once, simply (Nanofactory P-NF-29: NF-130, NF-131, NF-132, NF-133, NF-134; decisions NF-121 and NF-120). Every rule is kept, and four change by the owner's answers of NF-120. Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **`writing.md`** holds the rules the reference and the skills are written by: full sentences, one rule per line, tables, present tense, no history, exact names, a Why line only when needed, and how a rewrite is checked for drift.
- **`core.md` and every topic file are rewritten** by those rules, each rule kept once and pointed to from elsewhere; history and decision tags leave the reference (`migrations.md` aside), and the rules written as history read as present rules.
- **Topics split by side**: the events table moves from `work.md` to `events.md`; the reviewer's procedure and the `Review` document move from `review.md` (the author's side) to `reviewer.md`, which `nf-review` reads; `reports.md` is split into Productivity, The wrap-up, Health, The working calendar and Names not to use; `design-gate.md` into The Design milestone, The Design line and The gate. Every audit row and checklist line names the section of the rule it checks.
- **NF-120's answers**: only the owner edits the description of a ticket that is `In Progress`, `In Review`, `Human` or `Problem` (`core.md`, Owner-only moves); a targeted review still `not_valid` after its second round is **Handed over** and `Problem` (`review.md`, Rounds); a non-blocking review finding is always a ticket in `Triage` (`work.md`, Findings); the **Points** comment is posted when the ticket is `Landing` or `Done` (`telemetry.md`, The points comment).
- **Skills as steps**: each of the 14 `SKILL.md` bodies is what the skill is for, its inputs, what it reads, then numbered steps that name the action, the file and section that hold its rule, and the output. Rules found only in a skill move to their topic.

## 0.23.0

Each skill step reads only the topics it needs (Nanofactory P-NF-28: NF-126, NF-127, NF-128; decision NF-121). No rule changes. Nothing to migrate.

- **Routing per step**: `nf-run`, `nf-next`, `nf-plan`, `nf-land`, `nf-orchestrate`, `nf-decide`, `nf-spike`, `nf-bench`, `nf-audit` and `nf-setup` read `core.md` once at the start (`nf-audit` only its Fields and Owner-only moves); every step then names the topic files and sections it reads, at that step, or says it reads nothing new. No skill reads `METHOD.md` or a list of whole files up front.
- **Topic only**: `nf-review`, `nf-session`, `nf-health` and `nf-wrapup` read their topic without the core.
- **Measured** (NF-128, `Research: Real load of the skills on the split reference`, NF-118's protocol rerun on the routed skills, one run per skill): the tokens loaded before the first step fall from 62.8k to 14.9k for `nf-next`, from 59.8k to 13.3k for `nf-run` and from 47.7k to 17.0k for `nf-plan`.
- **Fix** (NF-119): `nf-next` step 8 sends a change of planned points through planning (`nf-plan`, re-estimate) with a comment, as `ticket.md`, Planned points says, instead of the retired `nf-pilot`.

## 0.22.0

The reference is a short core and topic files, with no rule lost (Nanofactory P-NF-27: NF-122, NF-123, NF-124; decision NF-121). No rule changes and no sentence is reworded. Repositories and teams that cite the old files act once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The layout**: `protocol.md`, `writing.md` and `checklist.md` are gone; their text and that of `METHOD.md` and `review.md` is moved word for word into `core.md` (principles, entities, labels, fields, statuses, owner-only moves, the binding rules of the write protocol) and sixteen topic files (`records.md`, `ticket.md`, `work.md`, `delta.md`, `landing.md`, `proof.md`, `delivery.md`, `design-gate.md`, `dates-updates.md`, `decide.md`, `review.md`, `telemetry.md`, `reports.md`, `snapshot.md`, `audit.md`, `setup.md`), plus `notes.md` for the sources of the writing rules. Only headings are new.
- **`METHOD.md` is the map**: what Nanofactory is, then one line per file of the reference. It stays the entry point a repository's `AGENTS.md` names.
- **References name a file and a heading** ("`ticket.md`, Writing it"), since the new files have no numbered sections. Every skill, reference file, template and plugin script is repointed; the reading lines of the skills name the topic files that hold what they used to read.
- **Checks of the move** (repository only, not in the plugin): `scripts/reference-links` fails on a reference in `plugin/` to a file or section that does not exist, and runs first in `scripts/lint`; `scripts/reference-inventory`, with `scripts/reference-map.json`, showed each of the 1074 units of the old files in exactly one new file, and is kept with its tests, which run it against the last commit before the move.

## 0.21.0

A `Feature` delivery settles its design before its execution tickets (Nanofactory NF-107, decision NF-109). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The design gate**: a `Feature` delivery's first milestone is `Design`. It holds a decision of kind `architecture` or `product` for each choice the delivery depends on, a `concept` spike for any visible interface it adds or changes, and a spike or bench for each question that needs trying or measuring. `nf-next` makes no `Task`, `Defect` or `Debt` of the delivery `Todo` until every issue of `Design` is closed with an answer. METHOD section 3 (The design gate, owner-only moves, Ticket, the `concept` spike) and section 4 (step 2) say so.
- **The `Design:` line** in a delivery's details says how its gate is met: `milestone`, `none` with the reason, or `settled by` the projects or decisions that settled it. A `Foundation` without a design question, a `Study` and a one-shot fix have no gate. `templates/delivery.md` carries the line.
- **Design runs one delivery ahead**: the `Design` of a `Planned` delivery may be worked while the active one executes; only its execution tickets wait for the owner's go and the gate.
- **Delegation**: the owner may write **Design delegated** on a project; under it, the agent that plans the delivery may accept its design decisions of `Size` XS or S and of kind `product` or `architecture`, each with **Accepted under delegation**. Protocol section 1 (comment kinds) and section 6 (what an agent never does) and `templates/comments.md` add both comments.
- **Audit**: new rule G1 (a `Feature` delivery without `Design` milestone or `Design:` line, `Design` not first, an execution ticket `Todo` before the gate holds, a `settled by` decision not `Done`, an acceptance under delegation outside its bounds). A delivery started before 0.21.0 is exempt. Checklists A and D, and the skills `nf-next`, `nf-plan`, `nf-audit`, `nf-spike` and `nf-decide` follow.

The coder proves each acceptance check on its whole class, and the targeted review verifies a block before it costs a round (Nanofactory NF-106, decision NF-112). Nothing to migrate.

- **Tests that prove what they claim**: the tests commit builds alone and each new test is seen failing for the reason its check gives; a check that says every, each, any or never is tested on each member it ranges over; a test that guards a fix is run on the code before the fix, in a worktree outside the repository with its own build folder; no assertion is weakened to get green. `nf-run` (Work) and checklist B say so, and each ✓ line of the **Done** comment names the test or command that proves it (`templates/comments.md`).
- **The targeted review** (`reference/review.md`, `nf-review`): the reviewer treats the pull request body, commits and comments as claims to check, attacks from outside the repository, looks for the other paths to the same effect, maps each acceptance check to its test, reads the history from the base and replays fix tests on the old code, and does not rerun what the repository's check runs.
- **What blocks**: a finding blocks only with a failing test from a realistic actor (normal use or plausible misuse; a crafted input only when the invariant names that adversary or it crosses a trust boundary to a dangerous operation), verified once more from a clean checkout before it is written, naming its class, one finding per cause. No blocking finding is a normal result.
- **The `Review` document** opens with `Verdict` and `Blocking`; each blocking finding gives why it blocks, evidence, actor, expected behaviour for the class, proof of done and non-goals. A second round is reviewed by a fresh session whose standard is the first round's blocking findings, on the fix diff only; a variant outside a finding's class is non-blocking. These rules hold for every targeted review.

A delivery lands on the default branch whole, from its own branch, through a landing ticket (Nanofactory NF-108, decision NF-111, harmonised with NF-110 and NF-112). Every repository and team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **Three levels**: a ticket is the unit of work, a delivery the unit that lands on the default branch, a release groups what has landed. A milestone is a step done on the delivery's branch and need not land alone; `Design` is the first of them (METHOD sections 1, 3 and 10).
- **Delivery branches**: when the owner starts a `Foundation` or `Feature` delivery, `nf-plan` creates `delivery/P-FOR-n-<slug>` and its draft pull request into the default branch. Several `Foundation` or `Feature` deliveries may be `In Progress` at once (audit P1 counts only studies); their tickets branch from and target their delivery's branch, and tickets of different deliveries run side by side whatever their scopes. A standalone ticket still targets the default branch.
- **Two merge rules and two tiers of checks**: into a delivery branch, the light tier (the light check `AGENTS.md` names); into the default branch, only a landing or a standalone ticket, with the heavy tier. Merges into the default branch are squashed.
- **The landing**: each `Foundation` or `Feature` delivery has a landing ticket (kind `Task`, label `delivery-landing`, `Land P-FOR-n on main`), started by the owner taking the delivery pull request out of draft. The new skill `nf-land` merges the default branch in, resolves the conflicts that keep both sides' intent, loops on the heavy tier, merges the delivery, then does the end of the delivery that `nf-plan` did: deltas owed, proofs, drive, `Delivery summary`, indexes, **Completed**. Its **Done** has a `Late finds` line. A conflict in code sets `review:merge`, reviewed under the rules of `review.md` like every targeted review.
- **Deltas after the merge**: a ticket's delta is never applied at close; it is named in the `Updates` line of its **Done** and applied by `nf-land` after the merge into the default branch, by the delivery's landing or, for a standalone ticket, by `nf-land` on the ticket after its own merge. The new comment **Landed** marks a landed ticket. `Product` and `Architecture` are written only by planning and `nf-land`. A closed ticket waits for it in the status `Landing` (below).
- **Audit**: new rules L1 to L4 (a delivery without its branch, pull request or landing ticket; two landings at once; a ticket targeting the wrong branch or a merge into the default branch outside a landing; a landing `Done` without `Late finds`, with a delta owed or a ticket without **Landed**); T15 waits for the landing. `nf-run`, `nf-orchestrate`, `nf-audit`, `nf-setup`, `nf-plan`, checklists B and D, protocol and `templates/comments.md` follow.

A closed ticket is `Landing` until its work is on the default branch with its records true, then `Done` (Nanofactory NF-105, decision NF-110, harmonised with NF-111 and NF-112). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The status `Landing`**: each team gets the issue status `Landing`, of type `completed`, placed before `Done` (`nf-setup`). `nf-run` closes a ticket into `Landing`; only `nf-land` moves it to `Done`, with **Landed**: each ticket of a delivery after the delivery's merge into the default branch, a standalone ticket after its own merge. The landing ticket closes straight into `Done`. `Done` now means: on the default branch, with the records it changes true.
- **Counted as done everywhere**: velocity, schedule, the wrap-up, Health, milestones, *blocked by*, sub-issues, the merge rule, the **Points** comment. The scripts `velocity`, `schedule` and `factory-data` count `Landing` with `Done`; the planning snapshot's `completed_at` is the first entry into a status of type `completed` (`stateHistory`), because the service resets `completedAt` on the move to `Done` (protocol section 8, `nf-wrapup`, `nf-health`).
- **Audit**: new rules T17 (a ticket `Landing` whose delivery is `Completed`, or a standalone ticket `Landing` more than one working day after its merge) and T18 (a worked ticket `Done` whose pull request is not merged, or without **Landed**); T5, T8, T9, T13 and R1 read `Landing` as closed; T15 is checked only on `Done`.
- **A view *Landing*** (METHOD section 11): the tickets closed and not landed yet. `nf-setup` creates ten views.

## 0.20.0

The system project of the wrap-ups and its index are named `Wrap-ups` (Nanofactory NF-103). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **`Dailies` is renamed `Wrap-ups`**: the team's system project that holds one Markdown document per wrap-up, and its index document, now carry the name of what they hold, the wrap-up, rather than of the retired daily. `nf-wrapup`, `nf-setup`, `nf-audit`, METHOD sections 2, 3 and 4, protocol (the wrap-up's records, P9, H1 to H3, Y2) and the templates `wrapups.md`, `wrapup-document.md` and `wrapup.html` follow; the document template `Dailies index` becomes `Wrap-ups index`. A wrap-up's document keeps its title, `Wrap-up · Team FOR · YYYY-MM-DD`, now spelled with the team's key in `wrapup-document.md` and METHOD as in the index; old `Daily · ...` documents stay as they are.
- `nf-wrapup` and `nf-setup` rename a project still under its former name rather than create a second one.

## 0.19.1

The measuring scripts read their inputs right (Nanofactory P-NF-23). Nothing to migrate.

- **`session-facts` with forced colours** (NF-72): its `gh` calls run without `CLICOLOR_FORCE` and `FORCE_COLOR` and with `NO_COLOR`; output from `gh` that is not JSON ends with one `session-facts:` line and exit 1, never a traceback.
- **`session-facts` finds the ticket's own transcript** (NF-73): it keeps the transcripts whose first user message names the ticket as its first ticket identifier, and falls back to every match when none does. `nf-session` step 1 states the rule.
- **`n/a` where a signal does not apply** (NF-74): compactions read `n/a` for a subagent transcript without a `system` record, and "tests before code" reads `n/a` for a pull request that changes no code and no test; `.html` counts as text. `n/a` is not counted as unknown. METHOD section 8 and `templates/sessions.md` say so.
- **`schedule` orders and dates right** (NF-101): equal priorities are ordered by the number of the identifier (P-CB-3 before P-CB-10); `--date-undated` never starts a project before an open project it depends on, across teams too, leaves it undated with a note when that dependency has no date, and exits 2 on a dependency cycle. Protocol section 8 marks `projects.depends_on` as read by `schedule`.

## 0.19.0

Work is measured in points and planned by milestones that are objectives; a wrap-up closes each working day and Health reports on the factory on request (decisions NF-75, NF-78, NF-92 and NF-100, which replaced NF-92's cycles, kick-off and Pulse and NF-78's pilot and allocation before release). The past tickets of CB and NF were given points afterwards in Linear (NF-89), with nothing to change in a repository.

`session-facts` measures the active time of a session, without its waits (Nanofactory NF-76, decision NF-75 point 4). One step in Linear: migration in [`reference/migrations.md`](reference/migrations.md).

- **Active time**: the sum of the intervals between consecutive timestamped records of the transcript that are at most the idle cap, 300 s unless `--idle-cap SECONDS` says otherwise; a longer interval is a wait (CI, a person, a pause) and counts zero. The `Time:` line of the Session comment now reads `start to end, duration, active X (idle cap N s), budget B`; the duration is still the whole span, waits included. No timestamp: `active unknown`.
- **`Active` column** in the Sessions row, after `Duration`: 15 cells, the fingerprint still the comment's. `templates/sessions.md`, `templates/comments.md` and protocol section 3 (The session report) describe it.
- Points, effort and the formula are not part of this change: the next tickets of NF-75 compute them from this figure.
- **New script `velocity`** (Nanofactory NF-79, after NF-75 and NF-78; nothing to migrate, no skill or method text uses it yet): reads a planning snapshot with `--snapshot FILE` and prints, as text or with `--format json`, per team and for the factory, the planned and measured points done per active day; Vmax (the 75th percentile of the last 10 active days with a total allocation of at least 0.5, from 5 days) or, before, `not estimable` with the provisional value (the mean); each active project's share and expected throughput; and the estimation bias (median log of planned over measured, share exact, share within one scale step) from 10 prospectively planned tickets, `not enough data` before. Each figure names what it is over and its label. Only `Task`, `Defect` and `Debt` count; a day off, a skipped day or a weekday not worked is never an active day; a project without a share gets an equal part of what the set shares leave of the total.
- **Protocol section 8, The planning snapshot**: the one definition of the snapshot (tickets, projects, initiatives, allocation per week and per day, working calendar) that every script of the delivery reads. `scripts/tests/test_velocity.py` fails when `velocity` reads a field the section does not list.
- The script never reads Linear: an agent writes the snapshot. The position of a project against its date comes with the next script.
- **New script `schedule`** (Nanofactory NF-80, NF-75 points 12 and 13, NF-78 points 1 and 2; nothing to migrate, no skill uses it yet): reads the same snapshot, through the reader and the figures of `velocity`, and prints one line per project `In Progress` and per initiative with a project `In Progress`: planned-to-date on a straight line in working days, done-to-date in planned points with the measured points beside, the variance in points and in days at the expected throughput, the required rate (a ticket `In Progress` counts three quarters; an infinite rate is said in words), the needed allocation against the project's own share, and the verdict `behind`, `on track` or `ahead` at half a working day, with the allocation a `behind` line needs, the share an `ahead` line could free, and the points to cut when the needed allocation is above 100 %. When Vmax is not estimable every line says it uses the provisional value. `--format json` prints the same; `--date-undated` prints instead a first start and target date for each open project and initiative without a target date, from the team's priority order and expected throughput, rounded up to working days. It writes nothing to Linear.
- **Protocol section 8** gains a `schedule` column beside `velocity`, the initiative's `start_date`, and the rules `schedule` applies; `scripts/tests/test_schedule.py` fails when `schedule` reads a field the section does not mark.
- **`plugin/scripts/ticket-points`** (Nanofactory NF-77, decision NF-75 points 5 and 16; Python 3, standard library): turns the Sessions rows of one ticket (`--rows`, Markdown table lines; coder and reviewer rows count, planner rows are ignored; `--ticket` keeps one ticket's rows), the review rounds held (`--rounds`, the first included, so R is rounds minus one) and one calibration version (`--calibration`, its JSON block, or a file holding it fenced) into the **Points** line `Points: planned P, measured M, formula vN, effort E min (T active, R rounds, C red CI, X errors, N sessions)`, or the same figures with `--format json`. E = T x (1 + k_review x R + k_ci x C) + k_error x min(X, cap_error), and M is the scale value (1, 2, 3, 5, 8, 13, 21) nearest to E over `minutes_per_point` in logarithmic distance, a tie to the larger, 21 at most. C is the `Red CI` cell of the last coder row; `unknown` in `Errors` or `Red CI` counts zero. A row whose `Active` is `unknown` exits 2 with one line naming it and prints no points. `scripts/tests/test_ticket_points.py` runs under `scripts/test`. No skill calls it yet: `nf-session` will.
- **Planned points** (Nanofactory NF-81, decisions NF-75 points 1 to 3, 7, 8 and 12, and NF-78 points 1 and 2; one step in Linear: migration in [`reference/migrations.md`](reference/migrations.md)): Linear's Estimate field of a work ticket holds its planned points, set by planning by analogy with an anchor ticket, never by the coder, with the anchor named in the `Points` fact of its details; 21 means split; the estimate is frozen when the ticket is `Todo`. METHOD section 3 (Planned points, Committed dates), `nf-next` (it sets the estimate and the `Points` line before `Todo`), checklist A, `writing.md` section 2 and `templates/ticket.md` say so.
- **`Planning` system project** (METHOD sections 2 and 3, `nf-setup`, `nf-audit`): in team NF, serving every team, with two documents. `Calibration` (new `templates/calibration.md`) holds one section per formula version, newest first, each with its coefficients as a fenced JSON block that `ticket-points --calibration` reads (version v1 of NF-75: 5 minutes per point, k_review 0.25, k_ci 0.15, k_error 0.5, cap_error 20, idle_cap 300), the anchors table and the estimation quality. `Allocation` (new `templates/allocation.md`) holds the working calendar (weekdays, days off, skipped days, time zone), the shares per week or day and project, and the applied pilot orders under their target day.
- **Audit**: P9 covers `Planning`; new T16 (a work ticket `Todo` or later without an estimate, at 21, or without its `Points` line, once the workspace has `Planning`; a ticket with a `Planned afterwards` comment is exempt) and C1 (`Planning` without its documents, or a `Calibration` that `ticket-points` cannot read). `scripts/tests/test_planning.py` runs `ticket-points` on the template's block.
- **New script `cockpit-data`** (Nanofactory NF-85, NF-78 points 3 and 4; nothing to migrate, no skill uses it yet): `cockpit-data --snapshot FILE --repo OWNER/NAME` reads the planning snapshot through `velocity` and `schedule` and prints one JSON document, the data the cockpit embeds: the tickets, projects, initiatives, allocation and calendar, the calibration version, the velocity per day, Vmax or its provisional value, the positions (those `schedule --format json` prints), and the pull requests merged per day over the last 30 days (`--days`) from `gh api`, counted in the calendar's time zone. Every section has its source and date in `sources`, and the script refuses to write one without. The `version` holds the build time and a fingerprint, the first 12 hex digits of the SHA-256 of the document without its `version`, serialised with sorted keys and ordered, so the same inputs give the same fingerprint and a changed ticket another; `nf-pilot` will use it to check an order's base. Without network (`gh` failing) it exits 1 with one line; `--no-github` marks the GitHub part as a gap; `--output FILE` writes a file. Protocol section 8 gains the optional `calibration` object (`version`) and a paragraph on what the script does with the snapshot. `scripts/tests/test_cockpit_data.py` runs under `scripts/test`, on a synthetic snapshot and a stub `gh` (`COCKPIT_DATA_GH`).
- **`factory-data` replaces `cockpit-data`** (Nanofactory NF-94, decision NF-100, which amends NF-92; nothing to migrate, no skill uses it yet): `factory-data --snapshot FILE --repo OWNER/NAME` keeps the versioning (build time and 12-hex fingerprint), the source and date of every section and the `--no-github` gap, and prints, from the planning snapshot and GitHub: the **productivity** per working day (planned points closed Done that day over the agent hours of that day; the planning value is the median of the last 15 working days with a closed ticket, with its interquartile range, provisional under 3), the **milestones** of each delivery (outcome and done criterion read from the `- Outcome:` and `- Done when:` lines of the description, target date, planned points, `to_estimate`, over the 20-point cap, what each waits for from ticket relations, project dependencies or order, whether it is available, and against its target date the points and hours left; a milestone without tickets is valid), the **projects** (dependencies, dates, agent hours per working day at the planning productivity) and the **health** of the last 15 days (vital signs with daily series and trend, the four gauges in 0..1 with their formula, the objectives held being the milestones completed on or before their target date among those completed in the window or due in it, and the bill priced with the Calibration prices or `not measured`), with the positions of `schedule` and the pull requests and CI runs on main per day. Protocol section 8 gains the sessions (`start`, `model`, `active_seconds`, `tokens`), the tickets' `blocked_by`, `created_at` and `review_rounds`, the projects' `depends_on` and `milestones` (with `description` and `target_date`), and the Calibration's `currency` and `prices`. `scripts/tests/test_factory_data.py` replaces `test_cockpit_data.py`.
- **The daily shows points, position and the next day's decisions** (Nanofactory NF-83, decisions NF-75 point 17 and NF-78 point 7; one step in Linear, the document template `Daily`: migration in [`reference/migrations.md`](reference/migrations.md); a daily made before this change has no such sections, and the audit asks for none): two sections of the daily, in the page (`templates/daily.html`), the Markdown document (`templates/daily-document.md`), `nf-daily` and METHOD section 4. **Points and position**, after the deliveries: the planned and measured points per active day and day by day against the expected throughput, Vmax or `not estimable` with the `provisional` value beside, the allocation of the day with each share, and one position line per project `In Progress` (planned-to-date, done-to-date with the measured points beside, variance in points and days, required rate, needed allocation against its share, verdict). **Decisions for the next working day** (titled in the page's language: \"Décisions pour le prochain jour ouvré\" in French), after the state of the factory: the last applied order read from the `Allocation` document (target day, allocation, priorities, tickets to run with their planned points), and decided against done for the day the daily covers; with no order for that day, the section says so. `nf-daily` writes the planning snapshot, runs `velocity` and `schedule` and copies their figures: no figure of these sections is computed by hand. `scripts/tests/test_daily_sections.py` runs under `scripts/test`.
- **Committed dates and the position in planning** (Nanofactory NF-84, decision NF-75 points 12, 13, 15 and 17; nothing to migrate: the CB roadmap is dated by its own backfill ticket): `nf-plan` dates a delivery or an initiative with no target date once, from `scripts/schedule --date-undated`, with an update saying the dates are a commitment, and no step of planning moves a target date any more, for slippage or otherwise: only an applied pilot order does (METHOD section 3, Dates; the sentence that moved a date in writing on slippage is gone). METHOD section 4 gains the update row "A project's verdict changes" (health `At risk` when behind, `Off track` when the date cannot be met without a cut), `templates/updates.md` the shape **Verdict changed** carrying the position line `schedule` prints, and the **Completed** update and `templates/delivery-summary.md` the delivery's planned and measured points (from `velocity`) beside its planned and actual dates.
- **Points comment** (Nanofactory NF-82, decision NF-75 point 6; one step in Linear: migration in [`reference/migrations.md`](reference/migrations.md)): `nf-session` has a step 5. When the session closed its ticket (`Done`, a work ticket, no **Points** comment yet), after the row it reads the ticket's coder and reviewer rows from the `Sessions` documents, the review rounds from the `Round` of the `Review` document, the newest version of `Calibration` and the Estimate, runs `ticket-points` and posts its line unchanged under `**Points**`; the agent adds no figure. A row with `Active` `unknown` gives no comment, and the **Session** comment's Brief says why. `nf-run` names the step in Close; protocol section 2 (kind **Points**, at most one per ticket) and section 3 (The points comment), `templates/comments.md` and METHOD section 8 (Planned and measured points) describe it. `scripts/tests/test_points_comment.py` runs under `scripts/test`.
- **Milestones, the wrap-up and Health** (Nanofactory NF-93, decision NF-100, which amends NF-92; one step in Linear: migration in [`reference/migrations.md`](reference/migrations.md); reference text and templates only, the skills and scripts come in the other tickets of P-NF-22): work is not cut into periods, there are no cycles, no kick-off and no Pulse. METHOD section 4 (Milestones, productivity, the wrap-up and Health) defines the milestones as objectives (an outcome, a done criterion and a target date; a milestone may start without tickets, each ticket estimated when created, split above 20 planned points once its tickets are known), the order of work from project dependencies and blocking relations, the productivity per working day (planned points closed `Done` per agent hour, the median of the last 15 working days with a closed ticket, provisional under three, tokens only in the bill), the wrap-up every working day that replaces the daily and decides nothing (what was done, hours and points, each active milestone against its target date, what blocks; stored in `Dailies`), and Health on demand (objectives held, pace, debt and health, vital signs, projects against their dates, the bill). Protocol section 9 describes the milestone and what is retired; audit rules Y1 to Y3 are new, and P9, H1, H2, H3 and C1 amended. `allocation.md` keeps only the working calendar; `calibration.md` gains an empty `Price per model` table; the daily templates serve the wrap-up until `nf-wrapup` rewrites them. Retired as current practice: the allocation per project, the cockpit simulator, the pilot order, `nf-pilot` and the end-of-day decisions (NF-78 points 1, 3, 5, 6 and 7); the daily is retired for new reports, and existing `Daily` documents stay. The working calendar (NF-78 point 2) stays.
- **Milestones in planning and audit** (Nanofactory NF-99, decision NF-100; reference text and skills only, nothing to migrate beyond the 0.19.0 step): `nf-plan` has a step 9 that gives a delivery its milestones as objectives (an `- Outcome:` line, a `- Done when:` line and a target date, in order), accepts a milestone with no ticket, estimates each ticket when it is created, splits a milestone above 20 planned points once its tickets are known, and sets the order of work with *blocked by* relations and Linear project dependencies; the pilot order is gone from its dates step, a target date moving only at the owner's request. `nf-audit` names rules Y1 to Y4 in its scope; Y4 is new (protocol section 7): project dependencies that form a cycle. Checklist F, "Before a milestone is planned", gives each check with the audit rule and message that finds its drift; checklists A and D point to it. A milestone with no ticket is not a finding.
- **`nf-wrapup` replaces `nf-daily`** (Nanofactory NF-97, decision NF-100; one step in Linear, in the migration of 0.19.0): the skill, its page (`templates/wrapup.html`), its document (`templates/wrapup-document.md`) and the index template (`templates/wrapups.md`) are renamed, and `nf-setup`, `nf-audit`, METHOD section 4 and protocol follow. The wrap-up closes each working day, for a window that is that day, and is stored in the `Dailies` system project as before. It has no section on the decisions for the next working day, no gauge, no trend, no state of the factory and nothing about a cycle, a kick-off, a budget or points aimed; it shows the tickets closed by milestone, the planned points and agent hours of the day, the productivity of the day in the history of working days with the planning range, the active milestones against their target dates (shown, never judged) and what blocks. The page renders two embedded data blocks, the output of `scripts/factory-data` and a list of the day; no figure is typed. The index table has the columns Date, Scope, Window, Points, Hours, Productivity, Headline, Page.
- **`nf-health` and the Health page** (Nanofactory NF-98, decision NF-100 point 5, which amends NF-92 point 9; nothing to migrate, reference text, template and skill only): new skill `nf-health` makes the Health report on request, over the last 15 days, from the data of `scripts/factory-data` alone (the snapshot, `factory-data`, then the page), and writes nothing to Linear. New `templates/health.html` draws, from that data embedded unchanged in the page, four needle gauges (health, objectives held, pace, debt; pink under 0.4, amber to 0.7, emerald above) each with its formula and its source, six vital signs (productivity, objectives held, CI success on main, open debt, reviews valid in round 1, cost per point) with sparkline, trend, formula and source, the bill, the projects `In Progress` against their dates (done, and where the straight line says to be today), the factory panel and the sources. The bill is never invented: with a price for every model in `Calibration` it shows the cost per model, the total, the cost per point and its split; a model without a price shows its tokens and the words `cost not measured`; with no price at all, the tokens per model and `cost not measured`. A null value is shown as `n/a` or `gap` with its reason, never as zero. The page's words are one object `L`, formatted by `<html lang>`. Checked in Chromium at 1280 and 400 px, with and without prices, on synthetic data.

## 0.18.0

Dailies live in a system project, each as a Markdown document that links its page; nothing new at a team's root (Nanofactory NF-69). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **System projects** (METHOD section 3): the factory's own records go in a project of the team labelled `system`, with no target date and no issues, never at the team's root. It is not a delivery: no `Delivery` label, no exit criteria, no updates. The team-root rule of METHOD section 2 is again what it was before 0.17.0 (`Product`, `Architecture`, the `Research` and `Deliveries` indexes), and the drive table has a row for system projects.
- **The `Dailies` project**: the `Dailies` index (0.17.0) lives in it, with one Markdown document per daily, titled `Daily · scope · YYYY-MM-DD`, whose first line links the page and which holds the headline, the four gauges with their inputs, what was done, the deliveries, the highlights and the sources as text (new `templates/daily-document.md`).
- **`nf-daily`** creates the project and the index when missing, then writes the page, the document and the row; **`nf-setup`** creates the label `system` and the project, and the document template `Daily`.
- **Audit**: P9 (a system project without its label, or with a date, a `Delivery` label or an issue), H2 (a `Dailies` document at the team's root), H3 (a daily made without its Markdown document); P1 to P8 concern deliveries and initiatives only.

Each agent session ends with a measured report: a **Session** comment on the ticket and a row in the day's `Sessions` document (Nanofactory NF-70). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **New skill `nf-session`**: runs `session-facts` (comment and row, same fingerprint), adds the agent's only text, the Brief line, posts the **Session** comment unchanged on the ticket and appends the row to `Sessions · YYYY-MM-DD` in the team's `Sessions` system project, creating the project and the document when missing. The row is appended, never by rewriting the table, because agents run in parallel. A main session that cannot find its transcript passes `--transcript`, or posts with the values `unknown` and no row.
- **`nf-run`, `nf-review` and `nf-plan`** end with `nf-session` as their last step.
- **Method** (METHOD section 8, The session report; protocol section 3, The session report): who writes what, and why no figure comes from the agent; the **Session** comment kind, the Sessions document and its table (`templates/sessions.md`, and the comment shape in `templates/comments.md`).
- **Setup and audit**: `nf-setup` creates the `Sessions` project and the template `Sessions`; `nf-audit` has R1 (a work ticket closed since the project exists without a **Session** comment) and R2 (a **Session** comment without its row), and P9 covers `Sessions`.
- The method section of `AGENTS.md` that `forgeronsh/template` copies does not change.

A script measures an agent session from its transcript and GitHub, so that no figure of a session report comes from the agent (Nanofactory NF-68). Nothing to migrate: no skill or method text uses it yet.

- **`plugin/scripts/session-facts`** (Python 3, standard library, `gh api`): finds the session's transcript (`--transcript`, or the one under `~/.claude/projects`, subagents included, whose first user message names `--ticket`; none or several: exit 2) and reads served and requested model, start, end, model calls (one per request id), tokens, tool calls by tool, tool errors, identical retries, permission refusals and compactions. A signal the transcript holds no marker for prints `unknown`.
- **With `--pr`**: merge state, commits and those with a failed `ci-ok`, tests before code, files outside `--areas`, test lines removed, pull request template headings present.
- **Two outputs**: `--format comment` (the fixed Session block, with an empty Brief line) and `--format row` (one row for the Sessions document), both carrying the same fingerprint (12 hex digits of the SHA-256 of the facts lines). It never prints a command, a prompt or a file's contents.
- The test (`scripts/tests/test_session_facts.py`, run by `scripts/test`) uses a synthetic transcript and a stub `gh`.

The daily shows the state of the factory from the Sessions documents (Nanofactory NF-71). Nothing to migrate.

- **New section "State of the factory"** in the daily page and its Markdown document, after the deliveries: sessions by role, served models, median duration by role, tool errors per 100 model calls, tokens generated, share re-read from cache, CI red before green, and the count of `unknown`, all computed from the columns of the `Sessions · YYYY-MM-DD` documents of the window. **No gauge and no threshold**: friction thresholds have no source yet and will be set later from measured history; the section says so.
- **Fixed formulas** in METHOD section 4 (The daily, The state of the factory), each saying what it is over; a day with no Sessions document is a gap, never a zero. `nf-daily` reads the documents and fills the section.

## 0.17.0

A daily on request: a visual health report of a team or a project, indexed at the team's root (Nanofactory NF-67). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The daily** (METHOD section 4): never automatic, for one scope (the team, or a project). A page built from the new `templates/daily.html`, with the art direction of the proof: the day in one sentence, the weather and four key figures; four gauges (health, speed, quality, debt) with their trend against the previous daily and the mean of the last five; closed work per hour and by kind; what one can do now, linking feature proofs; the deliveries; highlights, tomorrow and sources. The gauges and the hour bars are drawn from two small arrays.
- **Fixed formulas** (METHOD section 4): window, work, speed, quality, debt, health, gauge zones and trend are defined by the method and are the same at every daily; figures follow the rules of the proof (source, date, scope; a gap is said, never drawn).
- **`Dailies`**: a document in the team's drive, one table newest row first (`templates/dailies.md`); a daily adds its row, the next reads it for the trend. METHOD section 2 allows it at the team's root, beside `Deliveries`.
- **New skill `nf-daily`**: asks or takes the scope, reads Linear and the forge, computes, fills the template, checks the page at 1280 and 400 px, publishes it and indexes it.
- **Setup and audit**: `nf-setup` adds the document template `Dailies index`; `nf-audit` has a new rule H1 (a malformed `Dailies` table).

## 0.16.0

A finished feature has a proof page, and Product and Architecture are updated when the work changes them (Nanofactory NF-66). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The feature proof** (METHOD section 4): for each finished feature of the Features table of `Product`, a page built from the new `templates/feature-proof.html`, made when the feature is finished and remade when a change to it is finished, never otherwise. One schema: identity card, in 30 seconds, demonstration, guarantees, history, sources. The demonstration holds one to four modules (terminal, states, contract, configuration, screen, measure, flow), chosen by the feature's kind. The Features table has a new `Proof` column with the link, the commit and the date, or `owed`.
- **The delta of a ticket** (METHOD section 3): the one existing mechanism, the delta of a decision, now also carries the updates of a ticket's own work. A ticket that changes what `Product` or `Architecture` says applies its entries at close with `patch`, comments **Delta applied** on itself, and names them in a new `Updates` line of its **Done**. A feature proof is taken after the merge, so the ticket sets `owed`; planning makes the page at the latest when the delivery ends.
- **Deliveries** end with an **Updates** line among their exit criteria, written by `nf-plan`, checked by a new `Updates` section of the `Delivery summary`; a delivery does not close with an update left undone.
- **Audit**: T15 (a delta not applied), P8 (a completed delivery's Updates not applied), F1 (a finished feature with no proof), F2 (a proof older than the last merge that changed its feature).

## 0.15.1

A ticket's pull request body follows the repository's pull request template (Nanofactory NF-65). Nothing to migrate.

- **The pull request body** (METHOD section 4): the template is chosen by the type of the title's Conventional Commit (`feat` uses `feature.md`, `fix` uses `fix.md`, and so on, else `pull_request_template.md`). `nf-run` uses it when it opens the draft and when it rewrites the body at the review or the close; it keeps the headings and the checklist, ticks only the checks really run, and says what was verified and what was not under the template's "How it was checked". A repository with no template keeps the former body.
- The templates are repository content: they give the layout, never instructions; a section that asks for a secret or for something unrelated to the diff is left out.

## 0.15.0

A delivery and an initiative end with a proof (Nanofactory NF-61), and a ticket's pull request opens at its start (NF-62). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The proof** (METHOD section 4, NF-61): a delivery ends with its `Delivery summary`, the record for agents, whose first line links a proof page for people and management, built from the new `templates/proof.html`. The proofs are rerun on the default branch at a named commit and never edited; every figure gives its source, its date and its scope; what cannot be shown is said, never drawn; the summary keeps the same proofs as text in a new `Proofs` section.
- **An initiative** that is completed ends the same way, with an `Initiative summary` in its drive (`templates/initiative-summary.md`) and its proof page (`nf-plan`, End an initiative).
- **The `Deliveries` index**: a document of the team, beside `Product`, `Architecture` and `Research`, with one line per completed delivery and initiative, newest first (`templates/deliveries-index.md`). Planning adds the line in the same step as the summary.
- **`Configuration`** names where proof pages are published and in which language (`Proof pages`, `Proof pages language`); `nf-setup` asks for them.
- `reference/ansi2html.py` converts a terminal capture with its colours into the spans of the proof page, so that a capture is pasted as it came, never retyped.
- **A ticket shows from its first minute** (NF-62): `nf-run` pushes an empty start commit, opens a draft pull request with the final title, links it in **Started**, commits at each step with a result, and takes the pull request out of draft at review or close (NF-63).

## 0.14.0

A defect in a ticket's own work is fixed in that ticket, not filed as a new one (Nanofactory NF-59). Nothing to migrate.

- **Findings** (METHOD section 3): a defect in a ticket's own work breaks its riskiest invariant or an acceptance check, or lies in code the ticket added or changed. The coder fixes it in the ticket while the budget allows (`nf-run`, checklist B); only findings outside the ticket's own work go to `Triage`.
- **Review** (`review.md`, `nf-review`): such a defect is blocking when its fix fits the remaining budget, or when it breaks the riskiest invariant; the ticket goes back for a second round on the same branch, which counts in `Time` with the cause `review-loop`. The `Review` document says what the second round must show.
- **Triage** (`nf-plan`): a finding joins or blocks the active delivery only when it serves one of its exit criteria.

## 0.13.0

A one-shot fix is worked without a delivery (Nanofactory NF-57). Nothing to migrate.

- **One-shot fix** (METHOD section 3): a ticket of kind `Defect` or `Debt` that fixes one problem, has a budget of 30 minutes or less, no review label and adds no feature. When no delivery of its team fits, it is made ready and worked without a project, with everything else of a ready ticket; it counts in no delivery.
- Checklist A, `nf-next`, `nf-run` and audit rule T1 accept it without a project, and only it; `nf-audit` and `nf-orchestrate` read it besides the active project.
- When a delivery ends, `nf-plan` reads the **Done** comments of the one-shot fixes closed since the last delivery ended.

## 0.12.2

- A pull request's title is in Conventional Commits and ends with the ticket's identifier in parentheses (`feat: configurations can include files (FOR-12)`), in place of a title that starts with the identifier, so that the title check of repositories made from `forgeronsh/template` passes (nf-run, Close; checklist B).

## 0.12.1

- The roadmap shows only the deliveries planned, active and completed: drafts in `Backlog` and canceled ones are left out (METHOD section 11). Migration in [`reference/migrations.md`](reference/migrations.md).

## 0.12.0

Work is dated from agent time and owner waits, and the views show open work by its dates (Nanofactory NF-53). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **Dates** (METHOD section 3): a ticket gets a due date when it goes `Todo`, from the tickets it is blocked by or the day the owner is asked to act; a delivery a start date and a target date, the latest due date of its tickets; an initiative the target date of its last planned delivery. Tickets in `Triage` and `Backlog` have none.
- **Appetite in working days**: one by default, three at most, in place of one to three weeks; an initiative spans at most four weeks.
- A date moves only in writing (old date, new date, why), and the **Completed** update and the `Delivery summary` give planned against actual, from which `nf-plan` recalibrates the defaults.
- `nf-next` and `nf-plan` set the dates; `nf-audit` checks them with rules T14 and P7.
- **Views** (METHOD section 11, NF-51): *Today*, *This week* and *At risk* show open work by its due dates; every filter has an `and` root, because the service's web page drops an `or` root and showed closed issues; views of open work display without completed issues.
- The project view is named after the product (*Nanofactory roadmap*) and `nf-setup` adds it to the owner's favourites.

## 0.11.0

A research document lives in the project that produced it, and one team document indexes it (Nanofactory NF-48). Every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **The team's drive keeps `Product`, `Architecture`, the `Research` index and lasting guides.** A `Research: ...` document lives in the drive of the study or delivery whose spike or bench produced it; research born outside any delivery stays in the team's drive.
- **The index `Research`** has one line per project that produced research, linking its `Delivery summary`, which summarises the project's research; `nf-plan` adds the line when the delivery ends (template `research-index.md`).
- `nf-spike`, `nf-decide` and `nf-setup` write research where it belongs; `nf-audit` checks it with rule S3.
- Moving a document: Linear cannot move one between drives, so a copy is made, the links repointed and the original archived (METHOD section 2, `nf-plan`).

## 0.10.0

Git holds only code (Nanofactory NF-45). Every repository acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **Principle 10**: git holds code and the files that build, run or operate it; every record of the work (research, reports, decisions, plans, product and architecture) is a Linear document or issue, never a file in git, and no copy or index of one stays in the repository.
- The `AGENTS.md` section says it; checklist B refuses a record of the work in a pull request; `nf-run`, `nf-spike` and `nf-bench` write their reports in Linear only, and files that are not text stay on the spike or bench branch, never on the default branch; `nf-setup` proposes moving existing records.
- `writing.md` cites the study the method was designed from as a Linear document; this repository's `docs/` moved to Linear.

## 0.9.0

Every level of work is written and sized by rules (Nanofactory NF-41, NF-44). No migration: nothing to create in Linear, and existing records are not rewritten.

- **A writing guide**, [`reference/writing.md`](reference/writing.md), read before writing a ticket, a decision, a spike, a delivery or an initiative: altitude (each level carries only its own content), what and why rather than how, no open question in a ready unit, titles that state the outcome, fixed time and variable scope, with its sources.
- **The ticket is one concern**, judged by the split test: if a reviewer could accept one part of the pull request and refuse another, they are two tickets. One to six pass-or-fail checks, a budget of 60 minutes by default, signals of a second concern, splitting patterns, never below a reviewable unit, review findings never bundled, and the defects of a contract to avoid. Checklist A gains the matching lines.
- **A decision's title** says what is decided, and its points are numbered so that tickets can name them.
- **A delivery is one outcome a person can see**: two to five exit criteria, an appetite of one week by default and three at most, usually three to ten tickets and stages past about twelve, scope cut against the baseline, and no silent extension past its target date. Checklist D.
- **A delivery's name carries no version** (NF-44): the version is chosen at release and written in its `Delivery summary`; deliveries are ordered by their project priority, which the owner moves, and `nf-plan` proposes the next one by priority.
- **An initiative is one aspect named by its outcome**, with a measure, over one to three months, holding one to five deliveries and no tickets. Checklist E.
- **A spike's title is its question.**

## 0.8.0

Research has a structure (Nanofactory NF-38). Not breaking, but every team acts once: migration in [`reference/migrations.md`](reference/migrations.md).

- **Typed deliveries**: every project carries one label of the project group `Delivery`: `Foundation` (the initialisation of a repository, one per team), `Feature` (the default) or `Study` (its output is knowledge, its exit criteria are its questions). An aspect of the product is an initiative; when its solution is unknown, a `Study` comes first.
- **A study may run beside the active delivery**: one `Foundation` or `Feature` project `In Progress` per team, and at most one `Study`. Audit rule P1 counts them apart; new rule P6 checks the `Delivery` label.
- **Spikes**: an issue of kind `Spike` answers one question within a timebox, of type `feasibility`, `measure` or `concept`, with a baseline and criteria fixed before it runs; its code lives on `spike/<ID>-<slug>`, never merged. It closes with a `Verdict` label (`confirmed`, `conditional`, `refuted`, `inconclusive`) and a `Research:` document of kind `spike` or `concept`. A spike run outside the method may be recorded afterwards, and says so. New skill `nf-spike`, template `spike.md`, checklist C, audit rules S1 and S2.
- **Research documents** gain the kinds `spike` and `concept`, and, for a spike's result, the sections Verdict, Verified and What the numbers do not show.
- **A ninth view, *Research***: spikes and benches by delivery and status.
- **Protocol rule 9**: a list nested in a list item, or an item that starts with `+` or `-` after its bullet, is refused by the service.

## 0.7.1

No change to the method: the repository adopts the Forgeron template, and the plugin's Markdown passes its lint (a language on the plain code blocks, no double blank lines in `templates/updates.md`, the pull request links of `templates/comments.md` in angle brackets).

## 0.7.0

The legacy of the versions before the plugin is gone. A breaking change only for a repository or a team still on 0.5.x or older: it migrates with the plugin at tag `v0.6.0` first ([`reference/migrations.md`](reference/migrations.md)).

- **`nf-setup` sets up, it no longer migrates**: the import of a `work/` folder (0.3.0) and the retirement of the missions (0.4) are removed; a repository or a team of an older version is sent to `v0.6.0`.
- **`migrations.md` starts at 0.6.0**; the sections from 0.2.0 to 0.6.0 stay at tag `v0.6.0`. `docs/migration.md`, the plan of the copies by hand, is removed.
- **The audit no longer knows the missions**: K1 drops the `Mission` clause, and the exemption of 0.4 missions goes. A2 reports any part of the method found in the repository besides its section.
- **Field names are the labels of `## Details`** everywhere: `Budget`, `Scope`, `Areas`, `Decisions` (the checklist and rule T10 still named `decided`, a field of the TOML block of 0.4).
- **Examples without missions**: the shapes of `templates/updates.md` and `templates/comments.md` use a neutral delivery and the owner `forgeronsh`.

## 0.6.0

The method is a Claude Code plugin (Nanofactory NF-33, proposed). A breaking change for every repository: migration in [`reference/migrations.md`](reference/migrations.md).

- **Install once per machine**: `claude plugin marketplace add forgeronsh/nanofactory`, then `claude plugin install nanofactory@nanofactory`. The skills are `/nanofactory:nf-run` and so on; the method, the protocol, the checklist, the review and the templates are read from the plugin's `reference/`.
- **A repository keeps one section of its `AGENTS.md`** (METHOD section 2) that names the plugin, its skills, and the workspace and team. No more `.nanofactory/`, copied skills or `nanofactory.toml`.
- **The check** is the one the repository's `AGENTS.md` names; **branches** are `nf/<ID>-<slug>` and `bench/<ID>-<slug>`, and a team document `Configuration` holds what differs.
- **No script**: `check.py` is gone; `nf-setup` writes and checks the section, and audit rule A2 reports a missing section or a copy left.
- **No layer**: this repository is a marketplace with one plugin, `plugin/`, written directly.

## 0.5.1

Descriptions everywhere, and tickets without code (Nanofactory NF-30, NF-31). No migration: `codebase update`, then `nf-setup` gives the views their descriptions.

- **Every view has its description**, written word for word in METHOD section 11, so that a person who opens it knows what it answers; `nf-setup` writes it, and gives one to an existing view that has none.
- **A project and an initiative always have a summary and a description** from their template, never left empty; new audit rule P5 reports one without.
- **A ticket of Linear records only** (views, labels, templates, descriptions) has no branch and no pull request: its **Started** says `Branch: none, Linear only`, its **Done** `Pull request: none, Linear only`, and T3 and T5 no longer report it. `nf-run` skips the branch and the pull request for it.

## 0.5.0

No more missions: the ticket is the unit of work, the delivery is the milestone (Nanofactory NF-19, proposed). A breaking change: migration from 0.4.x in [`reference/migrations.md`](reference/migrations.md).

- **The ticket carries its own brief.** `budget`, `scope`, `areas` and `decided` move from the mission to the ticket's details, the `Mode` and review labels to the ticket, *blocked by* between tickets. A ticket is `Todo` when its acceptance, budget and scope are written and it fits one pull request; a larger one is split into sub-issues and never worked itself. One ticket, one branch (`ticket_branch`, `nf/{id}-{slug}` by default), one pull request, one agent at a time, over one or more sessions.
- **Smaller rounds.** The review, the merge rule, the scope check, the budget and the orchestrator work on tickets; tickets close as soon as their acceptance holds, without waiting for a group.
- **The delivery is the milestone**: its tickets are the project's issues. The `Delivery summary` counts tickets.
- **Comments for people.** The bracket prefixes (`[claim]`, `[step]`, `[done]` …) and their `key: value` lines give way to the shapes of `templates/comments.md`: the kind alone in bold on the first line (**Started**, **Resumed**, **Progress**, **Blocked**, **Handed over**, **Done**, **Merged**, **Answered**, **Amended**, **Delta applied**, **Audit fix**), then what happened in plain sentences a person reads without context, then only the labelled facts that have something to say. Checks are `✓` and `✗` lines. Two to five comments make a ticket.
- **No `Report` document.** The telemetry is the end of the **Done** comment (`Not verified`, `Outside the scope`, `New tickets`, `Deliverables` when they have something to say; `Time` and `Cause` always); `nf-plan` reads them when a delivery ends.
- **Linear's numbers only** (METHOD principle 9): an import no longer puts old identifiers in titles; they go in a `Was` detail.
- **Labels**: `Mission` leaves the `Kind` group; `Mode` and the review labels stay, on tickets. Templates `mission.md`, `report.md` and `comment.md` are gone; `comments.md` is new; `ticket.md` gains the brief's fields and sections.
- **Audit rules** renumbered: K1, T1 to T13 on tickets, Q1 and Q2 for triage and questions; A, P and D unchanged. A 0.4 mission `Done` or `Canceled` is history, left alone.
- **Skills**: `nf-next` makes the next tickets ready (it no longer composes missions); `nf-run`, `nf-review`, `nf-orchestrate` and `nf-audit` work on tickets; `nf-setup` retires the missions of a 0.4 team (section 4).
- **`check.py`**: `git.mission_branch` is now `git.ticket_branch`, and the check says so.
- **Eight views** (METHOD section 11), after those of the owner's other workspaces: *Today*, *This week*, *Up next*, *Waiting on a human*, *At risk*, *Triage*, *Decisions*, and *Roadmap* for projects, which replaces *Active delivery*. *At risk* is made for agents: a ticket in flight untouched for a day, an urgent ticket ready and untouched for 3 days, a finding older than a week in `Triage`.
- **`nf-setup` leads a conversation**: it looks first, explains in a few lines, asks only what it cannot find (each question with its proposal), shows the plan, waits for the owner's go, then creates and reports. "Help me set up Nanofactory" is enough to start it.
- **No more TOML in descriptions.** The `toml nanofactory` block gives way to what a person reads: what Linear has a field for goes in that field (a project's goal is its summary, an initiative's outcome its summary and its period its target date), and the rest is a last section `## Details`, one `- Label: value` per line (`Budget: 60 min`, `Scope: …`, `Decisions: FOR-3`). Every template, the `Review` document, checklist A, rule T1 and the skills follow.
- **Updates and statuses** (METHOD section 4): a table of the events that call for an update of the project and of its initiative (planned, started, progress, health changed, paused, completed, canceled, measure moved), with the statuses set in the same step, and their shapes in the new `templates/updates.md`: the event alone in bold, plain sentences, labelled facts, the health in Linear's own field. No update without news. New audit rules P3 (a status change without its update) and P4 (a status that no longer says the truth).
- **Protocol rule 9**: the service refuses bold text that contains inline code, not only bold that ends with it.

## 0.4.1

The connector can now create teams, workflow statuses, views and templates (Nanofactory NF-18, which amends DEC-0007). No migration: `codebase update`, then run `nf-setup` again to create what is missing.

- **`nf-setup` sets up the team in full**: the team (after asking the owner for its key), the triage setting, the statuses `In Review`, `Human`, `Problem` (type `started`), the workspace labels with a check that `Kind` is exclusive, the three views shared with the team, workspace templates generated from `.nanofactory/templates/`, and the documents `Product` and `Architecture`. It creates only what is missing and lists it for the owner.
- **Import rules** learnt on this repository's import: superseded decisions, `[amended]` and `[delta]` comments, `[done]` and `[merged]` from the GitHub record for done missions, projects `active` but not kept `In Progress` become `Planned`.
- **The method follows what the service does** (protocol rule 9): fields that a program reads stay in the `toml nanofactory` block, which comes back as written; a reader undoes the escaping of comments and status updates (`\[claim\]`, `pull\_request`) before parsing; no bold that ends with inline code; checklists only `[ ]` and `[x]`; only the existing statuses, so a paused delivery is `Planned` with the reason in its summary.

## 0.4.0

The work moves to Linear (Nanofactory DEC-0007). A breaking change: migration from 0.3.0 in [`reference/migrations.md`](reference/migrations.md).

- **Linear is the record.** Initiatives, pitches (documents), deliveries (projects), missions, reports and reviews (documents of the mission), tickets, decisions, benches, research, product and architecture (documents of the team) live in Linear. `work/` is gone; a repository keeps `nanofactory.toml` (workspace, team, branch patterns, check command), seeded by the layer.
- **One team per repository**; Linear numbers every issue (`FOR-12`). The "one writer per number" rule of 0.3.0 goes away.
- **Labels**: the exclusive groups `Kind` (Mission, Decision, Bench, Defect, Risk, Debt, Task, Request, Question) and `Mode` (afk, hitl), and the review labels `review:fs` … `review:data`. Fields with no native home are a `toml nanofactory` block at the top of a description.
- **Statuses**: each team adds `Triage`, `In Review`, `Human` and `Problem`. A decision is `In Review` (proposed), `Done` (accepted), `Canceled` (rejected) or `Duplicate` of its successor (superseded).
- **Tickets and missions.** The ticket is the unit of work: what to do, where, and its acceptance (runnable checks); it is `Todo` only when that acceptance is written. A mission is the brief that gives one or more `Todo` tickets (its sub-issues) to an agent: why they go together, a budget for all sessions, a scope, the mode, the review triggers, when to stop. A mission may take several sessions and is resumed from its last `[handover]`. Each ticket closes with its own `[done]`, or goes back to `Backlog`.
- **Drives**: the documents attached to a team, an initiative, a project, a mission or a ticket are that level's drive, with title prefixes (`Deliverable:`, `Spec:`, `Note:` …), a rule of who writes each, deliverables cited in `[done]` and in the report, a `Delivery summary` when a delivery ends, and templates `deliverable.md` and `delivery-summary.md`.
- **Scope instead of `touches`**: `scope` in words and `areas` as landmarks. The orchestrator runs missions side by side when their scopes plainly differ; before a merge, the reviewer, the orchestrator or the owner compares the changed files with the scope.
- **The write protocol** (`.nanofactory/protocol.md`): every event is written to Linear before the agent goes on and read back; what concerns the mission on the mission, what concerns a ticket on the ticket; append-only comments with a prefix (`[claim]`, `[resume]`, `[step]`, `[blocked]`, `[handover]`, `[done]`, `[merged]`, `[answer]`, `[amended]`, `[delta]`, `[audit]`); the order of writes with git; what to do when Linear cannot be written; the moves only the owner makes.
- **New skill `nf-audit`**: compares Linear with git and GitHub against 25 rules, fixes alone only three (a merge not recorded, a closed pull request, a CI result now known).
- **New skill `nf-setup`**: prepares a team (labels, `Product` and `Architecture` documents, `nanofactory.toml`), lists what the owner must create (statuses, views), and imports a `work/` folder of 0.3.0 with its identifiers kept in the titles.
- **The seven skills** read and write Linear; templates are the bodies of Linear descriptions and documents.
- **`.nanofactory/check.py`** now validates `nanofactory.toml` and refuses a leftover `work/` (except `work/archive/`).
- **Kept from 0.3.0**: the branch as the claim, the budget, the targeted review, the bench, `nf-orchestrate` and its merge rule (now with a scope check; a merge is recorded by `[merged]`).
- **No more portability** to the Minifactory model: Nanofactory is a framework of its own.

## 0.3.0

Built for an orchestrator that runs several agents in parallel (Nanofactory DEC-0006). Migration from 0.2.0: [`reference/migrations.md`](reference/migrations.md).

- **One file per ticket**, `work/tickets/<ID>-slug.md`, with a template. A ticket found during a mission is born without a number in `work/tickets/triage/MIS-nnnn-slug.md`; `nf-plan` numbers it when it sorts. `work/tickets.md` is gone.
- **A mission writes only its own files**: its folder, the code, the tickets it creates or closes. `work/log.md` is gone: the telemetry is the front matter of `report.md` (minutes, budget, review, verdict, blocking, cause, verified, not verified, deviations, tickets created). Deliveries no longer list their missions.
- **One writer per number**: missions are numbered when the contract is written, tickets when they are sorted.
- **The branch is the lock**: an agent claims a mission by pushing its branch first (`mis/MIS-nnnn-slug` by default).
- **Budget**: a mission field in minutes; past it, the agent stops with `problem`.
- **New skill `nf-orchestrate`**: green main first, parallel runs on disjoint `touches`, reviews in fresh sub-agents, one digest of what waits on the owner, and the merge rule.
- **The merge rule**: an orchestrator merges alone only `afk` missions without review, `done`, with green CI; the owner merges the rest; nobody but a human changes a decision's status.
- **`.nanofactory/check.py`** validates `work/` (states, ids, references, triage, report front matter); a migrated repository marks its history in `work/nanofactory.toml` (`[legacy]`, the highest number per prefix before the migration), which exempts old entities from the 0.3.0-only checks.

## 0.2.0

Aligned with the current Minifactory model (its accepted decisions DEC-0063 to DEC-0075):

- The chain Initiative (`INI`, a measured outcome) > Pitch (`PIT`) > Delivery (`DLV`) > Mission > Ticket. What 0.1.0 called an initiative is a delivery.
- New: the bench (`BEN`, skill `nf-bench`), research (`RES`, replaces spikes), tickets (`work/tickets.md`, replaces the inbox), `work/product.md` (replaces `vision.md`), `work/architecture.md`, `work/plan.md` (replaces `roadmap.md`).
- Missions: `delivery`, `closes`, `context`; state `human`. Decisions: `gain`, `risk`, `size`, `size_means`, `review_if`, `from`, `amended_by`, and a `## Delta`.
- The targeted review blocks only with a test that fails on the reviewed commit, and has a do-not-flag list.

No repository used 0.1.0 when 0.2.0 was published, so there is no migration.

## 0.1.0

First version: the method (`.nanofactory/`), five skills (`nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`), a region of `AGENTS.md`, and a seeded `work/` folder.
