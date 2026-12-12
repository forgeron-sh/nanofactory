---
name: nf-intake
description: Sort what comes in (a bug, an idea, a finding, a note, a signal) and send it to a ticket, a delivery or an initiative, the smallest path that fits (Nanofactory V2). Use when something new arrives that is not yet a ticket, when the owner states a wish, or when `Triage` holds unsorted items.
---

# Sort what comes in

Takes one item, or the whole `Triage`, and ends each as a ticket, a delivery, an initiative, a duplicate, a decline or a parked item. The default is the smallest path: a typo is a ticket, never a delivery.

Inputs: the words of the person, or the items in `Triage`. Read `${CLAUDE_PLUGIN_ROOT}/reference/intake.md`; read nothing else unless a step names it (`model.md` only if a status or a kind is in doubt).

1. **Capture.** A person's words become an item from `templates/intake.md` in `Triage`: two lines for a small one. Items already there are read as they are.
2. **Duplicate.** Search the open issues, the pool issues (`Research`, `Design`, `Spec`) and the decisions for the same symptom or key (`list_issues` with `query`). A match: `Duplicate` or `Decline`, with its link, and stop.
3. **Flags.** Answer A to E (intake.md). Look at the code or the records only as far as a flag needs, five minutes at most. Design nothing here.
4. **Route** by the table of intake.md. Write only what the route needs:
   - Ticket: rewrite the item from `templates/ticket.md`, with no estimate; `Todo` when intake.md allows it without asking, otherwise keep `Triage` and propose the route in a comment. No question.
   - Spike: a `Spike` ticket from `templates/ticket.md`, one question, a timebox.
   - Delivery: create it in `Backlog` from `templates/delivery.md` with the Brief started and the gate lines proposed (`frame.md`, Gates); status `Human` on the item until the owner accepts.
   - Initiative: create it `Proposed` (`templates/initiative.md`), the pitch table left to `nf-plan`.
5. **Ask** at most two questions, in one message, each with its recommended answer. A tiny item asks none.
6. **Close the item** with one comment, `Routed: <target> (A+ B+ C+ D+ E+)`, and the status of intake.md, Links.

A route above ticket is accepted by the owner alone. When unsure between two routes, take the smaller. Rewrite nothing the person already wrote clearly.
