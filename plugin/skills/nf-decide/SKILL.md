---
name: nf-decide
description: Write a decision or a research entry in Linear (Nanofactory method). Use when two real options exist, when the owner asks to decide or record something, when a choice would change an accepted decision, or when something learnt must be kept with its sources. For a choice that needs measuring, use nf-bench first.
---

# Decide, or learn first

Writes a proposed decision, or a research entry, in Linear.

Inputs: the choice or what was learnt, and where it comes from (a bench, a question, a ticket, the owner). The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

## Is the answer known?

Read `decide.md`, Decision, bench, spike and research and Choosing. Pick the skill the need calls for (Choosing); something learnt that must outlive the session is a research entry.

## A research entry

Read `decide.md`, Research: studies, spikes and benches, and `records.md`, Drives, What the service keeps and Comments; these steps read nothing more.

1. Search the team's documents for an entry on the same question; update it rather than write a second one.
2. Write the `Research: ...` document from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research.md` in its drive, and its line in the `Research` index when it was born outside any delivery (Research: studies, spikes and benches).
3. Give each fact its source and date, and set `Kind`, `Checked` and `Feeds` (`decide.md`, Decision, bench, spike and research, Research). A spike's result is `nf-spike`'s.

## A decision

Read `decide.md`, The decision, and `records.md`, What the service keeps and Comments. Each step names what it reads besides; a step that names nothing reads nothing new.

1. Search the team's issues of kind `Decision` for one on the same subject.
2. Write the issue of kind `Decision`, status `In Review`, its title as The decision says, its description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/decision.md` with its details (`decide.md`, Decision, bench, spike and research, Decision).
3. Read `delta.md`, Product, architecture and the delta, and write its `## Delta` (The delta).
4. Relate it to the bench, question or ticket it comes from.
5. When it replaces or amends an accepted decision, say so in its context and relate it to that decision (`decide.md`, Decision, bench, spike and research, Decision).
6. Leave it `In Review`: its acceptance is the owner's (`core.md`, Owner-only moves). A decision that settles a `Feature` delivery's design goes in its project and its `Design` milestone: for one, read `design-gate.md`, The gate. You may edit it while it is `In Review`, never once it is accepted.

Tell the owner, in a few lines, the decision's identifier, what is proposed and what they must decide.
