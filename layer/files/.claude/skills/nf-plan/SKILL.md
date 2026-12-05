---
name: nf-plan
description: Keep the roadmap and initiatives of this repository true (Nanofactory method). Use when the owner asks to plan, to re-plan, to add or reorder an initiative, when an initiative ends, or when work/inbox.md must be sorted.
---

# Plan with Nanofactory

Read `.nanofactory/METHOD.md` first if it is not in context.

## Keep the roadmap true

1. Read `work/vision.md`, `work/roadmap.md` and the initiatives in `work/initiatives/`.
2. Exactly one initiative is `active`. If none is, propose the next one to the owner; do not choose alone between two real options.
3. For a new initiative, copy `.nanofactory/templates/initiative.md`, take the next `INI` number, fill outcome, appetite, exit criteria, risks. Add it to `work/roadmap.md` at its place.
4. When the open questions of an initiative block its cutting into missions, propose a spike (`nf-decide`) rather than a mission.

## End an initiative

1. Check each exit criterion with evidence. If one fails, say so; do not lower it without the owner.
2. Set the initiative `done` and move the next one to `active` in `work/roadmap.md`, with the owner's go.
3. Read the last ten lines of `work/log.md`. If a cause repeats, propose a decision on the method (`nf-decide`).
4. Sort `work/inbox.md` (below).

## Sort the inbox

For each entry: turn it into a mission of the next initiative, a decision, or a line in an existing mission; or delete it, with one word of reason in the commit message. The inbox is empty or short after sorting. If it holds more than twenty entries at any time, the next mission is a sorting.

## Output

The changed files in one commit, `docs(work): ...`. Say to the owner which initiative is active and what the next mission should be.
