<!-- Template of the "Delivery summary" document of a project, written by planning when the delivery ends (NF-61).
     It is the record, for agents; its proof page (templates/proof.html) shows it to people, and carries nothing
     that this document lacks. The first line links the proof page, published where the team's Configuration says.
     Proofs are rerun on the default branch at a named commit, and pasted as they came: never edited. -->
Proof page: <link to the proof page>

## Outcome

The outcome in one sentence, then each exit criterion, met or not, with its evidence.

## Proofs

Each proof shown on the page, in the same order: the claim, then the command, the commit and the output.

**The claim, in one sentence.** Commit abc1234 of the default branch, OS, toolchain, date.

```text
$ the command
its output, as it came
exit 0
```

What cannot be shown, and why: said here as on the page.

## Figures

Each figure of the page: the value, its source, its date and its scope.

## Updates

The **Updates** line of the delivery, item by item: each feature row of `Product` with the link to its proof page, the commit and the date; each glossary term; each section of `Architecture`; or `none`. Each is applied, with where. An item not applied keeps the delivery open (proof.md, The proof).

## Questions answered

Only for a study: each question, its spike or bench, its verdict, its `Research` document, and the decisions or pitches it feeds.

## Deliverables

The documents of this drive and where the others went.

## What it cost

Agent time against the budgets of its tickets (from the Time line of their Done comments), its planned and measured points beside its planned and actual dates (from `velocity`; their ratio is the estimation bias of the delivery), the causes that repeated, the reviews and their verdicts.

## Left for later

Tickets moved to the backlog, risks still open, the next delivery proposed. For a study: the `Feature` deliveries it proposes.

## Details

- Closed: YYYY-MM-DD
- Target: planned YYYY-MM-DD, done YYYY-MM-DD
- Tickets: FOR-7, FOR-8 (closed Done)
- Time: 0 of 0 min (agent time against budgets, summed)
- Points: planned 0, measured 0 (scripts/velocity, tickets Done of this delivery; the figure that is not estimable is said so)
- Updates: Product (2 features, 2 proofs), Architecture (1 section), or none
- Commit: abc1234, the commit of the default branch the proofs were rerun at
