+++
id = "DEC-0005"
title = "Nanofactory follows the current Minifactory model: initiative, pitch, delivery, mission, ticket, bench, research, product"
status = "superseded"
kind = "process"
gain = "A later import into Minifactory stays mechanical; the bench, product design and tickets the owner asked for are part of the method."
risk = "More files to keep true than in 0.1.0; mitigated by keeping pitches, architecture and initiatives optional."
size = "M"
size_means = "Rewrites the method, templates and skills; three repositories to migrate."
review_if = "Minifactory changes its model again, or a folder of the method stays empty in all three repositories for a month."
from = "human"
superseded_by = "DEC-0007"
amended_by = ["DEC-0006"]
+++

## Context

DEC-0001 was written from a copy of Minifactory 1 741 commits behind its `main`. The current model (Minifactory DEC-0063 to DEC-0075, accepted there) has a chain Initiative > Pitch > Delivery > Mission > Ticket, a bench, research, a product and an architecture. What Nanofactory 0.1.0 called an initiative is a delivery there.

## Decision

Nanofactory 0.2.0 uses the entities, prefixes, fields and states of the current model, as described in `.nanofactory/METHOD.md` section 3, and keeps its own deliberate differences (section 9): targeted review, indicative `touches`, no `checks` or `held` state, no entity that needs a CLI or a server. If accepted, it amends DEC-0001 on the list of folders; the rest of DEC-0001 holds.

The deliveries of this repository are renamed `INI-0001..0003` → `DLV-0001..0003`, same numbers: DEC-0003 holds, only the prefix follows the model.

Accepted by the owner on 2026-12-06.

## Options set aside

- Stay on 0.1.0: the three repositories would migrate twice, and Minifactory itself would run a method that contradicts its own decisions.
- Copy the whole Minifactory model: sessions, drives, gate timers and the optimizer need a CLI or a server.

## Consequences

Layer 0.2.0. Nanofactory's own `work/` is converted. `docs/analysis.md` carries a correction for the Minifactory part. On acceptance, the owner sets `amended_by = ["DEC-0005"]` on DEC-0001.

## Delta

- `+ FEAT-0003` bench, research, tickets, product, architecture; skill `nf-bench`.
