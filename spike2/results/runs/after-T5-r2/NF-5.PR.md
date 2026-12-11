# NF-5 Never sell more than the stock

TODO (one proof per line; every public path that can reach a cart's quantities is covered)
- [x] add: apple 5 works, one more raises OutOfStock (same call or later) — `python3 -m unittest tests.test_stock.StockTest.test_add_limit`
- [x] add: unknown sku (kiwi) raises OutOfStock — `python3 -m unittest tests.test_stock.StockTest.test_add_unknown_sku`
- [x] merge: raises OutOfStock, cart unchanged even if other lines fitted — `python3 -m unittest tests.test_stock.StockTest.test_merge_atomic`
- [x] merge: cumulative over both carts for the same sku — `python3 -m unittest tests.test_stock.StockTest.test_merge_cumulative`
- [x] after any OutOfStock, skus/quantity/subtotal unchanged — `python3 -m unittest tests.test_stock.StockTest.test_refused_add_unchanged tests.test_stock.StockTest.test_merge_atomic`
- [x] from_dict (restore of a saved session) refuses over-stock / unknown sku — `python3 -m unittest tests.test_stock.StockTest.test_from_dict_refuses`
- [x] importer.load_cart (bulk feed, writes `_lines` directly) refuses over-stock, duplicate rows add up — `python3 -m unittest tests.test_stock.StockTest.test_importer_refuses`
- [x] `./scripts/check` passes — `./scripts/check`

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_017C6Wwec7hMFCiLi2ckbKoF
