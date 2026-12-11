**Review: valid**
Non-blocking (max 3, one line each):
- merge, to_dict/from_dict do not carry the code: a saved or merged cart loses its discount (author flagged it; ticket does not require it).
- Tests cover every acceptance line, none weakened; files match scope.
Pre-existing (information, max 2): importer.load_cart writes `_lines` directly, skipping the price/qty checks of `add`.
Tried: re-ran the 17 tests and ./scripts/check on a clean clone of nf-2 (pass); 1005/WELCOME10 gives 101/904, spaces and case, unknown code, second code, fixed discount never above subtotal (HALF on 0 gives total 0); merge, restore and importer never give two codes or a negative total.
