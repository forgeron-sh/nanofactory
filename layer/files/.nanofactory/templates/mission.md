<!-- Template of a mission: the description of an issue of kind Mission, in the project In Progress.
     Native: Mode label (afk | hitl), review labels (review:fs ...), "blocked by" the missions it depends on,
     sub-issues = the tickets it closes. The identifier (FOR-n) is Linear's. Nobody edits this once it runs. -->
```toml nanofactory
budget = 120                # minutes of agent time; past it, stop: Problem
touches = []                # indicative: files and folders expected to change
decided = []                # accepted decisions it applies, e.g. ["FOR-3"]
```

## Why

How this mission serves the delivery, in two or three sentences.

## Context

What to read before starting, besides the decisions: documents, files, issues.

## Goal

The behaviour that will exist when the mission is done.

## Out of scope

What a reasonable agent might do here and must not.

## Acceptance

- [ ] A check that is a command or an observation, runnable today.

## Riskiest invariant

Only with a review label: the one property that must hold, in one sentence.

## Human decision

Only in `hitl` mode: the decision a person must take, and what the agent does before it.

## Stop when

What done looks like, and what makes the agent stop early (the budget always does).
