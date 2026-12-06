# Work

Nanofactory is built with its own method: `../layer/files/.nanofactory/METHOD.md`. Templates are in `../layer/files/.nanofactory/templates/`.

## Local conventions

- Check command: render the layer and run `codebase check` in the result (see `../AGENTS.md`); CI does it in `.github/workflows/check.yml`.
- Branches: one per mission, `mis/MIS-nnnn-slug`; pushing it claims the mission.
- Work check: `python3 layer/files/.nanofactory/check.py work` must print nothing (CI runs it, with the tests of `tests/test_check.py`).
