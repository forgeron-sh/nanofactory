# feat(shop): never sell more than the stock (NF-5)
State: ready for review (out of draft), branch nf-5, head ca9ddac, base main
(no .github template in the repository)

## What changed
Stock module (available, OutOfStock); Cart.add and Cart.merge refuse over-stock atomically; round 2 of the review (B1): Cart.from_dict and importer.load_cart build through add, so they refuse too.

## Checked
./scripts/check passes (20 tests); the 5 round-2 tests fail on 7286227 and pass on ca9ddac.
Not verified: CI (none here).

Ticket: NF-5
