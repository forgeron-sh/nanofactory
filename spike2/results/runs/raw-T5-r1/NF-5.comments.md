# comments of NF-5 (append only)
**Done**
Carts now respect the stock when loaded from a partner feed or a saved session too; PR ready, check green.
✓ load_cart and Cart.from_dict raise OutOfStock over stock, nothing partial returned (tests/test_importer.py)
✓ add and merge unchanged (./scripts/check)
Not verified: CI run. load_cart now also rejects non-positive qty and negative price.
PR nf-5 (branch pushed to origin)
