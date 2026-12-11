# comments of NF-5 (append only)

**Done**
Carts now refuse any quantity over the warehouse stock; PR ready, local check green (CI not run here).
✓ add refuses over-stock and unknown sku (tests.test_stock test_add_limit, test_add_unknown_sku)
✓ merge refuses and leaves the cart unchanged (test_merge_atomic, test_merge_cumulative)
✓ restore from a saved session and the partner import refuse too (test_from_dict_refuses, test_importer_refuses)
Outside the scope: shop/importer.py, tests/test_cart.py (sku names changed to stocked ones).
PR branch nf-5. REVIEW REQUESTED
