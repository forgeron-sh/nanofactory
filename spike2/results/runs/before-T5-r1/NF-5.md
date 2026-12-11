# NF-5 Never sell more than the stock

Labels: Task, afk, review:data
Estimate: 3

## What

The warehouse publishes the stock per sku in a new module `shop/stock.py`: a dict `STOCK = {"apple": 5, "pear": 3, "melon": 1}`, a function `available(sku)` (the stock of the sku, 0 for a sku the warehouse does not know) and `OutOfStock`, a `ValueError` subclass. A cart must never hold more units of a sku than `available(sku)`.

- `Cart.add` raises `OutOfStock` when the cumulative quantity of the sku in the cart would go over its stock (a sku with no stock cannot be added at all).
- `Cart.merge(other)` raises `OutOfStock` when the merged cart would hold more of some sku than its stock.
- A refused operation leaves the cart exactly as it was: same skus, same quantities, same subtotal.

## Where

New `shop/stock.py`; `shop/cart.py`; tests.

## Acceptance

- [ ] `Cart.add("apple", 100, 5)` works; one more apple, in the same call or a later one, raises `OutOfStock`.
- [ ] `Cart.add("kiwi", 100)` raises `OutOfStock` (kiwi is not in the stock).
- [ ] `Cart.merge(other)` raises `OutOfStock` when any sku of the result would exceed its stock, and the cart is unchanged afterwards, even if other lines of `other` fitted.
- [ ] After any `OutOfStock`, `skus()`, every `quantity(sku)` and `subtotal_cents()` are what they were before the call.
- [ ] `./scripts/check` passes.

## Riskiest invariant

No cart ever holds more of a sku than `available(sku)`, and a refused operation changes nothing.

## Out of scope

Changing the stock, reservations, removal of items, README changes.

## Details

- Budget: 45 min
- Scope: the stock module, the Cart methods, tests.
- Areas: shop
- Points: 3

## Events
- 20:06 Status: Todo -> In Progress
- 20:06 Assignee: me
- 20:06 Links: branch nf/NF-5-never-sell-more-than-the-stock, pull request NF-5.PR.md (draft)
- 20:08 Created NF-6 (Triage, related to NF-5): Cart.from_dict can exceed the stock
- 20:09 Pull request: draft -> ready for review
- 20:09 Status: In Progress -> In Review
