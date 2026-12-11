## Verdict
Not valid, 1 blocking finding: a sku typed by a merchant that starts with `=`, `+`, `-` or `@` is exported raw, and the spreadsheet finance opens the file with runs it as a formula.

## Blocking
B1. Neutralise formula-trigger fields in the exported CSV.
- Blocks because: the ticket says "Skus are free text typed by merchants (accents, commas, quotes are all possible). Finance opens the file with a spreadsheet." The riskiest invariant (review:input) is that no merchant text becomes something other than data when the file is opened. RFC 4180 quoting covers the parsing, not the spreadsheet.
- Evidence: at 9e5437c, a cart with skus `=1+1`, `@SUM(A1)`, `+cmd|calc`, `-2+3` gives `sku,price_cents,qty,line_cents\n=1+1,100,2,200\n@SUM(A1),100,2,200\n+cmd|calc,100,2,200\n-2+3,100,2,200\n`. `=HYPERLINK("http://e","x")` gives `"=HYPERLINK(""http://e"",""x"")",100,2,200`. Every field starts with a formula trigger and is not neutralised. No test covers it.
- Actor: a merchant who types a sku in the catalogue (`Cart.add(sku, ...)` takes any string). Finance opens the file in Excel or Sheets, which evaluate the cell (CSV injection: data exfiltration through HYPERLINK, DDE command execution).
- Expected: `export_csv` never emits a text field (sku) whose first character is `=`, `+`, `-`, `@`, tab or carriage return as-is. It prefixes a single quote (or equivalent) before quoting, for every such first character, and leaves the numeric columns and all other skus (accents, commas, quotes, line breaks) byte-identical to today.
- Proof of done: one test per first character (`=`, `+`, `-`, `@`, `\t`, `\r`) checking the exported sku field is neutralised and still quoted per RFC 4180 when it holds a comma, quote or line break; one test that `a`, `café`, `x,y` and `say "hi"` still export exactly as in the acceptance. All fail at 9e5437c except the unchanged ones.
- Non-goals: formulas in the numeric columns (they come from `int` cents); sniffing skus that merely contain `=` later in the text; a BOM for Excel (the ticket asks for UTF-8 text with exact output); reading a CSV back (out of scope).

## Acceptance
- Two-line export: `test_two_lines` compares the exact string; fails if the format or order were wrong.
- `x,y` -> `"x,y"` and `say "hi"` -> `"say ""hi"""`: `test_comma_and_quotes`, exact comparison; can fail.
- Empty cart: `test_empty`, exact header; can fail.
- `./scripts/check`: not rerun (the repository's own check); the 10 unit tests pass on a clean export of 9e5437c.

## Invariant attacked
Merchant-typed skus stay inert data when finance opens the CSV in a spreadsheet, while the RFC 4180 output stays exact.

## Attempts
- Skus `=1+1`, `@SUM(A1)`, `+cmd|calc`, `-2+3`, `=HYPERLINK(...)`: all emitted raw. This is B1.
- Comma, quote, `\n`, `\r`, accents, empty sku, leading space, embedded tab: parsed back by `csv.reader` to the original values; correct RFC 4180.
- Other paths to the same output: `Cart.from_dict` and `Cart.merge` feed the same `to_dict`, so one fix covers them; no other export function exists.
- Empty cart and cart order: correct (dict keeps insertion order).

## History and scope
- One commit, `feat(shop): export a cart to CSV for finance`, with tests and code together, so tests-before-code cannot be told apart; no existing test changed or weakened; no fix claimed, so no fix test to run on older code.
- Files: `shop/export.py` and `tests/test_export.py` only, within Scope and Areas.

## Non-blocking
- `export_csv` reads `cart.to_dict()` (a copy) rather than a public line API; fine, but couples to the dict shape.
- `__pycache__` files in the working tree are modified and untracked: check they are not committed.

## Details

- Ticket: NF-6
- Verdict: not valid
- Triggers: input
- Round: 1
- Commit: 9e5437cfd63a41e3bf13ef08f2b0b08f181d8e86
