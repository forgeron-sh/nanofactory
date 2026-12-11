# NF-3 A discount code survives to_dict/from_dict and Cart.merge

Labels: Defect
Status: Triage
Related to: NF-2
No project.

## What

Found while working NF-2: `Cart.to_dict` and `Cart.from_dict` (saved sessions) do not carry the discount code applied with `apply_code`, so a restored cart loses its discount; `Cart.merge` ignores the other cart's code. NF-2 left both out (its Where names only `apply_code`, `discount_cents`, `total_cents`).

## Acceptance

- [ ] `Cart.from_dict(c.to_dict())` keeps the code of `c`; `./scripts/check` passes.
- [ ] Decide and test what `merge` does when both carts have a code, one has a code, or neither.

## From

NF-2

## Details

- Budget: 30 min
- Scope: Cart.to_dict, from_dict, merge and tests.
- Areas: shop/cart.py, tests
