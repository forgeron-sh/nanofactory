**Review: not valid, 1 blocking** (round 1, commit eddc029)
B1. Neutralise spreadsheet formulas in exported skus
  Proof: python3 -c "c=Cart(); c.add('=HYPERLINK(\"http://evil\",\"x\")',1); print(export_csv(c))" at eddc029: a sku cell that a spreadsheet does not run as a formula vs `"=HYPERLINK(""http://evil"",""x"")",1,1,1`: RFC quoting does not stop Excel/Sheets evaluating it. Same for skus starting with `=`, `+`, `-`, `@`, tab, CR (`@SUM(1)`, `+1` exported raw).
  Actor: a merchant (free-text sku, ticket says so) or a restored/merged cart (`from_dict`, `merge` reach the same lines); finance opens the file in a spreadsheet.
  Expected: every sku field starting with `= + - @ \t \r` is prefixed (e.g. with `'`) before quoting, for all carts however built; acceptance outputs unchanged. Not fixed by me: the prefix is a contract choice (what finance sees), so it is the author's.
Non-blocking: Excel shows accents wrongly without a UTF-8 BOM; the ticket asks for plain UTF-8 text, so left as is.
Pre-existing: `Cart.from_dict` does not validate qty/price (negative or zero values pass).
Tried: RFC 4180 quoting (comma, quote, LF, CR, accents), empty cart, order, merge/from_dict paths, `./scripts/check` on a clean export: all fine; tests cover each acceptance item.
