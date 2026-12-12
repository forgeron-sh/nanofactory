# Framing: the pool, the Brief, the gates

How a delivery is framed before it is broken into tickets, and how a framing document reaches the agents who code and review.

## The pool

Research, design and spec are entities of the team, not of a delivery (`model.md`, Entities). Each is an issue of kind `Research`, `Design` or `Spec`, in no project, carrying one Linear document of the same title. The issue gives the document a number (`NF-15`), relations and a status; the document holds the content.

| Kind | Holds | Template |
| --- | --- | --- |
| `Research` | a question, sourced findings graded `[O]` official, `[T]` third party, `[I]` inferred, spike results, what to test next | `templates/research.md` |
| `Design` | everything the end user touches, a person or an agent: commands and output, screens, messages, files read; one example of each; when/then cases with one failure; an acceptable and an unacceptable result | `templates/design.md` |
| `Spec` | how it is built where code and tests do not decide: components, boundaries, data and its owner, dependencies, and a `Contract` section (data shapes, API and tool schemas, formats) | `templates/spec.md` |

The same entity serves any number of deliveries and tickets. A document written elsewhere (a chat, a file) joins the pool afterwards: create the issue, attach the document, add a `Brief` if it lacks one. No ticket is needed for that.

## The Brief

Every pool document starts with a `Brief` of 15 lines or fewer, complete on its own: goal, surface, structure, `Must`, `Must not`. It is what agents receive.

- `nf-brief brief <issue>` prints the Brief and `Out of scope` of a pool document; the dispatcher adds it to the prompt of every author and reviewer job of a ticket or delivery that references the document.
- When the whole document is 150 lines or fewer, the dispatcher passes it whole: a Brief alone lost a byte-exact example in a trial and the author stopped to ask (orchestrator-less spike, case F1).
- A document whose issue is not `Done` is passed with the line `DRAFT, not agreed`: context, not a rule.

## Gates

A delivery carries three gate lines in `## Details`, one per kind, written when it is created:

- `Research: NF-12`, `Design: NF-15`, `Spec: NF-16`: holds when that issue is `Done` (the owner agreed it);
- `Design: none, <why>`: holds when the owner accepts the reason (a plain fix needs no design);
- `Spec: settled by NF-9`: holds when that decision or pool issue is `Done`.

The fourth gate is **Breakdown**: when the three hold, `nf-plan` breaks the delivery into tickets (`templates/ticket.md`), with the landing ticket and the delivery branch. No ticket of the delivery is `Todo` before. The dispatcher refuses to start a ticket whose delivery has a gate that does not hold.

## Asking the owner without wearing them out

Used by `nf-plan` (initiative, pitch), `nf-design` and `nf-research`:

1. Read first: the pitch, the referenced pool documents, the code. Never ask what they answer.
2. One batch of five questions at most, each with a recommended answer, so that "ok" is enough. Ask only what changes the result: what is seen and done, constraints, what must not happen, what is out, when it is done.
3. Everything else is an `Assumption:` line in the document, with how to undo it.
4. Enough is known when the Brief can be filled, every `Must` and `Must not` included, and one example of the surface written. Otherwise one second batch, never a third.
5. An unanswered point stays `[OPEN: question]`. A document with an `[OPEN]` cannot be agreed (`nf-brief check` fails).
