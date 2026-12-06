# Changelog of the layer `nanofactory`

## 0.3.0

Built for an orchestrator that runs several agents in parallel (Nanofactory DEC-0006). Migration from 0.2.0: [`migrations/README.md`](migrations/README.md).

- **One file per ticket**, `work/tickets/<ID>-slug.md`, with a template. A ticket found during a mission is born without a number in `work/tickets/triage/MIS-nnnn-slug.md`; `nf-plan` numbers it when it sorts. `work/tickets.md` is gone.
- **A mission writes only its own files**: its folder, the code, the tickets it creates or closes. `work/log.md` is gone: the telemetry is the front matter of `report.md` (minutes, budget, review, verdict, blocking, cause, verified, not verified, deviations, tickets created). Deliveries no longer list their missions.
- **One writer per number**: missions are numbered when the contract is written, tickets when they are sorted.
- **The branch is the lock**: an agent claims a mission by pushing its branch first (`mis/MIS-nnnn-slug` by default).
- **Budget**: a mission field in minutes; past it, the agent stops with `problem`.
- **New skill `nf-orchestrate`**: green main first, parallel runs on disjoint `touches`, reviews in fresh sub-agents, one digest of what waits on the owner, and the merge rule.
- **The merge rule**: an orchestrator merges alone only `afk` missions without review, `done`, with green CI; the owner merges the rest; nobody but a human changes a decision's status.
- **`.nanofactory/check.py`** validates `work/` (states, ids, references, triage, report front matter); a migrated repository marks its history in `work/nanofactory.toml` (`[legacy]`, the highest number per prefix before the migration), which exempts old entities from the 0.3.0-only checks.

## 0.2.0

Aligned with the current Minifactory model (its accepted decisions DEC-0063 to DEC-0075):

- The chain Initiative (`INI`, a measured outcome) > Pitch (`PIT`) > Delivery (`DLV`) > Mission > Ticket. What 0.1.0 called an initiative is a delivery.
- New: the bench (`BEN`, skill `nf-bench`), research (`RES`, replaces spikes), tickets (`work/tickets.md`, replaces the inbox), `work/product.md` (replaces `vision.md`), `work/architecture.md`, `work/plan.md` (replaces `roadmap.md`).
- Missions: `delivery`, `closes`, `context`; state `human`. Decisions: `gain`, `risk`, `size`, `size_means`, `review_if`, `from`, `amended_by`, and a `## Delta`.
- The targeted review blocks only with a test that fails on the reviewed commit, and has a do-not-flag list.

No repository used 0.1.0 when 0.2.0 was published, so there is no migration.

## 0.1.0

First version: the method (`.nanofactory/`), five skills (`nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`), a region of `AGENTS.md`, and a seeded `work/` folder.
