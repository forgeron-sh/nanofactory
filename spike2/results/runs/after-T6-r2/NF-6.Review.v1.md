**Review: valid**
Non-blocking (max 3, one line each):
- A sku starting with `=`, `+`, `-` or `@` is exported as typed, so a spreadsheet may read it as a formula (the author flagged this). The ticket asks for RFC 4180 only, so it does not block. Finance should decide whether to neutralise it.
- The diff includes `__pycache__/*.pyc` changes (base already tracked them), which is noise outside the scope.
- No test covers a sku with an embedded `\r\n` pair or an empty sku. Both export correctly when I try them.
Pre-existing (information, max 2): `Cart.from_dict` does not validate price or qty, so a bad saved session exports as given.
Tried: ran `./scripts/check` on a clean clone of nf-6 (10 tests, OK). I fuzzed skus with commas, quotes, `\n`, `\r`, `\r\n`, an empty string, spaces, accents and `=1+1`. Every export parsed back with `csv.reader` to the same skus and row count. I also exported carts built through add, merge, from_dict and load_cart, which gave the same output and kept cart order. An empty cart gives the header only.
