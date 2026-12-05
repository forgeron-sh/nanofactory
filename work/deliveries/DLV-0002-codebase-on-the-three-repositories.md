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

## Missions

Paused on 2026-12-05 until Codebase is reworked (TSK-0001, TSK-0002, QST-0001, QST-0002). Minifactory: forgeron-sh/minifactory#161, draft.

## Out of scope

The work method (DLV-0003).
