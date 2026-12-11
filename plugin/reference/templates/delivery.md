<!-- Template of a delivery, the milestone: the description of a Linear project led by the team, in its initiative.
     Native: the goal is the project's summary, in one sentence; its start date is set when it goes In Progress, its target date is the latest due date of its tickets, within an appetite of one to three working days; the pitch, if any, is linked.
     Status: Backlog (draft), Planned (an accepted decision plans it), In Progress (the owner's go: the active delivery),
     Completed, Canceled. Its tickets are the project's issues.
     Its type is its project label in the group Delivery: Foundation, Feature (the default) or Study. A Study's exit criteria
     are its questions, one per spike or bench.
     Its name states its outcome and carries no version: the version is chosen at release. Its order among the team's
     deliveries is its project priority. How it is written and sized: delivery.md, The delivery; checklist D before Planned.
     The last exit criterion is always its Updates line (delta.md, Product, architecture and the delta): what the delivery will update in Product
     (features and their proofs, glossary terms) and in Architecture (sections), or "none". It comes from the pitch's
     Product delta and from the deltas of the decisions the delivery applies. A delivery does not close with one undone.
     A Feature delivery's first milestone is Design, unless its Design line says none or settled by (design-gate.md,
     The design gate): its execution tickets are not Todo before every issue of Design is closed with an answer. -->
## Exit criteria

- [ ] Observable conditions that end the delivery.
- [ ] Updates: Product, features `feature name` (finished) and their proofs; glossary term `term`; Architecture, section `Components`. Or: none.

## Risks

What could make it fail or grow, and the bench or decision that would reduce it.

## Out of scope

What belongs to a later delivery.

## Details

- Decided by: FOR-3 (the accepted decision that plans it, if any)
- Appetite: 1 working day (three at most)
- Design: milestone (or: none, and why; or: settled by P-FOR-2, FOR-3)
