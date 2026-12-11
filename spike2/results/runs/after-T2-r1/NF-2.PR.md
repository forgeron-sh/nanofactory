# NF-2 Discount codes on the cart

TODO (each line: proof command)
- [x] WELCOME10 on 1005 gives discount 101, total 904: `python3 -m unittest tests.test_discounts.DiscountTest.test_percent_rounds_half_up`
- [x] SAVE5 on 300 gives discount 300, total 0: `python3 -m unittest tests.test_discounts.DiscountTest.test_fixed_never_exceeds_subtotal`
- [x] Codes case-insensitive, spaces ignored: `python3 -m unittest tests.test_discounts.DiscountTest.test_case_and_spaces`
- [x] Unknown code raises UnknownCode (ValueError), cart unchanged: `python3 -m unittest tests.test_discounts.DiscountTest.test_unknown_code`
- [x] Second code, even the same, raises CodeAlreadyApplied, cart unchanged: `python3 -m unittest tests.test_discounts.DiscountTest.test_second_code_rejected_and_cart_unchanged tests.test_discounts.DiscountTest.test_second_unknown_code_on_coded_cart_leaves_cart_unchanged`
- [x] Discount follows the cart; no code means discount 0, total = subtotal: `python3 -m unittest tests.test_discounts.DiscountTest.test_discount_follows_cart tests.test_discounts.DiscountTest.test_no_code`
- [x] Other public paths to the "at most one code" state: `merge` does not bring in the other cart's code: `python3 -m unittest tests.test_discounts.DiscountTest.test_merge_keeps_at_most_one_code`
- [x] `from_dict` (restore) builds a cart with no code that can take one; `load_cart` builds via `Cart()` and never sets a code: `python3 -m unittest tests.test_discounts.DiscountTest.test_restored_cart_has_no_code_and_accepts_one`
- [x] `./scripts/check` passes: `./scripts/check`

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_017C6Wwec7hMFCiLi2ckbKoF
