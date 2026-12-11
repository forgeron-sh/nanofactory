# Decisions and research

## Decision, bench, spike and research

**Decision.** An issue of kind `Decision` (The decision, below).

- Its description says what is decided, why, what was set aside, the consequences, and a `## Delta` of the `Product` and `Architecture` documents.
- Its details: `Kind` (`product`, `architecture`, `process`), `Gain`, `Risk`, `Size` (`XS` to `XL`, with what it means here), `Review if`, `From` (a pitch, a bench, a question, a ticket, or the owner).
- Planning applies its delta once the owner accepts it.
- An accepted decision is never edited. A later decision supersedes it (*duplicate of*), or amends it (*related to*, and an **Amended** comment from planning on the older one).

**Bench.** A measured choice between options (The bench, below).

**Spike.** One question answered within a timebox, with criteria fixed before it runs, closed by a verdict (The spike, below).

**Research.** A document titled `Research: ...`: what was learnt, with sources and dates; never a figure without its source.

- It lives in the drive of the project that produced it; research born outside any delivery (a watch, a one-off analysis) lives in the team's drive.
- Its details: `Kind` (`benchmark`, `survey`, `study`, `watch`, `spike`, `concept`), `Checked` (the date the sources were last checked), `Feeds`.
- It is stale when `Checked` is too old for what it feeds.

## Choosing

| The need | The skill |
| --- | --- |
| a choice between real options, with the evidence in hand | `nf-decide` |
| a choice that needs measuring | `nf-bench` first, then `nf-decide` |
| a question nobody can answer without trying, measuring or sketching (can it be done, how much does it cost, what should it look like) | `nf-spike` |

## Research: studies, spikes and benches

Research is work like any other: framed before it runs, recorded as it goes, closed by a result a person can use.

| Shape | What it answers |
| --- | --- |
| study | the questions of an initiative, as a delivery of type `Study` (`delivery.md`, Initiative, pitch and delivery) |
| spike | one question: can it be done, how much, what should it look like |
| bench | which option, with measures; it often follows a spike that showed the options are feasible |

- What is learnt and worth keeping, whatever produced it, is a `Research: ...` document in the drive of the project that produced it.
- The project's `Delivery summary` summarises its research.
- The team's drive keeps one index, the document `Research` (`templates/research-index.md`): one line per project that produced research (its theme, its verdicts counted, a link to its `Delivery summary`), and one line per research document born outside any delivery.
- When a delivery that produced research ends, planning adds its line to the index in the same step as its `Delivery summary`.
- The team's drive holds nothing else of the research.

### The study

- A study is a project with the label `Study`, in the initiative whose questions it answers.
- Its exit criteria are those questions, one checkbox each, answered when the spike or bench that carries it is `Done`.
- It may run beside the active delivery.
- When it ends, its `Delivery summary` lists each question with its verdict, its `Research` document and the decisions or pitches it feeds, then the `Feature` deliveries it proposes (`templates/delivery-summary.md`).
- Its decisions are proposed with `nf-decide`; the owner accepts them as any other.

### The spike

A spike is an issue of kind `Spike`, described from `templates/spike.md`:

| Part | What it holds |
| --- | --- |
| question | one question, and the hypothesis it tests |
| type, in its details | `feasibility` (can it be done, at what cost, under which conditions), `measure` (how much, where does the time go) or `concept` (what should it look like: a prototype, a mock-up, screens; the spike a `Feature` delivery's `Design` milestone holds for a visible interface, `design-gate.md`, The Design milestone) |
| baseline | the status quo or a named alternative, so that the spike can conclude "change nothing" |
| criteria | gates that pass or fail, and measures with a metric and a threshold |
| protocol | what is built, on which data, how many runs, what is measured |
| budget | the timebox, in minutes of agent time; past it, the spike ends with what it has |

The rules:

1. **Criteria are fixed before the run.** A spike is `Todo` once its question, baseline, criteria and budget are written; in `hitl` mode the owner approves the criteria first. From `In Progress` on, its description is not edited: a criterion that proves wrong is a finding, written with why in the result, never a silent change, and the spike goes on with the criterion as written.
2. **A spike changes no product code.** Its code lives on the branch `spike/<ID>-slug`, linked from the issue and never merged, with one throwaway folder per option or variant; the branch keeps only the harness, the data and the raw outputs. Files that are not text (screens, recordings) are committed there and linked by commit.
3. **Every number comes with its environment**: the machine, the system, the versions of what was measured, the number of runs. A judgement (an estimate of effort, a risk) is called a judgement.
4. **A spike ends with a verdict**, its `Verdict` label:
   - `confirmed`: the hypothesis holds;
   - `conditional`: it holds under conditions, listed; each becomes a ticket in `Triage` or a proposed decision, *related to* the spike;
   - `refuted`: it does not hold;
   - `inconclusive`: the data cannot say; the result names what would settle it.
5. **Its result is a `Research: ...` document in the drive of the spike's project**, of kind `spike` or `concept`, from `templates/research.md`: the verdict first, then what was verified, criterion by criterion, the measures with their environment, the findings, and what the numbers do not show. The **Done** comment gives the verdict and cites the document.
6. **A spike run outside the method may be recorded afterwards.** Its description says `Recorded afterwards` at its top, its criteria heading is followed by `(set afterwards)`, and it never claims they were fixed before the run. Its **Started** and **Done** say `Recorded afterwards`, and its `Time` says `not measured` when it was not.

The skill `nf-spike` works a spike like a ticket (claim by its branch, **Started**, **Progress**, **Done**), with no pull request: its **Done** names the branch and the commit instead.

### The bench

A bench answers "which option?" with measures, not opinions. It is an issue of kind `Bench` with two documents:

- `Frame`: kind (`tech`, `product`, `process`), who asked and for what, the problem, the constraints taken from accepted decisions and `Architecture`, a timebox, the criteria weighted `must`, `high` or `low`, the options and their results;
- `Rounds`: one entry per workshop round with the owner (who, what, what it changes), appended, never rewritten.

The measuring script and one throwaway folder per option live on the branch `bench/<ID>-slug`, linked from the issue.

The steps, in order:

1. **Frame.**
2. **Research**: candidates that break a constraint are dropped, with the reason; what is learnt and worth keeping becomes `Research` documents, never files in the repository.
3. **Options** side by side.
4. **Try** the same small task with each option, measured by the same script.
5. **Workshop** with the owner (`Human`).
6. **Recommend** one option with its confidence and evidence (`In Review`).
7. **Decide**: a decision with `From` naming the bench, whose gain, risk and size come from the measures.

The bench is `Done` when the owner accepts its decision. A bench may be dropped (`Canceled`, with one line of why) when the answer becomes obvious.

## The decision

- A decision settles one choice.
- Its title says what is decided, as a sentence that stays true once accepted ("Every delivery has a type"), not the question ("Should deliveries have a type?").
- Its points are numbered, so that the tickets that apply it can name them; a point that needs no other is a ticket of its own (`ticket.md`, How to split).
- It never holds the work that applies it: that work is written in tickets of a delivery, which name the decision in `Decisions`.

## The spike

- A spike's title is its question, ending with a question mark: "Can a snapshot of the target rebuild a worktree in under five seconds?", not "Target snapshot" or "Spike: caching".
- A second question is a second spike.
- Its timebox is its `Budget`, and its criteria are fixed before it runs (Research: studies, spikes and benches, The spike, rule 1; checklist C).

## C. Before a spike is `Todo`

Each line checks a part of Research: studies, spikes and benches, The spike.

- [ ] It asks one question, in one sentence, and says the hypothesis it tests.
- [ ] Its baseline is named.
- [ ] Every criterion is a gate or a measure, and says how it is measured.
- [ ] Its protocol is written.
- [ ] `Type` is `feasibility`, `measure` or `concept`, and `Budget` is set in minutes.
- [ ] It belongs to a delivery of the team, usually a `Study`, and is *related to* what it feeds.
- [ ] In `hitl` mode, the owner approved the criteria in a comment (rule 1).
- [ ] No other spike, bench or `Research:` document already answers the question.
