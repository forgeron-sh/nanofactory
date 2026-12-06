+++
id = "MIS-0007"
title = "Layer 0.3.0: parallel agents and an orchestrator"
status = "done"
delivery = "DLV-0004"
decided = ["DEC-0006"]
closes = []
context = ["DEC-0006", "layer/files/.nanofactory/METHOD.md"]
touches = ["layer/", "tests/", "work/", "docs/", "README.md", ".github/workflows/"]
mode = "afk"
review = []
depends_on = ["MIS-0003"]
budget = 240
+++

## Goal

Several agents can run missions of the same repository at once without writing the same file, and an orchestrator can schedule and merge them under a written rule.

## Acceptance

- [x] The layer renders and `codebase check` is conform.
- [x] `python3 -m unittest tests/test_check.py` passes.
- [x] `check.py` passes on the rendered layer and on `work/`.
- [x] No file of the layer tells a mission to write `log.md`, `tickets.md`, `plan.md` or its delivery.

## Stop when

The pull request is merged with the CI green, or the budget is spent.
