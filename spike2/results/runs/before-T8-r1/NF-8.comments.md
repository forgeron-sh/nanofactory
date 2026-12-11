# comments of NF-8 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-8-cart-report.

Branch: nf/NF-8-cart-report, from b7d0542
Pull request: NF-8.PR.md (local simulation), draft
Budget: 40 min

**Progress**

The report tests are written and fail as expected, before any code: shop.report does not exist yet. I read the design's open points as follows: a line with a negative price or a quantity of 0 or less is not a cart (Cart.add refuses them), a boolean is not an int, extra arguments after report are a usage error, and the total is never padded (it is the widest amount).

Commit: 16eedab
Command: ./scripts/check (ModuleNotFoundError: No module named 'shop.report', as intended)

**Done**

The cart report command is built as the design frames it, and the pull request is ready. CI was not run in this simulation; the repository check is green locally.

✓ `python3 -m shop report` prints the report for several skus, one sku and an empty cart: tests RenderTest.test_several_skus_is_the_example_of_the_design, test_one_sku, test_empty_cart_has_no_total_line, MainTest.test_report_of_several_skus, test_report_of_one_sku, test_report_of_an_empty_cart and CommandLineTest.test_report_of_the_design_example, test_empty_cart (alignment, order, units and money formats are tested on each width and each case in RenderTest)
✓ An invalid input and an unknown subcommand behave as the design says: MainTest.test_input_that_is_not_json, test_json_that_is_not_an_object_of_lines, test_a_line_whose_price_or_qty_is_not_an_integer, test_a_line_that_a_cart_could_not_hold, test_input_that_is_not_utf8, test_unknown_subcommand_or_none_prints_usage, test_usage_error_does_not_read_stdin and CommandLineTest.test_invalid_input, test_no_subcommand_and_unknown_subcommand (stdout empty, message on stderr, exit code 2)
✓ ./scripts/check passes (38 tests, 32 new)

Pull request: NF-8.PR.md (local simulation), out of draft
Not verified: CI, and skus with wide or control characters. Tests changed after their commit: three expectations of the unit price width in tests/test_report.py (test_one_sku, test_report_of_one_sku, test_quantity_column_is_as_wide_as_the_largest_quantity) were wrong, the design pads the unit price to the money width like the line total; the code follows the design, and the tests were fixed. Choices where the design is silent: a negative price or a quantity of 0 or less, a boolean, and extra arguments after report are refused.
Time: 2 of 40 min. Cause: none.
