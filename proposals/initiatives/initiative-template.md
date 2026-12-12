<!-- PROPOSAL, replaces plugin/reference/templates/initiative.md. Not adopted.
     Description of a Linear initiative. Status: Proposed, then Planned; Active is the owner's go.
     Native fields: summary = the outcome in one sentence, owner = one person, target date = that of the last must-have pitch.
     Under one page. The current value of the measure is never here: it is the Current line of the updates.
     Checklist E (proposal) in nf-initiative/SKILL.md. -->
## Outcome

One sentence: what will be true, for whom, seen how. A result, not an activity ("agents finish a ticket for at most +15% tokens", not "write the light method").

## Measure

`<metric>` from `<today>` to `<target>` by `<date>`, read from `<source>`. One metric, optionally one guard-rail that must not get worse.

## Why now

Two sentences at most, with the evidence (a report, a number, a link).

## Out of scope

What this initiative will not do, so a pitch does not drift into it.

## Pitches

One line per future delivery, in order. Only the first one or two are detailed; the others stay a line until their turn.

| # | Pitch (what a person can see) | Type | Appetite | Needs | Cut |
| --- | --- | --- | --- | --- | --- |
| 1 | ... | Study | 2d | | must |
| 2 | ... | Feature | 3d | 1 | must |

`Cut`: `must` (the measure cannot be reached without it) or `nice` (dropped first when the period runs out). `Needs`: the pitches that must be `Completed` before this one starts.

## Unknowns and risks

Riskiest first, each with the pitch that settles it. A pitch that settles an unknown is a `Study` and comes first.

## Details

- Owner: one person
- Period: at most four weeks
- Decided by: FOR-3 (if any)
