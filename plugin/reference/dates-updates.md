# Dates and updates

## Dates

A date says when something is due, never how long a person would take (NF-53). Work done by agents takes about its agent time in calendar time: the deliveries P-NF-6, P-NF-11 and P-NF-12 each took less than half an hour from start to completion. What takes days is waiting on the owner. Dates therefore come from two sources only: the `Budget` of tickets, and owner waits (a decision, a `hitl` choice, a review, a merge). They fall on working days of the team's time zone.

| Entity | Date | Set by, when | Default |
| --- | --- | --- | --- |
| Ticket | due date: the day it must be closed (`Landing` or `Done`) | `nf-next`, when it goes `Todo` | the day it is made ready, plus one working day per ticket it is *blocked by* still open, in chain |
| Ticket waiting on the owner (`hitl`, `Human`, a decision `In Review`, a blocking question) | due date: the day the owner is asked to act by | whoever asks the owner | the next working day |
| Delivery | start date, then target date | `nf-plan`: the start when it goes `In Progress`, the target when its tickets are dated | the latest due date of its tickets, within its appetite |
| Initiative | target date | `nf-plan`, when one of its deliveries is planned, moved or completed | the target date of its last planned delivery |

A ticket in `Triage` or `Backlog` has no due date: it is not planned. A delivery's **appetite** is counted in working days, one by default and three at most; a plan that does not fit in three is two deliveries. An initiative spans at most four weeks; longer means two outcomes.

**A committed date is set once** (NF-75 point 12). A delivery or an initiative with no target date gets one once, from the plan: its start is the end of the delivery before it in the team's priority order, or today; its target is the start plus its remaining planned points divided by the team's expected throughput, rounded up to working days. The dates are written with an update saying they are a commitment, from `scripts/schedule --date-undated`. Afterwards the target date moves only at the owner's explicit request, through `nf-plan`, with the old date, the new one and why in the update of the project or the initiative; planning never moves it, and slippage never does: a delay is measured against the date, in points and days (`scripts/schedule`), not absorbed by moving it. The defaults above still date tickets and a delivery's first target date.

**A date moves only in writing.** Whoever moves a due date writes the old date, the new one and why, in a **Progress** comment on the ticket; a target date of a delivery or an initiative moves only at the owner's explicit request, through `nf-plan`, which writes them in the update of the project or the initiative. A date passed on open work puts it in the view *At risk* (`setup.md`, The views); it is never moved silently to leave it.

**Calibration.** The `Delivery summary` and the **Completed** update give the planned target date and the actual completion date, with the delivery's planned and measured points beside them (from `scripts/velocity`). When three deliveries in a row of a team finish more than a working day later, or earlier, than planned, `nf-plan` proposes a decision on these defaults.

## Updates and statuses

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
