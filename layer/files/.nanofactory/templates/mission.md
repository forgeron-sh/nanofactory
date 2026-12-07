<!-- Template of a mission: the brief of an agent, as the description of an issue of kind Mission in the project In Progress.
     It does not describe the work again: its tickets do. Its tickets are its sub-issues (at least one, all Todo).
     Native: Mode label (afk | hitl), review labels (review:fs ...), "blocked by" the missions it depends on.
     The identifier (FOR-n) is Linear's. Nobody edits this once it runs. -->
```toml nanofactory
budget = 120                # minutes of agent time, all sessions together; past it, stop: Problem
scope = "The part of the code this mission may change, in words."
areas = []                  # landmarks that locate the scope: paths or modules, not a closed list
decided = []                # accepted decisions it applies, e.g. ["FOR-3"]
```

## Why

How this set of tickets serves the delivery, and why they go together, in two or three sentences.

## Tickets

The order in which to take them, if it matters, and what links them. Their content is in the tickets.

## Out of scope

What a reasonable agent might do here and must not, beyond what the tickets already exclude.

## Riskiest invariant

Only with a review label: the one property that must hold, in one sentence.

## Human decision

Only in `hitl` mode: the decision a person must take, and what the agent does before it.

## Stop when

What done looks like for the whole mission (every ticket done, the repository's check green), and what makes the agent stop early (the budget always does).
