+++
mission = "MIS-0007"
date = "2026-12-06"
minutes = 180
budget = 240
budget_exceeded = false
review = []
verdict = ""
blocking = 0
cause = "none"
verified = ["layer rendered with path:layer and codebase v0.2.0 release binary, codebase check conform", "check.py prints nothing on the rendered layer", "python3 -m unittest tests/test_check.py: 20 tests pass", "check.py prints nothing on this repository's work/"]
not_verified = ["nf-orchestrate on a real run of parallel agents", "the [legacy] table on the codebase repository itself (dry run only: 89 errors on old files without it)", "reading the layer from the tag v0.3.0, until the owner pushes it"]
deviations = ["the migration note is in layer/migrations/README.md: Codebase reserves migrations/v<X.Y.Z>/ for <id>.toml files and refused a README there (CBK-0400)", "minutes are declared, about"]
tickets_created = []
+++

## Summary

Layer 0.3.0, from DEC-0006: one file per ticket, triage tickets born unnumbered, a mission writes only its own files, the branch as claim, `nf-orchestrate`, mission budgets, a machine-readable report front matter, `.nanofactory/check.py` with its tests, a merge rule, and `work/nanofactory.toml` `[legacy]` for repositories with a history. This repository's `work/` is converted the same way.

## Acceptance

| Check | Result | How it was checked |
| --- | --- | --- |
| Layer renders, conform | pass | `codebase new demo --policy gh:forgeron-sh/codebase@v0.2.0 --shape simple --layer path:layer --defaults`, `codebase check`: 0 errors, 0 warnings, 1 info |
| Tests of the check | pass | `python3 -m unittest tests/test_check.py` |
| Check on rendered layer and on `work/` | pass | `python3 .nanofactory/check.py` in the demo, `python3 layer/files/.nanofactory/check.py work` here |
| No mission writes a shared file | pass | `grep -rn 'log.md\|tickets.md\|plan.md'` in the rendered layer: only planning writes `plan.md` |

## Notes

DEC-0005 and DEC-0006 were accepted by the owner on 2026-12-06. The tag `v0.3.0` must be pushed by the owner: the session's proxy refuses tag pushes.
