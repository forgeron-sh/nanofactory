+++
id = "MIS-0001"
title = "Study the three repositories and write the method, skills and layer"
status = "done"
initiative = "INI-0001"
decided = []
depends_on = []
mode = "hitl"
review = []
touches = ["docs/", "layer/", "work/", "README.md", "AGENTS.md"]
+++

## Why

Nanofactory must rest on what actually worked in Codebase, Minifactory and Stackforge, not on assumptions.

## Goal

A study of the three repositories, and a first version of the method, checklists, templates, skills and Codebase layer drawn from it.

## Out of scope

Changing the three repositories.

## Acceptance

- [x] `docs/analysis.md` sources every figure.
- [x] The layer renders with `codebase new --layer path:layer` and the result passes `codebase check`.

## Human decision

Review policy, hosting and numbering: taken by the owner on 2026-12-05 (DEC-0002, DEC-0003, repository in `forgeron-sh`).

## Stop when

The repository is pushed with a pull request.
