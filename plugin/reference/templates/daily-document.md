<!-- Template of the Markdown document of one daily, in the drive of the team's `Dailies` system project (NF-69;
     METHOD section 4, The daily, and section 3, System projects). Written by `nf-daily` in the same step as the
     page and the row of the index (templates/dailies.md), for agents and for search: the page shows the daily to
     people, this document is the record as text, and says nothing the page does not.
     Title: `Daily · scope · YYYY-MM-DD`, scope `Team` or the project's short name (`P-FOR-2`), as in the index;
     a second daily of the same scope and day adds the time: `Daily · Team · 2026-12-10 20:40`.
     The first line links the page, published where the team's Configuration says. Write it in the page's language.
     Every figure gives its source, its date and its scope; a gap is said (`n/a`, and why), never estimated.
     Values and inputs are those of the fixed formulas of METHOD section 4: copy them from the page's arrays. -->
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

## Highlights

- Went well:
- To watch:
- Missing:

Tomorrow: what comes next, from the tickets.

## Sources

Each source with its date and scope: the Linear queries, the pull requests merged in the window, the CI runs on the default branch, the `Review` documents. A source that could not be read is listed as a gap.
