<!-- Template of the Markdown document of one daily, in the drive of the team's `Dailies` system project (NF-69;
     METHOD section 4, The daily, and section 3, System projects). Written by `nf-daily` in the same step as the
     page and the row of the index (templates/dailies.md), for agents and for search: the page shows the daily to
     people, this document is the record as text, and says nothing the page does not.
     Title: `Daily · scope · YYYY-MM-DD`, scope `Team` or the project's short name (`P-FOR-2`), as in the index;
     a second daily of the same scope and day adds the time: `Daily · Team · 2026-12-10 20:40`.
     The first line links the page, published where the team's Configuration says. Write it in the page's language.
     Every figure gives its source, its date and its scope; a gap is said (`n/a`, and why), never estimated.
     Values and inputs are those of the fixed formulas of METHOD section 4: copy them from the page's arrays.
     Points and position, and the decisions for the next working day (NF-75 point 17, NF-78 point 7): every figure is
     the output of `scripts/velocity` and `scripts/schedule`, with its label (`provisional`, `not estimable`), copied
     from the page, never computed by hand. The heading of the decisions is in the page's language: in French
     "Décisions pour le prochain jour ouvré", in English "Decisions for the next working day". -->
<!-- THE WRAP-UP REPLACES THE DAILY (NF-100, METHOD section 4): this template serves the wrap-up, which keeps its
     content without the section on the decisions for the next working day, and without the allocation rows and the
     shares of the position lines, which no longer exist; its milestone lines replace the position lines. Documents
     are titled `Wrap-up · scope · YYYY-MM-DD`. Until the template is rewritten for `nf-wrapup`, leave those parts
     out. Existing `Daily · ...` documents stay as they are. -->
Page: <link to the daily page>

## Headline

The day in one sentence, as on the page.

- Scope: `Team FOR` or `P-FOR-2`
- Window: `from → to (time zone)`, as in the index
- Previous daily of the scope: its date and link, or `first daily of this scope`

## Gauges

| Gauge | Value | Inputs | Trend vs previous | Trend vs mean of last five |
| --- | --- | --- | --- | --- |
| Health | 72 | mean of the gauges below, with the CI success rate (`n` runs succeeded of `m` completed) | +3 points | -1 point |
| Speed | 4.4/h | `n` work tickets over `h` active hours (first to last close) | +0.5/h | n/a |
| Quality | 67 % | `n` reviews valid in round 1 over `m` finished in the window | n/a | n/a |
| Debt | 45 % | `n` Defect and Debt closed over `m` created | -5 points | n/a |

A gauge that is `n/a` leaves the health mean: say which, and why. The first daily of a scope says so and has no trend.

## What was done

Work tickets closed in the window by kind (`Task`, `Defect`, `Debt`), the hours of the closes, and how many records were left out of the count (decisions, questions, spikes, benches, risks, requests). Each item names its ticket.

- FOR-12 Task: what it made possible, in one sentence.

## What one can do now

One line per feature card of the page, with the feature proof it links when it has one. A claim with no ticket is left out.

## Deliveries

Each active delivery of the scope: its name, its exit criteria met over total, its health.

## Points and position

From `scripts/velocity` and `scripts/schedule` on the planning snapshot of `date` (protocol section 8); no figure here is computed by hand, and every one keeps the label the script printed.

- Velocity: planned `4.7` and measured `6.3` points per active day, `measured`, over `3` active days (`5` tickets). The days of the window: `2026-12-09` planned 7, measured 10, 2 tickets; `2026-12-10` planned 4, measured 6, 2 tickets. A day with no ticket done, or not worked, has no row.
- Vmax: `not estimable` (needs 5 active days with a total allocation of at least 0.5, has `3`); provisional value `4.7` points per day, the mean of those days. Or the value, `measured`, over its days.
- Expected throughput of the team: `4.7` points per day, `provisional`.
- Allocation of the day: total `1`; `P-FOR-2` share `1` (`equal part`), or a share set by the Allocation document or an order.

| Project | Target | Planned to date | Done to date (measured) | Variance | Required rate | Needed allocation / share | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-FOR-2 | 2026-12-18 | 7.3 pts | 14 pts (19) | +6.7 pts, +1.4 days | 1.33 pts/day over 6 working days | 29 % / 100 % | ahead: could free a share of 71 % (throughput `provisional`) |
| P-FOR-3 | 2026-12-22 | 10 pts | 4 pts (6) | -6 pts, -1.3 days | 2.4 pts/day over 5 working days | 51 % / 30 % | behind: needs an allocation of 51 % |
| P-FOR-4 | 2026-12-30 | n/a | n/a | n/a | n/a | n/a | not estimable: no throughput figure to compare with |

One row per project `In Progress` of the scope. A project with no target date has no row, said here with its number; tickets with no planned points are left out, with their number. A snapshot that could not be written is a gap said here, with no figure.

## State of the factory

From the rows of the `Sessions · YYYY-MM-DD` documents (team `Sessions` system project) whose Start is in the window: `n` sessions, over the days `dates`. No gauge and no threshold: friction thresholds have no source and will be set later from measured history. Every figure is over these rows only (METHOD section 4, The state of the factory); a day with no Sessions document is a gap, said here. `unknown` cells are left out of the figure they belong to, and the count left out is given.

| Figure | Value | Over |
| --- | --- | --- |
| Sessions by role | coder 5, reviewer 1, planner 0 (6) | rows of the window |
| Served models | `model` 5, `model` 1 | rows, by Model cell |
| Median duration | coder 41 min 12 s, reviewer 9 min 30 s | rows of the role with a Duration (`n`) |
| Tool errors per 100 model calls | 2.4 | sum of Errors over sum of Calls (`n` rows) |
| Tokens generated | 184000 | sum of Generated |
| Share re-read from cache | 94 % | median of Cache (`n` rows) |
| CI red before green | 3 red commits in 2 of 6 sessions | sum and count of Red CI (`n` rows) |
| Unknown | 4 in 3 of 6 sessions | sum and count of Unknown |

## Decisions for the next working day

From the `Applied orders` of the `Allocation` document, read on `date`; nothing here is computed by hand.

- Target day: `2026-12-11`, the next working day of the calendar; order applied on `2026-12-10`.
- Allocation: total `1`; `P-FOR-2` `0.6`, `P-FOR-3` `0.4`.
- Priorities, in the order given: `P-FOR-2`, then `P-FOR-3`.
- Tickets to run, with their planned points: `FOR-12` 3, `FOR-13` 5. The total of planned points is the order's own, when it states one.

Decided against done, for `date` (the day this daily covers): the order whose target day it was asked for `FOR-10` (3 points) and `FOR-11` (2 points); `FOR-10` was done at `15:20`, `FOR-11` was not. The planned and measured points of the tickets done are the entry of that day in `scripts/velocity` run on the snapshot kept to the order's tickets.

No order for the next working day: say `No order for the next working day.`, and name the target day of the last order applied, or that none was ever applied; the same line for the day covered when no order had it as its target day.

## Highlights

- Went well:
- To watch:
- Missing:

Tomorrow: what comes next, from the tickets.

## Sources

Each source with its date and scope: the Linear queries, the pull requests merged in the window, the CI runs on the default branch, the `Review` documents. The `Sessions` documents read, by day. The planning snapshot (Linear read on `date`), the `Allocation` document and the scripts run on it. A source that could not be read is listed as a gap.
