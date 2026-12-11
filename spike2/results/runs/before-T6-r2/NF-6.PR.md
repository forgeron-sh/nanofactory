# feat: finance can export a cart to CSV (NF-6)

Ready for review. Branch: nf/NF-6-export-cart-csv, into main. Ticket: NF-6.

## What changed

- New `shop/export.py` with `export_csv(cart)`: UTF-8 text, `\n` line ends, the header `sku,price_cents,qty,line_cents`, then one line per cart line in the cart's order, `line_cents` being price times quantity.
- Fields follow RFC 4180: a field with a comma, a double quote, a carriage return or a line feed is wrapped in double quotes and its double quotes are doubled. An empty cart gives the header only.
- New `tests/test_export.py`, written first and seen failing (the module did not exist), then green.

## How it was checked

- `./scripts/check` passes locally: 15 tests, 10 new.
- Each acceptance check of NF-6 has a test: the two-line export, the quoted `x,y` and `say "hi"`, the empty cart. Line breaks are tested for `\n`, `\r` and `\r\n`.
- Not verified: opening the file in a real spreadsheet. Two risks found there are filed, not fixed: NF-7 (a sku starting with `=`, `+`, `-` or `@` is read as a formula) and NF-8 (no byte order mark, so Excel may misread accents).
- CI: none in this setting.

## Checklist

- [x] `./scripts/check` run, result seen
- [x] Tests written before the code, in their own commit
- [ ] CI green (not available here)
