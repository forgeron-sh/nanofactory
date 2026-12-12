---
name: nf-plan
description: Plan the work (Nanofactory V2) - frame an initiative and cut it into pitches, open a delivery when the owner bets on a pitch, and break a framed delivery into tickets. Use when the owner states a large goal, picks a pitch to bet on, or asks to break down a delivery whose gates hold.
---

# Plan

Three moves, each one a step of the lifecycle. Read `${CLAUDE_PLUGIN_ROOT}/reference/model.md` and `frame.md`; ask the owner by the protocol of `frame.md` (one batch of five questions at most, each with a recommended answer). Never number anything: Linear numbers issues and projects.

## Initiative: outcome, measure, pitches

1. Write the outcome as a state a person can observe, and the measure as `metric from X to Y by date, source`. With no baseline, the first pitch is a study that creates it.
2. Cut into pitches by outcome a person can see, never by layer. Each pitch can be built, integrated and finished alone; appetite 1 to 3 days; one to five pitches (a sixth means two initiatives).
3. Put the riskiest unknown first. Order by `Needs`; what is independent runs in parallel. Mark each `must` or `nice`: the period is fixed, `nice` is dropped first.
4. Detail only the next one or two pitches. Check: every `must` done means the measure is reached; a fresh agent could frame pitch 1 from its row alone.
5. Create the initiative `Proposed` from `templates/initiative.md`. The owner sets it `Active`. Re-cut the remaining rows after each delivery.

## Delivery: when the owner bets on a pitch

1. Create the project in `Backlog` from `templates/delivery.md`: the Brief from the pitch row, `Done when`, appetite, budget, target date, priority.
2. Write the three gate lines. For each kind, reference an existing pool issue when one fits (search the team's `Research`, `Design` and `Spec` issues first), else create one in no project with its empty document from the template, else propose `none, <why>`.
3. The owner moves it to `Planned` (the bet). Framing is `nf-research` and `nf-design` on the pool issues.

## Breakdown: when every gate holds

1. Read the delivery's Brief and the Briefs of its gates and `Refs`, and the code the work touches.
2. Write atomic tickets from `templates/ticket.md`: one concern each, runnable acceptance, `Scope`, `Areas` narrow enough for parallel work, `Refs`, the riskiest invariant where you know it. Link order with *blocked by* only where order really matters.
3. Add the landing ticket (label `delivery-landing`), the delivery branch `delivery/P-NF-n` and its draft pull request.
4. More than 6 tickets or more than the appetite: say so; the delivery is two, or an initiative.
5. Set the tickets `Todo` and an estimate on each. The owner moves the delivery `In Progress`; the dispatcher takes over.
