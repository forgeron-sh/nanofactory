---
name: nf-spike
description: Frame, run and close a spike in Linear (Nanofactory method) - one question answered within a timebox, criteria fixed before it runs, a verdict at the end. Use when nobody can answer a question without trying, measuring or sketching (can it be done, how much does it cost, where does the time go, what should it look like), when the owner asks for a spike, a proof of concept, a prototype or a study, or to record afterwards a spike run outside the method.
---

# Run a spike

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team; the spike branch is `spike/<ID>-<slug>` unless the team's `Configuration` document says otherwise (landing.md, Where things are).

A spike that chooses between options is a bench (`nf-bench`). A question answered by reading alone is a `Research:` document (`nf-decide`). Each step names what it reads; a step that names nothing reads nothing new.

## 1. Frame

Read `decide.md`, Research: studies, spikes and benches, and `records.md`, What the service keeps and Comments.

1. Search the team's issues of kind `Spike` and `Bench`, its `Research` index and the `Research:` documents it leads to, for the same question; build on what exists rather than repeat it.
2. An issue of kind `Spike`, titled with its question and a question mark (`${CLAUDE_PLUGIN_ROOT}/reference/decide.md`, The spike), description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/spike.md`: one question, the hypothesis, the baseline, the criteria (gates and measures with thresholds), the protocol, the `Type` and the `Budget`. It belongs to a delivery of the team, usually the `Study` of the initiative it serves, or the `Design` milestone of a `Feature` delivery whose design it settles (`design-gate.md`, The design gate, read at this step for a spike of a `Design` milestone: a `concept` spike for each visible interface the delivery adds or changes, such as a command with its flags and output); *related to* what it feeds.
3. Read `decide.md`, The spike and section C, and lint it with checklist C. In `afk` mode, set `Todo`. In `hitl` mode, set `Human` and ask the owner to approve the criteria; set `Todo` once they have.

## 2. Run

Read `work.md`, Findings and sessions and When to stop and ask; these steps read nothing more.

1. Claim it as a ticket (`nf-run`, start): push the branch `spike/<ID>-slug` from the default branch, then `In Progress`, assignee, a link to the branch, comment **Started**.
2. From now on the description is not edited. A criterion that proves wrong is written down as a finding, with why, and the spike goes on with the criterion as written.
3. Follow the protocol on the branch: the harness, the data, one throwaway folder per option or variant. Record every number with its environment (machine, system, versions, number of runs). Commit screens, recordings and other files that are not text on the branch.
4. A result worth recording is a **Progress** comment, with the commit and the command. Past the `Budget`, stop with what you have: **Handed over** and `Problem`, or close with the verdict the data allows (often `inconclusive`).

## 3. Close

Read `records.md`, Drives. These steps read nothing more of the reference; `nf-audit` at step 4 reads its own.

1. Write the `Research: ...` document in the drive of the spike's project (NF-48), never a report file in the repository (core.md, Principles, 10): the branch keeps only the harness, the data and the raw outputs, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research.md`, of kind `spike` (or `concept` for a prototype, mock-up or screens): the verdict first, then what was verified criterion by criterion, the measures with their environment, the findings, what the numbers do not show, and the sources (the branch and commit).
2. Set its `Verdict` label: `confirmed`, `conditional`, `refuted` or `inconclusive`. For `conditional`, create one ticket in `Triage` or one proposed decision (`nf-decide`) per condition, *related to* the spike. For `inconclusive`, say in the document what would settle it.
3. Comment **Done** (`${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`, the spike's shape): the verdict in the sentence, the criteria as ✓ and ✗ lines, then `Branch`, `Verdict`, `Research` and `Time`. Status `Done`. The branch is never merged.
4. `nf-audit` on the spike prints nothing.

## Recording a spike afterwards

Reads what Frame, Run and Close name, and nothing more.

A spike that was run before it had an issue is recorded the same way, with `Recorded afterwards` at the top of its description and `(set afterwards)` after the heading of its criteria: it never claims they were fixed before the run. Its **Started** and **Done** say `Recorded afterwards`, its `Time` says `not measured` when it was not, and its `Research` line names the document that holds its result.

Tell the owner, in a few lines, the spike's identifier, its verdict, the conditions it leaves open and what they feed.
