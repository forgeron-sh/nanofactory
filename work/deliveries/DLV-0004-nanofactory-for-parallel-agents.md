+++
id = "DLV-0004"
title = "Nanofactory for parallel agents (layer 0.3.0)"
status = "done"
goal = "Several agents run missions at once without conflicts, under an orchestrator."
origin = "human"
initiative = ""
plan = ""
appetite = "1 day"
decided = ["DEC-0006"]
+++

## Outcome

Layer 0.3.0: one file per ticket, a mission writes only its own files, the branch as claim, `nf-orchestrate`, mission budgets, a machine-readable report and `.nanofactory/check.py`.

## Exit criteria

- [x] The layer renders and `codebase check` is conform.
- [x] `check.py` passes on the rendered layer and on this repository's `work/`, and its tests pass in CI.
- [x] A migration note leads a 0.2.0 repository to 0.3.0, history included.

## Risks

The three repositories still carry 0.2.0 drafts: they move to 0.3.0 within DLV-0003.

## Out of scope

Migrating the three repositories (DLV-0003).
