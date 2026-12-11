<!-- Template of the Markdown document of one wrap-up, in the drive of the team's `Wrap-ups` system project (METHOD
     section 4, Milestones, productivity, the wrap-up and Health, and section 3, System projects). Written by
     `nf-wrapup` in the same step as the page and the row of the index (templates/wrapups.md), for agents and for
     search: the page shows the wrap-up to people, this document is the record as text, and says nothing the page
     does not, and the page nothing it does not.
     Title: `Wrap-up · scope · YYYY-MM-DD`, scope `Team FOR` (the team's key) or the project's short name (`P-FOR-2`),
     as in the index; a second wrap-up of the same scope and day adds the time: `Wrap-up · Team FOR · 2026-12-10 20:40`.
     The first line links the page, published where the team's Configuration says. Write it in the page's language.
     Every figure is copied from the output of `scripts/factory-data` (the page's `fd` block) with its label
     (`provisional`, `not estimable`), never computed by hand; a gap is said, never estimated. The wrap-up decides
     nothing: no plan, no cycle, no kick-off, no verdict on a date, no "what to do next". -->
Page: <link to the wrap-up page>

## Headline

The day in one sentence, as on the page.

- Scope: `Team FOR` or `P-FOR-2`
- Day and window: `YYYY-MM-DD`, `from → to (time zone)`, as in the index
- Data: `factory-data` built `YYYY-MM-DDTHH:MM:SSZ`, fingerprint `0123456789ab`

## The day in figures

| Figure | Value | Source |
| --- | --- | --- |
| Planned points closed | 3 | `productivity.daily` of the day |
| Agent hours | 2 | `productivity.daily` of the day |
| Productivity of the day | 1.5 points per agent hour | `productivity.daily` of the day |
| Planning productivity | 2 (range 1.75 to 2.5), measured over 7 days, or `provisional` | `productivity.planning` |
| Tickets closed | 2 | the list below |

A day with no ticket closed and no agent time has no entry: say so in words, never a zero. Points with no agent time read `not estimable`.

## What was done

Tickets closed in the window, by milestone, each with its ticket, its kind and what it made possible in one sentence. A ticket outside any milestone is listed apart, and says that its points are in the day's total only.

- P-FOR-2 / M2 (3 of 8 planned points done): FOR-12 Task, one sentence.

## Productivity in the history of working days

The days of the last 15 working days with work, as the page draws them: date, planned points, agent hours, productivity; then the planning value with its range. Say that the day is placed among them.

## Active milestones

One line per active milestone (a ticket `In Progress` or closed in the window, or a target date within the next five working days): project and name, outcome, done criterion, target date and working days left, planned points done out of known, planned points remaining, agent hours to finish at the planning productivity (or `not estimable`), and what it waits for. The target date is shown, never judged.

## What blocks

Facts only: tickets `Human` or `Problem`, tickets blocked by an open ticket and by which, decisions `In Review`, milestones with no ticket yet, milestones with a ticket to estimate. `Nothing blocks.` when none.

## Highlights

- Went well:
- To watch:
- Missing:

Each claim names its ticket.

## Sources

Each source with its date and scope: the Linear queries, the planning snapshot (Linear read on `date`), `scripts/factory-data` and the sections it printed, the `Review` documents. A source that could not be read is listed as a gap.
