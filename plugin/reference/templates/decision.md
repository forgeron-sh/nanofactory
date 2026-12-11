<!-- Template of a decision: an issue of kind Decision, status In Review while proposed.
     Only the owner moves it: Done (accepted), Canceled (rejected), Duplicate of its successor (superseded).
     Native: "related to" the bench, question, ticket or decision it comes from or amends. Never edited once accepted.
     The title says what is decided, as a sentence that stays true once accepted (reference/decide.md, The decision). -->
## Context

What made a choice necessary. If it replaces or amends a decision, name it.

## Decision

What is decided, precisely enough to apply, in numbered points that the tickets applying it can name.

## Options set aside

Each real alternative, and why it was not chosen.

## Consequences

What this makes easier, harder, or impossible. Where it applies.

## Delta

Entries of the `Product` and `Architecture` documents, applied by planning once the decision is accepted:

- `+ FEAT-nnnn` ...
- `~ CNV-nnnn` ...
- `- TRP-nnnn` ...

## Details

- Kind: process (product, architecture or process)
- Gain: what we gain.
- Risk: what we risk.
- Size: S, meaning what the size stands for here (XS to XL).
- Review if: the signal that should make us look at it again.
- From: the owner (or a pitch, a bench, a question, a ticket)
