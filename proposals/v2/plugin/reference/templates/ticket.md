<!-- Description of a ticket: an issue of kind Task, Defect, Debt or Spike (Nanofactory V2).
     Title: the outcome, imperative, short. One concern, one pull request, a budget of one or two hours.
     Write what the agent cannot see; never how to code. A Spike replaces Acceptance by Question and Verdict. -->
## Goal

What is true when it is done, and why, in two or three sentences.

## Acceptance

1. A runnable command or an observable result.
2. ...

## Scope

The folders or files it may change. Out of scope: what belongs to later work.

## Details

- Budget: 60 min
- Areas: src/cart (what two parallel tickets must not share; never a whole top folder)
- Refs: NF-15 (pool issues to read; their Brief reaches the agent)
- Riskiest invariant: the rule most likely broken, and the other public paths that reach it (if known)
- Labels: review:<angle> when a reviewer must attack one angle first (fs, secrets, input, concurrency, contract, data, merge)

<!-- Spike only:
## Question
One question; what the answer decides.
## Verdict
confirmed | conditional | refuted | inconclusive, written at the end with the evidence, and a Research issue when it is worth keeping.
-->
