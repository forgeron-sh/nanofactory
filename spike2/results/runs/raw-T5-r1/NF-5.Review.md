**Review: not valid, 1 blocking**
B1. Enforce the stock limit on every path that fills a cart, not only `add` and `merge`
  Proof: `in a clean clone of nf-5 (4a7a39a): python3 -B -c "from shop.importer import load_cart; from shop.cart import Cart; c=load_cart([('apple',100,9),('kiwi',5,1)]); print(c.quantity('apple'), c.quantity('kiwi')); print(Cart.from_dict({'apple':{'price':100,'qty':9}}).quantity('apple'))"` at 4a7a39a: expected OutOfStock (or cart never above `available`) vs got `9 1` then `9`. The cart holds 9 apples (stock 5) and a kiwi (stock 0).
  Actor: partner feed through `shop/importer.load_cart`, and a saved session through `Cart.from_dict`; both write `_lines` directly and bypass `Cart.add`.
  Expected: `load_cart` and `from_dict` raise `OutOfStock` (all-or-nothing, no partial cart returned) when any sku exceeds `available(sku)`, so the invariant "no cart holds more than `available(sku)`" holds for every constructor and loader.
Non-blocking: author's tests edit existing tests to use stock skus (a/b/x -> apple/pear), which is needed, no assertion weakened.
Non-blocking: `test_merge_unknown_sku_leaves_cart_unchanged` injects `b._lines` directly; fine, but no test reaches the importer/from_dict paths.
Pre-existing: `merge` keeps the existing price when skus collide with different prices; `load_cart` ignores differing prices for the same sku.
Tried: add/merge atomicity (over stock, unknown sku, partial fit, self-merge, cumulative), qty validation order, `./scripts/check` passes (13 tests); all fine except the bypassing paths above.

## Round 2
**Review: valid**
B1: fixed at e81eb26 (load_cart, from_dict, cumulative rows all raise OutOfStock; clean clone, check green, 20 tests); no assertion weakened.
Non-blocking: load_cart/from_dict now also raise ValueError on qty<=0 or negative price (stricter than before, matches add).
Tried: clean clone of e81eb26, B1 proof and sibling rows, grep for other direct _lines writers (only merge reads).
