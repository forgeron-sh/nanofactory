+++
id = "MIS-0003"
title = "Align the method with the current Minifactory model (layer 0.2.0)"
status = "done"
delivery = "DLV-0003"
decided = ["DEC-0005"]
closes = []
context = ["Minifactory work/decisions/DEC-0063 to DEC-0075", "DEC-0005"]
touches = ["layer/", "work/", "docs/", "README.md"]
mode = "hitl"
review = []
depends_on = ["MIS-0002"]
+++

## Goal

The layer renders the entities, fields and states of the current Minifactory model, with Nanofactory's deliberate differences written down.

## Acceptance

- [x] The layer renders and `codebase check` is conform (CI `layer` job).
- [x] No file of the layer mentions inbox, roadmap, vision or spikes.

## Human decision

Accept, change or reject DEC-0005. The owner asked on 2026-12-05 to port the method into the three repositories; the alignment is built on DEC-0005 while it is `proposed`, and waits for it before merge. The owner accepted DEC-0005 on 2026-12-06.

## Stop when

The pull request is open with the CI green.
