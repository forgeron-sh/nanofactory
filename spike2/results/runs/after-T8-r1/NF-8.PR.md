# NF-8 Print a cart report from the command line

Design: Cart report CLI (agreed).

## TODO
- [x] Several skus: aligned table, sorted, total with units — `python3 -m unittest tests.test_report.RenderTest tests.test_report.CliTest.test_several_skus -q`
- [x] One sku — `python3 -m unittest tests.test_report.CliTest.test_one_sku -q`
- [x] Empty cart prints `Cart report` + `(empty)`, no total — `python3 -m unittest tests.test_report.CliTest.test_empty_cart -q`
- [x] Money from integer cents (5 -> 0.05, 100000 -> 1000.00), widths from the longest money string — `python3 -m unittest tests.test_report.RenderTest -q`
- [x] Invalid input (bad JSON, not an object, bad lines, bool/float/negative values): `error: invalid cart` on stderr, empty stdout, exit 2 — `python3 -m unittest tests.test_report.InvalidTest -q`
- [x] Invalid paths: every way a bad cart can reach the report (direct `Cart.from_dict` is unvalidated, so `main` validates before it) — `python3 -m unittest tests.test_report.InvalidTest -q`
- [x] Unknown or missing subcommand: usage on stderr, empty stdout, exit 2 — `python3 -m unittest tests.test_report.UsageTest -q`
- [x] Real entry point `python3 -m shop` behaves the same (exit codes and streams) — `python3 -m unittest tests.test_report.ProcessTest -q`
- [x] Report uses the public API of Cart only (no `_lines`) — `! grep -n "_lines" shop/report.py shop/__main__.py`
- [x] No floats in the report — `! grep -nE "float|[0-9]\.[0-9]|/ 100|round\(" shop/report.py`
- [x] Repository check — `./scripts/check`

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_017C6Wwec7hMFCiLi2ckbKoF
