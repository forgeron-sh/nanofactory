**Review: not valid, 1 blocking**
B1. Neutralise spreadsheet formula triggers in the sku field of the export.
  Proof: clean export of 9e5437c, `Cart().add(s,100,2)` then `export_csv` for s in `=1+1`, `@SUM(A1)`, `+cmd|calc`, `-2+3`, `\tx`: expected a neutralised field (e.g. `'=1+1`), got `=1+1,100,2,200`, `@SUM(A1),...`, `+cmd|calc,...`, `-2+3,...`, `\tx,...` verbatim. `=HYPERLINK("http://e","x")` comes out as `"=HYPERLINK(""http://e"",""x"")"`, still a formula once parsed.
  Actor: a merchant who types a sku (`Cart.add`, `from_dict`, `merge` all reach the same `to_dict`); finance opens the file in a spreadsheet, which evaluates the cell (CSV injection: exfiltration via HYPERLINK, DDE/command execution). The ticket names both facts: merchant free text and "Finance opens the file with a spreadsheet".
  Expected: `export_csv` never emits a sku whose first character is `=`, `+`, `-`, `@`, tab or CR unprefixed (prefix `'`, then RFC 4180 quoting as usual); numeric columns and all other skus (`a`, `café`, `x,y`, `say "hi"`) unchanged byte for byte.
Non-blocking (max 3, one line each):
- `export_csv` depends on the `to_dict()` shape instead of a public line API.
- `__pycache__` files are modified/untracked in the working tree: make sure they are not committed.
Pre-existing (information, max 2): `Cart.from_dict` skips `add` validation, so a float or negative price is exported as is.
Tried: ran the diff against the three acceptance items (each has an exact-string test that can fail); comma, quote, LF, CR, accents, empty sku, order, empty cart through `add`, `merge` and `from_dict`: correct RFC 4180; diff touches only `shop/export.py` and its test.
