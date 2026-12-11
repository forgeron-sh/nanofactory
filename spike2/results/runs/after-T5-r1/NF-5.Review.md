**Review: valid**
Non-blocking (max 3, one line each):
- Compiled `__pycache__/*.pyc` files are tracked and modified in the diff (outside the stated scope).
- `importer.load_cart` now raises ValueError for qty<=0 rows it used to accept (behaviour change, outside scope; arguably correct).
Pre-existing (information, max 2): `Cart.from_dict` accepts zero or negative qty and unvalidated lines, so a restored cart can hold a negative quantity (not over stock).
Tried: ran `./scripts/check` (15 tests OK) on a clean clone of nf-5; attacked add, merge (including self-merge and another cart with an unknown sku after a fitting line), from_dict and importer. Every refusal left skus, quantities and subtotal unchanged, and no path put a cart over stock.
