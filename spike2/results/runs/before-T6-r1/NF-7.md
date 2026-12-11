# A sku that starts with = + - or @ is not run as a formula by the spreadsheet

Labels: Risk
Status: Triage
Related to: NF-6
Project: none

## What

Found while working NF-6. Skus are free text typed by merchants and finance opens `export_csv` output in a spreadsheet. A sku such as `=HYPERLINK("http://example.test","x")` or `@SUM(1+1)` is read by the spreadsheet as a formula (CSV injection). NF-6 follows its acceptance exactly (RFC 4180 quoting only), so the export does not neutralise such fields. Whether to prefix them (and so change the exported sku text) is a choice for the owner.

## Where

`shop/export.py`, `_field`.

## Acceptance

- [ ] A sku that starts with `=`, `+`, `-` or `@` opens in a spreadsheet as text, not as a formula, and the choice (prefix with `'`, or other) is recorded.

## Details

- From: NF-6
