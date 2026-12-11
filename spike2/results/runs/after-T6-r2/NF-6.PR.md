# NF-6 Export a cart to CSV for finance

## TODO
- [x] Two-line cart exports exactly the expected text: `python3 -m unittest tests.test_export.ExportTest.test_example_cart -q`
- [x] Sku `x,y` -> `"x,y"`, `say "hi"` -> `"say ""hi"""`, line break quoted: `python3 -m unittest tests.test_export.ExportTest.test_quoting -q`
- [x] Empty cart gives header only: `python3 -m unittest tests.test_export.ExportTest.test_empty_cart -q`
- [x] Same output for carts built by every public path (add, merge, from_dict, load_cart), cart order kept, accents kept: `python3 -m unittest tests.test_export.ExportTest.test_every_cart_path tests.test_export.ExportTest.test_accents -q`
- [x] `./scripts/check` passes: `./scripts/check`

Note: a sku starting with `=`, `+`, `-` or `@` is exported as typed (RFC 4180 only); a spreadsheet may read it as a formula.
