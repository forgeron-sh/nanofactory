## Verdict
valid: 0 blocking findings. Every path that builds a cart (`add`, `merge`, `from_dict`, `load_cart`) enforces the stock, and a refused operation leaves the cart unchanged.

## Blocking
None.

## Acceptance
- `add("apple",100,5)` works, then one more raises: `test_add_up_to_stock_then_refused` (fails if the guard is removed).
- `add("kiwi",100)` raises: `test_unknown_sku` (fails without the `available` default of 0).
- `merge` raises and leaves the cart unchanged even when other lines fit: `test_merge_over_stock_leaves_cart_unchanged` (pear fits, apple does not; would fail with a per-line check). I re-ran the same shape with melon in `other` last: unchanged.
- State after any `OutOfStock`: `snap` compares skus, quantities and subtotal in the tests; I confirmed the same by hand.
- `./scripts/check`: not re-run (the repository's check runs it); `unittest` passes, 11 tests.

## Invariant attacked
No cart ever holds more of a sku than `available(sku)`, and a refused operation changes nothing.

## Attempts
- `a.merge(a)` with apple 2: result 4, accepted (within stock); with apple 3 it is refused and unchanged (tested). OK.
- Merge where the first lines fit and the last does not: refused, cart unchanged. OK.
- Merge that fits exactly the stock (apple 3+2, pear 3, melon 1): accepted, quantities 5/3/1. OK.
- Other paths: `Cart.from_dict` over stock and unknown sku: raises `OutOfStock`. `load_cart` (importer) over stock via a duplicated sku, and unknown sku: raises. Both guarded, so no bypass. OK.
- `from_dict` is checked line by line on a fresh cart, so a refusal leaves no cart behind. OK.

## History and scope
- One commit, tests and code together; no test-first history to check. The existing tests changed only their sku names (`a`, `b`, `x` to `apple`, `pear`) because unknown skus now have no stock: setup only, assertions unchanged.
- No test claims to guard a prior fix; nothing to run before the fix.
- Scope: `shop/stock.py`, `shop/cart.py`, tests are in scope. `shop/importer.py` and `Cart.from_dict` are outside the named files, but they are the other public paths to the same state and the change is 3 lines each; justified by the invariant (Areas: shop).

## Non-blocking
- `from_dict` and `load_cart` accept qty 0 or negative (a negative qty lowers the held total and can hide an over-stock line); pre-existing and not in the ticket.
- `from_dict({"kiwi": {"qty": 0}})` creates a line for an unknown sku with quantity 0.
- `from_dict`/`load_cart` are not named in the acceptance and `test_importer_and_restore_respect_stock` has no unchanged-state check (the cart is discarded on refusal).

## Details

- Ticket: NF-5
- Verdict: valid
- Triggers: data
- Round: 1
- Commit: 2c182b5
