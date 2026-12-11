# feat: export a cart to CSV for finance (NF-6)

Status: ready for review (out of draft)
Branch: nf-6, head 34f8d57, into main

## What changed
- `shop/export.py`: `export_csv(cart)` returns RFC 4180 CSV text (header, one line per cart line, `\n` line ends).
- Review round 2 (B1): a text field starting with `=`, `+`, `-`, `@`, tab or carriage return is prefixed with `'`, so a spreadsheet never runs a merchant-typed sku as a formula. Quoting applies on top.
- `tests/test_export.py`: acceptance tests, plus one test per leading character and one exact-line formula test.

## How it was checked
- [x] `./scripts/check`: 15 tests OK at 34f8d57.
- [x] The new formula tests failed on eddc029 code (7 failed) before the fix.
- [ ] CI: not run (simulated, no forge).
- Not verified: opening the file in a real spreadsheet.

Ticket: NF-6
