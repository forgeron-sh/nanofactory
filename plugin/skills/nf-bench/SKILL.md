---
name: nf-bench
description: Run a bench, a measured choice between options, recorded in Linear (Nanofactory method). Use when a decision depends on comparing libraries, tools, designs or ways of working, when the owner asks to compare or benchmark options, or when "which one should we use?" has no evidence yet.
---

# Run a bench

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team; the bench branch is `bench/<ID>-<slug>` unless the team's `Configuration` document says otherwise (landing.md, Where things are). A step that names nothing reads nothing new.

1. **Frame.** Read `decide.md`, Choosing and Research: studies, spikes and benches, and `records.md`, What the service keeps and Comments. An issue of kind `Bench`, description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/bench.md`: the problem, who asked and for what, the constraints taken from accepted decisions and the `Architecture` document, the criteria weighted `must`, `high`, `low`, a timebox. Status `In Progress`.
2. **Research.** List candidates. Drop those that break a constraint, with the reason. What is learnt and worth keeping becomes `Research:` documents (`nf-decide`), never files in the repository (core.md, Principles, 10).
3. **Options.** Keep two to four, side by side in the description's table.
4. **Try.** Read `work.md`, Findings and sessions. On the branch `bench/<ID>-slug`, linked from the issue: one script that runs the same small task against each option and measures the criteria, one throwaway folder per option. Results in the table, with the command and the commit that produced them; a **Progress** comment for each (`${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`).
5. **Workshop.** Read `records.md`, Drives. Status `Human`: show the owner the table. Append each round to the issue's document `Rounds` (`${CLAUDE_PLUGIN_ROOT}/reference/templates/rounds.md`): who, what was shown, what was said, what it changes. Loop until the owner has what they need.
6. **Recommend.** One option, the confidence, the evidence. Status `In Review`.
7. **Decide.** A decision with `from` naming the bench, *related to* it (`nf-decide`): gain, risk and size from the measures; the delta writes the libraries, tools or conventions chosen. The bench is `Done` once the owner accepts the decision.

Keep it proportionate: a bench can be dropped (`Canceled`, with one line of why) when the answer becomes obvious.
