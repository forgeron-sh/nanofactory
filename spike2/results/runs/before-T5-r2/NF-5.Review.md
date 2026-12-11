## Verdict
valid: 0 blocking findings. Every path I found into a cart (add, merge, from_dict, load_cart) refuses over-stock and leaves the cart unchanged.

## Blocking
None.

## Acceptance
- `add("apple",100,5)` works, one more apple raises (same call or later): `test_add_up_to_stock_works_for_every_sku`, `test_add_over_stock_in_one_call`, `test_add_one_more_in_a_later_call`. Each fails on main plus stock.py, so each can fail.
- `add("kiwi",100)` raises: `test_add_unknown_sku_refused`. Can fail.
- `merge` raises and leaves the cart unchanged even if other lines fit: `test_merge_refused_even_if_other_lines_fitted`, `test_merge_over_stock_refused_and_cart_unchanged`. Can fail.
- After any OutOfStock, skus, quantity and subtotal are unchanged: `snapshot()` compared before and after in the add and merge tests. Can fail.
- `./scripts/check` passes: 23 tests, OK in my copy.

## Invariant attacked
No cart ever holds more of a sku than `available(sku)`, and a refused operation changes nothing.

## Attempts
- add 5 apples, then 1 more: refused, cart unchanged.
- `cart.merge(cart)` at 5 apples (self-merge): refused, unchanged.
- merge with a different price on the same sku: accepted within stock, existing price kept (same as before the change).
- from_dict with qty 5 then add pear: works, refused at the edge.
- importer rows `apple -3` then `apple +8`: gives 5, within stock. Over-stock is refused at every step.
- importer row `("kiwi",1,0)` and from_dict `kiwi` qty 0: accepted. They create a kiwi line with 0 units (see Non-blocking). It does not hold more than the stock (0).
- mutating `STOCK` after a cart is filled: the cart keeps its units. Out of scope ("Changing the stock").

## History and scope
- Tests came in 6fc9c9f, the code in ffb4fd6.
- Existing cart tests changed only their skus (a, b, x became apple, pear), assertions unchanged. The author named this and it is needed, because the old skus are unknown to the warehouse.
- The 23 tests run against the base code plus stock.py give 12 failures, so the new behaviour tests guard the fix.
- Files outside the Scope: `shop/importer.py` and `Cart.from_dict`. The author named both and justified them: they are other paths to the same invariant, and the change is small. `shop/importer.py` imports the private `_require_stock`, which is a design remark only.
- `__pycache__` files are tracked in the repository and modified by the diff: noise.

## Non-blocking
- `load_cart` and `from_dict` accept qty 0 or negative. For a sku with no stock this leaves a 0-quantity line (`skus()` lists `kiwi`). This predates the ticket and stays within the stock limit, but `add` would refuse qty 0.
- `from_dict` and `load_cart` do not check price or qty type; out of the ticket's scope.
- `shop/importer.py` imports the private `_require_stock`; consider a public name.
- Tracked `__pycache__` files are in the diff; the owner may want to ignore them.

## Details

- Ticket: NF-5
- Verdict: valid
- Triggers: data
- Round: 1
- Commit: ffb4fd6
