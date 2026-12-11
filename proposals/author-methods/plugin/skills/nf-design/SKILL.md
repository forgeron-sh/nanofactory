---
name: nf-design
description: Frame what a thing must look like and do, and how it is structured, with the human, as a `Design:` document in Linear (Nanofactory method). Use when the owner designs a feature, an interface, a behavior or an architecture in conversation, or asks to attach a design to a delivery, now or afterwards.
---

# Design with the human

Design is research with the human. The owner knows what they want only by reacting, so the author proposes and the owner corrects, in short rounds, until the result is framed tightly enough that an agent cannot deliver something off target. It decides what and why, not how (`core.md`, Writing and sizing the work).

Inputs: the thing to design, and where it is attached (a delivery, an initiative, a ticket, or nothing yet). Read `${CLAUDE_PLUGIN_ROOT}/reference/design-gate.md`, The Design milestone. A design settles choices; a single choice with options is a decision (`nf-decide`).

## 1. Interview (3 to 6 questions, one round at a time)

Read the existing `Product` and `Architecture` documents and any `Research:` first; never ask what they answer. Each question comes with your proposed answer, so the owner can say "yes". Ask in this order, stop as soon as it is clear:

1. **Outcome**: who does what, and what is better afterwards?
2. **Surface**: what is seen or typed (a command and its output, a screen, a file format)? Show a concrete sketch, not a description.
3. **Behavior**: three to five cases as `when X, then Y`, including one failure.
4. **Structure**: which parts, who owns what, what must not depend on what.
5. **Limits**: appetite (how much to spend), non-goals, what must stay unchanged.
6. **Risks**: what is too unknown to commit to; each becomes a spike.

Anything the owner has not answered is written as `[OPEN: question]`, never guessed.

## 2. Write

Fill `${CLAUDE_PLUGIN_ROOT}/reference/templates/design.md`, under one page, titled `Design: <what is settled>`. Each `[OPEN]` stays visible. Show the owner the document and one concrete example of an acceptable result and one of an unacceptable one (the off-target check).

## 3. Attach

1. Put it in the drive of the delivery it frames (`records.md`, Drives); with no delivery yet, in the team's drive and name it in `Feeds`.
2. Attaching afterwards needs no ticket: move the document to the delivery's project, add a one-line **Progress** comment on the delivery citing it, and say `Recorded afterwards` in its `Details` when it was written before the attachment.
3. When it settles a design question of a `Feature` delivery, link it from the `Design` milestone issue it answers; the gate (`design-gate.md`, The gate) is the owner's to count.

## 4. Check (the owner's acceptance is not implied by writing)

- [ ] Outcome in one sentence; surface shown, not described.
- [ ] Every behavior case can become a test; one is a failure.
- [ ] Non-goals and appetite are written.
- [ ] No `[OPEN]` left, or each one named to the owner.
- [ ] No how: no types, no code, unless nothing else determines it.
- [ ] Status stays `Proposed` until the owner says it is accepted.
