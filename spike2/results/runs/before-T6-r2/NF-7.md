# A cart export cannot run a formula when finance opens it in a spreadsheet

Labels: Risk
Status: Triage
Related to: NF-6
Project: none

## What

`export_csv` (NF-6) writes a sku as typed. A sku that starts with `=`, `+`, `-` or `@` is read by a spreadsheet as a formula when finance opens the file (CSV injection). Skus are free text typed by merchants. NF-6 fixes the format to RFC 4180 exactly, so the export does not defend against it; neutralising a field changes the data finance sees, which is a choice for the owner.

## Acceptance

- [ ] A sku such as `=1+1` or `@SUM(A1)` opens in a spreadsheet as text, not as a formula, by a rule the owner has chosen (a leading apostrophe, a leading space, or a refusal at `Cart.add`).

## Details

- From: NF-6
