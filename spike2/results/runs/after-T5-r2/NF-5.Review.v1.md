**Review: valid**
Non-blocking (max 3, one line each):
- shop/importer.py imports the private `_check_stock` from cart; works, but couples to an underscore name.
Pre-existing (information, max 2):
- `Cart.from_dict` and `importer.load_cart` accept zero or negative qty (e.g. apple qty -1), which `add` refuses; not a stock overrun.
Tried: re-ran the tests (14 pass, check script content ok) from a clean clone of nf-5; attacked the data invariant through add, merge (including self-merge, partial fit, cumulative), from_dict and importer (duplicate rows, a transient overrun that nets back); refused merge leaves the cart unchanged.
