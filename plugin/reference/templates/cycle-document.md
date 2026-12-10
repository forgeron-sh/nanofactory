<!-- Template of the document of one cycle, in the drive of the team's `Cycles` system project (METHOD section 4,
     Cycles; protocol section 9). Title: `Cycle N · YYYY-MM-DD`, N the cycle's number in the team, the date its start
     in the team's time zone. Two parts, written at different times:
     1. `Kick-off`, written by `nf-kickoff` once its checks pass. The order is the fenced `yaml` block of protocol
        section 9, exactly as the page produced it; the words around it are free. Never edited afterwards.
     2. `Wrap-up`, appended by `nf-wrapup` at the end of the cycle, in the same step as the page. Written in the
        page's language; it says nothing the page does not, and decides nothing. Every figure gives its source, its
        date and its scope; a gap is said (`n/a`, and why), never estimated. Points figures are the output of the
        scripts, with the label they print (`provisional`, `not estimable`), never computed by hand.
     Delete this comment from the document. -->
## Kick-off

Recorded on `YYYY-MM-DD HH:MM` by `nf-kickoff`, for the team `FOR`, after the checks of protocol section 9.

```yaml
format: 1
team: FOR
cycle: 1
start: 2026-12-11T09:00:00Z
length: "4h"
end: 2026-12-11T13:00:00Z
budget_hours: 4
productivity:
  points_per_hour: 5.5
  provisional: true
base:
  fingerprint: "000000000000"
  at: 2026-12-11T08:41:00Z
milestones:
  - project: P-FOR-2
    milestone: "1 · The first slice"
    tickets:
      - id: FOR-12
        points: 3
      - id: FOR-13
        points: 5
    points: 8
total_points: 8
```

Capacity: `budget_hours` times `points_per_hour`, `22` points, against `8` aimed. When it falls short, the shortfall in hours, from the same figures; otherwise `fits`.

## Wrap-up

Page: <link to the wrap-up page>

Appended on `YYYY-MM-DD HH:MM` by `nf-wrapup`. Window: `from → to (time zone)`, the cycle. Scope: `Team FOR`, or a project.

### Headline

The cycle in one sentence, as on the page.

### Gauges

| Gauge | Value | Inputs | Trend vs previous | Trend vs mean of last five |
| --- | --- | --- | --- | --- |
| Health | 72 | mean of the gauges below, with the CI success rate (`n` runs succeeded of `m` completed) | +3 points | -1 point |
| Speed | 4.4/h | `n` work tickets over `h` active hours (first to last close) | +0.5/h | n/a |
| Quality | 67 % | `n` reviews valid in round 1 over `m` finished in the window | n/a | n/a |
| Debt | 45 % | `n` Defect and Debt closed over `m` created | -5 points | n/a |

A gauge that is `n/a` leaves the health mean: say which, and why. The first wrap-up of a scope says so and has no trend. The next wrap-up reads this table for its trend.

### The cycle's points

From `scripts/velocity` on the planning snapshot of `date` (protocol section 8).

- Points done against aimed: `16` of `18` planned points of the tickets closed `Done` in the cycle.
- Hours: `3.4` agent hours consumed against a budget of `4`.
- Productivity of the cycle: `4.7` points per agent hour, `measured`. History used to plan: median `5.5`, interquartile range `5.0 to 6.1`, over `9` cycles.
- Burn-up: planned points done by hour of the cycle, against the aimed total.

### Milestones

| Project | Milestone | Points | Outcome |
| --- | --- | --- | --- |
| P-FOR-2 | 1 · The first slice | 8 | delivered |
| P-FOR-3 | 1 · The second slice | 10 | carried over: 3 points left, FOR-31 open |

### What was done

Work tickets closed in the window by kind (`Task`, `Defect`, `Debt`), the hours of the closes, and how many records were left out of the count (decisions, questions, spikes, benches, risks, requests). Each item names its ticket.

- FOR-12 Task: what it made possible, in one sentence.

### What one can do now

One line per feature card of the page, with the feature proof it links when it has one. A claim with no ticket is left out.

### Deliveries

Each active delivery of the scope: its name, its exit criteria met over total, its health.

### State of the factory

From the rows of the `Sessions · YYYY-MM-DD` documents (team `Sessions` system project) whose Start is in the window: `n` sessions, over the days `dates`. No gauge and no threshold. Every figure is over these rows only (METHOD section 4, The state of the factory); a day with no Sessions document is a gap, said here. `unknown` cells are left out of the figure they belong to, and the count left out is given.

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

### Highlights

- Went well:
- To watch:
- Missing:

### What the next kick-off will find

Facts only; no recommendation and no decision.

- Carried over: the milestones above, with their remaining points.
- Blocked: the tickets blocked, and by what.
- Dates: each project in progress, its remaining planned points against the straight line to its target date, and whether it holds.
- Waiting for the owner: the decisions in review, the tickets `Human` or `Problem`.

### Sources

Each source with its date and scope: the Linear queries, the pull requests merged in the window, the CI runs on the default branch, the `Review` documents, the `Sessions` documents read by day, the planning snapshot (Linear read on `date`) and the scripts run on it. A source that could not be read is listed as a gap.
