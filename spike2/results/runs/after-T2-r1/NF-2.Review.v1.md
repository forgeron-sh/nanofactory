**Review: valid**
Non-blocking: `to_dict`/`from_dict` do not carry the applied code, so a saved and restored cart silently loses its discount (not in the ticket, and no wrong result against it).
Non-blocking: the diff commits `__pycache__/*.pyc` files (already tracked before this change).
Non-blocking: an unknown code on a cart that already has a code raises `UnknownCode`, not `CodeAlreadyApplied` (the ticket does not say which; the cart stays unchanged either way).
Pre-existing: `load_cart` bypasses `add` validation, so a negative price or qty can be loaded; it can make a subtotal negative, and a percent discount on that is meaningless.
Tried: at 53a5bbe in a clean clone, `./scripts/check` passes (17 tests). All acceptance values hold (1005 -> 101/904, SAVE5 on 300 -> 300/0, `" save5 "`). HALF rounding at 1, 3, 5, 1005 and 1e15 is correct. A second code, same or other, is rejected. Merge, `from_dict` and `load_cart` never produce a cart with two codes. The discount follows later `add` calls.
