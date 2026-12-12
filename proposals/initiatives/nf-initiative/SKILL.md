---
name: nf-initiative
description: PROPOSAL, not adopted. Frame and decompose an initiative (Nanofactory method) into its measure and an ordered list of pitches (deliveries). Use when the owner asks for a new initiative, a large goal to cut into deliveries, or to re-cut an initiative whose pitches no longer fit.
---

# Frame and decompose an initiative

Output: an initiative description from `initiative-template.md` and a list of pitches, each one a delivery stub (`Backlog`) with its appetite and its needs. No tickets: the Breakdown gate of each delivery cuts them later (flow v2, PR 65).

Inputs: the owner's goal. Read first, and ask nothing that they answer: `Product`, `Architecture`, the `Research` index, the team's initiatives and deliveries, and `delivery.md`, The initiative.

## 1. State the outcome and the measure

1. Write the outcome as a result a person can observe, in one sentence. If it starts with a verb of activity (write, study, set up, refactor), rewrite it as the state that follows.
2. Write the measure as `metric from X to Y by date, source`. It needs an evidence of completion someone can open (a number, a bench run, a page). If no number exists, the first pitch is a `Study` that creates the baseline.
3. Write what is out of scope in one to three lines.

## 2. Ask once, then assume

One batch of five questions at most, each with a recommended answer so that "ok" is enough: the outcome, the measure, the period, what must not change, what is out. Everything else becomes an `Assumption:` line. One second batch at most.

## 3. Cut into pitches

Cut by outcome a person can see, never by layer (database, API, screen).

1. Each pitch is a piece that can be built, integrated and finished alone (a Shape Up scope). Test: if it were the only one done, would something still work and be demonstrable?
2. Size by appetite, not estimate: 1 to 3 working days. Bigger than 3 days: narrow the problem, then split. A few hours: it is a ticket of another pitch, not a pitch.
3. One to five pitches. A sixth means two initiatives: cut at the seam with the fewest `Needs`.
4. Put the unknown first. A pitch whose solution is not known is a `Study`; the riskiest `Study` comes first, so a bad surprise costs a day, not a week.
5. Order by `Needs`. Everything with no `Needs` can run in parallel; do not chain what is independent. The first `Feature` is the thinnest path that makes the measure move.
6. Mark each pitch `must` or `nice`. The period is fixed and the scope varies: when the sum of appetites exceeds the period, drop `nice` pitches, never extend.
7. Detail only the next one or two pitches (a goal sentence and its `Done when`). The rest stay a line: they will change after the first results.

## 4. Check, then create

Lint with checklist E (proposal):

- [ ] The outcome is a state, the measure has a source and a target value.
- [ ] Reached test: if every `must` pitch is `Completed`, the measure is reached. If not, a pitch is missing.
- [ ] Every pitch is a visible outcome with an appetite of 1 to 3 days and its `Needs`; no cycle in `Needs`.
- [ ] Delegation test: a fresh agent can start the Research, Design and Spec gates of pitch 1 from its line and this description alone. If it would have to ask, the line is too vague.
- [ ] The first pitch settles the biggest unknown.
- [ ] No ticket, at most five pitches, at most four weeks.

Then `nf-plan` creates the initiative `Proposed` and one `Backlog` delivery per pitch with its three empty documents and its gate lines (flow v2, section 5). The owner moves the initiative `Active`.

## 5. Re-cut

After each delivery `Completed`, reread the `Unknowns`, the measure's `Current` line and the remaining pitches. Rewrite them as needed and say in one line in the update what changed. A pitch never grows: a bigger one is split, a dead one is `Canceled`.
