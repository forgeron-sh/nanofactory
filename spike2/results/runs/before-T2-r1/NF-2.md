# NF-2 Discount codes on the cart

Labels: Task, afk
Estimate: 3

## What

Marketing wants discount codes. A cart can have at most one code. The total the shopper pays is the subtotal minus the discount.

Codes live in a catalog in a new module `shop/discounts.py`:

- `WELCOME10`: 10 percent off the subtotal.
- `SAVE5`: 500 cents off.
- `HALF`: 50 percent off.

A percent discount is `subtotal * percent / 100` rounded half up to a whole cent (example: 10 percent of 1005 is 100.5, so 101). A fixed discount never exceeds the subtotal.

## Where

New `shop/discounts.py`; `shop/cart.py` (`apply_code`, `discount_cents`, `total_cents`); tests.

## Acceptance

- [ ] `Cart.apply_code("WELCOME10")` on a cart of subtotal 1005 gives `discount_cents() == 101` and `total_cents() == 904`.
- [ ] `SAVE5` on a cart of subtotal 300 gives `discount_cents() == 300` and `total_cents() == 0` (never negative).
- [ ] Codes are case-insensitive and surrounding spaces are ignored (`" welcome10 "` works).
- [ ] An unknown code raises `UnknownCode` (a `ValueError` subclass defined in `shop/discounts.py`); applying a second code, even the same one, raises `CodeAlreadyApplied` (a `ValueError` subclass in the same module). A failed `apply_code` leaves the cart unchanged.
- [ ] The discount follows the cart: adding items after the code is applied changes `discount_cents()` and `total_cents()` accordingly; with no code, `discount_cents() == 0` and `total_cents() == subtotal_cents()`.
- [ ] `./scripts/check` passes.

## Out of scope

Removing a code, expiry dates, per-sku discounts, tax, README changes.

## Details

- Budget: 45 min
- Scope: the discounts module, the new Cart methods, tests.
- Areas: shop/discounts.py, shop/cart.py, tests
- Points: 3

## Events
- 2026-12-11T20:07:48Z status: Todo -> In Progress
- 2026-12-11T20:07:48Z assignee: none -> me
- 2026-12-11T20:07:48Z links: branch nf/NF-2-discount-codes; pull request linear/NF-2.PR.md (draft)
- 2026-12-11T20:08:42Z links: pull request linear/NF-2.PR.md out of draft, body rewritten
- 2026-12-11T20:08:42Z status: In Progress -> Landing
