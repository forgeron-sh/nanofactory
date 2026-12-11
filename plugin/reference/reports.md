# Reports: productivity, the wrap-up and Health

Work is not cut into periods: no cycle, no kick-off, no budget per period, and no order that fixes a scope in advance. Milestones say where the work is going; two reports say where it stands.

- The **wrap-up** is made every working day by `nf-wrapup` (The wrap-up).
- **Health** is made on demand by `nf-health` (Health).
- Neither decides anything, and neither writes a ticket, a project or a status.
- A new report is never titled `Daily`; a `Daily · ...` document is read as a wrap-up (`records.md`, Drives).
- Nothing in this file is a format a script parses beyond what `work.md` and `snapshot.md` define.

## Productivity

- The productivity of a working day is the planned points of the tickets closed that day, divided by the agent hours consumed that day.
- A ticket is closed on the day of its first entry into `Landing` or `Done`.
- Only tickets of kind `Task`, `Defect` or `Debt` are work.
- The agent hours are the active time of the sessions (`scripts/session-facts`; `telemetry.md`, Telemetry: the end of the Done comment).
- Days not worked (The working calendar) are not working days.
- Measured points are never used for it. Why: they come from time, and dividing them by time would be circular.
- Tokens are not part of the effort: they enter only the bill of Health.
- The **planning value** is the median of the last 15 working days with at least one ticket closed, with its interquartile range. With fewer than three such days it is labelled **provisional**.
- The planning value feeds Health and the forecast of milestone dates: the agent hours that the planned points remaining of a milestone take at that productivity.

## The wrap-up

`nf-wrapup` makes it every working day, at the end of the day, or on request. Its scope is the team or, for the content that has a scope, one project. What it writes is in `events.md`, Events and their writes.

**What it holds.** What was done, the agent hours and points closed, the day's productivity placed in the history of working days, where each active milestone stands against its target date, and what blocks.

- It holds no gauges of its own (health, speed, quality, debt), no trends and no state of the factory: the gauges are those of Health.
- It **decides nothing and compares to no plan**: it says where things stand, never what to do and never whether a plan was held, and it has no section on the next day.
- It sets no due date, moves no milestone, and records no plan to compare with.
- It is never a substitute for the delivery proof.

**The page.**

- It is built from `templates/wrapup.html`, with the art direction and the figure rules of the proof: every figure gives its source, its date and its scope; a gap is said, never drawn.
- It is in the language `Configuration` names (`Proof pages language`), published where `Configuration` says (`Proof pages`).
- It renders two data blocks: `fd`, the output of `scripts/factory-data`, unchanged; and `day`, the scope, the window, a lead of one sentence, the tickets closed with their title, kind and time, the facts that block and the highlights, with no figure. Each claim of `day` names its ticket and is traced to the **Done** comments or the reviews.
- Its sections are fixed and in this order, so that wrap-ups compare: the day in one sentence and four figures; what was done, by milestone; the productivity of the day in the history of working days; the active milestones; what blocks; the highlights (went well, to watch, missing); the sources.
- Figures are printed by the script or counted from a list of the day, never typed or computed by hand; a figure the script does not print is not on the page, and a source that cannot be read is a gap, never estimated.
- It is checked as the proof page is, before it is published (`proof.md`, The proof: the end of a delivery or an initiative).

**The formulas** belong to the method, not to the agent, and are the same at every wrap-up; a page that redefines one is wrong.

| Item | Formula |
| --- | --- |
| Scope | the team, or one project: a team wrap-up counts every ticket of the team, a project wrap-up only those of the project |
| Window | the working day, from midnight to now in the team's time zone; hours on the page are in that time zone. A day not worked has no wrap-up; a worked day without one is not caught up (audit Y2) |
| Points closed, agent hours and productivity of the day | the entry of the day in `productivity.daily` of `scripts/factory-data` (Productivity). A day with no such entry says so in words, never a zero; points with no agent time read `not estimable` |
| The history | the last working days of `productivity.daily` that have a productivity, up to 15 as for the planning value, beside the planning value and its interquartile range from `productivity.planning`, `provisional` below three days |
| Tickets closed | the count of the tickets of the window listed under `closed`; each is placed under its milestone from the milestones of `fd`; a ticket of no milestone is listed apart, its points in the day's total only |

**Milestones.** One line per **active milestone**: not done, and with a ticket `In Progress` or closed in the window, or with a target date within the next five working days.

- The line comes from `milestones` of `scripts/factory-data`: its project, outcome, done criterion, target date and working days left; the planned points done out of the planned points known; the planned points remaining and the agent hours they take at the planning value; and what it waits for.
- The target date is shown, never judged: no verdict, no "late" or "on track".
- A figure the script could not compute is `not estimable` and says why, never a zero.
- A snapshot that could not be written is a gap said in the section.

**What blocks** is facts only, and recommends nothing: the tickets `Human` or `Problem`; the tickets blocked by an open ticket, and by which; the decisions `In Review`; the milestones with no ticket yet, and those with a ticket to estimate, said in those words.

**Its document.** Each wrap-up is also a Markdown document, for agents and for search, in the drive of the team's **`Wrap-ups`** system project (name `Wrap-ups`, label `system`, no target date, no issues; `records.md`, System projects).

- It is built from `templates/wrapup-document.md` and titled `Wrap-up · scope · YYYY-MM-DD`: the scope is `Team FOR`, with the team's key, or the project's short name, as in the index; a second wrap-up of the same scope and day adds the time.
- Its first line links the page. It holds as text the headline, the figures of the day, what was done, the history of the productivity, the active milestones with the labels the scripts print, what blocks, the highlights and the sources.
- It says nothing the page does not, and the page nothing it does not.

**The index.** The same drive keeps the **`Wrap-ups`** index (`templates/wrapups.md`): one table, newest row first, with the date, the scope, the window, the points closed, the agent hours, the productivity, the one-sentence headline and the link to the page.

- A wrap-up adds its row in the same step as the page and its document.
- `nf-wrapup` creates the project and the index when they are missing.
- A wrap-up whose document or row cannot be written is said to the owner, with the content and the link: a published wrap-up is never left unrecorded or unindexed without telling.

## Health

`nf-health` reports on the factory over the last 15 days. It writes nothing but a page, and no Linear record. The page holds four needle gauges, vital signs with their trend over the 15 days, the projects against their dates, and the bill.

| Gauge | Formula |
| --- | --- |
| *objectives held* | the share of the milestones completed in the window on or before their target date, among the milestones completed in the window and those whose target date fell in it and are not completed |
| *pace* | the productivity of the window (planned points closed over agent hours, over its working days) over the planning median, capped at 1 |
| *debt* | the `Defect` and `Debt` tickets closed over those created in the window, at most 1; 1 when none was created and some closed; `n/a` when there is nothing of either |
| *health* | the mean of the three gauges above and of the success rate of the CI workflow on the default branch over the window |

- A gauge that is `n/a` leaves the mean, and the page says so.
- The zones of every gauge: 0 to 0.4 pale pink, 0.4 to 0.7 amber, 0.7 to 1 emerald.
- **Vital signs**: the current value and the trend over the window of the productivity, the objectives held, the CI success, the open debt (`Defect` and `Debt` tickets not closed), the share of reviews valid in round 1, and the cost per point when the bill is measured.
- **Projects against their dates**: for each project `In Progress` with a target date, its planned points done, and the points that the straight line of the working calendar says should be done today.
- **The bill**: the tokens per model, read from the transcripts, priced with the **price per model** table of the `Calibration` document.
- A model with no price has its tokens shown and its cost said **not measured**; the total says how many models are unpriced. Never a cost from memory.
- When every model is priced, the page shows the cost per model, the total, the cost per point and the split of the cost; with one model unpriced, the cost per point is **not measured**.
- With no price at all, the page shows the tokens per model, says **cost not measured**, names the models and points to the **Price per model** table of `Calibration`.
- Only the owner fills the prices, in `Calibration`; an agent never writes one and never converts a currency. Once the prices are filled, Health is made again.
- Every figure of the page comes from `scripts/factory-data`, embedded in the page as data: the agent computes, corrects and adds none. A value the script prints as `null`, a gap or `not measured` stays so, with its reason; never a zero or an estimate.
- Health is never scheduled or repeated by an agent on its own.
- The page is built from `templates/health.html`, whose formulas, zones and order of sections are not changed. Its headline is its only free text: one sentence on what is now true, and a claim not traced to a figure of the data is left out.
- It is checked as the proof page is, before it is published (`proof.md`, The proof: the end of a delivery or an initiative).

## The working calendar

- The `Allocation` document of the `Planning` system project holds only the working calendar: the working weekdays, the days off, the days skipped and the time zone.
- A day that is not worked is not a working day: it counts neither in productivity, nor in the straight line of a project's planned-to-date, nor in the working days left to a milestone.
- Milestones with their target dates say where the work goes: there is no share per project, no simulator and no pilot order (Names not to use).

## Names not to use

These are not used: no rule writes them or a record of them.

- **Cycles, the kick-off, the kick-off order and Pulse**: there is no `Cycles` system project and no due date set by a period.
- **The pilot order and `nf-pilot`**: nothing applies an order to priorities, scope or target dates. A target date moves only in writing at the owner's request (`dates-updates.md`, Dates).
- **Allocation shares**: the `Allocation` document holds no `Shares` or `Applied orders` section, and none is written. The snapshot's `allocation` fields stay readable (`snapshot.md`, The planning snapshot).
- **The cockpit simulator, and decisions of the next working day**: the wrap-up decides nothing.
