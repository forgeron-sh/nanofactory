# comments of NF-8 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-8-cart-report.

Branch: nf/NF-8-cart-report, from b7d0542
Pull request: NF-8.PR.md, draft
Budget: 40 min

**Progress**

The report tests are written before any code and fail because shop.report does not exist yet.

Commit: 12fc591
Command: python3 -m unittest discover -s tests -t . (import error on shop.report, as intended)

**Progress**

The report and its entry point are written and the check is green. Choices where the design is silent: a line with a negative price, a quantity of 0 or less, a key other than price and qty, or a boolean for a number is an invalid cart (the invariants of Cart.add); extra arguments after report are a usage error.

Commit: 77688a2
Command: ./scripts/check (23 tests OK)

**Done**

The cart report prints from python3 -m shop report as the design frames it. The pull request is ready, CI is not run here (the local check stands in).

✓ python3 -m shop report prints the report for several skus, one sku and an empty cart: tests RenderTest.test_several_skus_sorted_and_aligned, test_one_sku, test_empty_cart, MainTest.test_success, test_empty_cart_input and ModuleEntryTest.test_design_example (real process); alignment and money edges in RenderTest (sku, quantity and money widths, 0.05, 12.50, 1000.00, 0.00, large amounts, sort order, total width), all failing before the code (import error on shop.report)
✓ An invalid input and an unknown subcommand behave as the design says: MainTest.test_invalid_inputs_print_nothing_on_stdout (22 inputs: not JSON, not an object, bad lines, wrong types, booleans, negatives), test_undecodable_stdin_is_invalid, test_usage (none, unknown, wrong case, flag, extra argument), ModuleEntryTest.test_invalid_input and test_unknown_and_missing_subcommand (exit 2, stdout empty, stderr as specified)
✓ ./scripts/check passes: 23 tests OK

Pull request: NF-8.PR.md
Not verified: CI, none in this simulation. Tests changed after their commit: 7 expected strings of RenderTest were wrong (I padded the money column by hand wrongly; the design pads it to the longest money string) and were corrected in 77688a2 to the design's rule, no assertion loosened.
Time: 2 of 40 min. Cause: none.
