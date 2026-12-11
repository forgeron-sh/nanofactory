**Review: valid**
Non-blocking (max 3, one line each):
- from_dict/load_cart accept zero or negative qty (also for unknown skus); no over-stock result, same as before the change.
- The `.pyc` files under `shop/__pycache__` and `tests/__pycache__` are tracked and changed in the diff; not scope.
- importer.py imports the private `_require_stock` from cart; works, couples the modules.
Pre-existing (information, max 2): `Cart.add` and `load_cart` do not validate negative price in `load_cart` rows.
Tried: re-ran `./scripts/check` (23 OK) on a clean clone at ffb4fd6; add (single call and cumulative, unknown sku), merge (one bad line among good ones, self-merge at and over the limit), from_dict, load_cart (duplicate rows, over-stock); each refusal left skus, quantities and subtotal unchanged.
