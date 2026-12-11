# comments of NF-5 (append only)

**Done**
Carts can no longer hold more of a sku than the stock; PR ready, local check green (CI not run here).
✓ 5 apples fit, a sixth is refused (test_add_up_to_stock_then_refused)
✓ unknown sku kiwi is refused (test_unknown_sku)
✓ merge is all or nothing (test_merge_atomic)
✓ refused add leaves cart unchanged (test_add_refused_changes_nothing)
Outside the scope: shop/importer.py and from_dict also bypassed the rule, now covered; fixtures in tests/test_cart.py moved to stocked skus. PR RUN/linear/NF-5.PR.md
REVIEW REQUESTED
