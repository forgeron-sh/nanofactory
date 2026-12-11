**Done**

# DES-1 Design: the text receipt of an order

## Brief

- Outcome: `render(summary, lines)` (`shop/receipt.py`) returns the receipt as plain text, 32 columns wide, fixed layout.
- Money: input integer cents; text shows units with exactly two decimals, `.` separator, no symbol, `-` for negatives. No floats.
- It only displays the numbers it is given, never recomputes tax, discount or shipping; it raises ValueError on an inconsistent summary.
- `lines` is a list of (sku, unit_price_cents, qty). Must not depend on Cart.

## Surface

summary = {"subtotal": 600, "discount": 100, "taxable": 500, "tax": 100, "shipping": 490, "total": 1090}; lines = [("a", 250, 2), ("b", 100, 1)]. Output exactly (each line 32 chars, one trailing newline):

```text
RECEIPT
================================
a             2 x   2.50    5.00
b             1 x   1.00    1.00
--------------------------------
Subtotal                    6.00
Discount                   -1.00
Taxable                     5.00
Tax                         1.00
Shipping                    4.90
--------------------------------
Total                      10.90
```

Cart line: sku left 12, qty right 3, " x ", unit price right 6, line total right 8. Summary line: label left 22, amount right 10. Discount printed negative; discount 0 prints 0.00 (never -0.00).

## Behaviour

- Inconsistent summary (missing key, non-int or bool amount, subtotal-discount != taxable, taxable+tax+shipping != total, sum(price*qty) != subtotal) raises ValueError.
- Empty cart: header, no lines, summary with 0.00. Sku longer than 12 is cut.

## Open questions

- [OPEN: width 32?] proposed yes.
