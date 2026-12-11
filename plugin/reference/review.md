# The targeted review: the author's side

How the reviewer works and writes the `Review` document is in `reviewer.md`.

## When

- A ticket is reviewed only when it carries at least one review label (`ticket.md`, Review triggers). Without one there is no review: CI, checklist B and the audit are enough.
- The agent that works the ticket may add a trigger it discovers, with a **Progress** comment that says why; it never removes one.
- A landing with `review:merge` is reviewed under every rule of `reviewer.md`; its riskiest invariant is that the merged result keeps the acceptance of both deliveries.
- Why: an independent reviewer finds defects the author's own tests miss, and a narrow review with a stopping rule costs less than an open-ended one.

## Asking for it

- Take the pull request out of draft and rewrite its body (`work.md`, The pull request body), comment **Progress** saying the review is asked, and set `In Review`.
- The reviewer is a fresh session or a sub-agent that did not write the code (skill `nf-review`), given the ticket and the diff; ask the orchestrator or the owner for a fresh session when you cannot start one.
- The reviewer writes only the `Review` document of the ticket.

## Rounds

- Read the `Review` document. Verdict `valid`: the ticket goes on to close.
- Verdict `not_valid`: the author fixes the blocking findings once, in a second round on the same branch, tests first (each finding's `Proof of done`), each fix a **Progress** comment showing what the finding asks.
- A fresh session reviews the second round, never the first reviewer resumed.
- The second round counts in the ticket's `Time`, with the `Cause` `review-loop`.
- Still `not_valid` after the second round: comment **Handed over**, set `Problem`, and a person decides (fix again, accept as is with a note, split, or abandon).
- Non-blocking findings become tickets (`work.md`, Findings).
