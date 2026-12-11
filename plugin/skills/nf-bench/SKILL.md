---
name: nf-bench
description: Run a bench, a measured choice between options, recorded in Linear (Nanofactory method). Use when a decision depends on comparing libraries, tools, designs or ways of working, when the owner asks to compare or benchmark options, or when "which one should we use?" has no evidence yet.
---

# Run a bench

Answers "which option?" with measures, and ends in a proposed decision.

Inputs: the choice and who asked for it. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team; the bench branch follows `landing.md`, Where things are, unless the team's `Configuration` document says otherwise.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. A step that names nothing reads nothing new. Steps 1 to 7 are those of `decide.md`, The bench.

1. **Frame.** Read `decide.md`, Choosing and Research: studies, spikes and benches, and `records.md`, What the service keeps and Comments. Write the issue of kind `Bench` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/bench.md` (The bench, `Frame`). Status `In Progress`.
2. **Research.** List the candidates and drop those that break a constraint, with the reason; what is learnt and worth keeping becomes `Research:` documents (`nf-decide`; The bench, 2).
3. **Options.** Keep two to four, side by side in the table of its description.
4. **Try.** Read `work.md`, Findings and Sessions. On the bench branch, linked from the issue, one script runs the same small task against each option, one throwaway folder per option. Each result goes in the table with its command and commit, and in a **Progress** comment (`${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`).
5. **Workshop.** Read `records.md`, Drives. Status `Human`: show the owner the table, and append each round to the `Rounds` document (`${CLAUDE_PLUGIN_ROOT}/reference/templates/rounds.md`), until the owner has what they need.
6. **Recommend.** One option, its confidence and its evidence. Status `In Review`.
7. **Decide.** A decision *related to* the bench, `From` naming it (`nf-decide`), its gain, risk and size from the measures, its delta the libraries, tools or conventions chosen. The bench is `Done` once the owner accepts it.

Keep it proportionate: a bench may be dropped when its answer becomes obvious (The bench).
