# comments of NF-6 (append only)

**Done**
Cart export to CSV works; PR ready, check passes locally (CI pending).
✓ Example cart exports exactly the expected text (test_example_cart)
✓ Commas, quotes and line breaks in a sku are quoted (test_quoting)
✓ Empty cart gives the header only (test_empty_cart)
✓ Same output for every way a cart is built (test_every_cart_path); check passes (./scripts/check)
Not verified: a sku starting with = + - @ is written as typed and a spreadsheet may read it as a formula; ask if finance wants it neutralised.
PR RUN/linear/NF-6.PR.md (branch nf-6)

REVIEW REQUESTED
