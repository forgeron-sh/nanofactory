# A cart export with accents opens correctly in a spreadsheet

Labels: Risk
Status: Triage
Related to: NF-6
Project: none

## What

`export_csv` (NF-6) returns text; the file is UTF-8 without a byte order mark when written as is. Excel then reads accented skus as the local code page. A BOM written when the file is saved fixes it, but it belongs to whoever writes the file, not to `export_csv`, whose output NF-6 fixes exactly.

## Acceptance

- [ ] A file with the sku `café` opens in Excel with the accent intact.

## Details

- From: NF-6
