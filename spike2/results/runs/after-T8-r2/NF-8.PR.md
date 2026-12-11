# NF-8 Print a cart report from the command line

## TODO
- [x] Several skus: aligned table, sorted, totals (`python3 -m unittest tests.test_report.RenderTest.test_several_skus`)
- [x] Alignment widths with mixed sku/qty/money lengths, incl. 100000 -> 1000.00 and 5 -> 0.05 (`python3 -m unittest tests.test_report.RenderTest.test_alignment`)
- [x] One sku (`python3 -m unittest tests.test_report.RenderTest.test_one_sku`)
- [x] Empty cart: `Cart report`, `(empty)`, no total (`python3 -m unittest tests.test_report.RenderTest.test_empty` and `tests.test_report.MainTest.test_empty_cart`)
- [x] End to end via `python3 -m shop report`, exit 0 (`python3 -m unittest tests.test_report.CliTest.test_report`)
- [x] Invalid input (bad JSON, not an object, bad line shape, non-int, bool, float, negative) gives `error: invalid cart` on stderr, empty stdout, exit 2, on every path: `main` and the real command (`python3 -m unittest tests.test_report.MainTest.test_invalid tests.test_report.CliTest.test_invalid`)
- [x] Unknown or missing subcommand: usage on stderr, empty stdout, exit 2 (`python3 -m unittest tests.test_report.MainTest.test_usage tests.test_report.CliTest.test_usage`)
- [x] No float and no private `_lines` use in the report (`! grep -nE "_lines|float|[0-9]\.[0-9]|/ " shop/report.py`)
- [x] `./scripts/check` passes (`./scripts/check`)
