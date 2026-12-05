+++
id = "DEC-0004"
title = "Nanofactory is distributed as a Codebase layer"
status = "proposed"
kind = "architecture"
date = "2026-12-05"
supersedes = []
superseded_by = ""
+++

## Context

The three repositories are to move to Codebase (INI-0002). Codebase layers can live in any repository (`gh:<owner>/<repo>//<path>@<tag>`) and declare an ownership per file.

## Decision

`layer/` is a Codebase layer named `nanofactory`. It manages `.nanofactory/` and `.claude/skills/nf-*` (updated with the layer), adds its region to `AGENTS.md`, and seeds `work/`, which belongs to the repository after creation.

## Options set aside

- Copying the files by hand into each repository: drifts at the first change.
- A layer inside `forgeron-sh/codebase`: ties the method's releases to Codebase's.

## Consequences

Updating the method is `codebase update` in each repository. Codebase reads `gh:` sources without a token; whether a private `forgeron-sh/nanofactory` can be read from CI is open (MIS-0002).
