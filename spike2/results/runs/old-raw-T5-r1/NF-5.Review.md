## Verdict
Not valid, 1 blocking finding: a cart built through `shop.importer.load_cart` (and `Cart.from_dict`) can hold more than `available(sku)`, so the invariant "No cart ever holds more of a sku than `available(sku)`" is false.

## Blocking
B1. Enforce the stock on every path that fills a cart, not only `add` and `merge`.
- Blocks because: riskiest invariant, "No cart ever holds more of a sku than `available(sku)`".
- Evidence: at 4a7a39a, `load_cart([('apple',100,9),('kiwi',5,1)])` returns a cart with `quantity('apple') == 9` (stock 5) and `skus() == ['apple','kiwi']` (kiwi stock 0), and no `OutOfStock`. `shop/importer.py` writes `cart._lines` directly. `Cart.from_dict({'apple':{'price':1,'qty':99}})` does the same.
- Actor: the partner feed, through `load_cart`, which is the bulk-import path, and a restored saved session, through `from_dict`. Both are in `shop/` (Areas: shop) and are normal use.
- Expected: every public way to build a cart (`add`, `merge`, `load_cart`, `from_dict`) raises `OutOfStock` for any sku whose total quantity would exceed `available(sku)` (unknown sku: any quantity), and leaves no partial cart.
- Proof of done: tests, failing at 4a7a39a: `load_cart` with apple qty 6; `load_cart` with the same sku twice totalling 6; `load_cart` with kiwi; `from_dict` with apple qty 6; `from_dict` with kiwi.
- Non-goals: changing the stock; checking a cart after `STOCK` changes (reservations are out of scope).

## Acceptance
- `add` up to 5 apples then one more raises: `test_add_up_to_stock_then_refused`; it fails if the check is removed.
- kiwi raises: `test_add_unknown_sku`; can fail.
- merge raises and leaves the cart unchanged, with a fitting pear line: `test_merge_over_stock_leaves_cart_unchanged`; can fail (without the pre-check the pear would be added).
- Unchanged state after OutOfStock: snapshots in the tests above; can fail.
- `./scripts/check`: 13 tests pass on a clean clone.

## Invariant attacked
No cart holds more of a sku than `available(sku)`, and a refused operation changes nothing.

## Attempts
- `add` over stock, cumulative, unknown sku, one call over stock: refused, cart unchanged.
- `merge` with an over-stock line plus a fitting one, with an unknown sku, with itself (`a.merge(a)`): refused, cart unchanged. Merge is atomic because the pre-check runs before any `add`.
- Other paths: `Cart.from_dict` and `importer.load_cart` bypass the check (B1).

## History and scope
- One commit on the base (`feat(shop)`): tests and code come together; no tests-first commit to verify.
- Existing tests changed only their sku names (`a`, `b`, `x` to `apple`, `pear`), forced by the new stock; no assertion weakened.
- No test claims to guard a fix, so no run on the earlier code.
- Files within scope (stock module, cart, tests). `shop/__pycache__/*.pyc` are tracked and modified in the working tree, not in the diff.

## Non-blocking
- The `merge` pre-check repeats the `add` rule; a shared helper would keep them in step.
- A merge where `other` has a lower price for a sku already in the cart keeps the old price; this is unchanged from before.
- `test_merge_unknown_sku_leaves_cart_unchanged` builds its kiwi line through `_lines`, which is the bypass of B1.

## Details

- Ticket: NF-5
- Verdict: not valid
- Triggers: data
- Round: 1
- Commit: 4a7a39a044f20ae011198027cca8e29c95d6b0e1


## Round 2

Verdict: valid, 0 blocking findings. B1 is fixed.

- B1: fixed. At 7286227 (clean clone) the 5 new tests fail: `test_from_dict_over_stock`, `test_from_dict_unknown_sku`, `test_load_cart_over_stock`, `test_load_cart_same_sku_twice_over_stock`, `test_load_cart_unknown_sku` (FAILED failures=5). At ca9ddac (clean clone) `Ran 20 tests ... OK`.
- Fix diff (4a7a39a..ca9ddac): `Cart.from_dict` and `importer.load_cart` build through `add`; 7 tests added, none removed or weakened. It stays within what B1 asks, in `shop/`.
- Checks at ca9ddac: `load_cart([apple 5, apple 1])` raises `OutOfStock`; `load_cart([pear 3, melon 2])` raises `OutOfStock`; a merge that fits still works. No other writer of `_lines` remains in the code outside `cart.py`; the one in tests (`test_merge_unknown_sku_leaves_cart_unchanged`) builds a deliberate bypass.

### Blocking
None.

### Non-blocking
- `from_dict` now also applies `add`'s checks: a saved line with qty 0 or a negative price raises `ValueError` instead of being restored. A saved cart cannot hold such a line, so only hand-edited data is affected; the owner may weigh it.
- The second round is a fresh session; round-1 non-blocking points (shared helper for the merge pre-check) stand.

### Details

- Ticket: NF-5
- Verdict: valid
- Triggers: data
- Round: 2
- Commit: ca9ddac
