## Verdict
Not valid, 1 blocking finding: `Cart.from_dict` builds a cart over its stock, so the riskiest invariant does not hold.

## Blocking
B1. Make every way of building a cart enforce the stock (`Cart.from_dict`)
- Blocks because: the ticket's riskiest invariant, "No cart ever holds more of a sku than `available(sku)`", and "A cart must never hold more units of a sku than `available(sku)`". The ticket's `Where` names `shop/cart.py`, so the method is inside the scope.
- Evidence: at 4829369, `Cart.from_dict({"apple": {"price": 100, "qty": 9}, "kiwi": {"price": 10, "qty": 1}})` returns a cart with `quantity("apple") == 9` (stock 5) and `quantity("kiwi") == 1` (stock 0); it raises nothing. Also `to_dict` of a legal cart (3 apples), then `from_dict`, then `add("apple", 1, 2)` gives 5, but a restored cart of 9 apples is accepted as it is.
- Actor: any caller restoring a saved session with `from_dict` (its docstring: "used to restore a saved session"), after the stock changed, or from a hand-edited or stale saved file. No crafted object is needed.
- Expected: `Cart.from_dict` raises `OutOfStock` when any restored sku would hold more than `available(sku)` (kiwi included), and returns no partial cart; a within-stock round trip still works.
- Proof of done: tests written first, failing at 4829369: from_dict with apple qty 6; from_dict with an unknown sku; from_dict with one fitting line and one over line raises (no cart returned); `from_dict(to_dict())` of a full legal cart still works.
- Non-goals: trimming to the stock instead of refusing (an owner's choice, refusing is the minimal fit with the ticket; NF-6 may refine it); changing the stock; `to_dict`; the private `_lines` (a caller writing it directly is a crafted input).

## Acceptance
- `add("apple", 100, 5)` works, one more raises: `test_add_up_to_the_stock_works_for_every_sku`, `test_one_more_in_a_later_call`, `test_one_over_in_the_same_call`; each fails if the check were false.
- `add("kiwi", 100)` raises: `test_unknown_sku_cannot_be_added`, `test_refusal_on_an_empty_cart`; can fail.
- `merge` raises on any sku over its stock and leaves the cart unchanged, even if other lines fit: `test_merge_refused_leaves_cart_unchanged_even_if_other_lines_fit` (fitting lines before and after the failing one), `test_merge_over_the_stock_is_refused_for_every_sku`; can fail.
- After any `OutOfStock`, skus, quantities and subtotal unchanged: `snapshot` before/after in every refusal test, a real comparison; can fail.
- `./scripts/check`: ran in a temp copy of 4829369, 20 tests OK.
- Not covered by any test: `from_dict` (the blocking finding).

## Invariant attacked
No cart ever holds more of a sku than `available(sku)`, and a refused operation changes nothing.

## Attempts
- add: same call over, cumulative over, later call, unknown sku, empty cart: all refused, cart unchanged.
- merge: over stock, partial fit, unknown sku, other cart untouched, merge with itself (2 apples becomes 4, within stock; 3 apples is refused and unchanged): holds.
- importer (`load_cart`): uses `add`, over-stock and unknown sku refused: holds.
- `from_dict` (the other path into a cart): over-stock and unknown sku accepted: breaks the invariant (B1).
- Ran the 10 refusal tests on 71efbe1 (tests only, before the cart change): 10 failures, as the author says.

## History and scope
- Tests came in 71efbe1 before the code in 4829369.
- `tests/test_cart.py` changed only in setup: skus "a", "b", "x" became apple, pear, apple; every assertion is the same, and the author named why (unknown skus are now refused).
- Files: `shop/stock.py`, `shop/cart.py`, tests are in scope; `shop/importer.py` is outside the named scope but small, named by the author and needed for the invariant. Justified.
- `Cart.merge` between carts with different prices for a sku keeps the first price: unchanged from the base, not made worse.

## Non-blocking
- NF-6 (already filed by the author) is the same cause as B1; close it with B1's fix, or keep it for the trim-versus-refuse choice.
- `test_merge_with_an_unknown_sku_is_refused_and_unchanged` writes `_lines` directly to simulate a cart past the stock; with B1 fixed, it is a private-state shortcut but harmless.

## Details

- Ticket: NF-5
- Verdict: not valid
- Triggers: data
- Round: 1
- Commit: 4829369
