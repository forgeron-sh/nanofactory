<!-- Template of a spike: the description of an issue of kind Spike (decide.md, Research: studies, spikes and benches).
     Status: Backlog (asked), Todo (framed: question, baseline, criteria and budget written; in hitl mode, approved by the owner),
     In Progress (running), Human, Problem, Done (reported, with its Verdict label), Canceled (dropped).
     Native: project (often a Study), Mode label, "related to" what it feeds. The code lives on the branch spike/<ID>-slug,
     never merged. Nobody edits this description once the spike is In Progress: a criterion that proves wrong is a finding.
     Its title is its question, ending with a question mark (decide.md, The spike). -->
## Question

The one question this spike answers, in one sentence.

## Hypothesis

What we expect, so that the result can confirm or refute it.

## Baseline

The status quo, or the named alternative the result is compared with.

## Criteria

| Criterion | Kind | Threshold | How it is measured |
| --- | --- | --- | --- |
| ... | gate | passes or fails | ... |
| ... | measure | under 50 ms at p95 | ... |

## Protocol

What is built, on which data, how many runs, what is measured, on which machine.

## Out of scope

What a reasonable agent might try here and must not.

## Details

- Type: feasibility (feasibility, measure or concept)
- Budget: 90 min
- Feeds: the initiative, pitch, decision or bench it informs
- From: FOR-9 (or the owner)
