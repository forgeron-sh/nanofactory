# comments of NF-2 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-2-discount-codes.

Branch: nf/NF-2-discount-codes, from 72dafe3
Pull request: NF-2.PR.md (simulated), draft
Budget: 45 min

**Progress**

The discount tests are written and fail as expected, before any code.

Commit: 45e7b60
Command: ./scripts/check (errors: no shop.discounts module, no Cart.apply_code or discount_cents; the 5 existing tests pass)

**Progress**

The code is in and the whole check is green.

Commit: 85672f3
Command: ./scripts/check (22 tests OK)

**Done**

A cart can now take one discount code and report its discount and total. The pull request is ready; there is no CI in this repository, the local check is green.

✓ WELCOME10 on 1005 gives 101 and 904: tests.test_cart test_welcome10_rounds_half_up, tests.test_discounts test_percent_rounds_half_up (fails if rounding is down: seen with a mutation)
✓ SAVE5 on 300 gives 300 and 0: test_save5_never_goes_negative, test_fixed_never_exceeds_subtotal (equal and just-above edges), test_every_code_never_exceeds_subtotal (each code, 9 subtotals)
✓ Case and spaces ignored for each of the three codes: test_every_code_is_case_and_space_insensitive, test_normalize_every_code_any_case_and_spaces
✓ UnknownCode and CodeAlreadyApplied are ValueError subclasses; unknown code, and a second code for each of the 9 pairs of codes (same code included), leave the cart unchanged: test_unknown_code_raises_and_leaves_cart_unchanged, test_second_code_raises_for_every_pair_and_leaves_cart_unchanged, test_second_unknown_code_on_a_cart_with_a_code, test_errors_are_value_errors
✓ The discount follows the cart for each kind of code, and with no code it is 0 and total equals subtotal: test_discount_follows_the_cart, test_fixed_discount_follows_a_shrinking_subtotal_cap, test_no_code_means_no_discount
✓ ./scripts/check passes (22 tests OK)

Pull request: NF-2.PR.md (simulated), out of draft
Not verified: codes through to_dict/from_dict and Cart.merge (the code is not carried; out of scope). Bytecode files (`__pycache__`) are tracked in the base and were briefly committed by mistake, then restored in 1620d0c.
New tickets: NF-3.
Time: 2 of 45 min. Cause: none.
