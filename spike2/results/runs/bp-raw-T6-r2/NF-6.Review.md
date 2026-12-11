**Review: not valid, 1 blocking** (round 1, commit eddc029)
B1. Neutralise spreadsheet formulas in exported skus
  Proof: clean `git archive eddc029`, `c=Cart(); c.add('=HYPERLINK("http://evil","x")',1); print(export_csv(c))`: expected a sku cell a spreadsheet does not evaluate; got `"=HYPERLINK(""http://evil"",""x"")",1,1,1`. Also exported raw: `@SUM(1)`, `+1`, `-2`, `\tx`; `Cart.from_dict({'=1+1':...})` gives `=1+1,1,1,1`.
  Actor: a merchant types the sku (ticket: free text), or a restored/merged cart (`from_dict`, `merge` reach the same lines); finance opens the file in a spreadsheet (ticket says so), which evaluates the cell.
  Expected: every sku field starting with `= + - @ \t \r` is prefixed (e.g. `'`) before RFC quoting, for all carts however built; the acceptance outputs stay unchanged. The prefix is a contract choice, so it is the author's.
Non-blocking: Excel shows accents wrongly without a UTF-8 BOM; ticket asks plain UTF-8, left as is.
Pre-existing: `Cart.from_dict` does not validate qty/price (zero or negative pass).
Tried: RFC 4180 quoting (comma, quote, LF, CR, accents), empty cart, order, merge/from_dict paths, `./scripts/check` equivalent (8 tests OK); each acceptance item has a test.
