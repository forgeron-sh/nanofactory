**Review: not valid, 1 blocking**
B1. Neutralize spreadsheet formulas in exported skus
  Proof: in a clean `git archive nf-6` (6e1948e), `c=Cart(); c.add('=HYPERLINK("http://evil","x")',100,1); c.add('@SUM(1)',1,1); c.add('-2+3',1,1); export_csv(c)` gives lines `"=HYPERLINK(""http://evil"",""x"")",100,1,100`, `@SUM(1),1,1,1`, `-2+3,1,1,1`: cells starting with `=`, `+`, `-`, `@` (also tab/CR) are written as typed.
  Actor: a merchant types the sku (ticket: "free text typed by merchants"); finance opens the file in a spreadsheet (ticket), which evaluates it as a formula (data exfiltration, link, command). The author flagged it as "Not verified", it is not covered by any test.
  Expected: every sku (the whole class: leading `= + - @`, tab, CR) is exported so a spreadsheet reads it as text (e.g. prefix `'`), RFC 4180 quoting kept, the ticket's examples (`a`, `b`, `x,y`, `say "hi"`) unchanged, plus a test for each trigger character.
Non-blocking: the diff commits `__pycache__/*.pyc` files (tests/ and shop/), outside the scope.
Pre-existing: none.
Tried: `./scripts/check` on the clean archive (12 tests OK); acceptance examples; quoting of comma, quote, newline, accents; every cart path (add, merge, from_dict, importer.load_cart) in cart order; `\n` endings only.
