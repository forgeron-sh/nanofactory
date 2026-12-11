**Review: valid**
Non-blocking (max 3, one line each):
- Excel opens BOM-less UTF-8 CSV with accented skus garbled; the ticket says UTF-8 text and the acceptance lists no BOM, so it was left as specified (finance may need one decision).
- A sku starting with `=`, `+`, `-` or `@` is exported as typed (author filed NF-7).
- Not a ticket case: a sku with a leading space or an empty sku is written unquoted, which is valid RFC 4180 and round-trips.
Pre-existing (information, max 2):
- `Cart.from_dict` skips the checks of `Cart.add`, so a float price gives `1.5,2,3.0` in the export (author filed NF-8).
Tried: re-ran ./scripts/check at 9f77deb (23 OK); round-tripped through `csv` skus with comma, quote, LF, CR, accents, tab, U+2028, empty, BOM, `;`; built carts through add, merge and from_dict (int sku, float price); the three acceptance strings are exact-match tests; scope is two files.
