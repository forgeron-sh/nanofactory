# The design gate

A `Feature` delivery settles its design before its execution tickets: no `Task`, `Defect` or `Debt` of it is `Todo` while a choice it builds on is still open.

## The Design milestone

- It is the delivery's first milestone, first in the project's order, named `Design`.
- It holds the delivery's design issues, and no product code.
- Its `- Outcome:` says what is settled; its `- Done when:` is that every issue of `Design` is closed with an answer.
- Design issues carry no planned points.
- The execution tickets go in the later milestones, in `Backlog`, each *blocked by* the design issue it builds on.

| Design issue | One for each |
| --- | --- |
| a decision of kind `architecture` | architectural choice the delivery depends on |
| a decision of kind `product` | product or interface choice |
| a spike of type `concept`, whose `Research` document shows the interface | visible interface the delivery adds or changes: a command with its flags and output, a screen, a file format others read |
| a spike or a bench | question nobody can answer without trying or measuring |

**Design runs one delivery ahead.** The `Design` of a delivery `Planned` may be worked before the owner starts it, while the deliveries in progress execute; only its execution tickets wait for the owner's go and for the gate. The owner accepts its decisions in the same sitting as they start the delivery, so that the gate costs no day of its own.

**With milestones that do not land alone.** `Design` lands no code itself: it is done before the execution tickets branch from the delivery's branch, and the execution builds on it. Each `Feature` delivery in progress has its own `Design`, its own branch and its own landing.

## The Design line

The delivery's details say how its gate is met, in one of four forms:

| Line | When |
| --- | --- |
| `Design: milestone` | the delivery has a `Design` milestone |
| `Design: none,` and the reason | it has no design question: it applies decisions already accepted, or changes nothing a person sees or a program reads; the owner reads the line when they start it |
| `Design: settled by` and the projects or decisions | other work settled it; every decision named is `Done` |
| `Design: document`, with a `Designs:` line | design documents frame it; every document of the line is `agreed` (`designs.md`, The gate) |

| Kind of work | Gate |
| --- | --- |
| `Feature` delivery | the gate above |
| `Foundation` delivery | no `Design` milestone unless it has a design question (`Design: none, from the template`) |
| `Study` delivery | no gate: its content is design |
| one-shot fix | no delivery, so no gate |

## The gate

`Design` is done when each of its issues is closed with an answer:

| Issue | Closed with an answer when |
| --- | --- |
| decision | `Done`, with its **Delta applied** when its delta is not empty; or `Canceled` or `Duplicate` with a successor that is `Done` |
| spike | `Done`, with its `Verdict` and its `Research` document |
| bench | `Done` |

- What a `refuted` or `inconclusive` spike leaves open becomes a new design issue of `Design`.
- `nf-next` makes no execution ticket of the delivery `Todo` before the gate holds; `nf-audit` reports a breach (rule G1).
- Nobody opens the gate by hand: it holds when the design issues are closed.
- The human acts inside it are the owner-only moves (`core.md`, Owner-only moves), the acceptance of decisions, and the approval of `hitl` spike criteria.

**Delegation.** The owner may delegate the acceptance of small design decisions for one delivery with a **Design delegated** comment on its project. Each acceptance made under it carries an **Accepted under delegation** comment citing that comment.
