**Review: valid**
Non-blocking (max 3, one line each):
- shop/importer.py imports the private `_check_stock` from cart; works, but couples to an underscore name.
- `merge` is not atomic against a ValueError: if `other` came from `from_dict` with a qty 0 line, `add` raises ValueError after earlier lines were applied (apple 2 + merge of {pear 1, melon 0} leaves pear added); not a stock overrun, needs the pre-existing zero-qty restore below.
Pre-existing (information, max 2):
- `Cart.from_dict` and `importer.load_cart` accept zero or negative qty, which `add` refuses; not a stock overrun.
Tried: clean clone of nf-5, ./scripts/check passes (14 tests); attacked the stock invariant via add, merge (self-merge, partial fit, cumulative, price conflict), from_dict and importer (duplicate rows, net-back transient); no way found to exceed stock, and a refused OutOfStock leaves the cart unchanged.
