# Reports: productivity, wrap-up and Health

## Milestones, productivity, the wrap-up and Health

Work is not cut into periods: no cycle, no kick-off, no budget per period, no order that fixes a scope in advance. Milestones say where the work is going; two reports say where it stands, **Wrap-up** every working day and **Health** on demand. A new report is never titled `Daily`; a `Daily · ...` document is read as a wrap-up (`records.md`, Drives). Wrap-up and Health decide nothing and write no ticket, project or status.

**Productivity.** The productivity of a working day is the planned points of the tickets closed (`Landing` or `Done`, from their first entry into either) that day, divided by the agent hours consumed that day: the active time of the sessions (`scripts/session-facts`, `telemetry.md`, Telemetry: the end of the Done comment). The **planning value** is the median of the last 15 working days with at least one ticket closed, with its interquartile range; with fewer than three such days it is labelled **provisional**. Days not worked (the calendar, below) are not working days. Measured points are never used for it: they come from time, and dividing them by time would be circular. Tokens are not part of the effort: they enter only the bill of Health. The planning value feeds Health and the forecast of milestone dates: the agent hours that the planned points remaining of a milestone take at that productivity.

**The wrap-up** is made **every working day** by `nf-wrapup`, at the end of the day, for the team or, for the content that has a scope, one project, or on request. It holds what was done, the agent hours and points closed, the day's productivity placed in the history of working days, where each active milestone stands against its target date, and what blocks. It holds no gauges of its own (health, speed, quality, debt), no trends and no state of the factory: the gauges are those of Health, below. It **decides nothing and compares to no plan**: it says where things stand, never what to do and never whether a plan was held, and it has no section on the next day. It is never a substitute for the delivery proof, and changes no ticket, project or status.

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

Each wrap-up is also a Markdown document of its own, for agents and for search, in the drive of the team's **`Wrap-ups`** system project (name `Wrap-ups`, label `system`, no target date, no issues; `records.md`, System projects). It is built from `templates/wrapup-document.md` and titled `Wrap-up · scope · YYYY-MM-DD` (scope `Team FOR`, with the team's key, or the project's short name, as in the index; a second wrap-up of the same scope and day adds the time); a `Daily · ...` document is read as one (`records.md`, Drives). Its first line links the page; it holds as text the headline, the figures of the day, what was done, the history of the productivity, the active milestones with the labels the scripts print, what blocks, the highlights and the sources. It says nothing the page does not, and the page nothing it does not.

The same drive keeps the **`Wrap-ups`** index (`templates/wrapups.md`): one table, newest row first, with the date, the scope, the window, the points closed, the agent hours, the productivity, the one-sentence headline and the link to the page. A wrap-up adds its row in the same step as the page and its document. `nf-wrapup` creates the project and the index when they are missing.

**The working calendar.** The `Allocation` document of the `Planning` system project holds only the working calendar: the working weekdays, the days off, the days skipped and the time zone. A day that is not worked is not a working day: it counts neither in productivity, nor in the straight line of a project's planned-to-date, nor in the working days left to a milestone. Milestones with their target dates say where the work goes: there is no share per project, no simulator and no pilot order (Names not to use, below).

## Milestones and the wrap-up

Nothing here is a format a script parses beyond what `work.md` and `snapshot.md` already define.

### The wrap-up and Health

A wrap-up writes what `events.md`, Events and their writes says and decides nothing: it sets no due date, moves no milestone, and records no plan to compare with. Its window is the working day, from midnight to now in the team's time zone; a day with no wrap-up is not caught up (rule Y2). `nf-health` writes no Linear record.

### Names not to use

These are not used: no rule writes them or a record of them.

- **Cycles, the kick-off, the kick-off order and Pulse**: there is no `Cycles` system project and no due date set by a period.
- **The pilot order and `nf-pilot`**: nothing applies an order to priorities, scope or target dates. A target date moves only in writing at the owner's request (dates-updates.md, Dates).
- **Allocation shares**: the `Allocation` document holds no `Shares` or `Applied orders` section, and none is written. The snapshot's `allocation` fields stay readable (`snapshot.md`, The planning snapshot).
- **The cockpit simulator, and decisions of the next working day**: the wrap-up decides nothing.
