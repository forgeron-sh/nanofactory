+++
id = "DLV-0002"
title = "Codebase on the three repositories"
status = "active"
goal = "Codebase, Minifactory and Stackforge each pass codebase check."
origin = "human"
initiative = ""
plan = ""
appetite = "1 week"
decided = []
+++

## Outcome

Codebase, Minifactory and Stackforge each have a `codebase.toml` and pass `codebase check`.

## Exit criteria

- [ ] `codebase check` is conform in each repository, locally and in CI.

## Risks

Stackforge is a bun/moon monorepo; the `ts` layer may not fit it as is (see `docs/migration.md`).

## Out of scope

The work method (DLV-0003).
