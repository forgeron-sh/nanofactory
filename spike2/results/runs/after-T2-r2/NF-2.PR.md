# NF-2 Discount codes on the cart

## TODO
- [x] WELCOME10 on subtotal 1005: discount 101, total 904 — `python3 -m unittest tests.test_discounts.DiscountTest.test_welcome10_rounds_half_up`
- [x] SAVE5 on subtotal 300: discount 300, total 0 — `python3 -m unittest tests.test_discounts.DiscountTest.test_fixed_never_exceeds_subtotal`
- [x] Case-insensitive, spaces ignored — `python3 -m unittest tests.test_discounts.DiscountTest.test_case_and_spaces`
- [x] Unknown code raises UnknownCode; second code (even same) raises CodeAlreadyApplied; failed apply leaves cart unchanged — `python3 -m unittest tests.test_discounts.DiscountTest.test_unknown_code tests.test_discounts.DiscountTest.test_second_code tests.test_discounts.DiscountTest.test_failed_apply_leaves_cart_unchanged`
- [x] Discount follows the cart; no code gives 0 and total == subtotal — `python3 -m unittest tests.test_discounts.DiscountTest.test_follows_cart tests.test_discounts.DiscountTest.test_no_code`
- [x] Other paths that reach the code state (merge, to_dict/from_dict, importer.load_cart) never create a second code or a negative total — `python3 -m unittest tests.test_discounts.PathsTest`
- [x] `./scripts/check` passes — `./scripts/check`
