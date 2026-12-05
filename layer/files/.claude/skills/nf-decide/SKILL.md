---
name: nf-decide
description: Write a decision or a spike (Nanofactory method). Use when two real options exist, when the owner asks to decide, record or compare something, when a choice would change an accepted decision, or when a question needs evidence before a decision.
---

# Decide, or investigate first

Read `.nanofactory/METHOD.md` section 3 first if it is not in context.

## Is the answer known?

- If the options are clear and the evidence is in hand: write a decision.
- If the choice depends on facts nobody has checked: write a spike first, with a timebox.

## A spike

1. Copy `.nanofactory/templates/spike.md` to `work/spikes/SPK-nnnn-slug.md`, next `SPK` number.
2. One question. Compare the options on evidence: sources with their date, measurements, a prototype thrown away. Never a figure without its source.
3. End with a recommendation. Set `status = "answered"`.

## A decision

1. Copy `.nanofactory/templates/decision.md` to `work/decisions/DEC-nnnn-slug.md`, next `DEC` number.
2. Context, decision, options set aside with their reason, consequences.
3. Leave `status = "proposed"`. Only a human accepts, rejects or supersedes.
4. When it replaces an accepted decision: `supersedes = ["DEC-xxxx"]`. The old decision gets `superseded_by` only when the new one is accepted, by the human.
5. Never rewrite the body of an accepted decision.

Tell the owner, in a few lines, what is proposed and what they must decide.
