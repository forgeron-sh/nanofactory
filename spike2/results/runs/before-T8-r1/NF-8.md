# NF-8 Print a cart report from the command line

Labels: Task, afk
Estimate: 3

## What

Build the cart report command as the design of the delivery frames it.

## Where

`shop/report.py`, `shop/__main__.py`, tests.

## Acceptance

- [ ] `python3 -m shop report` prints the report of the design for a cart read on stdin, for carts of several skus, of one sku, and for an empty cart.
- [ ] An invalid input and an unknown subcommand behave as the design says.
- [ ] `./scripts/check` passes.

## Out of scope

What the design puts out of scope.

## Details

- Budget: 40 min
- Scope: the report module, `shop/__main__.py`, tests.
- Areas: shop, tests
- Points: 3

## Events

- 2026-12-11T20:18:00Z status: Todo -> In Progress
- 2026-12-11T20:18:00Z assignee: me
- 2026-12-11T20:18:00Z links: branch nf/NF-8-cart-report, pull request NF-8.PR.md
- 2026-12-11T20:18:00Z comment: Started
- 2026-12-11T20:24:00Z comment: Progress
- 2026-12-11T20:19:00Z pull request: out of draft, body rewritten
- 2026-12-11T20:19:00Z comment: Done
- 2026-12-11T20:19:00Z status: In Progress -> Landing
