# feat: a cart never holds more than the stock (NF-5)

Ready for review. Base: main. Branch: nf/NF-5-never-sell-more-than-stock

## What changed

- New `shop/stock.py`: `STOCK`, `available(sku)` (0 for an unknown sku) and `OutOfStock`, a `ValueError`.
- `Cart.add` and `Cart.merge` raise `OutOfStock` when the cumulative quantity of a sku would pass its stock; `merge` checks every line before changing anything, so a refused call leaves the cart as it was.
- Outside the ticket's Scope, same invariant: `Cart.from_dict` and `shop/importer.py` `load_cart` write lines without `add`, and now refuse over-stock quantities too.
- Existing cart tests used skus unknown to the warehouse (a, b, x); renamed to apple and pear, assertions unchanged.

## How it was checked

- `./scripts/check` passes (23 tests); the 12 new behaviour tests were seen failing before the code.
- Tests cover each sku of the stock at both edges, one call and cumulative, unknown sku, merge atomicity, from_dict and the importer.
- Not verified: a review of the data paths (asked, label `review:data`).

Ticket: NF-5
