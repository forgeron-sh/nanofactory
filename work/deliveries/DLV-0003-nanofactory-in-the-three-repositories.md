+++
id = "DLV-0003"
title = "Nanofactory in the three repositories"
status = "active"
goal = "The three repositories run on Nanofactory; their old work systems are converted."
origin = "human"
initiative = ""
plan = ""
appetite = "1 week"
decided = ["DEC-0003"]
+++

## Outcome

The three repositories carry the Nanofactory files (by copy until Codebase is reworked, then by the layer) and their old work systems are converted (`docs/migration.md`).

## Exit criteria

- [ ] Each repository has `work/` in the Nanofactory shape, with its history kept.
- [ ] The old flow documents and prompts are removed or superseded by decision.
- [ ] One mission has run end to end with the new method in each repository.

## Risks

Stackforge changes its tracking for the fourth time; old references must stay findable.

## Missions

- [ ] MIS-0003 Align the method with the current Minifactory model (layer 0.2.0).
- [ ] MIS-0004 Migrate codebase to Nanofactory.
- [ ] MIS-0005 Migrate minifactory to Nanofactory.
- [ ] MIS-0006 Migrate stackforge to Nanofactory.

## Out of scope

Importing `work/` into the Minifactory CLI.
