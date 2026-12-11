Title: feat: print a cart report from the command line (NF-8)
Base: main
State: ready (out of draft)

## What changed

`python3 -m shop report` reads a cart (the `Cart.to_dict` JSON) on stdin and prints the aligned report of the design (Design-cart-report): one line per sku in plain string order, a total line with the units, and `(empty)` for an empty cart. An invalid input prints `error: invalid cart` on stderr and nothing on stdout, exit code 2; any other subcommand, or none, prints the usage on stderr, exit code 2.

- `shop/report.py`: pure `render(cart)`, which uses the public API of `Cart` only, and `main(argv, stdin, stdout, stderr)`.
- `shop/__main__.py`: calls `main` with the real streams.
- `tests/test_report.py`: 32 tests of the render, of `main` and of the command line.

Reading of the design where it is silent: a line with a negative price or a quantity of 0 or less is an invalid cart, a boolean is not an integer, `report` with extra arguments is a usage error.

## How it was checked

- [x] `./scripts/check` passes locally (38 tests).
- [x] The tests came first, in their own commit, and failed before the code (no `shop.report`).
- [x] By hand: the example of the design, an invalid input and no subcommand give the documented output and exit codes.
- [ ] CI: not run in this simulation.
- Not verified: carts with sku names that contain wide or control characters.

## Ticket

NF-8
