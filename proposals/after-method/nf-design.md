---
name: nf-design
description: Frame what a result looks like and how it is built, with the owner, as a `Design:` document; or attach an existing design to a delivery or ticket, now or afterwards (Nanofactory method).
---

# Design with the owner, and attach it

A design decides what and why, not how (code, types). It is research with the owner: the author proposes, the owner corrects, in short rounds, until an agent cannot deliver something off target. A single choice among options is a decision (`nf-decide`), not a design.

Inputs: the thing to design (or an existing design: text, chat, document) and the level it frames (a delivery, an initiative, a ticket, or nothing yet). Read `${CLAUDE_PLUGIN_ROOT}/reference/designs.md`.

## 1. Write it (skip when the design exists)

1. Read the level it frames, its decisions, `Architecture` and any `Research:`; never ask what they answer.
2. Interview the owner, 3 to 6 questions, one round at a time, each with your proposed answer so they can say yes. In this order, stopping when it is clear: outcome (who does what, what is better); surface (what is seen or typed: a concrete sketch with a real example, not a description); behaviour (three to five `when X, then Y` cases, one a failure); structure (parts, owners, what must not depend on what); limits (appetite, non-goals, what stays unchanged); risks (what is too unknown: each becomes a spike).
3. What the owner has not answered is written `[OPEN: question]` in `Open questions`, never guessed.
4. Fill `${CLAUDE_PLUGIN_ROOT}/reference/templates/design.md` (the `Brief` is at most 15 lines and complete without the rest), `Status: draft`, titled `Design: <what it frames>`. Show one concrete acceptable and one unacceptable result, so an agent can tell.

## 2. Attach it

1. Make the document in the drive of the level it frames, content kept as written, its `Brief` written if missing.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/design-brief check <file>`; fix every finding.
3. Add its title to the `Designs:` line of the delivery or ticket, or comment **Design attached** on a ticket whose description only its owner edits (`designs.md`). No ticket is needed.
4. Never set `Status: agreed`: only the owner does, with `Open questions` empty.
5. Read the record back; tell the owner the title, its status, what it is attached to, and what the coder will now read.

## 3. Check

- [ ] Outcome in one sentence; surface shown, not described.
- [ ] Every behaviour case can become a test; one is a failure.
- [ ] Non-goals and appetite written; no how.
- [ ] No `[OPEN]` left unnamed to the owner.
