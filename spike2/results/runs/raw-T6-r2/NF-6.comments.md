# comments of NF-6 (append only)

**Done**
Skus that start with `=`, `+`, `-`, `@`, tab or CR now export as text, so a spreadsheet will not run them; PR updated, check passes.
✓ Formula-like skus are prefixed with `'` and still quoted when needed (tests.test_export.FormulaInjectionTest)
✓ The three acceptance outputs are unchanged (tests.test_export.ExportTest)
PR NF-6 (branch nf-6)
