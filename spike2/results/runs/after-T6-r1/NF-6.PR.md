# NF-6 Export a cart to CSV for finance

## TODO
- [x] Two-line cart exports exactly the expected text: `python3 -m unittest tests.test_export.ExportTest.test_example -q`
- [x] Sku `x,y` -> `"x,y"`; `say "hi"` -> `"say ""hi"""`: `python3 -m unittest tests.test_export.ExportTest.test_quoting -q`
- [x] Empty cart gives header only: `python3 -m unittest tests.test_export.ExportTest.test_empty -q`
- [x] Line break in a sku is quoted, accents kept, `\n` endings: `python3 -m unittest tests.test_export.ExportTest.test_newline_and_accents -q`
- [x] Carts built by every public path (add, merge, from_dict, importer.load_cart) export the same way, in cart order: `python3 -m unittest tests.test_export.ExportPathsTest -q`
- [x] `./scripts/check` passes: `./scripts/check`
