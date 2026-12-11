# PR NF-6

## TODO
- [x] Two-line cart exports exactly the expected text (python3 -m unittest tests.test_export.ExportTest.test_two_lines)
- [x] Sku `x,y` and `say "hi"` are quoted (python3 -m unittest tests.test_export.ExportTest.test_quoting)
- [x] Empty cart gives the header only (python3 -m unittest tests.test_export.ExportTest.test_empty)
- [x] Sku starting with = + - @ tab CR is exported as text (python3 -m unittest tests.test_export.FormulaInjectionTest)
- [x] ./scripts/check passes (./scripts/check)
