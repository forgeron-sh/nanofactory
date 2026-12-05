+++
id = "DEC-0004"
title = "Nanofactory is distributed as a Codebase layer"
status = "accepted"
kind = "architecture"
date = "2026-12-05"
supersedes = []
superseded_by = ""
+++

## Context

The three repositories are to move to Codebase (DLV-0002). Codebase layers can live in any repository (`gh:<owner>/<repo>//<path>@<tag>`) and declare an ownership per file.

## Decision

`layer/` is a Codebase layer named `nanofactory`. It manages `.nanofactory/` and `.claude/skills/nf-*` (updated with the layer), adds its region to `AGENTS.md`, and seeds `work/`, which belongs to the repository after creation.

Accepted by the owner on 2026-12-05.

## Options set aside

- Copying the files by hand into each repository: drifts at the first change.
- A layer inside `forgeron-sh/codebase`: ties the method's releases to Codebase's.

## Consequences

Updating the method is `codebase update` in each repository. The repository is public, so Codebase can read `gh:` sources from it without a token (MIS-0002 checks it).
