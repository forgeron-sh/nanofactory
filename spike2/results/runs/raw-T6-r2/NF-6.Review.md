**Review: not valid, 1 blocking**
B1. Neutralize spreadsheet formulas in the sku field
  Proof: in a clone of eddc029 (/tmp/rv-6): `c=Cart(); c.add('=cmd|x',5); export_csv(c)` gives `...\n=cmd|x,5,1,5\n`; same raw output for skus starting `@`, `+`, `-`, tab (`@SUM(1)`, `+1`, `-1`, `\tx`). Expected: the sku cell is not interpreted as a formula.
  Actor: a merchant types a sku (free text per the ticket); finance opens the file in a spreadsheet, which evaluates the cell (formula/DDE injection). Any cart path reaches it (add, merge, from_dict).
  Expected: a sku field whose first character is `=`, `+`, `-`, `@`, tab or CR is exported as text (e.g. prefixed with `'`, then RFC 4180 quoted as needed), for all of them; add a test; the three acceptance outputs stay unchanged.
Non-blocking: none.
Pre-existing: Cart.from_dict does not validate price/qty (a restored session can hold negative or non-int values that export as-is).
Tried: ran ./scripts/check (OK); acceptance outputs, commas/quotes/newline/CR/accents quoting, empty cart, insertion order, all correct; tests cover each acceptance check; scope is export + tests only.

## Round 2 (head 1ae670f)
**Review: valid**
B1: fixed. In a clean clone of 1ae670f, skus `=cmd|x`, `@SUM(1)`, `+1`, `-1`, tab, CR export prefixed with `'` (quoted when they hold a comma, quote or CR); via add and from_dict. `tests.test_export` (6) and `./scripts/check` pass.
Fix diff: export.py and tests only; no assertion weakened or removed; the three acceptance outputs unchanged.
Non-blocking: none.
