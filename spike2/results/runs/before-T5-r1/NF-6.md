# Restoring a saved cart with Cart.from_dict can exceed the stock

Labels: Debt
Status: Triage
Related to: NF-5
Project: none

## What

`Cart.from_dict` writes the saved lines straight into the cart, so a restored cart can hold more of a sku than `available(sku)` (or a sku the warehouse no longer knows), because the stock may have changed since the session was saved. NF-5 makes `add`, `merge` and the importer refuse over-stock; this path was left as it was, since refusing or trimming a restored cart is a choice about what the user sees.

## Where

`shop/cart.py`, `Cart.from_dict`; `tests/test_cart.py`.

## Acceptance

- [ ] To be written when the behaviour for an over-stock restore is chosen (refuse, or trim and tell).

## Details

- From: NF-5
