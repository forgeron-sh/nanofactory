+++
id = "DLV-0001"
title = "Nanofactory v0.1"
status = "done"
goal = "The method and its layer are published and can be installed from a tag."
origin = "human"
initiative = ""
plan = ""
appetite = "2 days"
decided = ["DEC-0001", "DEC-0002", "DEC-0003", "DEC-0004"]
+++

## Outcome

The method, its skills and its layer are published in `forgeron-sh/nanofactory`, tagged, and can be installed in a repository.

## Exit criteria

- [x] The layer renders with Codebase and the result passes `codebase check` (MIS-0001).
- [x] DEC-0001 and DEC-0004 are accepted or changed by the owner (accepted 2026-12-05).
- [x] Tag `v0.1.0`, and `gh:forgeron-sh/nanofactory//layer@v0.1.0` is readable from a CI runner (MIS-0002).

## Risks

Resolved: the repository is public, so Codebase reads it without a token.

## Missions

- [x] MIS-0001 Study the three repositories and write the method, skills and layer.
- [x] MIS-0002 Publish v0.1.0 and check that the layer can be read from CI.

## Out of scope

Applying the layer to the three repositories (DLV-0003).
