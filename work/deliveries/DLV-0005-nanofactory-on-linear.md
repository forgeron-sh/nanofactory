+++
id = "DLV-0005"
title = "Nanofactory on Linear (layer 0.4.0)"
status = "active"
goal = "The work of a repository lives in Linear, kept true by the agent under a written protocol, and checked by nf-audit."
origin = "human"
initiative = ""
plan = "DEC-0007"
appetite = "1 week"
+++

## Exit criteria

- [x] DEC-0007 is accepted by the owner.
- [ ] The layer 0.4.0 renders and `codebase check` is conform; `check.py` and its tests pass in CI.
- [ ] The owner has created the team(s), the four statuses and the three views in the workspace `forgeronsh`; `nf-setup` has created the labels and documents.
- [ ] One real mission has run end to end on Linear, and `nf-audit` printed nothing at its close.
- [ ] This repository's `work/` is imported into Linear and deleted.

## Risks

- The Linear service of the workspace may lack a feature the method assumes (custom statuses, a status of type triage, exclusive label groups): `nf-setup` checks each, and a gap becomes a question to the owner.
- Without a Linear user for the agent, the owner-only moves cannot be proved from history.

## Out of scope

Importing codebase, minifactory and stackforge (DLV-0003 continues, towards Linear).
