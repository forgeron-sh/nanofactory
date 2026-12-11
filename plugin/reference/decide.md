# Decisions and research

## Decision, bench, spike and research

**Decision.** An issue of kind `Decision`: what is decided, why, what was set aside, consequences, and a `## Delta` of the `Product` and `Architecture` documents. Details: `Kind` (`product`, `architecture`, `process`), `Gain`, `Risk`, `Size` (`XS` to `XL`, with what it means here), `Review if`, `From` (a pitch, a bench, a question, a ticket, or the owner). Planning applies the delta once the owner accepts it. An accepted decision is never edited: a later one supersedes it (*duplicate of*) or amends it (*related to*, and an **Amended** comment on the older one).

**Bench.** A measured choice between options (`decide.md`, Research: studies, spikes and benches).

**Spike.** One question answered within a timebox, with criteria fixed before it runs, closed by a verdict (`decide.md`, Research: studies, spikes and benches).

**Research.** A document titled `Research: ...`, in the drive of the project that produced it (NF-48): what was learnt, with sources and dates. Research born outside any delivery (a watch, a one-off analysis) stays in the team's drive. Details: `Kind` (`benchmark`, `survey`, `study`, `watch`, `spike`, `concept`), `Checked` (the date the sources were last checked), `Feeds`. Stale when `Checked` is too old for what it feeds.

## Choosing

A choice between real options goes through `nf-decide`. If it needs measuring, `nf-bench` first. A question nobody can answer without trying, measuring or sketching (can it be done, how much does it cost, what should it look like) is a spike: `nf-spike`.

## Research: studies, spikes and benches

Research is work like any other: framed before it runs, recorded as it goes, closed by a result a person can use. Three shapes, from the widest:

- a **study** is a delivery of type `Study` that answers the questions of an initiative (`delivery.md`, Initiative, pitch and delivery);
- a **spike** answers one question: can it be done, how much, what should it look like;
- a **bench** chooses between options, with measures. A bench often follows a spike that showed the options are feasible.

What is learnt and worth keeping, whatever produced it, is a `Research: ...` document in the drive of the project that produced it (NF-48). The project's `Delivery summary` summarises its research. The team's drive keeps one index, the document `Research` (`templates/research-index.md`): one line per project that produced research, with its theme, its verdicts counted and a link to its `Delivery summary`, and one line per research document born outside any delivery. When a delivery that produced research ends, planning adds its line in the same step as its `Delivery summary`. The team's drive holds nothing else of the research.

### The study

A study is a project with the label `Study`, in the initiative whose questions it answers. Its exit criteria are those questions, one checkbox each, answered when the spike or bench that carries it is `Done`. It may run beside the active delivery (`delivery.md`, Initiative, pitch and delivery). When it ends, its `Delivery summary` lists each question with its verdict, its `Research` document and the decisions or pitches it feeds, then the `Feature` deliveries it proposes (`templates/delivery-summary.md`). Its decisions are proposed with `nf-decide`; the owner accepts them as any other.

### The spike

A spike is an issue of kind `Spike`, described from `templates/spike.md`:

- **one question**, and the hypothesis it tests;
- its **type**, in its details: `feasibility` (can it be done, at what cost, under which conditions), `measure` (how much, where does the time go) or `concept` (what should it look like: a prototype, a mock-up, screens; the one a `Feature` delivery's `Design` milestone holds for a visible interface, `design-gate.md`, The design gate);
- a **baseline**: the status quo or a named alternative, so that the spike can conclude "change nothing";
- its **criteria**: gates that pass or fail, and measures with a metric and a threshold;
- its **protocol**: what is built, on which data, how many runs, what is measured;
- its **budget**, the timebox, in minutes of agent time; past it, the spike ends with what it has.

The rules:

1. **Criteria are fixed before the run.** A spike is `Todo` once its question, baseline, criteria and budget are written; in `hitl` mode the owner approves the criteria first. From `In Progress` on, its description is not edited: a criterion that proves wrong is a finding, written in the result, never a silent change.
2. **A spike changes no product code.** Its code lives on the branch `spike/<ID>-slug`, linked from the issue and never merged. Files that are not text (screens, recordings) are committed there and linked by commit.
3. **Every number comes with its environment**: the machine, the system, the versions of what was measured, the number of runs. A judgement (an estimate of effort, a risk) is called a judgement.
4. **A spike ends with a verdict**, its `Verdict` label: `confirmed` (the hypothesis holds), `conditional` (it holds under conditions, listed; each becomes a ticket in `Triage` or a proposed decision, *related to* the spike), `refuted` (it does not hold), `inconclusive` (the data cannot say; the result names what would settle it).
5. **Its result is a `Research: ...` document in the drive of the spike's project**, of kind `spike` or `concept`, from `templates/research.md`: the verdict first, then what was verified, the measures with their environment, the findings, and what the numbers do not show. The **Done** comment gives the verdict and cites the document.
6. **A spike run outside the method may be recorded afterwards.** Its description says `Recorded afterwards`, its criteria are marked as set afterwards, and it never claims they were fixed before the run.

A spike is worked like a ticket (claim by its branch, **Started**, **Progress**, **Done**), by the skill `nf-spike`, with no pull request: its **Done** names the branch and the commit instead.

### The bench

A bench answers "which option?" with measures, not opinions. It is an issue of kind `Bench` with two documents:

- `Frame`: kind (`tech`, `product`, `process`), who asked and for what, the problem, the constraints taken from decisions and `Architecture`, the criteria weighted `must`, `high` or `low`, the options and their results;
- `Rounds`: one entry per workshop round with the owner (who, what, what it changes), appended, never rewritten.

The measuring script and one throwaway folder per option live on the branch `bench/<ID>-slug`, linked from the issue.

The steps: **frame**; **research** (candidates that break a constraint are dropped; what is learnt becomes `Research` documents); **options** side by side; **try** the same small task with each option, measured by the same script; **workshop** with the owner (`Human`); **recommend** one option with its confidence and evidence (`In Review`); **decide**: a decision with `from` naming the bench, whose gain, risk and size come from the measures. The bench is `Done` when the owner accepts it.

## The decision

A decision settles one choice. Its title says what is decided, as a sentence that stays true once accepted ("Every delivery has a type"), not the question ("Should deliveries have a type?"). Its points are numbered so that the tickets that apply it can name them, and a point that needs no other is a ticket of its own (`ticket.md`, How to split). It never holds the work that applies it: that work is written in tickets of a delivery, which name the decision in `Decisions`.

## The spike

A spike answers one question (decide.md, Research: studies, spikes and benches). Its title is that question, ending with a question mark: "Can a snapshot of the target rebuild a worktree in under five seconds?", not "Target snapshot" or "Spike: caching". A second question is a second spike. Its timebox is its `Budget`, and its criteria are fixed before it runs (checklist C): a criterion that proves wrong is a finding, never a silent edit.

## C. Before a spike is `Todo`

- [ ] It asks one question, in one sentence, and says the hypothesis it tests.
- [ ] Its baseline is named: the status quo or an alternative, so that "change nothing" can be the answer.
- [ ] Every criterion is a gate that passes or fails, or a measure with a metric and a threshold, and says how it is measured.
- [ ] The protocol says what is built, on which data, how many runs, on which machine.
- [ ] `Type` is `feasibility`, `measure` or `concept`, and `Budget` is set in minutes.
- [ ] It belongs to a delivery of the team, usually a `Study`, and is *related to* what it feeds.
- [ ] In `hitl` mode, the owner approved the criteria in a comment.
- [ ] No other spike, bench or `Research:` document already answers the question.
