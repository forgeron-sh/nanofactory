## Brief

- Goal: a person can print a readable cart report from a saved cart with one command.
- Surface: `python3 -m shop report` reads a cart (the `Cart.to_dict` JSON) on stdin and prints an aligned table on stdout.
- Structure: a pure `render(cart)` in `shop/report.py`, a `main` that does the I/O, and a thin `shop/__main__.py`.
- Must: the output is exactly the format of Surface; money is shown from integer cents by integer math.
- Must not: read private names of `Cart` (`_lines`); print anything on stdout when the input is invalid; use floats.

## Surface

```
$ echo '{"pear":{"price":150,"qty":2},"apple":{"price":99,"qty":1}}' | python3 -m shop report
Cart report
apple 1 x 0.99 EUR = 0.99 EUR
pear  2 x 1.50 EUR = 3.00 EUR
Total: 3.99 EUR (3 units)
```

Format, line by line:

1. `Cart report`.
2. One line per sku, sorted by sku (plain string order): `{sku:<W} {qty:>Q} x {unit:>M} EUR = {line:>M} EUR`, where `W` is the length of the longest sku, `Q` the number of digits of the largest quantity, and `M` the length of the longest money string among all unit prices and line totals of the report. All lines are therefore aligned.
3. `Total: {total:>M} EUR ({units} units)`, `units` being the sum of the quantities, always the word `units`.
4. An empty cart prints `Cart report` then `(empty)`, and no total line.

Money is `<whole>.<two digits>` from integer cents (`5` is `0.05`, `1250` is `12.50`, `100000` is `1000.00`), no thousands separator.

Exit code 0 on success. When stdin is not valid JSON, or not a cart (an object of `{"price": int, "qty": int}` lines), print `error: invalid cart` on stderr, nothing on stdout, exit code 2. Any other subcommand than `report`, or none: print `usage: python3 -m shop report` on stderr, exit code 2.

## Structure

- `shop/report.py`: `render(cart) -> str` is pure (no I/O) and returns the text with its final newline; `main(argv, stdin, stdout, stderr) -> int` reads, builds the cart with `Cart.from_dict`, writes, and returns the exit code.
- `shop/__main__.py` only calls `main` with the real streams and exits with its result.
- The report uses the public API of `Cart` only (`skus`, `quantity`, `subtotal_cents`, `to_dict`, `from_dict`). Where it needs a unit price it takes it from `to_dict()`.

## Out of scope

Colours, other currencies, other commands, a file argument, README changes.

## Open questions

## Sources

- Product chat, 2026-12-11.

## Details

- Status: agreed
- Attached to: P-NF-9
- Origin: Claude chat, 2026-12-11
