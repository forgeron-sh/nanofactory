---
name: nf-design
description: Frame with the owner what a thing must look like and do (a Design) or how it is built (a Spec), as a pool issue and its document in Linear (Nanofactory V2). Use when the owner designs a feature, an interface, a behaviour or an architecture in conversation, or asks to attach a design written elsewhere to a delivery, now or afterwards.
---

# Design with the human

Design is research with the human. The owner knows what they want only by reacting, so the author proposes and the owner corrects, in short rounds, until the result is framed tightly enough that an agent cannot deliver something off target. A `Design` decides what the user sees and does; a `Spec` decides how it is built where the code does not (`frame.md`, The pool).

Inputs: the thing to design, and where it is attached (a delivery, an initiative, a ticket, or nothing yet). Read `${CLAUDE_PLUGIN_ROOT}/reference/frame.md`. A single choice between options is a `Decision` issue, not a design.

## 1. Interview (3 to 6 questions, one round at a time)

Read the referenced pool issues and the code first; never ask what they answer. Ask in one batch (`frame.md`, Asking the owner). Each question comes with your proposed answer, so the owner can say "yes". Ask in this order, stop as soon as it is clear:

1. **Outcome**: who does what, and what is better afterwards?
2. **Surface**: what is seen or typed (a command and its output, a screen, a file format)? Show a concrete sketch, not a description.
3. **Behavior**: three to five cases as `when X, then Y`, including one failure.
4. **Structure**: which parts, who owns what, what must not depend on what.
5. **Limits**: appetite (how much to spend), non-goals, what must stay unchanged.
6. **Risks**: what is too unknown to commit to; each becomes a spike.

Anything the owner has not answered is written as `[OPEN: question]`, never guessed.

## 2. Write

Fill `${CLAUDE_PLUGIN_ROOT}/reference/templates/design.md` (titled `Design: ...`, under one page) or `templates/spec.md` (titled `Spec: ...`). Each `[OPEN]` stays visible. Show the owner the document and one concrete example of an acceptable result and one of an unacceptable one (the off-target check).

## 3. Attach

1. The document belongs to an issue of kind `Design` or `Spec` in no project: create it, or use the one `nf-plan` opened for the delivery's gate.
2. Attaching afterwards needs no ticket: create the issue, attach the existing document (or copy it in), add a `Brief` if it lacks one, run `nf-brief check`, then reference the issue from the delivery's gate line or `Refs:`.
3. The same issue may serve several deliveries: reference it, never copy it.

## 4. Check (the owner's acceptance is not implied by writing)

- [ ] Outcome in one sentence; surface shown, not described.
- [ ] Every behavior case can become a test; one is a failure.
- [ ] Non-goals and appetite are written.
- [ ] No `[OPEN]` left, or each one named to the owner.
- [ ] No how: no types, no code, unless nothing else determines it.
- [ ] `nf-brief check` passes; the issue stays `In Progress` until the owner moves it to `Done`.
