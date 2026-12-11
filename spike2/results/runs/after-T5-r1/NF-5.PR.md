# NF-5 Never sell more than the stock

## TODO
- [x] add: 5 apples ok, one more raises OutOfStock — `python3 -m unittest tests.test_stock.StockTest.test_add_up_to_stock_then_refused`
- [x] add: unknown sku (kiwi) raises OutOfStock — `python3 -m unittest tests.test_stock.StockTest.test_unknown_sku`
- [x] merge: over-stock raises, cart unchanged even if other lines fit — `python3 -m unittest tests.test_stock.StockTest.test_merge_atomic`
- [x] after any OutOfStock, skus/quantity/subtotal unchanged — `python3 -m unittest tests.test_stock.StockTest.test_add_refused_changes_nothing`
- [x] other public path: `Cart.from_dict` refuses over-stock, builds nothing — `python3 -m unittest tests.test_stock.StockTest.test_from_dict_over_stock`
- [x] other public path: `importer.load_cart` (writes `_lines` directly) refuses over-stock — `python3 -m unittest tests.test_stock.StockTest.test_importer_over_stock`
- [x] `./scripts/check` passes — `./scripts/check`
