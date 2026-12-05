+++
id = "INI-0002"
title = "Codebase on the three repositories"
status = "planned"
appetite = "1 week"
decided = []
+++

## Outcome

Codebase, Minifactory and Stackforge each have a `codebase.toml` and pass `codebase check`.

## Exit criteria

- [ ] `codebase check` is conform in each repository, locally and in CI.

## Risks

Stackforge is a bun/moon monorepo; the `ts` layer may not fit it as is (see `docs/migration.md`).

## Missions

Written when the initiative is active.

## Out of scope

The work method (INI-0003).
