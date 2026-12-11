# comments of NF-6 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-6-export-cart-csv.

Branch: nf/NF-6-export-cart-csv, from 72dafe3
Pull request: NF-6.PR.md, draft
Budget: 30 min

**Progress**

The tests for export_csv are written and fail before any code, for the reason the checks give: the module shop/export.py does not exist. The code then made them pass.

Commit: e082f4d (tests), ee3c581 (code)
Command: ./scripts/check (tests commit: 1 import error, as intended; code commit: 15 tests, OK)

**Done**

Carts can now be exported to CSV by export_csv in the new shop/export.py, with RFC 4180 quoting. The pull request is ready, CI is pending (none runs here; ./scripts/check passes locally).

✓ A cart with a,250,2 and b,100,1 exports exactly the expected text: test_export.ExportCsvTest.test_two_lines_in_cart_order (also test_order_is_the_carts_not_sorted)
✓ A sku x,y is exported as "x,y" and say "hi" as "say ""hi""": test_comma_is_quoted, test_double_quotes_are_doubled (also a lone quote, and \n, \r and \r\n inside a sku: test_line_breaks_are_quoted, test_quote_alone_is_quoted_and_doubled)
✓ An empty cart exports the header line only: test_empty_cart_is_header_only
✓ ./scripts/check passes: 15 tests, 10 new, all failing before the code (module missing, in commit e082f4d)

Pull request: NF-6.PR.md
Not verified: opening the file in a real spreadsheet. Skus starting with = + - @ are read as formulas (NF-7), and the text carries no byte order mark for Excel (NF-8); both left as is, because the ticket fixes the format to RFC 4180.
New tickets: NF-7, NF-8.
Time: 1 of 30 min. Cause: none.
