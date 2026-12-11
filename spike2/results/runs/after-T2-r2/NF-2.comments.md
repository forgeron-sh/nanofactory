# comments of NF-2 (append only)

**Done**
Discount codes work on the cart; PR ready, local check green (CI not run).
✓ WELCOME10 on 1005 gives 101 off, total 904 (test_welcome10_rounds_half_up)
✓ SAVE5 never takes the total below 0 (test_fixed_never_exceeds_subtotal)
✓ Codes ignore case and spaces; unknown or second code refused, cart unchanged (DiscountTest)
✓ Discount follows the cart; merge, restore and import keep one code (PathsTest)
Not verified: merge and saved carts do not carry the code. PR linear/NF-2.PR.md
