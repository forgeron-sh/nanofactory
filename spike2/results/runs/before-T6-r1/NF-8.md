# load_cart rejects the rows Cart.add rejects

Labels: Defect
Status: Triage
Related to: NF-6
Project: none

## What

Found while working NF-6. `shop/importer.py` `load_cart` writes `cart._lines` directly, so a partner feed row with a negative price or a zero or negative quantity gets into the cart, where `Cart.add` would raise `ValueError`; a sku repeated with a different price keeps the first price silently. Such a cart would also be exported by `export_csv` with negative lines.

## Where

`shop/importer.py`, `shop/cart.py`.

## Acceptance

- [ ] `load_cart([("a", 100, 0)])` raises `ValueError`, as `Cart().add("a", 100, 0)` does.
- [ ] `load_cart([("a", -1, 1)])` raises `ValueError`.

## Details

- From: NF-6
