<!-- Template of a decision: an issue of kind Decision, status In Review while proposed.
     Only the owner moves it: Done (accepted), Canceled (rejected), Duplicate of its successor (superseded).
     Never edited once accepted. -->
```toml nanofactory
kind = "product"            # product | architecture | process
gain = "What we gain."
risk = "What we risk."
size = "S"                  # XS | S | M | L | XL
size_means = "What the size stands for here."
review_if = "The signal that should make us look at it again."
from = "human"              # a pitch title | a bench or question identifier | a ticket | human
```

## Context

What made a choice necessary. If it replaces or amends a decision, name it.

## Decision

What is decided, precisely enough to apply.

## Options set aside

Each real alternative, and why it was not chosen.

## Consequences

What this makes easier, harder, or impossible. Where it applies.

## Delta

Entries of the `Product` and `Architecture` documents, applied by planning once the decision is accepted:

- `+ FEAT-nnnn` ...
- `~ CNV-nnnn` ...
- `- TRP-nnnn` ...
