# The delta

## Product, architecture and the delta

### The documents

- `Product` and `Architecture` are two documents of the team: what the product is (identity, glossary, features), and how it is built (components, conventions, pitfalls, libraries and tools).
- The Features table of `Product` has the columns `Id`, `Feature`, `Status` (`planned`, `partial` or `finished`), `Since` and `Proof`.
- They change only through a delta (below), or through a question's answer.

### The delta

- A delta is a list of entries, each adding (+), changing (~) or removing (-) a row, a term or a section of `Product` or `Architecture`.
- A decision carries its delta in its `## Delta`; planning applies it once the owner accepts the decision.
- An entry that does not apply cleanly is a question to the owner, never a guess.
- A ticket whose work changes what `Product` says (a feature finished or changed, a term, the status line) or what `Architecture` says (a component, a convention) carries a delta too.
- A ticket's delta states what its own work made true. A choice between options is never part of it: that is a decision, whose delta planning applies.
- Why: `Product` and `Architecture` say what the default branch holds, so a ticket's entries are owed until its work is there.

### At close

- The ticket names its entries in the `Updates` line of its **Done** comment, with `Proof owed: <feature>` when a feature was finished or changed, and stops there.
- A ticket's delta is never applied at close, and no ticket edits `Product` or `Architecture` while it works.
- A ticket that changes neither document writes no `Updates` line.
- A document that is false for a reason the ticket's work did not cause is named in its **Done**, not changed.

### Applying a ticket's delta

- `nf-land` applies a ticket's owed entries after its work is merged into the default branch: with `save_document` and `patch`, anchored on the lines they change, read back; then it comments **Delta applied** on the ticket, the same comment a decision gets.
- For a ticket of a delivery, the delivery's landing does it once the delivery is merged; for a standalone ticket, `nf-land` does it on the ticket after its own merge (`landing.md`, Landing a ticket).

### Features

- A feature is a broad capability a person would name, such as `codebase lint` or hooks, never one per ticket.
- Its row in the Features table is the record for agents.
- Its `Proof` cell holds the link to its proof page, the commit and the date it was verified at (`[page](link) · abc1234 · 2026-12-10`), or `owed` while the page is not made.
- Only a `finished` feature has a proof.
