# Work

Nanofactory is built with its own method. Until this `work/` is imported into Linear, it follows the 0.3.0 method in files: `layer/files/.nanofactory/METHOD.md` and its templates at the tag `v0.3.0` (`git show v0.3.0:layer/files/.nanofactory/METHOD.md`, or the commit `893f10e` if the tag is not pushed).

## Local conventions

- Check command: render the layer and run `codebase check` in the result (see `../AGENTS.md`); CI does it in `.github/workflows/check.yml`.
- Branches: one per mission, `mis/MIS-nnnn-slug`; pushing it claims the mission.
- Work check: `python3 tools/check_work.py work` must print nothing (CI runs it, with the tests of `tests/`). This `work/` follows the 0.3.0 method (files) until it is imported into Linear; the layer itself is 0.4.0 (DEC-0007).
