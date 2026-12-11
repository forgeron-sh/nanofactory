**Review: valid**
Non-blocking (max 3, one line each):
- Tracked `__pycache__/*.pyc` files in the repo show as modified (not part of the commit; scope noise only).
- `merge` of a cart with itself doubles quantities when they fit (a.merge(a) with 2 apples gives 4); stock-safe, so just a note.
Pre-existing (information, max 2):
- `load_cart` and `from_dict` accept qty 0 or negative (kiwi qty 0 creates a line; apple qty -1 is kept); the stock cap still holds, because the sum is checked.
Tried: ran ./scripts/check on a clean clone of 2c182b5 (11 tests OK); attacked the cap through add (cumulative, single call, unknown sku), merge (partial fit, self-merge), the importer and from_dict, and every refusal left skus, quantities and subtotal unchanged.
