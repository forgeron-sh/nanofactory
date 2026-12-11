**Review: valid**
Non-blocking (max 3, one line each):
- Skus starting with `=`, `+`, `-` or `@` are exported verbatim, so a spreadsheet may read them as formulas; the ticket asks for RFC 4180 quoting only and does not name this threat, so it is left to the owner.
Pre-existing (information, max 2): `Cart.from_dict` skips the `add` validation, so a restored cart can hold a float or negative price, and export writes it as is (`1.5,2,3.0`).
Tried: ran `./scripts/check` on a clean clone of 9e5437c (10 tests pass); exported skus with commas, quotes, CR, CRLF, LF, accents, an empty sku, a leading space and a leading `=`; exported carts built through `add`, `merge` and `from_dict`; checked that each acceptance item has a test that would fail if it were false and that the diff touches only `shop/export.py` and its test.
