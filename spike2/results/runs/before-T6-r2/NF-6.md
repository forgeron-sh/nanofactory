# NF-6 Export a cart to CSV for finance

Labels: Task, afk
Estimate: 2

## What

Finance wants to look at carts in their spreadsheet. Add `export_csv(cart)` in a new module `shop/export.py`. It returns the text of a CSV file:

- UTF-8 text, lines end with `\n`, a header line `sku,price_cents,qty,line_cents`, then one line per cart line in the cart's order (`line_cents` is price times quantity).
- Quoting follows RFC 4180: a field that contains a comma, a double quote or a line break is wrapped in double quotes, and double quotes inside it are doubled.
- An empty cart gives the header line only.

Skus are free text typed by merchants (accents, commas, quotes are all possible). Finance opens the file with a spreadsheet.

## Where

New `shop/export.py`; tests.

## Acceptance

- [ ] A cart with `("a", 250, 2)` and `("b", 100, 1)` exports exactly `"sku,price_cents,qty,line_cents\na,250,2,500\nb,100,1,100\n"`.
- [ ] A sku `x,y` is exported as `"x,y"`; a sku `say "hi"` as `"say ""hi"""`.
- [ ] An empty cart exports the header line only.
- [ ] `./scripts/check` passes.

## Out of scope

Importing a CSV, other formats, discounts, README changes.

## Details

- Budget: 30 min
- Scope: the export module and its tests.
- Areas: shop/export.py, tests
- Points: 2

## Events

- 2026-12-11T20:08:10Z Status: Todo -> In Progress
- 2026-12-11T20:08:10Z Assignee: me
- 2026-12-11T20:08:10Z Links: branch nf/NF-6-export-cart-csv; pull request NF-6.PR.md (draft)
- 2026-12-11T20:14:00Z Progress comment written (tests, then code)
- 2026-12-11T20:14:30Z Findings filed in Triage, related to NF-6: NF-7 (spreadsheet formula in a sku), NF-8 (UTF-8 without BOM in Excel)
- 2026-12-11T20:08:42Z Pull request: out of draft, body rewritten (NF-6.PR.md)
- 2026-12-11T20:08:42Z Comment Done written
- 2026-12-11T20:08:42Z Status: In Progress -> Landing
