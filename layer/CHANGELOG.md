# Changelog of the layer `nanofactory`

## 0.2.0

Aligned with the current Minifactory model (its accepted decisions DEC-0063 to DEC-0075):

- The chain Initiative (`INI`, a measured outcome) > Pitch (`PIT`) > Delivery (`DLV`) > Mission > Ticket. What 0.1.0 called an initiative is a delivery.
- New: the bench (`BEN`, skill `nf-bench`), research (`RES`, replaces spikes), tickets (`work/tickets.md`, replaces the inbox), `work/product.md` (replaces `vision.md`), `work/architecture.md`, `work/plan.md` (replaces `roadmap.md`).
- Missions: `delivery`, `closes`, `context`; state `human`. Decisions: `gain`, `risk`, `size`, `size_means`, `review_if`, `from`, `amended_by`, and a `## Delta`.
- The targeted review blocks only with a test that fails on the reviewed commit, and has a do-not-flag list.

No repository used 0.1.0 when 0.2.0 was published, so there is no migration.

## 0.1.0

First version: the method (`.nanofactory/`), five skills (`nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`), a region of `AGENTS.md`, and a seeded `work/` folder.
