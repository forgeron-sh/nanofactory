---
name: nf-spike
description: Frame, run and close a spike in Linear (Nanofactory method) - one question answered within a timebox, criteria fixed before it runs, a verdict at the end. Use when nobody can answer a question without trying, measuring or sketching (can it be done, how much does it cost, where does the time go, what should it look like), when the owner asks for a spike, a proof of concept, a prototype or a study, or to record afterwards a spike run outside the method.
---

# Run a spike

Frames, runs and closes one spike: one question, criteria fixed before the run, a verdict and its `Research` document at the end.

Inputs: the question, and the delivery or design it serves. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team; the spike branch follows `landing.md`, Where things are, unless the team's `Configuration` document says otherwise.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. A spike that chooses between options is a bench (`nf-bench`); a question answered by reading alone is a `Research:` document (`nf-decide`).

## 1. Frame

Read `decide.md`, Research: studies, spikes and benches, and `records.md`, What the service keeps and Comments.

1. Search the team's spikes, benches, `Research` index and `Research:` documents for the same question; build on what exists.
2. Write the issue of kind `Spike` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/spike.md` (The spike), titled as `decide.md`, The spike, says, in its delivery and *related to* what it feeds. For a spike of a `Design` milestone, read `design-gate.md`, The design gate, at this step.
3. Read `decide.md`, The spike and C, and lint it with checklist C. In `afk` mode, set `Todo`. In `hitl` mode, set `Human` and ask the owner to approve the criteria; set `Todo` once they have (rule 1).

## 2. Run

Read `work.md`, Findings, Sessions and When to stop and ask; these steps read nothing more.

1. Claim it as `nf-run` claims a ticket, with no pull request: push the spike branch from the default branch, then `In Progress`, assignee, the link, **Started** (`decide.md`, The spike).
2. Follow the protocol on the branch under rules 1 to 3 of The spike.
3. Write a **Progress** for each result worth recording, with its commit and command. Past the `Budget`, stop with **Handed over** and `Problem`, or close with the verdict the data allows.

## 3. Close

Read `records.md`, Drives. These steps read nothing more of the reference; `nf-audit` at step 4 reads its own.

1. Write the `Research: ...` document as rule 5 of The spike says, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research.md`, its sources the branch and commit (`core.md`, Principles, 10).
2. Set its `Verdict` label, and do what that verdict asks (rule 4).
3. Comment **Done** in the spike's shape of `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`; status `Done`. The branch is never merged.
4. `nf-audit` on the spike prints nothing.

## Recording a spike afterwards

Reads what Frame, Run and Close name, and nothing more. Record it the same way, as rule 6 of The spike says.

Tell the owner, in a few lines, the spike's identifier, its verdict, the conditions it leaves open and what they feed.
