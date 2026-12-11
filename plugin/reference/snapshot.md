# The planning snapshot

## The planning snapshot

The scripts of `scripts/` that compute the figures of points, velocity, allocation and schedule (NF-75 point 16) read one JSON file, the planning snapshot. An agent writes it from what it read in Linear; no script reads Linear. The format is defined here, once, for every script. `scripts/velocity` and `scripts/schedule` read the fields marked `reads` in their column (`schedule` reuses the reader of `velocity`, so it reads every field `velocity` reads); a test of the repository fails when a script reads a field this section does not list or marks. A field a script does not read may be present: it is ignored.

Dates are `YYYY-MM-DD`; a time is a UTC timestamp such as `2026-12-10T09:30:00Z`. A value that Linear does not hold is `null`, never invented. Points are on the scale 1, 2, 3, 5, 8, 13, 21.

Since 0.19.0 (NF-92, NF-100) the allocation of shares per project and the pilot order are retired: no skill writes `allocation` any more, and a snapshot written without it holds an empty `weeks` and `days`, which every script reads as the total 1 and no share. The fields stay in this section until the scripts that read them are changed, so that no script reads a field the section does not list; the working calendar stays and is the only part of the `Allocation` document still written.

### The snapshot

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `version` | number | the format version, `1` | reads | reads |
| `as_of` | date | the day the snapshot describes, in the calendar's time zone; nothing after it counts | reads | reads |
| `tickets` | list | the tickets, below | reads | reads |
| `projects` | list | the projects, below | reads | reads |
| `initiatives` | list | the initiatives, below | no | reads |
| `allocation` | object | the allocation, below | reads | reads |
| `calendar` | object | the working calendar, below | reads | reads |
| `calibration` | object or null | the Calibration in force when the snapshot was written, below; `null` when it is not given | no | no |
| `sessions` | list | the rows of the `Sessions` documents, below; none when there is none | no | no |

### tickets

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `identifier` | string | the ticket's identifier, `NF-79` | reads | reads |
| `team` | string | the team's key | reads | reads |
| `kind` | string | the Kind label; only `Task`, `Defect` and `Debt` are work | reads | reads |
| `project` | string or null | the project's identifier, `P-NF-20` | reads | reads |
| `status` | string | the ticket's status; `Landing` and `Done` count as done (NF-110) | reads | reads |
| `planned_points` | number or null | the Estimate field | reads | reads |
| `planned_afterwards` | boolean | true when a `Planned afterwards` comment is on the ticket | reads | reads |
| `measured_points` | number or null | the points of its **Points** comment | reads | reads |
| `completed_at` | timestamp or null | when the ticket first entered a status of type `completed` (`Landing` or `Done`), read from its `stateHistory`: the service resets `completedAt` on every move into such a status, the move from `Landing` to `Done` included | reads | reads |
| `blocked_by` | list | the identifiers of the tickets that block it (Linear relations); empty when none | no | no |
| `created_at` | timestamp or null | when the ticket was created | no | no |
| `review_rounds` | number or null | the `Round` of its `Review` document (1 when it was reviewed once); `null` when it was not reviewed | no | no |

### projects

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `identifier` | string | the project's identifier | reads | reads |
| `team` | string | the team's key | reads | reads |
| `status` | string | the project's status; `In Progress` is active | reads | reads |
| `priority` | number | Linear's priority, 0 to 4 | no | reads |
| `start_date` | date or null | the project's start date | no | reads |
| `target_date` | date or null | the project's target date | no | reads |
| `initiative` | string or null | the identifier of its initiative | no | reads |
| `depends_on` | list | the identifiers of the projects it waits for (Linear project dependencies); empty when none | no | reads |
| `milestones` | list | the project's milestones, below; empty when it has none | no | no |

### projects.milestones

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `name` | string | the milestone's name, unique in its project | no | no |
| `order` | number | its place in the project, from 1 | no | no |
| `tickets` | list | the identifiers of its tickets; empty while its tickets are not created yet | no | no |
| `description` | string or null | the milestone's description; the script reads its `- Outcome:` and `- Done when:` lines | no | no |
| `target_date` | date or null | the milestone's target date | no | no |

### initiatives

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `identifier` | string | the initiative's identifier | no | reads |
| `start_date` | date or null | the initiative's start date; `null` is the earliest start of its projects | no | reads |
| `target_date` | date or null | the initiative's target date | no | reads |

### allocation

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `weeks` | list | one entry per week with a row in the `Allocation` document, below | reads | reads |
| `days` | list | one entry per day set by a pilot order, below; it holds for that day only | reads | reads |

### allocation.weeks

A week with no entry keeps the latest earlier entry; before the first, the total is 1 and no project has a share.

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `week` | date | the Monday of the week | reads | reads |
| `total` | number or null | the total allocation, 0 to 1; `null` is 1 | reads | reads |
| `shares` | list | the shares set, below; their sum is at most the total | reads | reads |

### allocation.days

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `day` | date | the day the order holds for | reads | reads |
| `total` | number or null | the total allocation of that day; `null` is 1 | reads | reads |
| `shares` | list | the shares set for that day, below | reads | reads |

### allocation.shares

A project with no share gets an equal part of what the set shares leave of the total.

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `project` | string | the project's identifier | reads | reads |
| `share` | number | its share, 0 to 1 | reads | reads |

### calendar

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `working_weekdays` | list | the weekdays worked, 1 (Monday) to 7 (Sunday) | reads | reads |
| `days_off` | list | dates that are not worked | reads | reads |
| `skipped_days` | list | dates skipped by an order | reads | reads |
| `time_zone` | string | the IANA time zone in which a completion is a day | reads | reads |

### calibration

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `version` | number or null | the version of the Calibration in force, a whole number from 1 | no | no |
| `currency` | string or null | the currency of the prices below | no | no |
| `prices` | list | the price per model, below; empty when the Calibration has none | no | no |

### calibration.prices

Prices are per million tokens. A model with no entry, or an entry with a field that is `null`, is not priced.

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `model` | string | the model, as the `Model` cell of the Sessions row names it | no | no |
| `input` | number | price of new input tokens | no | no |
| `output` | number | price of generated tokens | no | no |
| `cache_read` | number | price of tokens read from the cache | no | no |
| `cache_creation` | number | price of tokens written to the cache | no | no |

### sessions

One entry per row of the `Sessions` documents.

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `start` | timestamp | the `Start` cell | no | no |
| `model` | string or null | the `Model` cell | no | no |
| `active_seconds` | number or null | the `Active` cell in seconds; `null` when it is `unknown` | no | no |
| `tokens` | object or null | the tokens of the session, below; `null` when the row has none | no | no |

### sessions.tokens

| Field | Type | Meaning | velocity | schedule |
| --- | --- | --- | --- | --- |
| `input` | number | new input tokens | no | no |
| `output` | number | generated tokens | no | no |
| `cache_read` | number | tokens read from the cache | no | no |
| `cache_creation` | number | tokens written to the cache | no | no |

### What `scripts/factory-data` does with it

`scripts/factory-data` (NF-94, decision NF-100) reads the same snapshot through `velocity` and `schedule`, and the fields it adds (those marked `no | no` above), and prints one JSON document. Each section carries its source and date in `sources`; the `version` holds the build time and the first 12 hex digits of the SHA-256 of the document without its `version`, serialised with sorted keys. No figure of a report is computed anywhere else.

- **`productivity`**: per working day (a day not worked is left out), the planned points of the work tickets closed (`Landing` or `Done`) that day, the agent hours (the `active_seconds` of the sessions that started that day) and their ratio. `planning` is the median of the last 15 working days with both points and hours, with the first and third quartiles; `provisional` under 3 days, `not estimable` with none.
- **`milestones`**: per project not `Completed` or `Canceled`, its milestones in order, each with its outcome and done criterion (the `- Outcome:` and `- Done when:` lines of its description), its target date, the planned points (a ticket with no estimate counts 0), `to_estimate` when a ticket has none, `over_cap` above 20 points, `waits_for`, and against its target date the points left, the working days left, the agent hours needed at the planning productivity and per working day, and `overdue`. A milestone with no ticket is valid and is never done. It waits for the milestone that owns a ticket blocking one of its tickets (`relation`); a project dependency is a wait on that project being `Completed` (`dependency`, on every milestone of the project). When no relation joins two milestones of a project, each waits for the one before it (`order`). `available`: not done and every wait met. A milestone is completed when it has tickets and all are Done, on the day of the latest of their completions.
- **`projects`**: dependencies, dates, the planned points left, and for a dated project the agent hours needed at the planning productivity and per working day from `as_of` to the target date (the calendar's working days).
- **`health`**: over the 15 days ending on `as_of`, the vital signs with their daily series and trend, four gauges in 0..1 with their formula, and the bill: tokens per model of the window, priced with `calibration.prices`, `not measured` for a model without a price. `objectives_held` is the share, among the milestones completed in the window and those whose target date fell in it without being completed, of those completed on or before their target date (a milestone completed without a target date is in the first group and not held); missing when there is none. `pace` is the window's productivity over the planning median, at most 1. `health` is the mean of `objectives_held`, `pace`, `debt` and the CI success rate on main; a part with no value is left out and named.
- **`positions`**: those `schedule --format json` prints. **`github`**: the pull requests merged and the completed workflow runs on main per day, from GitHub, or a gap with `--no-github`.

### What `scripts/velocity` computes from it

- **Active day**: a worked day (a working weekday, neither a day off nor skipped) on which a team, or the factory, completed at least one work ticket with planned points. Work completed on a day not worked, or with no planned points, is counted in "left out" and never in a day.
- **Vmax and the provisional value**: NF-75 point 11 over the factory's active days whose total allocation (the day's entry, else the latest week's) is at least 0.5: the 75th percentile (linear interpolation) of the day's planned points over its total allocation, over the last 10 such days, measured from 5; with fewer, `not estimable` and the mean as the `provisional` value.
- **Share and expected throughput** of an active project on `as_of`: its set share, else an equal part of what the set shares leave of the total; times Vmax, or the provisional value with its label.
- **Estimation bias** (NF-75 point 14): the median of the natural log of planned over measured points, the share exact and the share within one scale step, over closed (`Landing` or `Done`) work tickets with both values on the scale, not planned afterwards; from 10 tickets, otherwise `not enough data`.

### What `scripts/schedule` computes from it

All working days below are those of the calendar (a working weekday, neither a day off nor skipped), and today is counted as elapsed. The tickets of a project are its work tickets (`Task`, `Defect`, `Debt`) other than `Canceled`; those without planned points are counted aside and left out. An initiative covers the tickets of all its projects other than `Canceled`.

- **Lines**: one per project `In Progress`, and one per initiative with a project `In Progress`. The start of an initiative without a `start_date` is the earliest start of its projects; its share is the sum of the shares of its active projects.
- **Planned-to-date**: the total planned points times the working days from the start to today (at most the target), over the working days from the start to the target.
- **Done-to-date**: the planned points of the tickets `Landing` or `Done` on or before `as_of`; the measured points of the same tickets are shown beside.
- **Variance** in points: done-to-date minus planned-to-date; in days: over the expected throughput (the share times Vmax, or the provisional value).
- **Required rate**: the remaining points (a ticket `In Progress` counts three quarters of its points) over the working days after today up to the target. With none left and points remaining, it is infinite and said so in words; with nothing remaining, zero.
- **Needed allocation**: the required rate over Vmax (or the provisional value), compared with the share.
- **Verdict**: `behind` when the delay exceeds half a working day, or the needed allocation is above the share (and then it names the allocation needed); `ahead` when the advance exceeds half a working day and the needed allocation is below the share (it names the share it could free); `on track` otherwise; `not estimable` when there is no throughput figure to compare with. Exactly half a day, or a needed allocation equal to the share, is not a threshold crossed. When the needed allocation is above 1, the points to cut are the remaining points minus what full allocation delivers by the target.
- **`--date-undated`**: for each open project (not `Completed` or `Canceled`) and each initiative without a target date, a first start and target date. Per team, in the priority order (Linear's 1 urgent to 4 low, then 0, then the identifier), the start is the first working day after the target of the project before it (today or the next working day for the first, and its own `start_date` when it has one), and the target is the start plus the remaining points over the team's expected throughput, rounded up to whole working days. The team's throughput is the sum of the shares of its active projects times Vmax (or the provisional value); a team with no active project has an equal part of the total. An initiative gets the earliest start and the latest target of its projects. With no throughput figure, no date is given and the line says why.
