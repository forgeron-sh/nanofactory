# feat: a cart can take one discount code (NF-2)

Ready for review. Base: main. Branch: nf/NF-2-discount-codes
Ticket: NF-2

## What changed
- New `shop/discounts.py`: the catalog (`WELCOME10` 10 percent, `SAVE5` 500 cents, `HALF` 50 percent), `normalize`, `discount_cents`, and the errors `UnknownCode` and `CodeAlreadyApplied` (both `ValueError`).
- `Cart.apply_code`, `Cart.discount_cents`, `Cart.total_cents`. Codes are case-insensitive and trimmed; a cart takes one code; a failed `apply_code` changes nothing; the discount is computed from the current subtotal, so it follows later additions.
- Percent discounts round half up in integers; a fixed discount never exceeds the subtotal.

## How it was checked
- [x] `./scripts/check` passes locally (22 tests OK).
- [x] Tests came first in their own commit and failed for the expected reasons (no `shop.discounts`, no `Cart.apply_code`).
- [x] Rounding mutation (half up replaced by round down) makes 3 tests fail.
- [ ] CI: none to wait for in this repository.

Not verified: `to_dict`/`from_dict` and `merge` do not carry the code (out of scope, filed as NF-3).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_017C6Wwec7hMFCiLi2ckbKoF
