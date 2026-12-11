---
name: nf-decide
description: Write a decision or a research entry in Linear (Nanofactory method). Use when two real options exist, when the owner asks to decide or record something, when a choice would change an accepted decision, or when something learnt must be kept with its sources. For a choice that needs measuring, use nf-bench first.
---

# Decide, or learn first

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

## Is the answer known?

Read `decide.md`, Decision, bench, spike and research and Choosing.

- The options are clear and the evidence is in hand: write a decision.
- The choice depends on options to measure: `nf-bench`.
- Nobody can answer without trying, measuring or sketching: `nf-spike`.
- Something learnt must outlive the session: write a research entry.

## A research entry

Read `decide.md`, Research: studies, spikes and benches, and `records.md`, Drives, What the service keeps and Comments; these steps read nothing more.

1. Search the team's documents for an existing entry on the same question; update it rather than write a second one.
2. A document titled `Research: ...`, in the drive of the project that produced it, or of the team when it was born outside any delivery (then add its line to the team's `Research` index), from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research.md`.
3. Facts with their sources and dates; never a figure without its source. Set `Kind`, `Checked` and `Feeds`. A spike's result is written by `nf-spike`, with its verdict.

## A decision

Read `decide.md`, The decision, and `records.md`, What the service keeps and Comments. Each step names what it reads besides; a step that names nothing reads nothing new.

1. Search the team's issues of kind `Decision` for one on the same subject.
2. An issue of kind `Decision`, status `In Review`, its title what is decided (`${CLAUDE_PLUGIN_ROOT}/reference/decide.md`, The decision), description from `${CLAUDE_PLUGIN_ROOT}/reference/templates/decision.md`: context, decision, options set aside with their reason, consequences; and its details `Kind`, `Gain`, `Risk`, `Size` (with what it means here), `Review if`, `From`.
3. Read `delta.md`, Product, architecture and the delta, then write the `## Delta`: the entries of the `Product` and `Architecture` documents it adds, changes or removes. Planning applies it once the decision is accepted.
4. When it comes from a bench, a question or a ticket, relate it to that issue.
5. When it replaces or amends an accepted decision, say so in the context and relate it to that decision. The owner marks the old one `Duplicate` of the new one when it is superseded; an amended one gets an **Amended** comment from planning.
6. Leave it `In Review`. Only the owner accepts (`Done`), rejects (`Canceled`) or supersedes it, except a design decision of a delivery whose project carries the owner's **Design delegated** comment, of `Size` XS or S and of kind `product` or `architecture`: planning may accept that one (`nf-plan`, the design gate). A decision that settles a `Feature` delivery's design goes in its project and its `Design` milestone: for one, read `design-gate.md`, The gate. You may edit it while it is `In Review`; never once it is accepted.

Tell the owner, in a few lines, the decision's identifier, what is proposed and what they must decide.
