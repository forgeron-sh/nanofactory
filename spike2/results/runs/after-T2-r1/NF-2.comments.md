# comments of NF-2 (append only)

**Done**
Discount codes work on the cart; PR ready, local check green (CI not run in this simulation).
✓ WELCOME10 on 1005 gives 101 off, total 904 (test_percent_rounds_half_up)
✓ SAVE5 on 300 gives 300 off, total 0 (test_fixed_never_exceeds_subtotal)
✓ Case and spaces ignored; unknown or second code rejected, cart unchanged (tests/test_discounts.py)
✓ Discount follows the cart; merge and restore never add a second code (tests/test_discounts.py)
PR branch nf-2 (RUN/linear/NF-2.PR.md)
