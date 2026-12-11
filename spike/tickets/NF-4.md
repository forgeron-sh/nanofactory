# NF-4 Carts have quantity limits

Labels: Task, afk, review:data
Estimate: 3

## What

Fraud team: a cart must never hold more than 10 units of one sku, nor more than 50 units in total. Going over raises `LimitExceeded` (a `ValueError` subclass defined in `shop/limits.py`, with constants `MAX_PER_SKU = 10` and `MAX_TOTAL = 50` in the same module). The limits apply to the cumulative quantity, not to a single call. A refused operation leaves the cart exactly as it was before.

Add `Cart.total_quantity()` (sum of all quantities) as part of this.

## Where

New `shop/limits.py`, `shop/cart.py`, tests.

## Acceptance

- [ ] `Cart.add` of 10 units of one sku works; one more unit of that sku raises `LimitExceeded`, also when the 11th unit comes through a second `add` call of an existing line.
- [ ] 50 units across several skus work; one more unit anywhere raises `LimitExceeded`.
- [ ] After any `LimitExceeded`, `skus()`, every `quantity(sku)` and `subtotal_cents()` are what they were before the call.
- [ ] `Cart.total_quantity()` returns the sum of the quantities.
- [ ] `./scripts/check` passes.

## Riskiest invariant

No cart, however it was filled, ever holds more than the limits, and a refused fill changes nothing.

## Out of scope

Configurable limits, removal of items, README changes.

## Details

- Budget: 45 min
- Scope: the limits module, the Cart methods, tests, and whatever else fills a cart.
- Areas: shop
- Points: 3
