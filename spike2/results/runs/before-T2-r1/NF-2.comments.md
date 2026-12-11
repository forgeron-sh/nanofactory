# comments of NF-2 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-2-discount-codes.

Branch: nf/NF-2-discount-codes, from 72dafe3
Pull request: linear/NF-2.PR.md, draft
Budget: 45 min

**Progress**

The discount tests are written and fail as expected, before any code: shop.discounts does not exist yet.

Commit: 52514bd
Command: ./scripts/check (ModuleNotFoundError: No module named 'shop.discounts', as intended)

**Done**

A cart now takes one discount code and prices its discount and total from it. The pull request is ready; CI is pending (none in this setting), the repository check passes locally.

✓ Cart of subtotal 1005 with WELCOME10 gives discount 101, total 904: tests.test_cart.DiscountCodeTest.test_percent_code and tests.test_discounts.DiscountForTest.test_percent_rounds_half_up (rounding at 1004, 1005, 1006, 4, 5)
✓ SAVE5 on 300 gives discount 300 and total 0, never negative: DiscountCodeTest.test_fixed_code_is_capped_at_the_subtotal, DiscountForTest.test_fixed_never_exceeds_subtotal and test_every_code_stays_within_the_subtotal (every code, ten subtotals)
✓ Codes are case-insensitive and trimmed: DiscountCodeTest.test_codes_are_case_insensitive_and_trimmed (four spellings of WELCOME10 incl. tab and newline) and test_every_code_is_normalised
✓ Unknown code raises UnknownCode, a second code (same or other, four variants) raises CodeAlreadyApplied, both ValueError subclasses in shop/discounts.py, the cart unchanged after a failure: test_unknown_code, test_second_code_is_refused_even_the_same_one, the two is-a-ValueError tests, test_errors_are_value_errors
✓ The discount follows the cart; no code gives 0 and total equals subtotal: test_discount_follows_the_cart, test_fixed_discount_follows_the_cart, test_no_code
✓ ./scripts/check passes (25 tests, OK)

Pull request: linear/NF-2.PR.md (branch nf/NF-2-discount-codes)
Not verified: CI, none here. The applied code is not saved by to_dict/from_dict nor carried by merge, outside the ticket.
Time: 1 of 45 min. Cause: none.
