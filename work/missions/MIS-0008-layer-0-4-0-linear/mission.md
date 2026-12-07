+++
id = "MIS-0008"
title = "Layer 0.4.0: the work lives in Linear, under a write protocol"
status = "done"
delivery = "DLV-0005"
decided = ["DEC-0007"]
closes = []
context = ["DEC-0007", "layer/files/.nanofactory/METHOD.md", "DEC-0006"]
touches = ["layer/", "tests/", "tools/", "work/", "docs/", "README.md", ".github/workflows/"]
mode = "hitl"
review = []
depends_on = ["MIS-0007"]
budget = 240
+++

## Why

The owner chose on 2026-12-07 to run the whole method in Linear, without GitHub integration nor portability to Minifactory (DEC-0007, proposed). The layer must say how, and make the agent's updates rigorous.

## Goal

A repository that installs the layer 0.4.0 knows where its work lives in Linear, how every entity maps to Linear, what the agent writes at each event, and how to detect a record that fell behind.

## Out of scope

Creating anything in Linear; importing a `work/` folder (this repository's included).

## Acceptance

- [x] The layer renders and `codebase check` is conform.
- [x] `python3 -m unittest tests/test_check.py tests/test_check_work.py` passes.
- [x] `.nanofactory/check.py` fails on the seeded `nanofactory.toml` and passes once it is filled.
- [x] No file of the layer tells an agent to write `work/`.

## Human decision

DEC-0007 must be accepted by the owner before the pull request is merged; the layer is written from the choices the owner made on 2026-12-07. Accepted by the owner on 2026-12-07.

## Stop when

The pull request is open with CI green, or the budget is spent.
