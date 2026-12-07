+++
mission = "MIS-0008"
date = "2026-12-07"
minutes = 210
budget = 240
budget_exceeded = false
review = []
verdict = ""
blocking = 0
cause = "none"
verified = ["layer rendered with path:layer and codebase v0.2.0 release binary, codebase check conform (0 errors, 0 warnings, 1 info)", "check.py on the rendered layer: fails on the seeded nanofactory.toml with 3 lines, passes once filled", "python3 -m unittest tests/test_check.py tests/test_check_work.py: 34 tests pass", "touches appears in the rendered layer only as the 0.3.0 field mapped by nf-setup's import", "tools/check_work.py prints nothing on this repository's work/", "no file of the rendered layer tells an agent to write work/ (grep; only nf-setup's import table names it)"]
not_verified = ["the skills against the Linear workspace: nothing was created there", "that the workspace's Linear service supports custom statuses, a status of type triage and exclusive label groups", "nf-audit on a real team", "reading the layer from the tag v0.4.0, until the owner pushes it"]
deviations = ["branch claude/charming-brahmagupta-7dzowe instead of mis/MIS-0008-layer-0-4-0-linear: the session may push only to that branch", "the mission was written and run in the same session, from the owner's request; DLV-0005 and plan.md were written by it too", "the layer was written while DEC-0007 was proposed; the owner accepted it on 2026-12-07, before the merge, and its delta was applied to work/product.md then", "the 0.3.0 check moved to tools/check_work.py with its tests, to keep checking this repository's work/", "AGENTS.md of this repository updated: its line on the Minifactory model became false", "minutes are declared, about"]
tickets_created = []
+++

## Summary

Layer 0.4.0, from DEC-0007 (proposed): the work lives in Linear. `METHOD.md` maps every entity to Linear (initiatives, projects, issues of kind Mission, Decision, Bench and the six ticket kinds, documents for pitches, reports, reviews, research, product and architecture), with labels, statuses and a `toml nanofactory` fields block. The new `protocol.md` makes the updates rigorous: write before going on, read back, append-only prefixed comments, the order of writes with git, stop when Linear cannot be written, owner-only moves, and 25 audit rules. Each level (team, initiative, project, mission, ticket) has a drive of documents for its deliverables. After the owner's review of the draft, missions became briefs that group ready tickets (their sub-issues), over one or more resumable sessions, with a scope in words instead of `touches` and a scope check before the merge. Two new skills: `nf-setup` (team, labels, documents, import of a 0.3.0 `work/`) and `nf-audit` (Linear against git and GitHub). The seven skills, the checklist, the review and the templates are rewritten for Linear. `check.py` now validates `nanofactory.toml` and refuses a leftover `work/`.

## Acceptance

| Check | Result | How it was checked |
| --- | --- | --- |
| Layer renders, conform | pass | `codebase new demo --policy gh:forgeron-sh/codebase@v0.2.0 --shape simple --layer path:layer --defaults`, `codebase check` |
| Tests of the checks | pass | `python3 -m unittest tests/test_check.py tests/test_check_work.py` |
| Seeded config fails, filled config passes | pass | `python3 .nanofactory/check.py` in the demo, before and after filling it |
| No instruction to write `work/` | pass | `grep -rn "work/"` in the rendered `.nanofactory`, `.claude` and `AGENTS.md` |

## Notes

Read on 2026-12-07 in the workspace `forgeronsh`: one team `FOR`, created that day, empty; the standard statuses only; labels Bug, Feature, Improvement. The connector cannot create teams, statuses, views or templates: `nf-setup` lists them for the owner. Open for the owner: one team per repository (the method assumes it) and a Linear user for the agent.
