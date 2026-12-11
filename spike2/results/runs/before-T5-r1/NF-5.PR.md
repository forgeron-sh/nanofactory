# feat: a cart never holds more than the stock (NF-5)
Base: main. Branch: nf/NF-5-never-sell-more-than-the-stock. State: ready for review

## What changed
- New `shop/stock.py`: `STOCK`, `available(sku)` (0 for an unknown sku) and `OutOfStock`, a `ValueError` subclass.
- `Cart.add` raises `OutOfStock` when the cumulative quantity of a sku would pass its stock; a sku with no stock cannot be added.
- `Cart.merge` checks every line first and raises `OutOfStock` before changing anything.
- `shop/importer.py` goes through `Cart.add`, so the feed import obeys the stock too (outside the ticket's named scope, needed for the invariant).
- `tests/test_cart.py` uses skus the warehouse knows (apple, pear); same assertions.

## How it was checked
- `./scripts/check`: compile and 20 tests, OK. The 10 refusal tests in `tests/test_stock.py` were seen failing before the cart change (commit 71efbe1).
- Not verified: `Cart.from_dict`, which still restores lines without a stock check (NF-6).

## Checklist
- [x] `./scripts/check` passes
- [x] Tests added for the behaviour, written first
- [ ] Targeted review (`review:data`) valid

Ticket: NF-5
