# comments of NF-6 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-6-export-cart-csv.

Branch: nf/NF-6-export-cart-csv, from 72dafe3
Pull request: NF-6.PR.md (simulated), draft
Budget: 30 min

**Progress**

The export tests are written and fail as expected, before any code: the module `shop.export` does not exist yet.

Commit: 19cfb18
Command: ./scripts/check (1 error, ImportError on shop.export, as intended)

**Progress**

`export_csv` is written and the tests pass.

Commit: 9f77deb
Command: ./scripts/check (23 tests OK, 18 of them new)

**Progress**

Two findings outside this ticket's work are filed in Triage, related to NF-6: NF-7 (a sku that starts with a formula character is read as a formula by the spreadsheet) and NF-8 (load_cart skips the checks of Cart.add). Neither changes the NF-6 acceptance.

Command: searched linear/ for an existing ticket on either subject (none)

**Done**

`export_csv(cart)` now exists in the new module `shop/export.py` and the pull request is ready. There is no CI here, so the local check stands in: `./scripts/check` is green (pending in CI terms: none configured).

✓ A cart with ("a", 250, 2) and ("b", 100, 1) exports exactly the expected text: test tests.test_export.ExportCsvTest.test_two_lines_in_cart_order (exact string equality; order checked on its own by test_order_is_the_carts_not_sorted)
✓ A sku `x,y` is exported as `"x,y"` and `say "hi"` as `"say ""hi"""`: tests test_sku_with_comma_is_quoted and test_sku_with_double_quote_is_quoted_and_doubled; every other trigger of the rule is tested too (line feed, carriage return, CRLF, comma and quote together, a lone quote), with plain, spaced and accented skus left unquoted and a round trip through the csv module
✓ An empty cart exports the header line only: test test_empty_cart_is_header_only
✓ ./scripts/check passes: 23 tests OK, 18 new, which failed before the code (ImportError on shop.export, commit 19cfb18)

Pull request: NF-6.PR.md (simulated; branch nf/NF-6-export-cart-csv, last commit 9f77deb)
Not verified: opening the file in a real spreadsheet; no CI exists in this repository.
New tickets: NF-7, NF-8.
Time: 1 of 30 min. Cause: none.
