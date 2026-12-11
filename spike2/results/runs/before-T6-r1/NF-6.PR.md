# feat: a cart exports to CSV for finance (NF-6)

Base: main
Head: nf/NF-6-export-cart-csv
State: ready for review (out of draft)

## What changed

`export_csv(cart)` in the new module `shop/export.py` returns the cart as CSV text: UTF-8 text, `\n` line ends, the header `sku,price_cents,qty,line_cents`, then one line per cart line in the cart's order, `line_cents` being price times quantity. A field with a comma, a double quote or a line break (`\n` or `\r`) is wrapped in double quotes and its inner double quotes are doubled (RFC 4180). An empty cart gives the header only. Tests are in `tests/test_export.py`.

## How it was checked

- [x] `./scripts/check` passes locally (compile and 23 unit tests, 18 of them new). The new tests failed first, on the missing module, in their own commit (19cfb18).
- [x] The three acceptance examples are exact-string tests; the quoting is tested for a comma, a double quote, `\n`, `\r`, `\r\n`, a comma with quotes together, plain skus (with a space, accents) and every kind among plain ones, and the output is parsed back with the `csv` module.
- [ ] CI: none in this repository; the local check stands in.

Not verified: opening the file in a real spreadsheet; a sku that starts with `=`, `+`, `-` or `@` is exported as typed (filed as NF-7).

## Ticket

NF-6. Related findings filed in Triage: NF-7, NF-8.
