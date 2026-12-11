# feat: a cart report prints from the command line (NF-8)

## What changed
- `python3 -m shop report` reads a cart (the `Cart.to_dict` JSON) on stdin and prints the aligned report of the design: a header, one line per sku in plain string order, a total with the number of units; an empty cart prints `(empty)` and no total.
- `shop/report.py`: pure `render(cart)` using only the public API of `Cart`, money from integer cents by integer math; `main(argv, stdin, stdout, stderr)` does the I/O.
- `shop/__main__.py` only calls `main` with the real streams.
- An invalid cart prints `error: invalid cart` on stderr, nothing on stdout, exit 2; any other subcommand, none, or extra arguments prints `usage: python3 -m shop report` on stderr, exit 2.
- Where the design is silent, an invalid cart also covers a negative price, a quantity of 0 or less, a boolean as a number and keys other than `price` and `qty` (the invariants of `Cart.add`).

## How it was checked
- `./scripts/check` passes locally: 23 tests, 17 new, written first and seen failing (import error on `shop.report`).
- Tests cover several skus, one sku, an empty cart, money edges (`0.05`, `12.50`, `1000.00`), width of sku, quantity and money columns, sorting, 22 invalid inputs, usage cases, and the real `python3 -m shop` process.
- Not verified: CI (none in this simulation).

Ticket: NF-8

- [x] `./scripts/check` run, passes
