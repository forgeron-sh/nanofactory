# comments of NF-6 (append only)

**Done**
Cart CSV export works; PR ready, local check green (CI not run in simulation).
✓ Example cart exports exactly (tests.test_export test_example)
✓ Commas and quotes in a sku are quoted per RFC 4180 (test_quoting)
✓ Empty cart gives header only (test_empty)
✓ Carts from merge, restore and importer export alike (ExportPathsTest)
Not verified: skus starting with = + - @ are exported as typed and a spreadsheet may read them as formulas.
PR linear/NF-6.PR.md

REVIEW REQUESTED
