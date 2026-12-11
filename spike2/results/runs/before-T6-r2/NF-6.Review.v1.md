**Review: valid**
Non-blocking (max 3, one line each):
- A sku starting with `=`, `+`, `-` or `@` is exported unchanged and a spreadsheet reads it as a formula. The ticket fixes the format to RFC 4180, and NF-7 is filed for it.
- The export has no UTF-8 byte order mark, so Excel may misread accents. NF-8 is filed for it.
- A sku of `""` exports as an empty first field. This is valid RFC 4180 and no test covers it.
Pre-existing (information, max 2): none.
Tried: At ee3c581 in a clean clone, `./scripts/check` passes (15 tests). I round-tripped skus with commas, quotes, `\n`, `\r\n`, accents and an empty string through `csv.reader`. Order matched the cart, including carts built by `from_dict` and `merge`. The empty cart gives the header only. All acceptance checks have tests, and the diff touches only `shop/export.py` and `tests/test_export.py`.
