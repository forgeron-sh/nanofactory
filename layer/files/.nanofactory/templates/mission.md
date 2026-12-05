+++
id = "MIS-nnnn"
title = "A behaviour, in a few words"
status = "draft"            # draft | ready | running | review | done | problem | abandoned
initiative = "INI-nnnn"
decided = []                # accepted decisions this mission applies, e.g. ["DEC-0012"]
depends_on = []             # missions that must be done first
mode = "afk"                # afk | hitl
review = []                 # triggers: fs, secrets, input, concurrency, contract, data
touches = []                # indicative: files and folders expected to change
+++

## Why

How this mission serves the initiative, in two or three sentences.

## Goal

The behaviour that will exist when the mission is done.

## Out of scope

What a reasonable agent might do here and must not.

## Acceptance

- [ ] A check that is a command or an observation, runnable today.
- [ ] ...

## Riskiest invariant

Only when `review` is not empty: the one property that must hold, in one sentence.

## Human decision

Only in `hitl` mode: the decision a person must take, and what the agent does before it.

## Stop when

What done looks like, and what makes the agent stop early.
