# feat: a cart accepts one discount code (NF-2)
Base: main. Branch: nf/NF-2-discount-codes. State: ready (out of draft)

## What changed
- New `shop/discounts.py`: the catalog (`WELCOME10` 10 percent, `SAVE5` 500 cents, `HALF` 50 percent), `UnknownCode` and `CodeAlreadyApplied` (both `ValueError`), and `discount_for` (percent rounded half up in integers, a fixed discount capped at the subtotal).
- `shop/cart.py`: `Cart.apply_code` (case-insensitive, spaces ignored, one code per cart, a failed call leaves the cart unchanged), `discount_cents` and `total_cents`; the discount is computed from the current subtotal, so it follows the cart.

## How it was checked
- Verified: `./scripts/check` passes locally (25 tests); the new tests were written first, in their own commit, and failed for the missing module before the code.
- Not verified: CI (none in this setting).
- Not covered, as the ticket says: removing a code, expiry, per-sku discounts, tax. The applied code is not part of `to_dict`/`from_dict` or `merge`.

Ticket: NF-2
