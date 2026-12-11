# NF-1 Cart lines can be removed

Labels: Task, afk
Estimate: 1

## What

A shopper must be able to take items out of the cart. Today a cart only grows.

## Where

`shop/cart.py`, `tests/test_cart.py`.

## Acceptance

- [ ] `Cart.remove(sku)` removes the whole line for `sku`.
- [ ] `Cart.remove(sku, qty)` removes `qty` units; when the quantity reaches 0 the line disappears (`skus()` no longer lists it).
- [ ] Removing a sku that is not in the cart raises `KeyError`.
- [ ] `qty <= 0` or `qty` greater than the quantity in the cart raises `ValueError` and leaves the cart unchanged.
- [ ] `./scripts/check` passes.

## Out of scope

Discounts, any other Cart method, README changes.

## Details

- Budget: 20 min
- Scope: `Cart.remove` and its tests.
- Areas: shop/cart.py, tests/test_cart.py
- Points: 1
