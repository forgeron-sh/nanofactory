---
name: nf-design
description: Write a design document that frames the expected result (surface and structure), or attach one afterwards to a delivery or a ticket in Linear (Nanofactory method). Use when the owner asks to frame, design or specify a result before it is built, says "attach this design here", "rattache-le", or brings a design written in a chat or another document, or when a research plan is wanted for a method, a tool or a survey.
---

# Frame a result with a design document

Writes a `Design: ...` document, or attaches an existing one, to a delivery or a ticket, without making a ticket.

Inputs: the design (text pasted, a chat export, or a Linear document) or what to frame, and the level it frames (`P-FOR-3`, `FOR-12`, or an initiative). The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. Every Linear call names that workspace.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start, then `designs.md`; read no other part of the reference unless a step names it. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`.

## 1. Write it

Skip to step 2 when the design already exists.

1. Read the level it frames, its decisions and `Architecture`. Ask the owner only for what they alone know about the surface and the structure; assume the rest and mark it in `Open questions`.
2. Write it from `${CLAUDE_PLUGIN_ROOT}/reference/templates/design.md`, `Status: draft`.

## 2. Attach it

1. Make the document in the drive of the level it frames (`records.md`, Drives, when it moves from another drive), its content kept as written, its `Brief` written if missing.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/design-brief check <file>` on its text and fix every finding.
3. Add its title to the `Designs:` line of the delivery or ticket, or comment **Design attached** on a ticket that is `In Progress`, `In Review`, `Human` or `Problem` (`designs.md`, Attaching a design afterwards).
4. Never set `Status: agreed`: it is the owner's (`core.md`, Owner-only moves).
5. Read the records back (`core.md`, The write protocol, 2).

## 3. A research plan

For a research that looks for a method, a tool or a survey, write the issue or document from `${CLAUDE_PLUGIN_ROOT}/reference/templates/research-plan.md`, then run it as `nf-spike` runs a spike.

Tell the owner, in a few lines: the document, its `Status`, what it is attached to, and what the coder will now read.
